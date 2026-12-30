"""Photo Archive Shrinker: makes delivered JPG photos about 3 times smaller with jpegli.

  shrink.py FOLDER                 simulation: counts, changes nothing
  shrink.py FOLDER --sample 5      writes 5 before/after pairs to compare by eye
  shrink.py FOLDER --run           shrinks; the originals are moved to "FOLDER_originals"
  shrink.py FOLDER --undo          puts every original back

EXIF, XMP, IPTC and the color profile are copied byte for byte from the original.
"""
import argparse
import csv
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
JOURNAL = "_shrink_journal.csv"
TMP = ".shrink-tmp"
STILL_LARGE = 5   # mean of the luma quantization table: about 1-3 for quality 95-100, 8-12 for quality 80
# The standard luma table (zigzag order) that libjpeg, Windows and many phones scale by quality. Its mean at quality 92-95 is 6-9,
# as high as in photos this tool made at --quality 88-92, so it is recognised exactly instead of raising STILL_LARGE.
_STD = (16, 11, 12, 14, 12, 10, 16, 14, 13, 14, 18, 17, 16, 19, 24, 40, 26, 24, 22, 22, 24, 49, 35, 37, 29, 40, 58, 51, 61, 60, 57, 51,
        56, 55, 64, 72, 92, 78, 64, 68, 87, 69, 55, 56, 80, 109, 81, 87, 95, 98, 103, 104, 103, 62, 77, 113, 121, 112, 100, 120, 92, 101, 103, 99)
STANDARD_HIGH = {bytes(max(1, (v * (200 - 2 * q) + 50) // 100) for v in _STD) for q in range(92, 96)}
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def encoder():
    for p in (HERE / "cjpegli.exe", HERE / "tools" / "cjpegli.exe"):
        if p.exists():
            return str(p)
    return shutil.which("cjpegli") or sys.exit("cjpegli.exe not found. Use the ZIP, or run get-cjpegli.ps1.")


# ---------- JPEG structure ----------

def segments(data):
    """[(marker, start, end)] for everything before the image data, plus the offset where the image data starts."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file")
    out, i = [], 2
    while True:
        while data[i:i + 2] == b"\xff\xff":
            i += 1
        if i + 4 > len(data) or data[i] != 0xFF:
            raise ValueError("damaged JPEG header")
        marker, size = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
        if marker == 0xDA:
            return out, i
        if size < 2 or i + 2 + size > len(data):
            raise ValueError("damaged JPEG header")
        out.append((marker, i, i + 2 + size))
        i += 2 + size


def quant_mean(data):
    for marker, a, b in segments(data)[0]:
        if marker == 0xDB:
            wide = data[a + 4] >> 4
            t = data[a + 5:a + 5 + (128 if wide else 64)]
            return sum(int.from_bytes(t[k:k + 2], "big") for k in range(0, 128, 2)) / 64 if wide else sum(t) / 64
    raise ValueError("no quantization table")


def still_large(data):
    return quant_mean(data) < STILL_LARGE or any(m == 0xDB and data[a + 5:a + 69] in STANDARD_HIGH for m, a, _ in segments(data)[0])


def frame(data):
    for marker, a, _ in segments(data)[0]:
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(data[a + 7:a + 9], "big"), int.from_bytes(data[a + 5:a + 7], "big"), data[a + 9]
    raise ValueError("no image size")


def with_metadata(original, small):
    """The new image with the original's EXIF, XMP, IPTC, comment and color profile."""
    def kept(data, m, a):   # not JFIF/Adobe (they describe the encoding) and not MPF (it holds file offsets)
        return (0xE1 <= m <= 0xED or m in (0xEF, 0xFE)) and not (m == 0xE2 and data[a + 4:a + 8] == b"MPF\0")
    icc = lambda data, m, a: m == 0xE2 and data[a + 4:a + 15] == b"ICC_PROFILE"
    segs, _ = segments(original)
    meta = b"".join(original[a:b] for m, a, b in segs if kept(original, m, a))
    has_icc = any(icc(original, m, a) for m, a, _ in segs)
    segs2, start = segments(small)
    head, rest = b"", b""
    for m, a, b in segs2:
        if m == 0xE0:
            head += small[a:b]
        elif not kept(small, m, a) or (icc(small, m, a) and not has_icc):
            rest += small[a:b]
    return b"\xff\xd8" + head + meta + rest + small[start:]


# ---------- shrinking one photo ----------

def smaller(cjpegli, src, quality):
    """The shrunken photo as bytes. Raises ValueError if the result is not clearly better."""
    data = Path(src).read_bytes()
    if data.rstrip(b"\0")[-2:] != b"\xff\xd9":   # cut short, or a motion photo with a video after the image
        raise ValueError("incomplete, or it has extra data after the image")
    with tempfile.TemporaryDirectory(prefix="shrink-") as d:
        Path(d, "a.jpg").write_bytes(data)   # plain names: cjpegli may not open paths with special letters
        r = subprocess.run([cjpegli, "a.jpg", "b.jpg", "-q", str(quality)], cwd=d, capture_output=True, creationflags=NO_WINDOW)
        if r.returncode or not Path(d, "b.jpg").exists():
            raise ValueError("cjpegli could not read it")
        out = with_metadata(data, Path(d, "b.jpg").read_bytes())
    if frame(out) != frame(data):
        raise ValueError("the result has another size or color type")
    if out[-2:] != b"\xff\xd9":
        raise ValueError("the result is incomplete")
    if len(out) > len(data) * 0.9:
        raise ValueError("it would not get at least 10% smaller")
    return data, out


def sha(data):
    return hashlib.sha256(data).hexdigest()


def shrink_one(cjpegli, src, orig, quality):
    st = os.stat(src)
    data, out = smaller(cjpegli, src, quality)
    if os.path.lexists(orig):
        raise ValueError(f"an original is already stored at {orig}")
    tmp = f"{src}{TMP}"
    try:
        with open(tmp, "wb") as f:
            f.write(out)
            f.flush()
            os.fsync(f.fileno())
        if Path(tmp).read_bytes() != out:
            raise ValueError("the new file was not written correctly")
        os.makedirs(os.path.dirname(orig), exist_ok=True)
        if os.path.splitdrive(src)[0].lower() == os.path.splitdrive(orig)[0].lower():
            os.rename(src, orig)
        else:   # another drive: the original leaves only after its copy is verified
            shutil.copy2(src, orig)
            if sha(Path(orig).read_bytes()) != sha(data):
                os.remove(orig)
                raise ValueError("the copy of the original did not verify")
            os.remove(src)
        try:
            os.rename(tmp, src)
        except OSError:
            shutil.move(orig, src)
            raise
        os.utime(src, ns=(st.st_atime_ns, st.st_mtime_ns))
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    return len(data), len(out), sha(out)


# ---------- whole folder ----------

def photos(root, originals, exclude):
    rx = re.compile(exclude, re.I) if exclude else None
    skip = os.path.normcase(originals)
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if os.path.normcase(os.path.join(d, x)) != skip and not os.path.islink(os.path.join(d, x))]
        for n in sorted(names):
            p = os.path.join(d, n)
            if n.lower().endswith((".jpg", ".jpeg")) and not os.path.islink(p) and not (rx and rx.search(os.path.relpath(p, root))):
                yield p


def scan(root, originals, exclude):
    large, done, bad = [], 0, []
    for p in photos(root, originals, exclude):
        try:
            with open(p, "rb") as f:
                large_enough = still_large(f.read(1 << 20))   # shortcut: headers over 1 MB count as unreadable, raise it if one shows up
            if large_enough:
                large.append(p)
            else:
                done += 1
        except (OSError, ValueError) as e:
            bad.append((p, str(e)))
    return large, done, bad


def gb(n):
    return f"{n / 1e9:.2f} GB" if n >= 1e8 else f"{n / 1e6:.1f} MB"


def run(root, originals, files, quality, jobs):
    cj = encoder()
    os.makedirs(originals, exist_ok=True)
    journal, new = os.path.join(originals, JOURNAL), False
    new = not os.path.exists(journal)
    before = after = ok = 0
    errors, t0 = [], time.time()

    def work(p):
        rel = os.path.relpath(p, root)
        try:
            return rel, shrink_one(cj, p, os.path.join(originals, rel), quality), ""
        except (OSError, ValueError) as e:
            return rel, None, str(e)

    with open(journal, "a", encoding="utf-8", newline="") as f, ThreadPoolExecutor(jobs) as pool:
        w = csv.writer(f)
        if new:
            w.writerow(["file", "before", "after", "sha256_after"])
        try:
            for i, (rel, r, err) in enumerate(pool.map(work, files), 1):
                if r:
                    ok, before, after = ok + 1, before + r[0], after + r[1]
                    w.writerow([rel, *r])
                    f.flush()
                else:
                    errors.append((rel, err))
                if i % 50 == 0 or i == len(files):
                    left = (time.time() - t0) / i * (len(files) - i) / 60
                    print(f"  {i}/{len(files)}  {gb(before)} -> {gb(after)}  about {left:.0f} min left", flush=True)
        except KeyboardInterrupt:
            pool.shutdown(cancel_futures=True)
            print("\nStopped. Run the same command again to continue.")
            return 1
    print(f"\nDone: {ok} photos, {gb(before)} -> {gb(after)}. Left unchanged: {len(errors)}.")
    for rel, err in errors[:20]:
        print(f"  unchanged: {rel}: {err}")
    print(f"The originals are in: {originals}\nThe space is free only after you check the photos and delete that folder yourself.")
    return 1 if errors else 0


def undo(root, originals):
    if not os.path.isdir(originals):
        sys.exit(f"No originals folder: {originals}")
    known = {}
    journal = os.path.join(originals, JOURNAL)
    if os.path.exists(journal):
        with open(journal, encoding="utf-8", newline="") as f:
            known = {r["file"]: r["sha256_after"] for r in csv.DictReader(f)}
    back, kept = 0, []
    for orig in list(photos(originals, "", "")):
        rel = os.path.relpath(orig, originals)
        dst = os.path.join(root, rel)
        # a photo edited after shrinking is somebody's work: never overwrite it
        if os.path.exists(dst) and sha(Path(dst).read_bytes()) != known.get(rel):
            kept.append(rel)
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(dst):
            os.remove(dst)
        shutil.move(orig, dst)
        back += 1
    print(f"Originals put back: {back}.")
    for rel in kept:
        print(f"  not touched, changed after shrinking: {rel} (the original stays in {originals})")
    if not kept:
        if os.path.exists(journal):
            os.remove(journal)
        for d, _, _ in os.walk(originals, topdown=False):
            try:
                os.rmdir(d)
            except OSError:
                pass
    return 1 if kept else 0


def sample(root, files, quality, n):
    out = Path(f"{root}_sample")
    out.mkdir(exist_ok=True)
    cj, step = encoder(), max(1, len(files) // n)
    for p in files[::step][:n]:
        try:
            data, small = smaller(cj, p, quality)
        except ValueError as e:
            print(f"  {os.path.basename(p)}: {e}")
            continue
        name = Path(p).stem
        (out / f"{name}_1_before.jpg").write_bytes(data)
        (out / f"{name}_2_after.jpg").write_bytes(small)
        print(f"  {name}: {gb(len(data))} -> {gb(len(small))}")
    print(f"Compare them at 100%: {out}")
    return 0


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--run", action="store_true", help="shrink the photos")
    g.add_argument("--undo", action="store_true", help="put the originals back")
    g.add_argument("--sample", type=int, metavar="N", help="write N before/after pairs")
    ap.add_argument("--quality", type=int, default=80, help="60 to 95, default 80")
    ap.add_argument("--jobs", type=int, default=max(1, min(6, (os.cpu_count() or 2) - 2)), help="photos at the same time")
    ap.add_argument("--originals", help='where the originals go, default "FOLDER_originals"')
    ap.add_argument("--exclude", help="skip paths that match this regular expression, for example \"album|print\"")
    a = ap.parse_args(argv)
    ask = not a.folder
    if ask:
        print(__doc__)
        a.folder = input("Drag the photo folder here and press Enter: ").strip().strip('"')
    root = os.path.abspath(a.folder)
    if not os.path.isdir(root) or os.path.dirname(root) == root:
        sys.exit("Give a folder with photos, not a whole drive.")
    if not 60 <= a.quality <= 95:
        sys.exit("--quality must be between 60 and 95.")
    originals = os.path.abspath(a.originals or f"{root}_originals")
    if os.path.normcase(originals) == os.path.normcase(root):
        sys.exit("--originals must be another folder.")
    if a.undo:
        return undo(root, originals)
    files, done, bad = scan(root, originals, a.exclude)
    size = sum(os.path.getsize(p) for p in files)
    print(f"To shrink: {len(files)} photos, {gb(size)}. Already small: {done}. Unreadable: {len(bad)}.")
    for p, e in bad[:20]:
        print(f"  unreadable: {os.path.relpath(p, root)}: {e}")
    if not files:
        return 0
    if a.sample:
        return sample(root, files, a.quality, max(1, a.sample))
    if ask and input('Type YES to shrink them, or press Enter to stop: ').strip() == "YES":
        a.run = True
    if not a.run:
        print("Simulation: nothing was changed. Add --run to shrink them.")
        return 0
    return run(root, originals, files, a.quality, max(1, a.jobs))


if __name__ == "__main__":
    code = main()
    if len(sys.argv) == 1:
        input("Press Enter to close.")
    sys.exit(code)

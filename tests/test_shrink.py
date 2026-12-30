"""Real encoder, generated photos. Needs Pillow and cjpegli.exe (get-cjpegli.ps1). py -B tests\\test_shrink.py"""
import io, os, random, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import shrink as s
from PIL import Image, ImageCms, ImageFilter


def photo(path, q=98, size=(900, 600), mode="RGB", **kw):
    random.seed(str(path.name))
    im = Image.frombytes("RGB", (90, 60), random.randbytes(90 * 60 * 3)).resize(size).filter(ImageFilter.GaussianBlur(2)).convert(mode)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, quality=q, subsampling=0, **kw)
    return im


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.root = Path(self.t.name, "Nuntă Ștefan 写真")
        self.orig = Path(f"{self.root}_originals")

    def tearDown(self):
        self.t.cleanup()

    def go(self, *a):
        out = io.StringIO()
        with redirect_stdout(out):
            sys.stdout.reconfigure = lambda **k: None
            code = s.main([str(self.root), *a])
        return code, out.getvalue()

    def files(self, d):
        return {str(p.relative_to(d)): p.read_bytes() for p in Path(d).rglob("*") if p.is_file()}

    def test_simulation_changes_nothing(self):
        photo(self.root / "a.jpg")
        before = self.files(self.t.name)
        self.assertEqual(self.go()[0], 0)
        self.assertEqual(before, self.files(self.t.name))

    def test_standard_quality_95_is_shrunk_once(self):
        for q in (85, 91, 92, 95):   # 92 and up are large, although their tables look as coarse as some jpegli ones
            photo(self.root / f"{q}.jpg", q=q)
        self.go("--run")
        self.assertEqual(sorted(p.name for p in self.orig.glob("*.jpg")), ["92.jpg", "95.jpg"])
        self.assertIn("To shrink: 0 photos", self.go()[1])

    def test_own_output_is_never_shrunk_again(self):
        for q in (80, 88, 90, 92):
            photo(self.root / "a.jpg")
            self.assertFalse(s.still_large(s.smaller(s.encoder(), self.root / "a.jpg", q)[1]), q)

    def test_run_metadata_and_undo(self):
        ex = Image.Exif(); ex[0x0112] = 6; ex[0x010F] = "Camera"; ex[0x9003] = "2026:06:14 12:00:00"
        icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
        old = photo(self.root / "ziua" / "ă 1.JPG", exif=ex, icc_profile=icc, comment=b"hello")
        os.utime(self.root / "ziua" / "ă 1.JPG", (1e9, 1e9))
        photo(self.root / "small.jpg", q=70)
        before = self.files(self.root)
        self.assertEqual(self.go("--run")[0], 0)
        p = self.root / "ziua" / "ă 1.JPG"
        self.assertLess(p.stat().st_size, len(before[str(Path("ziua/ă 1.JPG"))]) * .7)
        self.assertEqual(int(p.stat().st_mtime), 10**9)
        im = Image.open(p)
        self.assertEqual((im.size, im.info["icc_profile"], im.info["comment"]), (old.size, icc, b"hello"))
        self.assertEqual((im.getexif()[0x0112], im.getexif()[0x010F]), (6, "Camera"))
        diff = sum(abs(a - b) for a, b in zip(im.convert("L").resize((60, 40)).tobytes(), old.convert("L").resize((60, 40)).tobytes())) / 2400
        self.assertLess(diff, 3)
        self.assertEqual((self.root / "small.jpg").read_bytes(), before["small.jpg"])
        self.assertIn("To shrink: 0", self.go("--run")[1])          # second run never compresses again
        self.assertEqual(self.go("--undo")[0], 0)
        self.assertEqual(before, self.files(self.root))
        self.assertFalse(self.orig.exists())

    def test_undo_keeps_edited_photo_and_restores_missing(self):
        for n in "ab":
            photo(self.root / f"{n}.jpg")
        a = (self.root / "a.jpg").read_bytes()
        self.go("--run")
        (self.root / "a.jpg").unlink()                              # as after a power cut
        photo(self.root / "b.jpg", q=60, size=(300, 200))
        b = (self.root / "b.jpg").read_bytes()
        self.assertEqual(self.go("--undo")[0], 1)
        self.assertEqual(((self.root / "a.jpg").read_bytes(), (self.root / "b.jpg").read_bytes()), (a, b))
        self.assertTrue((self.orig / "b.jpg").exists())

    def test_never_overwrites_a_stored_original(self):
        photo(self.root / "a.jpg")
        self.orig.mkdir(); (self.orig / "a.jpg").write_bytes(b"older original")
        before = (self.root / "a.jpg").read_bytes()
        self.assertEqual(self.go("--run")[0], 1)
        self.assertEqual(((self.root / "a.jpg").read_bytes(), (self.orig / "a.jpg").read_bytes()), (before, b"older original"))

    def test_damaged_and_excluded(self):
        photo(self.root / "album" / "x.jpg"); photo(self.root / "cut.jpg")
        d = (self.root / "cut.jpg").read_bytes(); (self.root / "cut.jpg").write_bytes(d[:300])
        (self.root / "fake.jpg").write_bytes(b"text")
        photo(self.root / "motion.jpg")
        with open(self.root / "motion.jpg", "ab") as f:
            f.write(b"video")
        before = self.files(self.root)
        self.go("--run", "--exclude", "album|print")
        self.assertEqual(before, self.files(self.root))

    def test_gray_and_sample(self):
        photo(self.root / "g.jpg", mode="L")
        self.assertEqual(self.go("--sample", "1")[0], 0)
        self.assertEqual(len(list(Path(f"{self.root}_sample").iterdir())), 2)
        self.assertEqual(self.go("--run")[0], 0)
        with Image.open(self.root / "g.jpg") as im:
            self.assertEqual(im.mode, "L")


if __name__ == "__main__":
    unittest.main()

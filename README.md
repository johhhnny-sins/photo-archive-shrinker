# Photo Archive Shrinker: Compress a Folder of JPG Photos, With Undo

![An old photo print of a scooter in front of the words Photo Archive](images/banner.png)

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Photo Archive Shrinker makes the JPG photos you already delivered about three times smaller, so your archive takes less space. It uses Google’s jpegli encoder on your own Windows PC, keeps the pixel size, EXIF, ratings and color profile, and moves every original to a separate folder.

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="Download for Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Leave a tip" height="46"></a>
</p>

**Why this one**

- **Undo for the whole folder**: the originals are moved aside and one command brings them back
- **Fast and small**: 1.6 times faster than Caesium in my test, with 10% smaller files at about the same measured quality
- **Safe by default**: it simulates first and keeps the EXIF data

> [!NOTE]
> **Early version (0.1).** Compare a few samples at 100% before you shrink a whole archive.

![Demo: Photo Archive Shrinker](images/demo.gif)

## What has been tested

| Setup | Status |
| --- | --- |
| 90 edited photos, Nikon Z 6II, 24 megapixels | 0.75 GB became 0.20 GB in 14 seconds. Metadata was the same, and undo gave back identical files. |
| 36,606 delivered photos, with my earlier script and the same encoder settings | 148.7 GB became 39.4 GB, no errors |
| Photos from other cameras | Not tested |

## What it does

- Finds JPG files saved at very high quality, in all subfolders.
- Saves them again at quality 80. In my own comparison at 100%, the difference was very hard to see.
- Skips photos that are already small, so a second run never compresses them twice.
- Skips damaged files and motion photos, and any photo that would not get at least 10% smaller.

## Prerequisites and dependencies

| What | Needed? | How you get it |
| --- | --- | --- |
| Windows 10 / 11 | Yes | Tested on Windows 11 |
| cjpegli 0.11.2 | Yes | Included in the ZIP. From source, `get-cjpegli.ps1` downloads it from the official libjxl release (52 MB). |
| Free space | Yes | About one third of the photos’ size, until you delete the originals |
| Python 3.11+ | No | Only to run the code: Python 3.11 or newer. The ZIP does not need it. |

## Quick start

![Four steps: compare, simulate, shrink, undo](images/steps.png)

1. Download the ZIP, extract it and open **shrink.exe**.
2. Drag your photo folder into the window and press Enter. This first count changes nothing.
3. Type `YES` to shrink the photos.
4. Look at the result. When you are happy, delete the `_originals` folder yourself: only then is the space free.

## What keeps your data safe

- Originals are moved to `<folder>_originals`. The tool never deletes them.
- `--undo` puts them back. A photo you edited after shrinking is left alone.
- You can stop at any time and run it again to continue.
- Nothing is uploaded.

## Command line

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## Use it with Claude Code, Codex or another AI CLI

[`AGENTS.md`](AGENTS.md) tells the agent how to run it safely. Open your tool in the cloned folder and paste:

> Read AGENTS.md. Run the simulation, explain the result, and ask me before you change anything.

## How it compares

| Tool | Price | Download for Windows |
|---|---|---|
| **Photo Archive Shrinker** | **Free** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | Free | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | $59, without discounts | – |

Checked on 30 December 2026. Caesium and JPEGmini have a window and handle more formats. Photo Archive Shrinker is made for whole JPG archives: it moves the originals aside and one command brings them back.

Speed test: 40 photos of 24 megapixels, 340 MB. Photo Archive Shrinker needed 4.9 s and made 40 MB. Caesium (command line 1.5.0, quality 83) needed 7.6 s and made 44 MB, at about the same quality measured with SSIMULACRA2. AMD Ryzen 5 5600X, Windows 11.

## FAQ

**Does it lose quality?** Yes, a little: JPG compression cannot be reversed. Keep the originals of photos you will print large or edit again.

**Why is my disk not emptier?** The originals are still there. The space is free after you check the photos and delete the `_originals` folder.

**Does it work on RAW files?** No, only JPG.

**Can I choose the quality?** Yes, `--quality 60` to `95`. The default is 80.

## More free tools

- [SD Archive](https://github.com/johhhnny-sins/sd-archive): Copy SD cards to two drives and verify every file
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure): Batch exposure and white balance in Lightroom Classic, learned from your own edits
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup): Find the RAW photos you never exported and move them aside
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup): Copy photos from an Android phone to a PC over USB, verified
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android): Turn off Android bloatware over ADB, no root, reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv): Free up memory on a rooted LG webOS TV
- [Remap LG Remote](https://github.com/johhhnny-sins/remap-lg-remote): Make any button of an LG Magic Remote work as another one, on a rooted webOS TV
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator): Turn foreign radio into text on your PC, with an MCP server for Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup): Keep the history of your WordPress pages and posts in Git

## Contributing

Open an [issue](../../issues) with your camera model, the program that exported the JPG and the message you got. Do not post clients’ photos.

Questions or ideas? Ask in [Discussions](../../discussions).

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free, including for your own paid photo and video work. To sell it, offer it as a service or build it into a commercial product, ask first in an [issue](../../issues). Independent project, not affiliated with Google, Adobe, Nikon. Use at your own risk. The ZIP includes cjpegli from libjxl, under its own BSD license.

The banner uses two photos from Pixabay ([main photo](https://pixabay.com/photos/bike-porto-portugal-3875191/), [thumbs-up](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), which stay under the [Pixabay Content License](https://pixabay.com/service/license-summary/).

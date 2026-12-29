# Instructions for AI coding agents

This repo makes high quality JPG photos smaller with cjpegli and keeps every original. You are working on real photos, often a client's.

## Requirements

- Windows 10 or 11, Python 3.11 or newer (`py shrink.py ...`, no packages), or `shrink.exe` from the release ZIP with the same commands
- cjpegli: `powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1` downloads it into `tools\` and checks its SHA256

Do not run `shrink.py` without arguments: it asks questions in the window.

## Workflow

1. Ask which folder, and which photos must stay untouched (prints, albums). Use `--exclude` for those.
2. `py shrink.py "D:\Photos\Wedding" --sample 5`, then ask the user to compare the pairs at 100%.
3. `py shrink.py "D:\Photos\Wedding"` is a simulation. Show the count and the estimated space.
4. After the user confirms, add `--run`. It can be stopped and run again.
5. Report the errors and the skipped files. Tell the user that the space is free only after they delete `<folder>_originals`.

## Rules

- Never delete `<folder>_originals` or `_shrink_journal.csv`. The user does that, after checking the photos.
- Never use `--run` before the user confirms the simulation.
- To go back: `--undo` with the same folder.
- Do not post client photos or file lists.

## Editing this repo

- `shrink.py` is the whole tool, standard library only. Tests: `py -m pip install pillow`, then `py tests/test_shrink.py`.
- `images/demo.gif` is a 10 to 15 second recording of real output. Record it again when the output changes.
- “More free tools” lists the author’s other public tools. When a new one is published, add it here, in all 9 languages.

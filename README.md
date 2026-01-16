# media-sanity

media sanity checker: catches common “why is this file cursed” issues.

v1 checks:
- extension vs signature mismatch
- basic header validation for mp4 (ftyp), png/jpg/gif/pdf/zip, etc
- optional deeper image checks if Pillow is installed
- optional mp3 tag/frame sanity if mutagen is installed
- report output: text + optional HTML + optional JSON

## install

```bash
python -m pip install -e .
# optional deeper checks
python -m pip install -e .[deep]
```

## usage

```bash
media-sanity path/to/file-or-folder
media-sanity ./media --json report.json --html report.html
```

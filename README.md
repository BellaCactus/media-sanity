<div align="center">

# media-sanity

media sanity checker: flag corruption symptoms, mismatched extensions, and suspicious container metadata (reports to json/html).

![python](https://img.shields.io/badge/python-3.11%2B-0b0b0b?style=for-the-badge)
![cli](https://img.shields.io/badge/interface-cli-ff78c8?style=for-the-badge)
![license](https://img.shields.io/badge/license-mit-0b0b0b?style=for-the-badge)

</div>

---

## what is this?

media-sanity scans common media files and tries to catch obvious problems:
- broken headers / truncated containers
- extension does not match detected signature
- suspicious bitrate/codec tags (light checks)
- batch scanning folders with report output

it is meant for "my uploads are acting weird, which files are cursed?"

---

## install

requires python 3.11+.

```bash
python -m venv .venv
# windows
.venv\Scripts\activate
# mac/linux
source .venv/bin/activate

python -m pip install -U pip
python -m pip install -e .
```

optional deeper checks:

```bash
python -m pip install -e ".[deep]"
```

---

## usage

scan a single file:

```bash
media-sanity path/to/video.mp4
```

scan a folder and write reports:

```bash
media-sanity path/to/mediafolder --json report.json --html report.html
```

---

## output

- console summary (quick scan)
- optional json report (machine-readable)
- optional html report (shareable)

---

## license

MIT. see `LICENSE`.

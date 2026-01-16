from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .html_report import render_report
from .scanner import scan, to_json


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="media-sanity", description="media sanity checker")
    p.add_argument("path", help="file or folder")
    p.add_argument("--no-deep", action="store_true", help="disable optional deep checks (pillow/mutagen)")
    p.add_argument("--json", default=None, help="write json report")
    p.add_argument("--html", default=None, help="write html report")
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)

    try:
        findings = scan(args.path, deep=not args.no_deep)
    except Exception as e:
        print(f"media-sanity: error: {e}", file=sys.stderr)
        return 2

    bad = 0
    for f in findings:
        if f.issues:
            bad += 1
            print(f"! {f.path}")
            for i in f.issues:
                print(f"  - {i}")
        else:
            print(f"ok {f.path}")

    if args.json:
        Path(args.json).write_text(to_json(findings), encoding="utf-8")
        print(f"\nwrote json: {args.json}")

    if args.html:
        Path(args.html).write_text(render_report(findings, title=f"media-sanity • {Path(args.path).name}"), encoding="utf-8")
        print(f"wrote html: {args.html}")

    return 0 if bad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())

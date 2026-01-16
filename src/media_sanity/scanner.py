from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path

from .signatures import guess_label


@dataclass
class Finding:
    path: str
    size: int
    ext: str
    signature: str | None
    issues: list[str]


def _iter_paths(root: Path) -> list[Path]:
    if root.is_file():
        return [root]
    out: list[Path] = []
    for p in root.rglob("*"):
        if p.is_file():
            out.append(p)
    return out


def _deep_image_check(p: Path) -> list[str]:
    issues: list[str] = []
    try:
        from PIL import Image  # type: ignore

        with Image.open(p) as im:
            im.verify()  # validates structure
    except ImportError:
        return issues
    except Exception as e:
        issues.append(f"image decode/verify failed: {e}")
    return issues


def _deep_mp3_check(p: Path) -> list[str]:
    issues: list[str] = []
    try:
        from mutagen import File as MFile  # type: ignore

        f = MFile(p)
        if f is None:
            issues.append("mutagen could not parse file")
    except ImportError:
        return issues
    except Exception as e:
        issues.append(f"mp3 parse failed: {e}")
    return issues


def scan(path: str | os.PathLike[str], *, deep: bool = True) -> list[Finding]:
    root = Path(path)
    if not root.exists():
        raise FileNotFoundError(str(root))

    findings: list[Finding] = []

    for p in _iter_paths(root):
        ext = p.suffix.lower().lstrip(".")
        size = p.stat().st_size
        issues: list[str] = []

        head = p.read_bytes()[:4096]
        sig = guess_label(head)

        # mismatch heuristic
        if ext and sig:
            if sig.startswith("PNG") and ext not in ("png",):
                issues.append(f"extension mismatch: .{ext} but looks like PNG")
            if sig.startswith("JPEG") and ext not in ("jpg", "jpeg"):
                issues.append(f"extension mismatch: .{ext} but looks like JPEG")
            if sig.startswith("GIF") and ext not in ("gif",):
                issues.append(f"extension mismatch: .{ext} but looks like GIF")
            if sig.startswith("MP4") and ext not in ("mp4", "m4v", "mov"):
                issues.append(f"extension mismatch: .{ext} but looks like MP4/QuickTime")
            if sig.startswith("MP3") and ext not in ("mp3",):
                issues.append(f"extension mismatch: .{ext} but looks like MP3")

        # light checks
        if ext in ("mp4", "m4v", "mov"):
            if not (len(head) >= 12 and head[4:8] == b"ftyp"):
                issues.append("mp4 header check failed (missing ftyp)")

        if ext in ("png",) and not head.startswith(b"\x89PNG\r\n\x1a\n"):
            issues.append("png header check failed")

        if ext in ("jpg", "jpeg") and not head.startswith(b"\xff\xd8\xff"):
            issues.append("jpeg header check failed")

        if deep:
            if ext in ("png", "jpg", "jpeg", "gif", "webp"):
                issues.extend(_deep_image_check(p))
            if ext in ("mp3",):
                issues.extend(_deep_mp3_check(p))

        findings.append(Finding(path=str(p), size=size, ext=ext, signature=sig, issues=issues))

    return findings


def to_json(findings: list[Finding]) -> str:
    return json.dumps([asdict(f) for f in findings], indent=2, ensure_ascii=False)

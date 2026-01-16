from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Signature:
    ext: str
    label: str
    magic: bytes
    offset: int = 0


SIGS: list[Signature] = [
    Signature("png", "PNG image", b"\x89PNG\r\n\x1a\n"),
    Signature("jpg", "JPEG image", b"\xff\xd8\xff"),
    Signature("jpeg", "JPEG image", b"\xff\xd8\xff"),
    Signature("gif", "GIF image", b"GIF8"),
    Signature("pdf", "PDF document", b"%PDF-"),
    Signature("zip", "ZIP archive", b"PK\x03\x04"),
    Signature("ogg", "Ogg container", b"OggS"),
    Signature("flac", "FLAC audio", b"fLaC"),
]


def guess_label(head: bytes) -> str | None:
    for s in SIGS:
        if len(head) >= s.offset + len(s.magic) and head[s.offset : s.offset + len(s.magic)] == s.magic:
            return s.label

    if len(head) >= 12 and head[4:8] == b"ftyp":
        brand = head[8:12].decode("ascii", errors="replace")
        return f"MP4/QuickTime (ftyp {brand})"

    if head.startswith(b"ID3"):
        return "MP3 audio (ID3)"

    if len(head) >= 2 and head[0] == 0xFF and (head[1] & 0xE0) == 0xE0:
        return "MP3 audio (frame sync)"

    if head.startswith(b"MZ"):
        return "PE/COFF executable (MZ)"

    if head.startswith(b"\x7fELF"):
        return "ELF executable"

    return None

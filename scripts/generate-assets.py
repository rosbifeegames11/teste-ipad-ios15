#!/usr/bin/env python3
"""Generate the app icon and splash PNGs (solid colour) with only the stdlib.

The PNGs are generated in CI so the repository itself stays text-only.
"""
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CREAM = (255, 247, 232)


def write_png(path: Path, width: int, height: int, rgb=CREAM) -> None:
    def chunk(kind: bytes, data: bytes) -> bytes:
        return (
            struct.pack(">I", len(data))
            + kind
            + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        )

    raw = b"".join(b"\x00" + bytes(rgb) * width for _ in range(height))
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)
    print(f"wrote {path.relative_to(ROOT)} ({width}x{height})")


def main() -> None:
    assets = ROOT / "ios/App/App/Assets.xcassets"
    write_png(assets / "AppIcon.appiconset/AppIcon-512@2x.png", 1024, 1024)
    for name in (
        "splash-2732x2732.png",
        "splash-2732x2732-1.png",
        "splash-2732x2732-2.png",
    ):
        write_png(assets / "Splash.imageset" / name, 2732, 2732)


if __name__ == "__main__":
    main()

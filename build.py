"""Build Mystery_Box_Game_Offline.html from src/game.html.

Embeds every assets/sfx/*.ogg as base64 so the game stays a single offline file.
Usage:  python build.py
"""
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src" / "game.html"
OUT = ROOT / "Mystery_Box_Game_Offline.html"
SFX_DIR = ROOT / "assets" / "sfx"
PLACEHOLDER = "/*__SFX_DATA__*/{}"


def main() -> None:
    html = SRC.read_text(encoding="utf-8")
    if html.count(PLACEHOLDER) != 1:
        raise SystemExit(f"Expected exactly one {PLACEHOLDER!r} in {SRC}")
    sfx = {
        path.stem: base64.b64encode(path.read_bytes()).decode("ascii")
        for path in sorted(SFX_DIR.glob("*.ogg"))
    }
    out = html.replace(PLACEHOLDER, json.dumps(sfx, separators=(",", ":")))
    OUT.write_text(out, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT.name}: {len(out):,} bytes, {len(sfx)} sounds embedded")


if __name__ == "__main__":
    main()

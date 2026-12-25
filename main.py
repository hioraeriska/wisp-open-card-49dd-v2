"""Copy the finished Wisp Open golf card to the output directory."""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARD = HERE / "picture.jpg"


def check_card():
    data = CARD.read_bytes()
    if not (data.startswith(b"\xff\xd8") or data.startswith(b"\x89PNG")):
        raise ValueError("card is not a JPEG or PNG image")
    if len(data) > 1024 * 1024:
        raise ValueError("card exceeds the one-mebibyte gate")


def main():
    check_card()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(CARD, out_dir / "entry.png")


if __name__ == "__main__":
    main()

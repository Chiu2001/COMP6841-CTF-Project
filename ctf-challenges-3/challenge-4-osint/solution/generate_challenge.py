"""
generate_challenge.py
----------------------
Generates the challenge photo for Challenge 4 (OSINT), embedding the
flag inside the image's EXIF metadata. For the challenge author's own
use only - do NOT put this in the challenge/ folder given to players.

Usage:
    python3 generate_challenge.py
"""

import piexif
import piexif.helper
from PIL import Image, ImageDraw

FLAG = "FLAG{METADATA_REVEALS_TOO_MUCH}"


def create_base_image(path: str) -> None:
    """Create a simple placeholder 'office photo'."""
    img = Image.new("RGB", (800, 600), color=(235, 235, 235))
    draw = ImageDraw.Draw(img)
    draw.rectangle([80, 380, 320, 560], fill=(120, 90, 60))       # desk
    draw.rectangle([120, 260, 280, 390], fill=(40, 40, 40))       # monitor
    draw.rectangle([140, 280, 260, 370], fill=(120, 180, 220))    # screen
    draw.ellipse([500, 150, 700, 350], fill=(200, 200, 200))      # plant pot / decor
    draw.text((300, 30), "New standing desk setup!", fill=(0, 0, 0))
    img.save(path, "jpeg")


def embed_exif(path: str) -> None:
    exif_dict = {
        "0th": {
            piexif.ImageIFD.Artist: "Alex Rivera".encode(),
            piexif.ImageIFD.ImageDescription: (
                "New standing desk!! Loving the new office setup #worklife"
            ).encode(),
            piexif.ImageIFD.Software: "PixelSnap Editor 4.2".encode(),
        },
        "Exif": {
            # UserComment must be encoded with an 8-byte character-code
            # prefix; piexif.helper.UserComment handles this.
            piexif.ExifIFD.UserComment: piexif.helper.UserComment.dump(
                f"Internal QA note: do not share this file externally. {FLAG}",
                encoding="unicode",
            ),
        },
        "GPS": {},
        "1st": {},
        "thumbnail": None,
    }
    exif_bytes = piexif.dump(exif_dict)
    piexif.insert(exif_bytes, path)


if __name__ == "__main__":
    output_path = "office_photo_output.jpg"
    create_base_image(output_path)
    embed_exif(output_path)
    print(f"Challenge photo created at {output_path}")
    print(f"Flag embedded in EXIF UserComment field: {FLAG}")

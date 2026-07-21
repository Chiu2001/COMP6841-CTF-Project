"""
read_metadata.py
-----------------
Reads and displays the EXIF metadata embedded in office_photo.jpg.
This is the same kind of information a tool like exiftool would show
you - hidden data that isn't visible when you just look at the image.

Usage (works from any directory):
    python3 read_metadata.py
"""

import os

import piexif
import piexif.helper

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(SCRIPT_DIR, "office_photo.jpg")


if __name__ == "__main__":
    exif_dict = piexif.load(IMAGE_PATH)

    print(f"EXIF metadata for {os.path.basename(IMAGE_PATH)}:\n")

    print("-- Image info (0th IFD) --")
    for tag, value in exif_dict.get("0th", {}).items():
        name = piexif.TAGS["0th"].get(tag, {}).get("name", tag)
        if isinstance(value, bytes):
            value = value.decode(errors="replace")
        print(f"  {name}: {value}")

    print("\n-- Camera / photo info (Exif IFD) --")
    for tag, value in exif_dict.get("Exif", {}).items():
        name = piexif.TAGS["Exif"].get(tag, {}).get("name", tag)
        if tag == piexif.ExifIFD.UserComment:
            value = piexif.helper.UserComment.load(value)
        elif isinstance(value, bytes):
            value = value.decode(errors="replace")
        print(f"  {name}: {value}")

    gps = exif_dict.get("GPS", {})
    if gps:
        print("\n-- GPS info --")
        for tag, value in gps.items():
            print(f"  Tag {tag}: {value}")
    else:
        print("\n-- GPS info --\n  (none found)")

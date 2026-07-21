"""
solve.py
--------
Solution script for Challenge 4: extracts the flag directly from the
EXIF UserComment field of office_photo.jpg.

Usage (works from any directory):
    python3 solve.py
"""

import os
import re

import piexif
import piexif.helper

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(SCRIPT_DIR, "..", "challenge", "office_photo.jpg")


if __name__ == "__main__":
    exif_dict = piexif.load(IMAGE_PATH)

    comment_bytes = exif_dict.get("Exif", {}).get(piexif.ExifIFD.UserComment)
    if not comment_bytes:
        print("[-] No UserComment field found in this image's EXIF data.")
    else:
        comment = piexif.helper.UserComment.load(comment_bytes)
        print(f"[*] UserComment field: {comment}")

        match = re.search(r"FLAG\{[^}]+\}", comment)
        if match:
            print(f"[+] Flag found: {match.group(0)}")
        else:
            print("[-] No flag pattern found in the comment.")

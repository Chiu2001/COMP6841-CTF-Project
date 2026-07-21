# Challenge 4 — OSINT

**Category:** Open-Source Intelligence
**Difficulty:** ⭐ Beginner
**Points:** 100

## Description

While investigating a fictional persona, "Alex Rivera," you found a
small set of their public social media posts. Alex shares more online
than they realise — one particular post has an attached photo that
might carry more information than what's visible on the surface.

Your task: analyse the attached photo and find what Alex accidentally
left behind.

## Setup

```bash
pip install -r challenge/requirements.txt
```

## Files Provided

- [`social_bio.txt`](./challenge/social_bio.txt) — scraped public posts (the scenario)
- [`office_photo.jpg`](./challenge/office_photo.jpg) — the photo Alex posted
- [`read_metadata.py`](./challenge/read_metadata.py) — reads and displays
  the photo's hidden EXIF metadata
- [`check_flag.py`](./challenge/check_flag.py) — submit your flag to
  check whether it's correct

## Hints

1. Photos carry more than what you can see — metadata (EXIF data)
   embedded in the file can include the software used to edit it,
   comments left by whoever last touched the file, timestamps, and
   sometimes GPS coordinates.
2. Run `read_metadata.py` on the photo and look through every field,
   not just the obvious ones.
3. Some fields are meant for internal use only and were never supposed
   to leave the building.

## Flag Format

```
FLAG{...}
```

---
*After solving, see [`solution/SOLUTION.md`](./solution/SOLUTION.md) for the
full walkthrough, security analysis, and defence recommendations.*

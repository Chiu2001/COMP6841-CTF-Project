# Challenge 4 — Solution Write-up: OSINT

## 1. Challenge Description
Players are given a small set of fictional public social media posts
from a persona, "Alex Rivera," along with a photo Alex posted. Players
must recognise that the photo carries hidden EXIF metadata and extract
a flag left inside it.

## 2. Learning Objective
- Understand what EXIF metadata is and what kinds of information it
  can carry (device/software used, timestamps, comments, GPS location)
- Understand that metadata is not visible in the image itself, but is
  still present in the file and easily extracted with the right tools
- Practice using a script to systematically inspect a file for hidden
  information, a core OSINT technique

## 3. Challenge Materials
- `challenge/social_bio.txt`: the scenario - fictional public posts
- `challenge/office_photo.jpg`: the photo containing hidden metadata
- `solution/generate_challenge.py`: script used to create the
  challenge, embeds the flag using the `piexif` library
- `solution/solve.py`: automated solution script

## 4. Solution Walkthrough

### Step 1: Read the scenario
`social_bio.txt` establishes that Alex posted a photo of their new
desk setup, and includes an investigator's note pointing out that
photos often carry hidden EXIF metadata that isn't visible in the
image itself.

### Step 2: Inspect the photo's metadata
Running the provided tool against `office_photo.jpg`:
```python
exif_dict = piexif.load(IMAGE_PATH)
for tag, value in exif_dict["0th"].items():
    ...
```
reveals several fields, including an `Artist` field ("Alex Rivera")
and an `ImageDescription` field matching the caption from the social
post - confirming this is the right file to investigate further.

### Step 3: Check every field, not just the obvious ones
The `Exif` IFD (a separate metadata block from the basic `0th` IFD)
contains a `UserComment` field. Unlike most EXIF text fields, this one
requires special decoding (it's prefixed with a character-code marker),
which is why a purpose-built script is more reliable than opening the
file in a plain text editor:
```python
comment = piexif.helper.UserComment.load(exif_dict["Exif"][piexif.ExifIFD.UserComment])
```

### Step 4: Run the extraction
```
$ python3 solve.py
[*] UserComment field: Internal QA note: do not share this file externally. FLAG{METADATA_REVEALS_TOO_MUCH}
[+] Flag found: FLAG{METADATA_REVEALS_TOO_MUCH}
```

**Flag: `FLAG{METADATA_REVEALS_TOO_MUCH}`**

### Step 5: Verify
```
$ python3 check_flag.py
Enter the flag (format: FLAG{...}): FLAG{METADATA_REVEALS_TOO_MUCH}
[+] Correct! Well done, you found what Alex left behind.
```

## 5. Security Analysis
- EXIF metadata is embedded automatically by many cameras, phones, and
  editing tools, and most people never check what it contains before
  sharing a file publicly.
- In this challenge the leaked field was an internal comment left by
  mistake, but in real incidents EXIF data has leaked GPS coordinates
  (revealing home addresses from photos), device serial numbers, and
  original filenames/paths that expose internal file structures or
  usernames.
- This class of risk is a form of **information disclosure** through
  metadata rather than through the visible content of a file - the
  same category of mistake applies to PDFs (author names, tracked
  changes), Office documents (revision history), and even social media
  photos (GPS-tagged uploads).

## 6. Defence Mechanisms
- Strip metadata from files before sharing them publicly. Most
  operating systems and many social platforms offer a "remove
  metadata" or "remove location info" option before upload.
- Use dedicated tools (e.g. `exiftool -all= file.jpg`) to audit and
  clean metadata as part of a standard publishing workflow, especially
  for organisations that regularly publish photos or documents.
- Disable GPS tagging on cameras/phones by default unless it is
  specifically needed.
- Treat metadata review as part of any OSINT-aware security awareness
  training, since it is one of the simplest ways an organisation can
  unintentionally leak internal information.

## 7. Reflection
This challenge was the most different from the other three to design,
since the "vulnerability" isn't a flaw in code but a common human
oversight: forgetting that a file carries more information than what's
visible on screen. Choosing EXIF metadata as the mechanism made the
challenge self-contained and reproducible without depending on live
external websites or real people's data, while still representing a
genuine, common real-world OSINT technique. The main design challenge
was making sure the flag was discoverable through systematic
inspection (checking every metadata field) rather than through a lucky
guess, so the README hints deliberately point players toward "look at
every field" rather than revealing which one to check.

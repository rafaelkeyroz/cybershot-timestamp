import sys
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Input folder: first argument, or Fotos_CyberShot on the Desktop (English or Portuguese)
if len(sys.argv) > 1:
    input_folder = Path(sys.argv[1])
else:
    desktop_names = ["Desktop", "Área de trabalho", "Área de Trabalho"]
    input_folder = Path.home() / "Desktop" / "Fotos_CyberShot"

    for name in desktop_names:
        folder = Path.home() / name / "Fotos_CyberShot"
        if folder.is_dir():
            input_folder = folder
            break

output_folder = input_folder / "with_timestamp"

# Check requirements
if not input_folder.is_dir():
    print(f"Input folder not found: {input_folder}", file=sys.stderr)
    sys.exit(1)

# Create the output folder
output_folder.mkdir(exist_ok=True)

# Fonts to try, in order. To use your own font, add its file name
# (for example "MyFont-Regular.ttf") at the start of the list.
FONT_NAMES = ["DejaVuSans-Bold.ttf"]

# EXIF codes
EXIF_IFD = 0x8769            # block where the camera data is stored
DATE_TIME_ORIGINAL = 36867   # date and time the photo was taken

# Find JPG and JPEG files
files = sorted(
    file for file in input_folder.iterdir()
    if file.is_file() and file.suffix.lower() in (".jpg", ".jpeg")
)

for file in files:
    print(f"Processing: {file.name}")

    try:
        image = Image.open(file)
    except OSError:
        print(f"Warning: could not open: {file.name}")
        continue

    # Read the original date from EXIF
    exif = image.getexif()
    exif_date = exif.get_ifd(EXIF_IFD).get(DATE_TIME_ORIGINAL)

    if not exif_date:
        print(f"Warning: no EXIF date: {file.name}")
        continue

    # Parse the EXIF date
    try:
        date = datetime.strptime(exif_date.strip(), "%Y:%m:%d %H:%M:%S")
    except ValueError:
        print(f"Warning: invalid date: {file.name}")
        continue

    # Date and time format
    stamp = date.strftime("%d / %m / %Y  %H:%M")

    # Get image dimensions
    width, height = image.size

    # Font size proportional to image height
    font_size = max(30, round(height * 0.035))

    # Proportional margins to keep the date away from the corner
    right_margin = int(width * 0.08)
    bottom_margin = int(height * 0.07)

    # Load the first font found on this system
    font = None
    for name in FONT_NAMES:
        try:
            font = ImageFont.truetype(name, font_size)
            break
        except OSError:
            pass

    if font is None:
        font = ImageFont.load_default(font_size)

    # Stamp the date on the image (anchor "rd" = right, bottom)
    draw = ImageDraw.Draw(image)
    draw.text(
        (width - right_margin, height - bottom_margin),
        stamp,
        font=font,
        fill="#ff9e3d",
        stroke_width=3,
        stroke_fill="#000000",
        anchor="rd",
    )

    # Save to the output folder, keeping the original EXIF data
    output_file = output_folder / file.name
    image.save(output_file, quality=95, exif=image.info.get("exif", b""))

print(f"\nDone! Photos saved to: {output_folder}")
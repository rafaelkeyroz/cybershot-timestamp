# cybershot-timestamp

Scripts that read the original capture date from a photo's EXIF metadata and stamp it on the image, recreating the classic orange date imprint of old digital cameras like the Sony Cyber-shot.

There are two versions:

| Version | System | File |
|---|---|---|
| PowerShell + ImageMagick | Windows | `cybershot-timestamp.ps1` |
| Python + Pillow | Linux | `cybershot_timestamp.py` |

## Why

Many classic digital cameras save the date and time in the photo's metadata but never print it on the image. These scripts bring back that early-2000s look automatically, using the real date each photo was taken.

## Features

- Reads `DateTimeOriginal` from EXIF metadata
- Stamps the date in the bottom-right corner with the classic orange color and black outline
- Font size and margins scale with the image resolution
- Processes every `.jpg` and `.jpeg` file in a folder
- Never modifies the originals: processed photos are saved to a separate folder
- Skips photos without EXIF data and reports them

> **Note:** use the original files from the camera. Apps like WhatsApp and Instagram remove EXIF data, so photos shared through them have no date to read and will be skipped.

---

## Windows (PowerShell)

### Requirements

- Windows with PowerShell 5.1 or later
- [ImageMagick 7](https://imagemagick.org/script/download.php#windows), with the `magick` command available in your PATH

### Usage

1. Put your photos in a folder.
2. Run the script, pointing to that folder:

```powershell
.\cybershot-timestamp.ps1 -InputFolder "C:\path\to\your\photos"
```

If you omit `-InputFolder`, the script uses `Desktop\Fotos_CyberShot`.

If PowerShell blocks the script, run it with:

```powershell
powershell -ExecutionPolicy Bypass -File .\cybershot-timestamp.ps1 -InputFolder "C:\path\to\your\photos"
```

### Customization

| Setting | Variable / option | Default |
|---|---|---|
| Date format | `$date.ToString(...)` | `dd/MM/yyyy HH:mm` |
| Text color | `-fill` | `#FF913D` (orange) |
| Outline color | `-stroke` | `#000000` (black) |
| Font | `-font` | `Arial` |
| Font size | `$fontSize` | 3.5% of the image height |
| Position | `-gravity` | `southeast` (bottom-right) |

---

## Linux (Python)

### Requirements

- Python 3
- [Pillow](https://python-pillow.org/)

On Ubuntu and Debian-based distros:

```bash
sudo apt install python3-pil
```

### Font

By default, the script uses **DejaVu Sans Bold**, which comes with most Linux distros.

To use any other font:

1. Install the font file (`.ttf` or `.otf`) in `~/.local/share/fonts`.
2. Find its exact file name:

```bash
fc-list | grep -i "font name"
```

3. Add that file name at the start of the `FONT_NAMES` list in the script:

```python
FONT_NAMES = ["MyFont-Regular.ttf", "DejaVuSans-Bold.ttf"]
```

The script uses the first font it finds. If the name is misspelled, it silently falls back to the next one in the list.

### Usage

1. Put your photos in a folder.
2. Run the script, pointing to that folder:

```bash
python3 cybershot_timestamp.py "/path/to/your/photos"
```

If you omit the path, the script looks for a `Fotos_CyberShot` folder on your Desktop. It works with both English (`Desktop`) and Portuguese (`Área de trabalho`) systems.

> Paths with spaces must be wrapped in quotes.

### Customization

| Setting | Variable / option | Default |
|---|---|---|
| Date format | `date.strftime(...)` | `%d / %m / %Y  %H:%M` |
| Text color | `fill` | `#FF9E3D` (orange) |
| Outline color | `stroke_fill` | `#000000` (black) |
| Outline width | `stroke_width` | `3` |
| Font | `FONT_NAMES` | DejaVu Sans Bold |
| Font size | `font_size` | 3.5% of the image height |
| Position | `anchor` | `rd` (bottom-right) |

---

## Output

In both versions, the stamped photos are saved to a `with_timestamp` subfolder inside the input folder. The Python version also keeps the original EXIF data in the saved photos.

## How it works

1. Lists all JPG files in the input folder.
2. Reads the EXIF capture date and the image dimensions.
3. Converts the EXIF date (`yyyy:MM:dd HH:mm:ss`) to the chosen display format.
4. Draws the date on a copy of the image and saves it to the output folder.

The Windows version uses `magick identify` and `magick -annotate`. The Linux version does everything inside Python with Pillow.

## License

MIT

# cybershot-timestamp

A PowerShell script that reads the original capture date from a photo's EXIF metadata and stamps it on the image, recreating the classic orange date imprint of old digital cameras like the Sony Cyber-shot.

## Why

Many classic digital cameras save the date and time in the photo's metadata but never print it on the image. This script brings back that early-2000s look automatically, using the real date each photo was taken.

## Features

- Reads `DateTimeOriginal` from EXIF metadata
- Stamps the date in the bottom-right corner with the classic orange color and black outline
- Font size and margins scale with the image resolution
- Processes every `.jpg` and `.jpeg` file in a folder
- Never modifies the originals: processed photos are saved to a separate folder
- Skips photos without EXIF data and reports them

## Requirements

- Windows with PowerShell 5.1 or later
- [ImageMagick 7](https://imagemagick.org/script/download.php#windows), with the `magick` command available in your PATH

## Usage

1. Put your photos in a folder.
2. Run the script, pointing to that folder:

```powershell
.\cybershot-timestamp.ps1 -InputFolder "C:\path\to\your\photos"
```

If you omit `-InputFolder`, the script uses `Desktop\Fotos_CyberShot`.

The stamped photos are saved to a `with_timestamp` subfolder inside the input folder.

If PowerShell blocks the script, run it with:

```powershell
powershell -ExecutionPolicy Bypass -File .\cybershot-timestamp.ps1 -InputFolder "C:\path\to\your\photos"
```

## Customization

You can adjust the look by editing these values in the script:

| Setting | Variable / option | Default |
|---|---|---|
| Date format | `$date.ToString(...)` | `dd/MM/yyyy HH:mm` |
| Text color | `-fill` | `#FF913D` (orange) |
| Outline color | `-stroke` | `#000000` (black) |
| Font | `-font` | `Arial` |
| Font size | `$fontSize` | 3.5% of the image height |
| Position | `-gravity` | `southeast` (bottom-right) |

## How it works

1. Lists all JPG files in the input folder.
2. Uses `magick identify` to read the EXIF capture date and the image dimensions.
3. Converts the EXIF date (`yyyy:MM:dd HH:mm:ss`) to the chosen display format.
4. Uses `magick` with `-annotate` to draw the date on a copy of the image.

## License

MIT

param(
    [string]$InputFolder = "$env:USERPROFILE\Desktop\Fotos_CyberShot"
)

$outputFolder = Join-Path $InputFolder "with_timestamp"

# Check requirements
if (-not (Get-Command magick -ErrorAction SilentlyContinue)) {
    Write-Error "ImageMagick not found. Install it and make sure 'magick' is in your PATH."
    exit 1
}

if (-not (Test-Path $InputFolder)) {
    Write-Error "Input folder not found: $InputFolder"
    exit 1
}

# Create the output folder
New-Item -ItemType Directory -Force -Path $outputFolder | Out-Null

# Find JPG and JPEG files
$files = Get-ChildItem -Path $InputFolder -File |
    Where-Object { $_.Extension -match '^\.jpe?g$' }

foreach ($file in $files) {
    Write-Host "Processing: $($file.Name)"

    # Read the original date from EXIF
    $exifDate = & magick identify -format "%[EXIF:DateTimeOriginal]" $file.FullName

    if ([string]::IsNullOrWhiteSpace($exifDate)) {
        Write-Warning "No EXIF date: $($file.Name)"
        continue
    }

    # Parse the EXIF date
    try {
        $date = [datetime]::ParseExact(
            $exifDate.Trim(),
            "yyyy:MM:dd HH:mm:ss",
            [Globalization.CultureInfo]::InvariantCulture
        )
    }
    catch {
        Write-Warning "Invalid date: $($file.Name)"
        continue
    }

    # Date and time format
    $stamp = $date.ToString("dd/MM/yyyy HH:mm")

    # Get image dimensions
    $dimensions = & magick identify -format "%wx%h" $file.FullName
    $width, $height = $dimensions -split 'x' | ForEach-Object { [int]$_ }

    # Font size proportional to image height
    $fontSize = [Math]::Max(30, [Math]::Round($height * 0.035))

    # Proportional margins to keep the date away from the corner
    $rightMargin = [int]($width * 0.08)
    $bottomMargin = [int]($height * 0.07)

    # Output file path
    $outputFile = Join-Path $outputFolder $file.Name

    # Stamp the date on the image
    & magick $file.FullName `
        -font "Arial" `
        -weight Bold `
        -pointsize $fontSize `
        -gravity southeast `
        -stroke "#000000" `
        -strokewidth 3 `
        -fill "#FF913D" `
        -annotate "+${rightMargin}+${bottomMargin}" $stamp `
        $outputFile

    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Error processing: $($file.Name)"
    }
}

Write-Host "`nDone! Photos saved to: $outputFolder" -ForegroundColor Green

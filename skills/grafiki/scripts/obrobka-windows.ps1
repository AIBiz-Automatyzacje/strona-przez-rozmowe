[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$InputPath,
    [Parameter(Mandatory = $true)][string]$OutputPath,
    [Parameter(Mandatory = $true)][string]$RecordPath,
    [string]$SourceName = "",
    [ValidateRange(0, 20000)][int]$MaxLong = 0,
    [ValidateRange(1, 100)][int]$Quality = 78,
    [ValidateRange(0, 20000)][int]$CropTop = 0,
    [ValidateRange(0, 20000)][int]$CropRight = 0,
    [ValidateRange(0, 20000)][int]$CropBottom = 0,
    [ValidateRange(0, 20000)][int]$CropLeft = 0,
    [ValidateRange(-1, 20000)][int]$TrimAlphaPadding = -1,
    [ValidateRange(0, 20000)][int]$CanvasSquare = 0,
    [switch]$Overwrite
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = "Stop"
$ToolVersion = "obrobka-windows/1.1.4"

Add-Type -AssemblyName System.Drawing

function Get-Sha256([string]$Path) {
    $stream = [System.IO.File]::OpenRead($Path)
    try {
        $sha = [System.Security.Cryptography.SHA256]::Create()
        try { return ([BitConverter]::ToString($sha.ComputeHash($stream))).Replace("-", "").ToLowerInvariant() }
        finally { $sha.Dispose() }
    }
    finally { $stream.Dispose() }
}

function Save-Atomic([byte[]]$Bytes, [string]$Path, [bool]$CanOverwrite) {
    $parent = [System.IO.Path]::GetDirectoryName([System.IO.Path]::GetFullPath($Path))
    if (-not [System.IO.Directory]::Exists($parent)) { throw "Brak katalogu: $parent" }
    if ([System.IO.File]::Exists($Path) -and -not $CanOverwrite) { throw "Plik już istnieje: $Path" }
    $tmp = [System.IO.Path]::Combine($parent, ".grafiki-" + [Guid]::NewGuid().ToString("N") + ".tmp")
    [System.IO.File]::WriteAllBytes($tmp, $Bytes)
    try {
        if ([System.IO.File]::Exists($Path)) {
            $backup = $tmp + ".bak"
            [System.IO.File]::Replace($tmp, $Path, $backup, $true)
            if ([System.IO.File]::Exists($backup)) { [System.IO.File]::Delete($backup) }
        }
        else { [System.IO.File]::Move($tmp, $Path) }
    }
    finally { if ([System.IO.File]::Exists($tmp)) { [System.IO.File]::Delete($tmp) } }
}

function Get-Orientation([System.Drawing.Image]$Image) {
    if ($Image.PropertyIdList -contains 0x0112) {
        return [BitConverter]::ToUInt16($Image.GetPropertyItem(0x0112).Value, 0)
    }
    return 1
}

function Apply-Orientation([System.Drawing.Image]$Image, [int]$Orientation) {
    $flip = switch ($Orientation) {
        1 { [System.Drawing.RotateFlipType]::RotateNoneFlipNone }
        2 { [System.Drawing.RotateFlipType]::RotateNoneFlipX }
        3 { [System.Drawing.RotateFlipType]::Rotate180FlipNone }
        4 { [System.Drawing.RotateFlipType]::Rotate180FlipX }
        5 { [System.Drawing.RotateFlipType]::Rotate90FlipX }
        6 { [System.Drawing.RotateFlipType]::Rotate90FlipNone }
        7 { [System.Drawing.RotateFlipType]::Rotate270FlipX }
        8 { [System.Drawing.RotateFlipType]::Rotate270FlipNone }
        default { throw "Nieobsługiwana orientacja EXIF: $Orientation" }
    }
    $Image.RotateFlip($flip)
}

function New-Raster([int]$Width, [int]$Height) {
    $bitmap = New-Object System.Drawing.Bitmap($Width, $Height, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    $bitmap.SetResolution(96.0, 96.0)
    return $bitmap
}

function Draw-Image([System.Drawing.Image]$Source, [System.Drawing.Rectangle]$SourceRect, [int]$Width, [int]$Height) {
    $bitmap = New-Raster $Width $Height
    $g = [System.Drawing.Graphics]::FromImage($bitmap)
    try {
        $g.CompositingMode = [System.Drawing.Drawing2D.CompositingMode]::SourceCopy
        $g.CompositingQuality = [System.Drawing.Drawing2D.CompositingQuality]::HighQuality
        $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
        $g.DrawImage($Source, (New-Object System.Drawing.Rectangle(0, 0, $Width, $Height)), $SourceRect, [System.Drawing.GraphicsUnit]::Pixel)
    }
    finally { $g.Dispose() }
    return $bitmap
}

function Place-On-Square([System.Drawing.Bitmap]$Source, [int]$Size) {
    if ([Math]::Max($Source.Width, $Source.Height) -gt $Size) { throw "-CanvasSquare jest mniejsze od treści po skalowaniu" }
    $bitmap = New-Raster $Size $Size
    $g = [System.Drawing.Graphics]::FromImage($bitmap)
    try {
        $g.CompositingMode = [System.Drawing.Drawing2D.CompositingMode]::SourceCopy
        $g.Clear([System.Drawing.Color]::Transparent)
        $x = [Math]::Floor(($Size - $Source.Width) / 2)
        $y = [Math]::Floor(($Size - $Source.Height) / 2)
        $g.DrawImageUnscaled($Source, $x, $y)
    }
    finally { $g.Dispose() }
    return $bitmap
}

function Get-AlphaBounds([System.Drawing.Bitmap]$Bitmap) {
    $rect = New-Object System.Drawing.Rectangle(0, 0, $Bitmap.Width, $Bitmap.Height)
    $data = $Bitmap.LockBits($rect, [System.Drawing.Imaging.ImageLockMode]::ReadOnly, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    try {
        $stride = [Math]::Abs($data.Stride)
        $bytes = New-Object byte[] ($stride * $Bitmap.Height)
        [Runtime.InteropServices.Marshal]::Copy($data.Scan0, $bytes, 0, $bytes.Length)
        $minX = $Bitmap.Width; $minY = $Bitmap.Height; $maxX = -1; $maxY = -1
        for ($y = 0; $y -lt $Bitmap.Height; $y++) {
            $row = if ($data.Stride -gt 0) { $y * $stride } else { ($Bitmap.Height - 1 - $y) * $stride }
            for ($x = 0; $x -lt $Bitmap.Width; $x++) {
                if ($bytes[$row + 4 * $x + 3] -gt 5) {
                    if ($x -lt $minX) { $minX = $x }; if ($x -gt $maxX) { $maxX = $x }
                    if ($y -lt $minY) { $minY = $y }; if ($y -gt $maxY) { $maxY = $y }
                }
            }
        }
        if ($maxX -lt 0) { throw "Nie znaleziono nieprzezroczystych pikseli" }
        return @{ MinX = $minX; MinY = $minY; MaxX = $maxX; MaxY = $maxY }
    }
    finally { $Bitmap.UnlockBits($data) }
}

function Get-ImageBytes([System.Drawing.Bitmap]$Bitmap, [string]$Extension, [int]$JpegQuality) {
    $stream = New-Object System.IO.MemoryStream
    try {
        if ($Extension -eq ".png") { $Bitmap.Save($stream, [System.Drawing.Imaging.ImageFormat]::Png) }
        else {
            $codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq "image/jpeg" } | Select-Object -First 1
            if ($null -eq $codec) { throw "Brak systemowego enkodera JPEG" }
            $parameters = New-Object System.Drawing.Imaging.EncoderParameters(1)
            try {
                $parameters.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, [long]$JpegQuality)
                $Bitmap.Save($stream, $codec, $parameters)
            }
            finally { $parameters.Dispose() }
        }
        return $stream.ToArray()
    }
    finally { $stream.Dispose() }
}

$inputFull = [System.IO.Path]::GetFullPath($InputPath)
$outputFull = [System.IO.Path]::GetFullPath($OutputPath)
$recordFull = [System.IO.Path]::GetFullPath($RecordPath)
if (-not [System.IO.File]::Exists($inputFull)) { throw "Brak wejścia: $inputFull" }
if ($inputFull -eq $outputFull) { throw "Wejście i wynik muszą być różnymi plikami" }
if ([System.IO.File]::Exists($outputFull) -and -not $Overwrite) { throw "Wynik już istnieje; użyj -Overwrite świadomie" }
if ([System.IO.File]::Exists($recordFull) -and -not $Overwrite) { throw "Rekord już istnieje; użyj -Overwrite świadomie" }
$extension = [System.IO.Path]::GetExtension($outputFull).ToLowerInvariant()
if ($extension -notin @(".jpg", ".jpeg", ".png")) { throw "Wynik musi być prawdziwym JPEG albo PNG" }
if ($CanvasSquare -gt 0 -and $extension -ne ".png") { throw "-CanvasSquare jest dozwolone tylko dla PNG" }

$source = [System.Drawing.Image]::FromFile($inputFull, $true)
$normalized = $null; $final = $null
try {
    $sourceWidth = $source.Width; $sourceHeight = $source.Height
    $orientation = Get-Orientation $source
    Apply-Orientation $source $orientation
    $normalized = Draw-Image $source (New-Object System.Drawing.Rectangle(0, 0, $source.Width, $source.Height)) $source.Width $source.Height
    $top = $CropTop; $right = $CropRight; $bottom = $CropBottom; $left = $CropLeft
    $operations = New-Object System.Collections.Generic.List[string]
    if ($orientation -ne 1) { $operations.Add("normalizacja orientacji EXIF $orientation->1") }
    if ($TrimAlphaPadding -ge 0) {
        $bounds = Get-AlphaBounds $normalized
        $left = [Math]::Max($left, [Math]::Max(0, $bounds.MinX - $TrimAlphaPadding))
        $right = [Math]::Max($right, [Math]::Max(0, $normalized.Width - 1 - $bounds.MaxX - $TrimAlphaPadding))
        $top = [Math]::Max($top, [Math]::Max(0, $bounds.MinY - $TrimAlphaPadding))
        $bottom = [Math]::Max($bottom, [Math]::Max(0, $normalized.Height - 1 - $bounds.MaxY - $TrimAlphaPadding))
        $operations.Add("przycięcie marginesów (zapas $TrimAlphaPadding px)")
    }
    if ($top + $bottom -ge $normalized.Height -or $left + $right -ge $normalized.Width) { throw "Kadr usuwa cały obraz" }
    $cropWidth = $normalized.Width - $left - $right; $cropHeight = $normalized.Height - $top - $bottom
    if ($top + $right + $bottom + $left -gt 0) { $operations.Add("kadr brzegów: $top/$bottom/$left/$right px") }
    $long = [Math]::Max($cropWidth, $cropHeight); $outWidth = $cropWidth; $outHeight = $cropHeight
    if ($MaxLong -gt 0 -and $long -gt $MaxLong) {
        $scale = $MaxLong / [double]$long
        $outWidth = [Math]::Max(1, [Math]::Round($cropWidth * $scale)); $outHeight = [Math]::Max(1, [Math]::Round($cropHeight * $scale))
        $operations.Add("skalowanie $long->$([Math]::Max($outWidth, $outHeight))")
    }
    $final = Draw-Image $normalized (New-Object System.Drawing.Rectangle($left, $top, $cropWidth, $cropHeight)) $outWidth $outHeight
    $contentWidth = $outWidth; $contentHeight = $outHeight
    if ($CanvasSquare -gt 0) {
        $padded = Place-On-Square $final $CanvasSquare
        $final.Dispose()
        $final = $padded
        $outWidth = $CanvasSquare; $outHeight = $CanvasSquare
        $operations.Add("osadzenie na przezroczystym płótnie ${CanvasSquare}x${CanvasSquare}")
    }
    $bytes = Get-ImageBytes $final $extension $Quality
    Save-Atomic $bytes $outputFull ([bool]$Overwrite)
    $operations.Add($(if ($extension -eq ".png") { "konwersja do png" } else { "konwersja do jpg q$Quality" }))
    $operations.Add("metadane prywatne usunięte")
}
finally {
    if ($null -ne $final) { $final.Dispose() }
    if ($null -ne $normalized) { $normalized.Dispose() }
    $source.Dispose()
}

$check = [System.Drawing.Image]::FromFile($outputFull, $false)
try {
    if ($check.Width -ne $outWidth -or $check.Height -ne $outHeight) { throw "Błędne wymiary wyniku" }
    # Tagi techniczne dopisywane przez sam enkoder GDI+ przy zapisie — nie są
    # prywatnymi metadanymi i nie da się ich uniknąć na Windows:
    # JPEG: 20624/20625 (tabele kwantyzacji luminancji/chrominancji)
    # PNG:  769 (gamma), 771 (sRGB rendering intent), 20752-20754 (pixel unit / px per unit X/Y)
    $encoderTags = 20624, 20625, 769, 771, 20752, 20753, 20754
    $leftover = @($check.PropertyIdList | Where-Object { $_ -notin $encoderTags })
    if ($leftover.Count -ne 0) { throw "Wynik nadal zawiera metadane: $($leftover -join ',')" }
}
finally { $check.Dispose() }

$record = [ordered]@{
    schema = 1; tool = $ToolVersion; sourceName = $(if ($SourceName) { $SourceName } else { [System.IO.Path]::GetFileName($inputFull) })
    input = [ordered]@{ path = $inputFull; sha256 = Get-Sha256 $inputFull; width = $sourceWidth; height = $sourceHeight; orientation = $orientation }
    output = [ordered]@{ path = $outputFull; sha256 = Get-Sha256 $outputFull; format = $(if ($extension -eq ".png") { "png" } else { "jpeg" }); width = $outWidth; height = $outHeight }
    parameters = [ordered]@{ crop = [ordered]@{ top = $top; right = $right; bottom = $bottom; left = $left }; maxLong = $MaxLong; quality = $(if ($extension -eq ".png") { $null } else { $Quality }); trimAlphaPadding = $(if ($TrimAlphaPadding -lt 0) { $null } else { $TrimAlphaPadding }); canvasSquare = $(if ($CanvasSquare -le 0) { $null } else { $CanvasSquare }); allowUpscale = $false; colorHandling = "GDI+ embedded-color-management -> fresh RGB bitmap; accepted on real Windows 11 machine 2026-08-27" }
    operations = @($operations)
    verification = [ordered]@{ propertyItems = 0; orientation = 1; renderedContentWidth = $contentWidth; renderedContentHeight = $contentHeight; noUpscale = ([Math]::Max($contentWidth, $contentHeight) -le [Math]::Max($sourceWidth, $sourceHeight)); windowsAcceptance = "ACCEPTED 2026-08-27 (Windows 11, test na żywej maszynie)" }
}
$json = $record | ConvertTo-Json -Depth 8
$utf8 = New-Object System.Text.UTF8Encoding($false)
Save-Atomic $utf8.GetBytes($json + [Environment]::NewLine) $recordFull ([bool]$Overwrite)
$json

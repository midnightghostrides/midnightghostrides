param($src, $dst)
Add-Type -AssemblyName System.Drawing
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$p = New-Object System.Drawing.Imaging.EncoderParameters 1
$p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 84L
New-Item -ItemType Directory -Force $dst | Out-Null
foreach ($f in Get-ChildItem $src | Where-Object { $_.Extension -in '.png', '.jpg' }) {
  $img = [System.Drawing.Image]::FromFile($f.FullName)
  $w = $img.Width; $h = [int]($w * 9 / 16)
  if ($h -gt $img.Height) { $h = $img.Height; $w = [int]($h * 16 / 9) }
  $sx = [int](($img.Width - $w) / 2); $sy = [int](($img.Height - $h) / 2)
  $bmp = New-Object System.Drawing.Bitmap 1280, 720
  $g = [System.Drawing.Graphics]::FromImage($bmp); $g.InterpolationMode = 'HighQualityBicubic'
  $g.DrawImage($img, (New-Object System.Drawing.Rectangle 0, 0, 1280, 720), (New-Object System.Drawing.Rectangle $sx, $sy, $w, $h), 'Pixel')
  $bmp.Save((Join-Path $dst ($f.BaseName + '.jpg')), $codec, $p)
  $g.Dispose(); $bmp.Dispose(); $img.Dispose()
}

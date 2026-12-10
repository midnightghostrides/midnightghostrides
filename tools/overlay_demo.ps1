param($kit, $out)
Add-Type -AssemblyName System.Drawing
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$p = New-Object System.Drawing.Imaging.EncoderParameters 1
$p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 86L
$photo = [System.Drawing.Image]::FromFile("$kit/kit/png/_sample-photo.png")
foreach ($n in 'overlay-en-left','overlay-fr-arrived') {
  $ov = [System.Drawing.Image]::FromFile("$kit/kit/png/$n.png")
  $bmp = New-Object System.Drawing.Bitmap 540, 960
  $g = [System.Drawing.Graphics]::FromImage($bmp); $g.InterpolationMode = 'HighQualityBicubic'
  $src = New-Object System.Drawing.Rectangle 438, 0, 405, 720
  $g.DrawImage($photo, (New-Object System.Drawing.Rectangle 0, 0, 540, 960), $src, 'Pixel')
  $g.DrawImage($ov, 0, 0, 540, 960)
  $bmp.Save((Join-Path $out "$n.jpg"), $codec, $p)
  $g.Dispose(); $bmp.Dispose(); $ov.Dispose()
}
$photo.Dispose()

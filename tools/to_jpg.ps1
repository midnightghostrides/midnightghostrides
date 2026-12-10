param($src, $dst)
Add-Type -AssemblyName System.Drawing
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$p = New-Object System.Drawing.Imaging.EncoderParameters 1
$p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 86L
foreach ($f in Get-ChildItem $src -Filter *.png) {
  if ($f.Name -eq 'hero.png') { continue }
  $img = [System.Drawing.Image]::FromFile($f.FullName)
  $bmp = New-Object System.Drawing.Bitmap 1280, 720
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = 'HighQualityBicubic'
  $g.DrawImage($img, 0, 0, 1280, 720)
  $bmp.Save((Join-Path $dst ($f.BaseName + '.jpg')), $codec, $p)
  $g.Dispose(); $bmp.Dispose(); $img.Dispose()
}

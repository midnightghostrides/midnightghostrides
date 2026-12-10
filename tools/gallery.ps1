param($kit, $raw, $out)
Add-Type -AssemblyName System.Drawing
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$p = New-Object System.Drawing.Imaging.EncoderParameters 1
$p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 86L
$bg = [System.Drawing.ColorTranslator]::FromHtml('#12102a')
New-Item -ItemType Directory -Force $out | Out-Null
$jobs = @(
  @("$kit/kit/canva/thumbnail-en-1280x720.png", 'thumbnail-en', 1280, 720),
  @("$kit/kit/png/endscreen-en-1920x1080.png", 'endscreen-en', 1280, 720),
  @("$kit/kit/canva/tiktok-cover-en-1080x1920.png", 'cover-en', 540, 960),
  @("$kit/kit/canva/tiktok-cover-fr-1080x1920.png", 'cover-fr', 540, 960),
  @("$kit/kit/png/overlay-en-left.png", 'overlay-en-left', 540, 960),
  @("$kit/kit/png/overlay-fr-arrived.png", 'overlay-fr-arrived', 540, 960),
  @("$raw/mark-v1.png", 'mark-v1', 600, 600),
  @("$kit/kit/png/logo-rider-transparent-1000.png", 'mark-v2', 600, 600),
  @("$kit/kit/canva/avatar-canva-800.png", 'mark-avatar', 600, 600)
)
foreach ($j in $jobs) {
  $img = [System.Drawing.Image]::FromFile($j[0])
  $bmp = New-Object System.Drawing.Bitmap $j[2], $j[3]
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.Clear($bg); $g.InterpolationMode = 'HighQualityBicubic'
  $g.DrawImage($img, 0, 0, $j[2], $j[3])
  $bmp.Save((Join-Path $out ($j[1] + '.jpg')), $codec, $p)
  $g.Dispose(); $bmp.Dispose(); $img.Dispose()
}

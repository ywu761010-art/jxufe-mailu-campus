# 为离线导览生成轻量图像缓存，仅转换本项目的渲染成果。
[CmdletBinding()]
param([int]$MaxWidth=780,[switch]$V06,[switch]$V07,[switch]$V08)
$ErrorActionPreference='Stop'
$root = Split-Path -Parent $PSScriptRoot
Add-Type -AssemblyName System.Drawing
$images = Join-Path $root '04_预览'
if ($V08){$images = Join-Path $images 'v08'}
elseif ($V07){$images = Join-Path $images 'v07'}
elseif ($V06){$images = Join-Path $images 'v06'}
$thumbdir = Join-Path $images '导览缩图'
if (-not (Test-Path -LiteralPath $thumbdir)){ New-Item -Path $thumbdir -ItemType Directory |Out-Null }
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$cfg = [System.Drawing.Imaging.EncoderParameters]::new(1)
$cfg.Param[0] = [System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::Quality, [long]90)
$changed=0
$inputs=Get-ChildItem -LiteralPath $images -File -Filter '*.png'
foreach($file in $inputs){
    if ($file.Name -notmatch '^([A-Z]\d{2})_'){continue}
    $path=Join-Path $thumbdir ($Matches[1]+'.jpg')
    if ((Test-Path -LiteralPath $path) -and (Get-Item -LiteralPath $path).LastWriteTime -ge $file.LastWriteTime){continue}
    try{
        $src=[System.Drawing.Image]::FromFile($file.FullName)
        $factor=[Math]::Min(1.0,$MaxWidth/[Math]::Max($src.Width,$src.Height))
        $width=[int][Math]::Round($factor*$src.Width)
        $height=[int][Math]::Round($factor*$src.Height)
        $target=[System.Drawing.Bitmap]::new($width,$height)
        $context=[System.Drawing.Graphics]::FromImage($target)
        $context.InterpolationMode=[System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $context.PixelOffsetMode=[System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
        $context.DrawImage($src,0,0,$width,$height)
        $target.Save($path,$codec,$cfg)
        $changed+=1
    } finally {
        if($context){$context.Dispose()}
        if($target){$target.Dispose()}
        if($src){$src.Dispose()}
    }
}
$cfg.Dispose()
Write-Output "导览缩图 本次 $changed 张，现有 $((Get-ChildItem -LiteralPath $thumbdir -Filter '*.jpg').Count) 张"

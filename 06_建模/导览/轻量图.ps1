# 从项目实际渲染图为项目主页和便携包生成浏览级 JPEG，不处理或复制第三方照片。
[CmdletBinding()]
param([switch]$Reading,[switch]$Sight)
$ErrorActionPreference='Stop'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\..')).Path
$to=if($Sight){Join-Path $root '工作\视线单页'}elseif($Reading){Join-Path $root '04_预览\v08\阅读图'}else{Join-Path $root '工作\便携包_v08\views'}
New-Item -ItemType Directory -Force -Path $to |Out-Null
Add-Type -AssemblyName System.Drawing
$codec=[System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders()|Where-Object MimeType -eq 'image/jpeg'
$quality=[System.Drawing.Imaging.EncoderParameters]::new(1)
$quality.Param[0]=[System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::Quality,[long]84)
function Write-MailuPreviewJpeg([string]$inputPath,[string]$shortName,[int]$size){
 $target=Join-Path $to ($shortName+'.jpg')
 $source=Join-Path $root $inputPath
 if((Test-Path -LiteralPath $target) -and ((Get-Item -LiteralPath $target).LastWriteTime -gt (Get-Item -LiteralPath $source).LastWriteTime)){return}
 $dest=$null
 $context=$null
 $img=$null
 try{
  $img=[System.Drawing.Image]::FromFile($source)
  $f=[Math]::Min(1.0,$size/[Math]::Max($img.Width,$img.Height))
  $w=[int][Math]::Round($img.Width*$f)
  $h=[int][Math]::Round($img.Height*$f)
  $dest=[System.Drawing.Bitmap]::new($w,$h)
  $context=[System.Drawing.Graphics]::FromImage($dest)
  $context.InterpolationMode=[System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $context.PixelOffsetMode=[System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
  $context.DrawImage($img,0,0,$w,$h)
  $dest.Save($target,$codec,$quality)
 } finally{
  if($context){$context.Dispose()}
  if($dest){$dest.Dispose()}
  if($img){$img.Dispose()}
 }
}
if($Sight){
 try{
  Write-MailuPreviewJpeg '04_预览/v08/旧版同机位/Q05_旧版同机位.png' 'before' 1560
  Write-MailuPreviewJpeg '05_核对/v08/Q05_仅隐去广场端桥.png' 'near' 1560
  Write-MailuPreviewJpeg '04_预览/v08/Q05_沿东段街巷看二食堂.png' 'after' 1560
 } finally { $quality.Dispose() }
 Get-ChildItem -LiteralPath $to -Filter '*.jpg' | Select-Object Name,Length
 return
}
if($Reading){
 try{
  Write-MailuPreviewJpeg '04_预览/v08/E24_全校轴测横向总览.png' 'E24' 1920
  Write-MailuPreviewJpeg '05_核对/v08/林地_隐去局部树冠检查.png' 'hill' 900
  foreach($id in @('Q01','Q07')){
   Write-MailuPreviewJpeg ('04_预览/v08/旧版同机位/'+$id+'_旧版同机位.png') ('old'+$id) 960
   $photo=Get-ChildItem -LiteralPath (Join-Path $root '04_预览/v08') -Filter ($id+'_*.png')
   Write-MailuPreviewJpeg ('04_预览/v08/'+$photo.Name) $id 960
  }
 } finally { $quality.Dispose() }
 Get-ChildItem -LiteralPath $to -Filter '*.jpg' | Select-Object Name,Length
 return
}
$table=Import-Csv -LiteralPath (Join-Path $root '05_核对\v08\10_预览清单.csv')
if($table.Count -ne 142){throw '预览清单不完整'}
foreach($c in $table){
 $id=$c.'镜号'
 $max=1280
 if($id -in @('A01','A03','A04')){$max=2800}
 elseif($id -like 'Q0?' -or $id -in @('E24','D01','D02','Y11','J01','J06','K01','K02','K03','K04','K05','K11','K10','K12')){$max=1750}
 Write-MailuPreviewJpeg $c.'正式相对路径' $id $max
 if($c.'前一版对照'){Write-MailuPreviewJpeg $c.'前一版对照' ('old'+$id) 1024}
}
foreach($id in @('K01','K03','K04','K08')){
 Write-MailuPreviewJpeg ('04_预览/v07/旧版同机位/'+$id+'_旧版同机位.png') ('base'+$id) 1024
}
$extras=Get-ChildItem -LiteralPath (Join-Path $root '04_预览/v08/补拍') -Filter 'L0?_*.png'
if($extras.Count -ne 4){throw '需要四张补拍图'}
foreach($photo in $extras){
 Write-MailuPreviewJpeg ('04_预览/v08/补拍/'+$photo.Name) $photo.Name.Substring(0,3) 1600
}
Write-MailuPreviewJpeg '01_白模/A01_两区正北俯视.png' 'white' 2800
Write-MailuPreviewJpeg '05_核对/v08/林地_隐去局部树冠检查.png' 'hill' 1780
Write-MailuPreviewJpeg '05_核对/v08/视口_全校实体模式.png' 'solid' 1540
Write-MailuPreviewJpeg '05_核对/v08/底图_轮廓叠加.png' 'geo' 2200
$quality.Dispose()
Get-ChildItem $to -Filter '*.jpg' |Measure-Object -Property Length -Sum|Select-Object Count,Sum

# 仅在独立进程里从参数生成工作副本。正式版本及手工编辑不被覆盖。
[CmdletBinding()]
param(
    [ValidateSet(5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24)][int]$Stage=24,
    [switch]$Verify,
    [string]$Blender = 'E:\Blender-Portable\blender-4.5.18-windows-x64\blender.exe'
)
$ErrorActionPreference='Stop'
$project = (Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
if(-not (Test-Path -LiteralPath $Blender -PathType Leaf)){throw '请通过 -Blender 指定本机已经安装的 Blender 4.5 程序。'}
$inputs = @('00_资料\底图\OSM.json','06_建模\数据\导览数据.json','06_建模\数据\篆印截面.json','06_建模\build.py')
if($Stage -ge 9){$inputs += @('06_建模\数据\明德植坛_v09.json','00_资料\来源表.csv','00_资料\逐图索引.csv')}
if($Stage -ge 12){$inputs += '06_建模\对位12.json'}
if($Stage -ge 14){foreach($n in 14..$Stage){$inputs += "06_建模\对位$n.json"}}
if($Stage -ge 13){$inputs += '06_建模\对位13.json'}
if($Verify -and $Stage -ge 10){$inputs += '06_建模\数据\店招基准_v09.json'}
foreach ($file in $inputs) {
    if(-not (Test-Path -LiteralPath (Join-Path $project $file))){throw "项目文件缺失，重建中止。$file"}
}
$work = Join-Path $project '工作'
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
$target = Join-Path $work "副本_$stamp"
if(Test-Path -LiteralPath $target){throw '相同名字的副本已存在。'}
# 复制所需建模输入，连同生成时会刷新的树点和车位表一起隔离。
foreach($d in @('00_资料\底图','06_建模\数据','工作\temp','05_核对\v09')) {
    New-Item -Path (Join-Path $target $d) -ItemType Directory -Force | Out-Null
}
Get-ChildItem -LiteralPath $PSScriptRoot -File -Filter '*.py' | Copy-Item -Destination (Join-Path $target '06_建模')
if ($Stage -ge 14) {
    foreach($n in 14..$Stage){Copy-Item -LiteralPath (Join-Path $PSScriptRoot "对位$n.json") -Destination (Join-Path $target '06_建模')}
}
if ($Stage -ge 13) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot '对位13.json') -Destination (Join-Path $target '06_建模')
}
if ($Stage -ge 12) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot '对位12.json') -Destination (Join-Path $target '06_建模')
}
Get-ChildItem -LiteralPath (Join-Path $PSScriptRoot '数据') -File | Copy-Item -Destination (Join-Path $target '06_建模\数据')
Copy-Item -LiteralPath (Join-Path $project '00_资料\底图\OSM.json') -Destination (Join-Path $target '00_资料\底图')
if ($Stage -ge 9) {
    foreach ($f in @('00_资料\来源表.csv','00_资料\逐图索引.csv')) {
        Copy-Item -LiteralPath (Join-Path $project $f) -Destination (Join-Path $target $f)
    }
}
$names = 'TEMP','TMP','BLENDER_USER_CONFIG','BLENDER_USER_DATAFILES','BLENDER_USER_SCRIPTS','CUDA_CACHE_PATH','OPTIX_CACHE_PATH','PYTHONDONTWRITEBYTECODE'
$old = @{}
foreach ($k in $names){$old[$k]=[Environment]::GetEnvironmentVariable($k,'Process')}
Push-Location -LiteralPath $target
try {
    $env:TEMP=Join-Path $target '工作\temp'
    $env:TMP=$env:TEMP
    $env:BLENDER_USER_CONFIG=Join-Path $env:TEMP 'bl_config'
    $env:BLENDER_USER_DATAFILES=Join-Path $env:TEMP 'bl_data'
    $env:BLENDER_USER_SCRIPTS=Join-Path $env:TEMP 'bl_scripts'
    $env:CUDA_CACHE_PATH=Join-Path $env:TEMP 'cuda'
    $env:OPTIX_CACHE_PATH=Join-Path $env:TEMP 'optix'
    $env:PYTHONDONTWRITEBYTECODE='1'
    $options = @('--background','--factory-startup','--disable-autoexec','-t','10','--python-exit-code','2')
    & $Blender @options -P '.\06_建模\build.py' -- $Stage draft
    if ($LASTEXITCODE -ne 0){throw '工作副本生成失败，请查看上面的 Blender 消息。'}
    & $Blender @options -P '.\06_建模\validate.py' -- ("d" + $Stage)
    if ($LASTEXITCODE -ne 0){throw '工作副本未通过重开检查，请在副本下的 工作 目录查看结果。'}
    if ($Verify -and $Stage -eq 9) {
        & $Blender @options '.\工作\draft9.blend' -P '.\06_建模\check7.py' -P '.\06_建模\check9.py'
        if ($LASTEXITCODE -ne 0){throw '原版构件与方向检查有未通过项。若参数有改动，请逐项查看副本 工作/v09 的检查记录。'}
    }
    if ($Verify -and $Stage -ge 10) {
        & $Blender @options (".\工作\draft" + $Stage + ".blend") -P '.\06_建模\inspect10.py' -- $Stage draft
        if ($LASTEXITCODE -ne 0){throw '几何与机位校核未通过。请在副本的工作目录查看记录。'}
        $record=Get-Content -LiteralPath '.\工作\重开复核.json' -Encoding UTF8 -Raw|ConvertFrom-Json
        if (-not $record.通过){throw '几何与机位检查有待复查项。'}
    }
    Write-Output ('可编辑副本  ' + (Join-Path $target ("工作\draft" + $Stage + ".blend")))
} finally {
    Pop-Location
    foreach ($k in $names){[Environment]::SetEnvironmentVariable($k,$old[$k],'Process')}
}

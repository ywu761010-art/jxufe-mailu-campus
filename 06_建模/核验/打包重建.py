"""仅归档本项目的建模参数、建模程序、公开来源索引与检查记录。"""
from pathlib import Path
import zipfile,hashlib,json
home=Path(__file__).resolve().parents[2]
output=home/'06_建模/核验/v09_建模脚本与检查记录.zip'
prefix='Mailu-v09-source/'
patterns=['00_资料/*.md','00_资料/*.csv','00_资料/*.json','00_资料/底图/*.json',
'05_核对/*.json','05_核对/*.csv','05_核对/*.md',
'05_核对/v06/*.json','05_核对/v06/*.csv','05_核对/v06/*.md',
'05_核对/v07/*.json','05_核对/v07/*.csv','05_核对/v07/*.md',
'05_核对/v08/*.json','05_核对/v08/*.csv','05_核对/v08/*.md',
'05_核对/v09/*.json','05_核对/v09/*.csv','05_核对/v09/*.md','05_核对/v09/*.svg',
'06_建模/实地9/*.py','06_建模/实地9/*.css','06_建模/实地9/*.js','06_建模/实地9/*.html','06_建模/实地9/*.json',
'06_建模/*.py','06_建模/*.ps1','06_建模/数据/*.json','06_建模/数据/*.csv',
'06_建模/核验/*.tsv','06_建模/核验/*.csv','06_建模/核验/打包重建.py','06_建模/核验/同版比对9.py']
readme='''# 江西财经大学麦庐园 · v09 参数重建包

本包供修改和复建南北两区的 Blender 场景。仅需查看或手动编辑时，建议从项目的 03_全校 直接下载 v09 工程。

1. 将整个文件夹解压到独立目录，保留相对路径。Windows 需已有 Blender 4.5 LTS 和中文字体。测试环境为 Blender 4.5.18 LTS。
2. 在本说明所在目录打开 PowerShell。运行下行，路径换成本机 Blender 的实际位置。

```powershell
& '.\\06_建模\\重建副本.ps1' -Stage 9 -Verify -Blender 'E:\\Blender-Portable\\blender-4.5.18-windows-x64\\blender.exe'
```

3. 等待提示可编辑副本路径。打开 工作/副本_时间/工作/draft9.blend。每次另存为新副本。重开检查在同级的 重开检查_v09.json。可以另选 -Stage 5、-Stage 6、-Stage 7 或 -Stage 8。-Verify 会比对 v09 原版各构件。自行修改布局后可去掉该选项，仍会检查能否重开。
4. 在 Blender 按数字键盘 7 正北俯视，用 S7.02、S7.01、S7.P 和 S7.T1 定位商街东段、商街西段、生肖和水塔。比例为米，+X 东、+Y 北、+Z 上，Z=0 为南门参考地坪。
5. 东段两翼与 Q01 至 Q08 见 east8.py，入口轮廓参照见 east_points8.py。商业街西段的三个横桥、梯段、生肖圆心与半径见 06_建模/s7_layout.py。商铺、桥面、护栏见 plaza7.py，梯段见 life6.py，雕像见 zodiac7.py。修改前保留原始参数，重新生成不会读取手动编辑的 .blend。改变位置后也应检查取景和校订记录。

6. v09 从 detail9.py 组织增量构件。店名与格位在 shopdata9.py，立面与招牌看 signs9.py。门区看 entry9.py，荟庐看 hui9.py，看台看 stand9.py，两幅地图和八字绿篱看 mapbeds9.py、hedge9.py。一教与银杏看 streets9.py，第三食堂轮廓和建筑近景看 footprint9.py、facade9.py。照片取点与机位复核见 photo9.py。
7. 复建时可选的同版比对9.py 记录网格顶点、拓扑、材质分配、对象变换和相机指纹。用 Blender 在后台重开相应文件，带 -P 指向该脚本，并在 -- 之后指定英文输出标签。清单只写在 工作/几何指纹。
8. -Verify 写出的两个几何报告放在副本下的 工作/v09。复建包不含外部参考图，报告中“本机已读”为 0 时只能验证索引和模型的内部对应。正式版的源图核查结果保存在本包 05_核对/v09 中。

本包仅供场景复建，含原版资料索引和核对记录。仅运行上述重建入口即可。完整图册、预览、网页、渲染及参考照片均未打包，某些完整工程中的脚本和文档链接依赖那些文件。公开仓库不提供第三方原图。
https://github.com/ywu761010-art/jxufe-mailu-campus/tree/v09

使用者确认了水塔与假山、扶梯上行入口及生肖半圆的相对位置。具体坐标、高程、比例、材质与未见立面均含估计。请查阅 05_核对/v09/07_分项台账.csv 及 现场与模型.md。
底图及派生地理数据 © OpenStreetMap contributors，按 ODbL 1.0 发布。
https://www.openstreetmap.org/copyright
https://opendatacommons.org/licenses/odbl/1-0/
'''
def package():
    selected=sorted(set(p for pattern in patterns for p in home.glob(pattern) if p.is_file()))
    assert all(home in p.resolve().parents for p in selected)
    assert all(x in selected for x in (home/'00_资料/底图/OSM.json',home/'06_建模/数据/导览数据.json',home/'06_建模/重建副本.ps1'))
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
        z.writestr(prefix+'先读我.md',readme.encode('utf8'))
        for p in selected:z.write(p,prefix+p.relative_to(home).as_posix())
    with zipfile.ZipFile(output)as z:
        assert z.testzip()is None
        assert all(k.startswith(prefix) and '..'not in k and '00_资料/参考/' not in k and '00_资料/网页/' not in k for k in z.namelist())
        for p in selected:assert z.read(prefix+p.relative_to(home).as_posix())==p.read_bytes()
    print(output.name,len(selected)+1,output.stat().st_size,hashlib.sha256(output.read_bytes()).hexdigest())
if __name__=='__main__':package()

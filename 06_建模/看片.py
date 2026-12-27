"""在工作目录生成 Blender 输出的审片缩略图；不替换原始渲染。"""
from pathlib import Path
import sys
from PIL import Image
from 阅图 import sheet
root=Path(__file__).resolve().parents[1]
folder,size=sys.argv[1:3]
files=[]
for k in sys.argv[3:]:
    for p in sorted((root/folder).glob(k+'*.png')):
        files.append(p)
if int(size)<0:sheet('batch',files,w=-int(size),h=round(-int(size)*.73),ncol=2)
else:
    for p in files:
        t=Image.open(p)
        t.thumbnail((int(size),int(size)*2), Image.Resampling.LANCZOS)
        t.save(root/'工作'/'阅图'/(p.name[:3]+'.jpg'),quality=94)

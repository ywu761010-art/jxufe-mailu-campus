"""只读 C07_05，提取字面网格采样供造型。明德字圃另在 seal.py 依据实际俯视图描摹。"""
from pathlib import Path
from PIL import Image
import json
root=Path(__file__).resolve().parents[1]
def sample():
    with Image.open(root/'00_资料/参考/C07_05.png') as im:
        pic=im.convert('RGBA')
        def mark(x,y):
            r,g,b,a=pic.getpixel((x,y));front=bool(a>160 and g>149)
            radius2=(x-260)**2+(y-170)**2
            if 184<=x<=335 and 96<=y<=241:
                # 中部为朱文。四角白色留边与外印圈的白色部分不取。
                def in_corner():
                    return ((x<197 or x>322) and (y<106 or y>229) and
                      (x-max(196,min(323,x)))**2+(y-max(106,min(228,y)))**2>88)
                return not (front or in_corner()) and 191<=x<=328 and 100<=y<=234
            if x>=231 and x<=288 and y>=245 and y<=268:return front
            return 114**2<=radius2<=146**2 and front
        out=[]
        for y in range(20,321):
            runs=[];on=False
            for x in range(110,412):
                if mark(x,y)!=on:
                    on=not on;runs.append(x)
            if runs:out.append([y,runs])
        (root/'06_建模/数据/篆印截面.json').write_text(json.dumps(out,separators=(',',':')),'utf8')
        print(len(out),sum(len(x[1]) for x in out))
if __name__=='__main__':sample()

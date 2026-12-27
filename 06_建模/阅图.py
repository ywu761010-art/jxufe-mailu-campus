"""本地视觉索引，缩略图仅用于比对原资料。"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import sys,math
root=Path(__file__).resolve().parents[1]
def sheet(k,paths,fractions=[0],w=360,h=227,ncol=4):
    f=ImageFont.truetype('msyh.ttc',16)
    output=Image.new('RGB',(ncol*w,math.ceil(len(paths)*len(fractions)/ncol)*(h+25)),(243,242,238))
    g=ImageDraw.Draw(output)
    i=0
    for p in paths:
        im=Image.open(p)
        for frac in fractions:
            frame=round((getattr(im,'n_frames',1)-1)*frac)
            im.seek(frame)
            try:t=ImageOps.contain(im.convert('RGB'),(w-4,h-4))
            except OSError as e:
                print(p,frame,e)
                i+=1
                continue
            x,y=(i%ncol)*w,(i//ncol)*(h+25)
            output.paste(t,(x+(w-t.width)//2,y+(h-t.height)//2))
            g.text((x+8,y+h),p.stem+('  f'+str(frame) if len(fractions)>1 else ''),font=f,fill=(32,50,70))
            i+=1
    output.save(root/'工作'/'阅图'/(k+'.jpg'),quality=91)
if __name__=='__main__':
    p=root/'00_资料'/'参考'
    for k in sys.argv[1:]:
        files=[f for f in sorted(p.glob(k+'*')) if f.suffix.lower() in ['.jpg','.gif','.png','.jpeg'] and (k!='P22' or int(f.stem[-2:])<=33) and f.stem!='P20_19']
        if files:sheet(k,files,[0,.5,.98] if k=='P20' else [0],w=315 if k=='P20' else 345,h=174 if k=='P20' else 214,ncol=6 if k=='P20' else 4)


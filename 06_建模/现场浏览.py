"""现场各阶段的简化正交视图。相机索引和透视预览保持一一对应。"""
from pathlib import Path
import json,csv,sys
from math import degrees,atan2
import lenses13
base=Path(__file__).resolve().parent
root=base.parent
def framed(c,span,tall,depth=0,pitch=16):
    a,b=c[1:3]
    return b,degrees(atan2(a[0]-b[0],b[1]-a[1])),pitch,span,tall,depth

def plaza():
    p={
    1:((-16,298.5,10.95),90,3,21.7,14.25,12),
    2:((-16,298.5,8.3),66.5,10,16.8,8.54,10),
    3:((-15.4,299.98,7.205),130.8,18.39,10.12,6.32,6.679),
    4:((-16,298.5,6.07),0,90,13.46,13.46,0),
    5:((-14.85,298.04,7.416),72,8,4.94,3.61,3.71),
    6:((-15.81,302.7,6.544),132,19,2.625,2.038,2.46),
    7:((-16,298.5,14.74),71,5.726,4.41,4.91,4.42),
    8:((-16.68,298.51,10.673),135,24,25.6,18.66,12.4),
    9:((21.64,298.5,10.5),-90,8,43,17.8,18),
    10:((19.733,306.812,7.867),-79.8,13.84,19,8.71,14),
    11:((19.733,290.133,7.867),-101.86,13.84,19,8.71,14),
    12:((21.21,294.68,7.07),-115.8,10.12,6.1,4.47,6.36),
    13:((21.2,302.29,7.07),-67,11.86,6.31,4.89,6.3),
    14:((20.83,294.24,7.02),128.36,18.12,6.75,4.12,4),
    15:((20.66,307.21,7.133),-86.73,13.98,6.04,4.35,6.777),
    16:((20.83,298.138,7.09),-158.04,9,5.62,3.94,5.28),
    17:((20.46,298.5,7.78),-90,38,36.8,17.09,19),
    18:((19.26,298.5,7.33),0,90,16.7,39.76,0)}
    cams=lenses13.positions()
    p[19]=framed(cams['N19'],1.636,1.325,1.63,13.54)
    p[20]=framed(cams['N20'],1.848,1.486,1.72,21)
    for i in range(21,33):
        p[i]=framed(cams['N'+str(i)],2.06,2.97 if i in (27,28)else 2.658,1.6,14.89)
    return cams,p

def save(stage):
    from 对照册 import pages
    out=[];book={}
    for v,group,make in sets:
        if v>stage:continue
        cams,poses=make()
        with (base/f'视角{v}.csv').open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
        assert len(rows)==len(poses)==len(cams)
        for j,r in enumerate(rows,1):
            k=r['镜号']
            coords,yaw,pitch,span,height,cut=poses[j]
            assert k in cams and k==r['三维位置'] and k not in book
            out.append([group+' · '+r['组别'],k,r['对象'],cams[k][0],[round(q,4) for q in coords],
                        *[round(q,3) for q in (yaw,pitch,span,height,cut)],k,r['观察项']+r['边界']])
            book[k]=f'{v}_{pages[v][0]}.html#{k}'
    dump=lambda a:json.dumps(a,ensure_ascii=False,separators=(',',':'))
    (root/'07_三维/现场视角.js').write_text('/* 由 06_建模/现场浏览.py 生成。米制位置、简化视角与对照册索引。 */\nwindow.MAILU_SCENES=[\n'+',\n'.join(map(dump,out))+'\n];\nwindow.MAILU_BOOKS='+dump(book)+';\n',encoding='utf8')
    print('FIELD VIEWS',stage,len(book))
sets=[(13,'新民广场',plaza)]
if __name__=='__main__':save(int(sys.argv[1]))

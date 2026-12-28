"""由已保存的 v12 楼栋参数、直查表和镜头方向生成正交视图书签。
在完成第 12 版正式重开后运行，代码和书签不依赖 Blender 或浏览器扩展。
"""
from pathlib import Path
from math import degrees,radians,atan2,sin,cos,hypot
import csv,json,math
import lenses12
base=Path(__file__).resolve().parent
root=base.parent
# 透视->正交。狭小院落以剖开前景的深度为准，和渲染版不做像素对照。
views={
# 观察中心、方位、俯角、所需宽高、中心前方保留深度
28:((-201,248,18.21),143,10.5,115,59,45),
29:((-193,348,17.71),42,12,100,53,42),
30:((73,348,16.59),-12,4.6,89,46,29),
31:((55.47,180,18.37),89,11.4,49,32,27),
32:((137,180,17.64),91,8.5,45.67,30.55,20),
33:((149,204,18.72),89,15,162,60,72),
34:((86,555,16.99),47,14,149,64,77),
35:((75,479,16.8),68,17.26,117,54,61),
36:((210,449,17.15),38,20.4,169,74,100),
37:((100,474,16.89),65,8,124,38,68),
38:((-43,366,15.617),112,42,62,52,48),
39:((-161,360,17.6),7.5,11,74,50,40),
40:((-183,231,13.75),-89,6,33.2,19.12,13.05),
41:((96,344.85,15.341),18,6,37,26.67,15.98),
42:((83,203,18),70,57,185,188,0),
43:((215,449,16.8),51.39,44,174,145,0),
44:((-50,207,18.6),53.91,36,156,115,0),
45:((34.1,340.28,19.1),-50,16.3,74,42,66),
46:((108.1,472,14.3),62.4,16.5,101,54,53),
47:((209.5,423.4,10.289),-5.48,7,27,15.44,16.55),
48:((0,59,13.515),0,65,655,378,0),
49:((-23,285,18.65),122.45,8.55,80,46,43),
50:((-32,341,20.6),47,7.41,70,43,53),
51:((135.64,536.54,9.86),-3.27,13,29,14.9,9.88),
52:((73,166.1,23.76),-162,5.3,25,13,14.4)}
def views_for(items):
    out=[];cams=lenses12.positions()
    with (base/'视角12.csv').open(encoding='utf-8-sig',newline='')as file:rows=list(csv.DictReader(file))
    for j,r in enumerate(rows,1):
        k=r['镜号'];key=r['对象']
        assert k==f'V{j:02d}' and k in cams and key in items
        obs=r['观察项'];limit=r['边界']
        title=cams[k][0]
        if j<=27:
            a=items[key];b=a['blocks'][0]
            x,y,w,d,roll=b['ab'];ht=b['h']+(4.69 if key in ('S5.01','S5.02','S5.11','S6.12') else 2.25)
            z=a['base']+ht*.492
            # 以主楼主体的长轴投影校对视窗，避开前排楼。
            eye=cams[k][1]
            yaw=degrees(atan2(eye[0]-x,y-eye[1]))
            delta=math.copysign(1,yaw)
            yaw=delta*(54 if abs(yaw)<=90 else 126)
            yaw+=roll
            if j==11:yaw=15+roll
            if j==24:yaw=161+roll
            if j==26:yaw=139+roll
            if j in (6,14,19,21):yaw=(32 if delta>0 else -32)+roll
            pitch=32 if j in (1,3,5,7,8,10,12,17,18,20,23,24,25,26,27) else 25 if j!=11 else 17
            u=abs(cos(radians(yaw-roll)));v=abs(sin(radians(yaw-roll)))
            reach=(v*w+u*d+6)
            width=(w*u+d*v+8)*1.126
            height=(ht*cos(radians(pitch))+reach*sin(radians(pitch))+3.2)*1.114
            cut=.5*(reach*cos(radians(pitch))+ht*sin(radians(pitch)))+3.91
            pose=((x,y,z),yaw,pitch,width,height,cut)
        else:pose=views[j]
        coords,yaw,pitch,width,height,cut=pose
        out.append([r['组别'],k,key,title,[round(q,4)for q in coords],*[round(q,3)for q in (yaw,pitch,width,height,cut)],k,obs+limit])
    assert len(out)==52
    return out
if __name__=='__main__':
    v=json.loads((root/'05_核对/v12/构件_v12.json').read_text('utf8'))
    body=',\n'.join(json.dumps(i,ensure_ascii=False,separators=(',',':')) for i in views_for(v))
    (root/'07_三维/公寓视角.js').write_bytes(('/* v12 · 27 栋和 25 个对照视角，由 06_建模/住区浏览.py 生成 */\nwindow.MAILU_HOUSING=[\n'+body+'\n];\n').encode('utf8'))

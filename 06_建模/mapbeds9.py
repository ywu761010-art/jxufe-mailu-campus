"""明德南坡，按园艺实物的冠缘勾形。不是地理底图，离散植丛不作地理界线解释。
两座阶梯水池、坡顶树池行列、两跑大台阶对齐 I01。F91 指明题材，P21_07 同机位和
F93_03 交叉看近中轴一侧的紫叶和亮绿。林冠、草色和残损区只保留概形和缺口。
控制点保存在 06_建模/数据/明德植坛_v09.json，单位 m，X 东 Y 北，共用项目原点。
"""
from modules import *
from mathutils.geometry import tessellate_polygon
import random,csv,json
palette.update({'明德深紫':'4c2231','明德亮紫':'652735','明德新梢':'8b4650','明德暗叶':'3a2933',
                '明德青绿':'48702a','明德芽黄':'91ad2d','明德嫩绿':'aec734','明德中绿':'6e9429',
                '明德稀植':'686131','明德杂叶':'786644','明德草缘':'586731','明德深绿':'325325'})
TONES={
 '紫':('明德深紫','明德亮紫','明德深紫','明德新梢','明德暗叶'),
 '褐':('明德暗叶','明德深紫','明德杂叶','明德青绿','明德新梢'),
 '绿':('明德青绿','明德深绿','明德中绿','明德青绿','明德芽黄'),
 '黄绿':('明德芽黄','明德中绿','明德嫩绿','明德芽黄','明德青绿'),
 '疏':('明德稀植','明德草缘','明德杂叶','明德中绿','明德深紫')}
def smooth_ring(p,alpha=.167):
    return [interp(a,b,t)for a,b in zip(p,p[1:]+p[:1])for t in (alpha,1-alpha)]
def island(g,base,z,palette_index,rng,sparse):
    # 冠缘沿南坡逐点贴地。小尺度起伏仅表叶缘，不改变底图位置。
    base=[tuple(p)for p in base]
    if area(base)<0:base.reverse()
    p=smooth_ring(base)
    edge=[]
    for a,b in zip(p,p[1:]+p[:1]):
        n=max(1,ceil(dist(a,b)/.64))
        edge.extend(interp(a,b,j/n)for j in range(n))
    names=TONES[palette_index]
    def roof(x,y):
        return height(x,y)+z+.032*sin(x*1.79+y*.38)+.026*cos(y*.72+x*.33)
    def cap(t):return (*t,roof(*t))
    def low(t):return (*t,height(*t)-.11)
    # 以细密的表面格点补叶，外边沿轮廓单独处理。拐角采用三角剖分。
    for a,b in zip(edge,edge[1:]+edge[:1]):
        g.quad(low(a),low(b),cap(b),cap(a),names[1 if rng.random()<.11 else 0])
    def roof_tri(a,b,c,depth=0):
        if depth<4 and abs(area([a,b,c]))>3.9:
            ac=interp(a,c,.5);ab=interp(a,b,.5);bc=interp(b,c,.5)
            for tri in ((a,ab,ac),(ab,b,bc),(ac,bc,c),(ab,bc,ac)):roof_tri(*tri,depth+1)
        else:g.plane([cap(x)for x in (a,b,c)],names[0])
    points=[Vector((x,y,0.))for x,y in p]
    for face in tessellate_polygon([points]):
        tri=[p[k] if isinstance(k,int)else tuple(k[:2])for k in face]
        if area(tri)<0:tri.reverse()
        roof_tri(*tri)
    # 只在每个已描出的轮廓内分布叶簇，不随机生成色带、位置或图形。
    xmin,ymin,xmax,ymax=bbox(p)
    step=1.33 if sparse else .894
    count=0
    for j in range(ceil((ymax-ymin)/step)):
        for i in range(ceil((xmax-xmin)/step)):
            x=xmin+(i+.24+.49*(j%2)+rng.uniform(-.22,.22))*step
            y=ymin+(j+.45+rng.uniform(-.27,.27))*step
            if not inside((x,y),p):continue
            count+=1
            h=roof(x,y)
            m=rng.choice(names[:3]) if rng.random()<.44 else names[0]
            g.ball(x,y,h-.127,rng.uniform(.396,.773),rng.uniform(.409,.748),rng.uniform(.167,.274),m,6,3,.24,.163,rng)
            # 近距离可辨的小叶尖
            for _ in range(4 if not sparse else 2):
                dx,dy=rng.uniform(-.57,.57),rng.uniform(-.53,.53)
                a,ww=rng.random()*tau,rng.uniform(.059,.137)
                u,v=x+dx,y+dy
                zz=roof(u,v)+rng.uniform(.026,.14)
                g.plane([(u+ww*cos(a+t),v+ww*sin(a+t),zz+.031*sin(a+2*t)) for t in (0,1.4,3.141,4.7)],rng.choice(names))
    for x,y in edge:
        r=rng.uniform(.18,.362)
        g.ball(x,y,roof(x,y)-.09,r,r*1.11,.182,rng.choice(names[:3]),6,3,.11,.21,rng)
    return count
def build():
    data=json.loads((root/'06_建模'/'数据'/'明德植坛_v09.json').read_text('utf-8'))
    c=group('S1','09 明德 · 两侧植物地图')
    records=[]
    for ix,feature in enumerate(data['植片']):
        props=feature['侧别'],feature['植形'],feature['名称']
        side,key,title=props
        code=feature['编号']
        group1=subgroup((key,'09'),side+' │ '+key,c)
        g=Mesh();p=feature['轮廓'];tone=feature['叶色']
        n=island(g,p,feature['估高'],tone,random.Random(4584+ix*133),tone=='疏')
        obj=g.finish(code+' │ '+title,group1,prop={'对应位置':side,'题材':key,'叶色':tone,'依据':'U12 F91 F91_10 F93_03 I01 P21_07',
            '估算':feature['限制'],'备注':'园艺景观形状，并非地理边界。各植片可独立选择。'})
        records.append([code,side,key,title,tone,feature['估高'],len(p),' / '.join(str(round(i,2))for i in bbox(p)),
                        len(obj.data.polygons),feature['限制'],'U12 F91 F91_10 F93_03 I01 P21_07'])
    folder=root/('工作' if STAGE>=10 or 'draft' in sys.argv else '05_核对/v09')
    folder.mkdir(exist_ok=True,parents=True)
    with (folder/'明德植坛分件.csv').open('w',encoding='utf-8-sig',newline='')as dst:
        w=csv.writer(dst);w.writerow(['植片','区域','题材','局部','示意叶色','估高m','轮廓点','西南东北边界m','面数','限制','依据']);w.writerows(records)
    print('MAPBEDS',len(records),sum(r[8]for r in records),flush=True)
def views(camera):
    for code,label,eye,at,kw,size,ref in [
        ('M11','南坡两幅植物地图与中间校训',(0,-225.2,258),(0,-225.2,2.56),dict(ortho=276),(3480,1460),'F91 F91_09 F91_10 I01 · 正北朝上，西中国东世界'),
        ('M12','一教前中国地图花坛',(-55.64,-295.74,106.46),(-79.55,-221.74,3.11),dict(ortho=129),(2170,1476),'U12 I01 P21_07 · 南往北看西侧植坛'),
        ('M13','二教前世界地图花坛',(101.72,-302.565,111.88),(80.416,-222.829,3.075),dict(ortho=128),(2170,1476),'U12 I01 F93_03 · 南往北看东侧植坛'),
        ('M14','明德原航拍角度复核',(0,-299,62),(0,-199,-6.69),dict(lens=25.42),(2376,1782),'P21_07 F91_10 · 原片只拍到两侧靠中轴部分'),
        ('M15','明德入口全景与教学楼',(-.83,-334.55,106.64),(-.69,-188.18,2.94),dict(lens=23.04),(2912,1792),'P21_07 F93_03 I01 · 拉远以显示外缘'),
        ('M16','沿东侧坡地看彩叶层次',(37.69,-232.94,7.71),(69.17,-215.179,7.318),dict(lens=23.025),(2240,1400),'F91_10 F93_03 · 株高、修剪与季节配色为近似')]:
        c=camera(code,label,eye,at,size=size,ref=ref,**kw)
        c['曝光补偿EV']=.084

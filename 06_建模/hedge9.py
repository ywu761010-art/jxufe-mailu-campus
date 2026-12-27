"""至善广场。由航拍中铭石、楼前台阶与南向折扇铺装确定方位。
P21_09 北偏左上，P21_08 从图文楼向南看。两侧均由北向南，八字字脚朝圆心。
"""
from modules import *
def label_detail(o,k,j,a,c):
    o['旗杆方向']='字脚朝旗杆，字顶向广场外缘'
    o['花坛方位角']=a
    o['组别']='东侧 敬业乐群' if k else '西侧 臻于至善'
    o['从北到南']=j+1
    o['比对依据']='P21_08 P21_18' if (k,j)==(0,0) else 'P21_09 P21_08 P21_18'
    o['v09变化']='维持朝向' if k else '在原花坛中心旋转180度'
    # 从每个字顶面的三角形中按实体面积采样，叶片跟随单字，孔洞处不铺满
    r=random.Random(8164+4*k+j)
    m=o.data;m.calc_loop_triangles()
    g=Mesh();sx,sy,sz=o.scale
    for tri in m.loop_triangles:
        vv=[m.vertices[id].co for id in tri.vertices]
        if min(v.z for v in vv)<.498:continue
        p,q,h=vv;ar=(q-p).cross(h-p).length*.5*sx*sy
        for _ in range(int(ar*34+r.random())):
            u=r.random();v=r.random()
            if u+v>1:u,v=1-u,1-v
            x,y,z=p+(q-p)*u+(h-p)*v
            ang=r.random()*tau;w=r.uniform(.047,.105)
            dx=cos(ang)*w;dy=sin(ang)*w
            px=dy*.681;py=-dx*.681
            def pt(a,b,t):return (x+a/sx,y+b/sy,z+t/sz)
            alt=r.uniform(.026,.106)
            pts=[pt(dx,dy,-.015),pt(-px,-py,.002),pt(-dx,-dy,-.009),pt(px,py,-.012)]
            shade=r.choice(['hedge','bush','privet','bush','leaf','lime'])
            for i in range(4):g.plane((pts[i-1],pts[i],pt(0,0,alt)),shade)
    ob=g.finish('至善 · '+o['文字']+'字冠细叶',c,center=(0,0,0),prop={'部件':'可关闭的绿篱叶片，按字面采样'})
    if ob:ob.parent=o
def views(cam):
    # T01 画面依据使用者 36°截图的放射分缝，避开图文楼造成的遮挡
    a=radians(16.47);b=radians(36)
    cam('T01','至善广场同角度复看',(4.51+165*sin(a)*cos(b),11-165*cos(a)*cos(b),18.89+165*sin(b)),(4.51,11,18.89),ortho=74.48,size=(2400,1520),ref='U07 P21_18 · 高度角36度，方位角依铺装估算')
    c=cam('T02','八字绿篱正北俯视',(0,14,145),(0,14,8),ortho=78.2,size=(2184,1900),ref='P21_09 P21_08 · 图文楼在上，南门在下')
    c.rotation_euler=(0,0,0)
    cam('T03','图文楼前朝南看八字绿篱',(1.337,58.38,35.728),(0,14,8.765),lens=16.12,size=(2384,1788),ref='P21_08 · 近似航拍，原图为超广角非直线投影')
    # 全图俯视用原图方位，南向铺装在右下，铭石在左上；适度扩大取景以看全八个字
    c=cam('T04','航拍方位俯看至善广场',(0,-.18,150),(0,-.18,8),ortho=129.47,size=(2384,1788),ref='P21_09 · 保持航拍方向，扩展边界看全八字')
    c.rotation_euler=(0,0,radians(-56.8))
    for k,d in enumerate([-1,1]):
        c=cam('T0'+str(5+k),'西侧臻于至善' if d<0 else '东侧敬业乐群',(d*21.21,14,120),(d*21.21,14,8),ortho=54.25,size=(2412,1038),ref='P21_08 P21_09 · 从旗杆上方向外展读，字顶远离旗杆')
        c.rotation_euler=(0,0,radians(90 if d<0 else -90))
def notes(t):
    t.write('T01–06 至善广场。T01 对照 36° 截图，T02 上北，T03 图文楼向南，T04 对应航拍方位，T05–06 两侧各看。西侧四字各自原位旋转 180°，八字的字脚均朝旗杆。两排从北往南排，西侧站在中心看时右起。\n')

"""按 C11_09 的比例关系与 H01_01、I01 的屋顶方向，推断北面。非竣工图。"""
from modules import *
def north(u):
    g=Mesh();t=Mesh();h=Mesh();j=Mesh()
    palette.update({'北墙灰砖':'85868a','北面玻璃':'536b73','北墙拼缝':'a19fa0','北墙底石':'666563','条板银灰':'c6c7bf'})
    z=u.base
    for b in u.blocks:
        if b.form!='rear':continue
        x,y,w,d,a=b.ab
        fr=Frame(x,y,z,180)
        f=fr.sub(0,-d/2)
        fr.box(g,0,0,0,w,d,b.h-.55,'北墙灰砖','roofDark')
        roofedge(g,fr,w,d,b.h-.56,'北墙灰砖',.52,.22)
        # 两级灰石勒脚，下二层幕墙、上部窄窗及顶层横窗。
        f.box(g,0,-.055,0,w+.08,.23,.75,'北墙底石')
        f.box(t,0,-.102,.73,w+.08,.24,.11,'北墙拼缝')
        for i in range(1,72):
            f.box(t,0,-.015,.47+i*.526,w,.035,.013,'北墙拼缝')
        for q in range(13):
            for k in range(11):
                f.box(t,-w*.5+.55+k*1.25+(.56 if q%2 else 0),-.022,.96+q*2.69,.02,.03,2.62,'北墙拼缝')
        for p in range(4):
            v=(p-1.5)*3.535
            for q in (0,1):
                hh=3.89 if not q else 3.39
                glazing(t,f,v,-.09,1.03+q*4.86,2.65,hh,'glass2' if (q+p)%2 else '北面玻璃',3,3,'steel',.072,True)
            glazing(t,f,v,-.083,34.76,2.6,1.61,'glass5' if p in (0,2) else 'glass',3,2,'steel',.072,True)
        for p in range(8):
            v=(p-3.5)*1.786
            for q in range(7):
                base=10.61+q*3.44
                glazing(t,f,v,-.087,base,.911,2.21 if q<2 else 1.99,
                        ['glass2','北面玻璃','glass','glass5'][(p*9+q*7)%4],1,2,'steel',.059,True)
                f.box(t,v,-.157,base+.62,.91,.087,.055,'metal')
                if (q,p,x<0) in [(3,1,True),(5,1,False),(3,2,False),(2,0,True)]:
                    f.box(t,v,-.42,base-.23,1.11,.62,.66,'stone2')
                    f.rod(t,(v,-.73,base+.1),(v,-.77,base+.1),.247,'joint',16)
        # 从照片难以看到的侧墙，仅作分缝与折返。
        for sign in (-1,1):
            side=fr.sub(w/2*sign,0,0,90*sign)
            for q in range(1,37):
                side.box(t,0,-.015,q*1.045,d,.047,.023,'北墙拼缝')
            side.box(t,0,-.083,0,d,.172,.73,'北墙底石')
        if x<0:
            for i in range(4):
                fr.box(h,(i-1.5)*1.69,1.87,38.13,.77,.82,.9+i%3*.59,'limestone')
        else:
            fr.cyl(h,2.6,.45,38.1,.055,3.37,'metal',8)
    # 中轴凹入，二层通高幕墙。窗带与水平活动百叶各自为实体。
    f=Frame(0,100.5,z,180)
    f.box(g,0,-.2,9.64,17.72,.61,26.55,'cream')
    for i in range(7):
        zz=10.35+i*3.39
        for x,w,n in [(-7.24,2.56,2),(0,10.97,6),(7.24,2.56,2)]:
            glazing(t,f,x,-.564,zz,w,1.96,'glass2' if (i+int(x))%3 else 'glass5',n,2,'silver',.061)
        for v in range(6):
            f.box(t,0,-.952,zz-.068+v*.423,17.51,.393,.074,'条板银灰')
    for x in [-8.46,-5.68,-2.27,2.27,5.68,8.46]:
        f.box(t,x,-.913,9.92,.096,.17,24.93,'silver')
    panelgrid(t,f,0,-1.45,.55,17.47,9.06,10,4,'dark',6,'steel',.08)
    f.box(g,0,-1.44,0,17.62,2.85,.49,'granite')
    f.box(g,0,-.67,.46,17.7,1.4,9.64,'北面玻璃')
    for s in (-1,1):
        glazing(t,f,2.21*s,-1.65,.47,4.1,3.42,'glass2',4,2,'silver',.092)
        for v in [1.9,2.16]:
            f.box(t,v*s,-1.84,1.34,.06,.15,1.19,'silver')
    f.box(t,0,-1.61,4.13,17.61,.25,.87,'glass3')
    f.box(h,0,-3.04,9.46,18.87,6.06,.75,'granite','roof')
    for i in range(16):f.box(h,(i-7.5)*1.13,-6.095,9.42,.037,.1,.79,'steel')
    f.box(h,0,-6.06,9.38,18.47,.15,.14,'silver')
    railing(h,f,0,-.17,36.19,17.58,2.11,'steel',2.9,3,.077)
    stair(j,f,14.91,1.34,0,.47,4,y=-4.2)
    f.box(j,0,-8.98,.053,45.47,6.39,.183,'walk')
    # 照片可见路桩及浅灰面砖，停车位、车辆占用与导向标记不详。
    f.box(j,0,-17.94,.054,15.55,15.87,.187,'stone2')
    for s in [-1,1]:
        for k in range(1,5):
            x=s*k*1.99
            f.cyl(j,x,-7.94,.231,.092,.83,'red',10)
            for i in range(3):f.cyl(j,x,-7.94,.32+i*.22,.095,.103,'porcelain',10)
        f.box(j,s*5.94,-17.88,.24,.29,15.74,.023,'brown')
    for i in range(23):f.box(j,0,-10.31-i*.681,.245,15.56,.043,.013,'joint')
    asset(u,'11 北面 · 双塔与浅色横窗墙',g,.033)
    asset(u,'12 北面 · 百叶、窄窗与幕墙',t)
    asset(u,'13 北面 · 格栅、檐口与挑棚',h,.012)
    c,p=unitgroup(u)
    j.finish('S1.02 │ 北广场 · 台阶、路桩与铺地',c,p,prop={'依据':'C11_09 推测北面，踏步数量与铺装为估计。'})


"""乐群大道的高分枝树列。树种与每棵树的姿势取近似，只约束街景遮挡、分叉高度和树冠范围。"""
from fieldtools15 import *
palette.update({'树干20':'604f43','树皮20':'736559','根20':'776252','叶20深':'3c5333','叶20中':'657940',
                '叶20亮':'889349','叶20冬':'9c964e','叶20青':'566f3c','叶20黄':'a19153','苔20':'7a744a'})
variants={}
def crown(kind,rear):
    key=(kind,rear)
    if key in variants:return variants[key]
    r=random.Random(472+kind*16+rear*551)
    u=r.uniform;pick=r.choice;g=Mesh()
    def branch(a,b,rx,ry,m='树干20',n=6):
        g.rod(tuple(a),tuple(b),rx,m,n,ry)
    def vec(x,y,z):return Vector((x,y,z))
    def uv(a,rad,h):return vec(cos(a)*rad,sin(a)*rad,h)
    def canopy(v,x,y,z,bright):
        # 看台旁实景下部透空，较大的叶簇集中在上层。
        if rear:
            factor=sat((v.z-7.876)/3.947)*.713+.213
            x*=factor;y*=factor;z*=factor
        clr=pick(('叶20中','叶20亮','叶20青','叶20冬') if bright else ('叶20中','叶20青','叶20深'))
        # 分开的枝梢和散叶，留下可从枝隙看到立面的空隙。
        g.ball(*v,x,y,z,clr,6,5,r.random(),.276,r,True)
        for j in range(28):
            a=j*2.399+u(-.67,.67);h=u(-.927,.924);s=(1-h*h)**.5
            rad=u(.79,1.155)
            center=v+vec(x*cos(a)*s*rad,y*sin(a)*s*rad,z*h)
            l=uv(a+.6,.13,u(-.131,.158));w=uv(a+1.913,.109,u(-.095,.097))
            # 让最外侧的叶柄接回枝条，减少悬空碎片。
            if j%3==0:
                g.plane((tuple(v+(center-v)*.675),tuple(center-l*.35),tuple(center+w*.19)),clr)
            color=pick((clr,clr,'叶20青','叶20中','叶20亮') if r.random()>.037 else ('叶20黄','叶20冬'))
            g.plane((tuple(center-l),tuple(center+w),tuple(center+l),tuple(center-w)),color)
    # 底部白刷高度约一米，上部分叉不取对称轮廓。
    for j in range(6):
        a=j*tau/6
        p=uv(a,.358,.013)
        branch(p,vec(0,0,.322),.091,.087,'lime15',5)
    t0=vec(0,0,-.134);t1=vec(.018,.032,1.128);t2=vec(-.057,.083,2.649)
    branch(t0,t1,.218,.164,'lime15',10)
    branch(t1,t2,.164,.152,'树干20',10)
    c=t2
    for j in range(8):
        a=j*2.408+kind*.64+u(-.47,.47)
        back=1 if rear and cos(a)>.05 else 0
        if back:a=pi-a*.76 if j%2 else pi-.488*sin(a)
        # 看台靠西侧人行道很窄，低枝向路面而非穿过看台墙。
        cp=c+vec(u(-.251,.032) if rear else u(-.26,.266),u(-.244,.29),u(.621,1.116))
        branch(c,cp,max(.042,.149-.014*j),max(.032,.131-.014*j),'树干20',8)
        width=u(2.028,3.637)-.146*j
        first=c+uv(a,width*.337,u(.79,1.5));second=c+uv(a+.21,width*.727,u(1.66,2.315))
        branch(c,first,.118-j*.009,.083-j*.006)
        branch(first,second,.085-j*.006,.059-j*.004)
        for k in range(3):
            ph=a+(k-1)*.764+u(-.51,.52);v=first if k==2 else second
            if rear and cos(ph)>.048:ph=pi-ph
            to=v+uv(ph,u(.872,1.761),u(.816,2.262))
            branch(v,to,.047,.024,'树皮20')
            for h in range(3):
                a1=ph+h*2.314+u(-.458,.425)
                vv=to+uv(a1,u(.398,1.095),u(.187,.918))
                branch(to,vv,.021,.009,'树皮20',5)
                if (j<2 and k>0 and h==0) or (k==2 and h==2 and not rear):continue
                size=u(.481,1.096) if not rear else u(.54,1.122)
                canopy(vv,size,size*u(.736,1.268),size*u(.572,.932),j>2)
        c=cp
    for j in range(6):
        a=j*tau/6
        k=c+uv(a,u(.221,1.221),u(.871,1.71))
        branch(c,k,.032,.014)
        canopy(k,1.161,.934,.855,True)
    # 避开背墙和斜檐，保留跨到屋面上方的枝叶。
    if rear:
        def back(x,y,z):
            # 抬高主叉并在屋檐前向外偏，叶片不能穿入挑棚。
            t=z+.31*max(0,min(z-2.222,6.114))
            x-=(sat((t-2.63)/5.41)*2.17 if t<10.874 else 2.17*sat((13.5-t)/2.626))
            if z>2.232:
                w=min(sat((t-5.216)/2.65),sat((13.999-t)/2.067))
                x=min(x,.413-w*2.927)
            return (x,y,t)
        g.v=[back(*p)for p in g.v]
    model=buildmesh('树种 行道高枝 '+('看台' if rear else '体育馆')+str(kind+1),g.v,g.f,g.mi,list(g.keys),g.sm)
    variants[key]=model
    return model
def assign(row,i,rear=False):
    x,y=row[2:4];o=bpy.data.objects[row[5]];o.data=crown(i%2 if rear else i%3,rear)
    if rear:
        # 柱后留空，顶部枝叶可向后伸展。
        o.rotation_euler=(0,0,0)
        o.scale=(.777,.914,.914+.029*(i%3))
    else:
        o.rotation_euler=(0,0,1.648*i+.234)
        w=.665 if abs(y-22.483)<.31 or abs(y-32.193)<.21 or abs(y+59.825)<.2 else .917
        if 91<y<109:w=.763
        if 1.<y<80:w*=.912
        o.scale=(w,w,.865+.031*(i%3))
        if abs(y-101.778)<.41:
            o.scale=(.761,.693,.921)
    o['乐群树列']='F079–087、F101 树干下部刷白。树种、枝叶与高度作示意。'
    row[4]=round(max(v.co.z for v in o.data.vertices)*o.scale.z,2)
def adjust(trees):
    j=0
    for row in trees.plantlog:
        x,y=row[2:4]
        if 152.37<x<155.6 and -81.822<y<112.27:assign(row,j)
        elif 167<x<168.913 and 153.5<y<261:
            assign(row,j,True)
            if abs(y-223.105)<.25:slide(row,x,y-.37)
        elif 168<=x<172 and 268<=y<305:
            # F095 跑道北侧的网内是草地，树在网外。北端低株不遮挡后墙。
            xx,yy,h=min(((167.99,269.11,4.893),(168.075,276.184,2.925),
                         (168.071,289.182,4.151),(168.113,296.737,5.721),(170.284,305.621,7.276)),
                        key=lambda p:abs(p[1]-y))
            slide(row,xx,yy)
            ob=bpy.data.objects[row[5]];ob.location.z=surface_h(xx,yy)-.07
            ob.scale*=h/row[4];ob.scale.x*=.783;ob.scale.y*=.793
            row[4]=round(h,2)
            continue
        else:continue
        j+=1
    print('SPORT20 street trees',j)

"""仅切换北区银杏大道的季节。秋、冬两者共用同一组落点与尺度。"""
from math import tau, sin, cos
import random
NAME='05 北区对照 · 银杏落叶期'
cold={'D%02d'%i for i in (21,22,23,24,25,26,28,29,30,31,32,33,50,51,52,53,54)}
def form(seed):
    from kit import Mesh,Vector,buildmesh
    R=random.Random(1511+seed);g=Mesh()
    def pt(angle,r,z):return Vector((cos(angle)*r,sin(angle)*r,z))
    def bud(a,b,r,colour,sides=6,tip=.006):
        g.rod(a,b,r,colour,sides,tip)
    h=R.uniform(.95,1.07)
    trunk=[Vector((0,0,.003)),Vector((0,0,1.594))]+[pt(.645*j,.017*j,h*(2.57+j*.875))for j in range(9)]
    for j,(a,b)in enumerate(zip(trunk,trunk[1:])):
        bud(a,b,.167*(1-j/11),'lime15' if not j else 'trunk15',10,.164*(1-(j+1)/11))
    # 银杏的中央主干、第一层向上伸展的枝、短枝与冬芽。
    for i in range(28):
        n=2+i//4
        base=trunk[n].lerp(trunk[n+1],R.random()*.94)
        a=i*2.396+R.uniform(-.39,.39)
        width=R.uniform(1.46,2.69)*(.48+.62*(1-i/29)**.51)
        up=R.uniform(1.48,3.079)*(1-.72*(i/29)**1.58)
        prev=base
        for j in range(4):
            u=(j+1)/4
            p=base+pt(a+R.uniform(-.071,.071),width*u,up*u**1.28)
            bud(prev,p,.053*(1-j/4)*(1-i/52),'bark15' if j<2 else 'branch15',6,.047*(1-(j+.76)/4)*(1-i/52))
            for side in (-1,1):
                start=prev.lerp(p,R.uniform(.258,.983))
                yaw=a+side*R.uniform(.48,1.314)
                mid=start+pt(yaw,R.uniform(.14,.42),R.uniform(.217,.509))
                tip=mid+pt(yaw+.133,R.uniform(.08,.25),R.uniform(.201,.638))
                bud(start,mid,.015,'branch15',5,.011);bud(mid,tip,.011,'branch15',5,.004)
                if j%2==0 or side<0:
                    t=mid+pt(yaw-.864,.31,R.uniform(.172,.415))
                    bud(mid,t,.0078,'branch15',4,.0035)
            prev=p
    return buildmesh('银杏 · 冬枝 '+str(seed+1),g.v,g.f,g.mi,list(g.keys),g.sm)
def install(sc):
    from kit import bpy,subgroup,group,cameras
    old=bpy.data.collections.get('R39 │ 银杏主路 · N2')
    assert old
    # 与常态乔木分离，树穴和白刷树干不另算一棵树。
    winter=subgroup(('冬','R39'),'R39 │ 05 冬季乔木',group('N2'))
    meshes=[form(i)for i in range(4)];n=0
    for o in list(old.objects):
        if o.type!='MESH' or not o.name.startswith('R39 · 银杏'):continue
        o['叶相']='银杏秋'
        obj=bpy.data.objects.new(o.name+' · 落叶期',meshes[n%4])
        winter.objects.link(obj)
        obj.location=o.location.copy();obj.scale=o.scale.copy();obj.rotation_euler=o.rotation_euler.copy()
        obj['叶相']='银杏冬';obj['对应常态']=o.name;obj['来源']='U09 U21 F122'
        obj['说明']='拍摄季节已落叶。白刷树干、枝序及高度按道路实景估计。'
        n+=1
    assert n>15,n
    # R44 南排现场同样落叶，但树种未辨。两个季节层都保留这排裸枝，不计入银杏对数。
    for i,o in enumerate(ob for ob in sc.objects if ob.get('夏冬区别')):
        o.data=meshes[i%4]
        o.scale.x*=.834;o.scale.y*=.834
    # 秋色视图的叶片仍在，不在冬枝画面上重复画金色落叶。
    ground=bpy.data.collections.get('R39 │ 银杏主路 · 贴地构件')
    fall=subgroup(('秋叶','R39'),'R39 │ 金色散叶',group('N2'))
    for v in list(ground.objects):
        if '扇形落叶' in v.name:
            fall.objects.link(v);ground.objects.unlink(v);v['叶相']='散叶'
    cold_layer=sc.view_layers.new(NAME);cold_layer.use=False
    for layer in sc.view_layers:
        def visit(c):
            if layer==cold_layer:
                if c.name==old.name or c.name==fall.name or c.name=='S1 │ 12 至善 · 横臂灯 P21':
                    c.exclude=True;return
                if c.name.startswith('Z9 '):c.hide_viewport=True
            elif c.name==winter.name:
                c.exclude=True;return
            for child in c.children:visit(child)
        visit(layer.layer_collection)
    for k in cold:
        cameras[k]['建议视图层']=NAME
    sc['视图层']+=' 05 层只把 R39 道路两排银杏换成冬枝并隐藏金色落叶，其他绿化沿用原景。'
    bpy.context.view_layer.update()
    print('WINTER',n,flush=True)

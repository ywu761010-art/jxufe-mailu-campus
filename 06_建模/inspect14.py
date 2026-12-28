"""核查重开的牌面和新台阶；非营业名录，线段只验证网格采样。"""
from pathlib import Path
import math,hashlib,json,csv
from mathutils import Vector
from shopdata14 import CUES
import lenses14
def panels14(sc,snap,dest,ret,sheet):
    stock={o['牌号']:o for o in sc.objects if o.type=='MESH' and o.get('部件')=='牌面' and '牌号' in o}
    with (dest/'店招定位.csv').open(encoding='utf-8-sig')as f:rows=list(csv.DictReader(f))
    assert len(stock)==len(CUES)==len(rows)==114
    assert set(stock)==set(snap)==set(CUES)=={r['牌号'] for r in rows}
    checked=[]
    for r in rows:
        key=r['牌号'];o=stock[key];mark=CUES[key]
        assert o['层位']==r['层位']and o['读字']==mark.text==r['可读内容']and o['识读']==mark.status==r['识读'],key
        assert r['资料ID']==mark.src and o['来源']==(mark.src or '无对应实景'),key
        pts=[o.matrix_world@o.data.vertices[i].co for i in range(8)]
        a=math.radians(float(r['朝向角']))
        x=Vector((math.cos(a),math.sin(a),0));y=Vector((-x.y,x.x,0))
        center=sum(pts,Vector((0,0,0)))/8-y*.008
        near=Vector(tuple(float(r[s])for s in ('中心X','中心Y','中心Z')))
        val=[(p-center).dot(x) for p in pts];z=[p.z for p in pts]
        w=max(val)-min(val);h=max(z)-min(z)
        miss=[(center-near).length,abs(w-float(r['牌宽'])),abs(h-float(r['牌高']))]
        assert max(miss)<.0012,(key,miss)
        checked.append([key,r['层位'],r['可读内容'],r['识读'],r['资料ID'],*[round(v,6)for v in (*center,w,h,*miss)]])
    sheet('店招网格复核.csv','牌号 层位 可读内容 识读 资料ID 实际中心X 实际中心Y 实际中心Z 实际宽 实际高 表格舍入误差米 宽差米 高差米',checked)
    base=Path(__file__).parent/'数据/店招基准_v14.json'
    before=json.loads(base.read_text('utf8'))if base.exists()else {}
    diff=[k for k in sorted(set(before)|set(snap)) if before.get(k)!=snap.get(k)]
    ret['招牌复核']=dict(基准='v14 现场重排版',范围='按牌号核对读字、物体变换、点面、材质名及首层衬板和表格的位置差',牌数=len(snap),差异=diff,
            摘要=hashlib.sha256(json.dumps(snap,sort_keys=True).encode()).hexdigest())
    print('CHECK_SIGNS',len(snap),'DIFF',len(diff),diff[:4])
    return diff
def visit(dest,ray,tests,ret):
    wrong=[]
    with (dest/'店招定位.csv').open(encoding='utf-8-sig')as f:rows=list(csv.DictReader(f))
    for r in rows:
        key=r['牌号']
        a=math.radians(float(r['朝向角']))
        c=Vector(tuple(float(r[s])for s in ('中心X','中心Y','中心Z')))
        normal=Vector((math.sin(a),-math.cos(a),0))
        tag='牌面 '+key
        ray(tag,c+normal*.71,c-normal*.097,True)
        if key not in tests[tag]['相交物']:wrong.append([key,tests[tag]['相交物']])
    ret['牌前近距被挡待查']=wrong
    def step(n,x,y,z):
        ray(n+' 踏面',(x,y,z+.09),(x,y,z-.062),True)
        ray(n+' 上部',(x,y,z+.091),(x,y,z+1.9))
    for i in range(14):
        dy=(i+.5)*4.04/14;dz=(i+1)*2.328/14
        step(f'钢梯下段{i+1}',-154.447,304.306+dy,5.424+dz)
        step(f'钢梯上段{i+1}',-152.807,308.346-dy,7.752+dz)
    step('折返台',-153.653,309.104,7.752)
    step('西口上平台',-152.69,303.361,10.08)
    ray('钢梯平台至二楼',(-153.1,303.27,11.12),(-150.6,303.27,11.12))
    for i in range(10):
        step(f'明旭侧露天段{i+1}',-37.79,309.053+(i+.5)*.3096,5.808+(i+1)*.1659)
    step('塔门外平台',-37.79,313,7.467)
    ray('塔门入口',(-37.79,313,8.60),(-39.421,313,8.60))
    for east in (False,True):
        x,y,low,high,delta,n,m,label=((71.58,298.5,3.764,5.851,-.371,7,7,'东端') if east else
                    (-157.56,298.417,4.68,5.87,.398,5,3,'西端'))
        for i in range(n+m):
            tx=x+(i+.5)*delta if i<n else (63.56 if east else -152.04)-(m+n-i-.5)*delta
            step(label+f'广阶{i+1}',tx,y,low+(i+1)*(high-low)/(n+m))
    for offset in (-1.25,0,1.25):
        for z in (6.65,7.47,10.12,11.97,13.34):
            ray(f'东街中线偏{offset} 高{z}',(27.86,298.5+offset,z),(63.52,298.5+offset,z))
    return lenses14.cases

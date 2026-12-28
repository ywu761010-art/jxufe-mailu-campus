"""从已重开核验的 v08 以后的原件离线导出浏览用副本。使用原始网格，不求值倒角，不复制实景照片。
Blender 4.5 后台打开相应版本后运行。本脚本不会修改或保存当前 .blend。
"""
import bpy,numpy as np
from pathlib import Path
import math,re,json,hashlib,base64,gzip,io,collections,sys,csv,time
root=Path(__file__).resolve().parents[1]
def read(name):return json.loads((root/name).read_text('utf8'))
def compact(data):return json.dumps(data,ensure_ascii=False,separators=(',',':'),allow_nan=False)
version=int(re.search(r' · (\d{2}) ',bpy.context.scene.name)[1])
assert version>=8
ver=f'v{version:02}'
check=read('05_核对/重开检查_'+ver+'.json')
assert check['pass'] and Path(bpy.data.filepath).resolve()==(root/check['path']).resolve()
assert hashlib.sha256((root/check['path']).read_bytes()).hexdigest()==check['sha256']
dest=root/'07_三维'
dest.mkdir(exist_ok=True)
sc=bpy.context.scene
start=time.time()
index=read('06_建模/数据/导览数据.json')
basis={v['id']:v for v in index['records'] if isinstance(v['xy'][0],(float,int)) and isinstance(v['xy'][1],(float,int))}
if version>=9:
    basis['SB13']=dict(basis['TB01'],id='SB13',xy=[-145.42,-145.54],z=4.8)
def lookup(ob):
    if version>=9 and ob.name.startswith(('SB13','R39 ','MDC','MDW')):
        return 'SB13' if ob.name.startswith('SB13') else 'R39' if ob.name.startswith('R39 ') else 'S1.P1'
    if ob.parent and ob.parent.get('编号') in basis:return ob.parent['编号']
    for n in [ob.name]+[x.name for x in ob.users_collection]:
        prefix=re.split('[ │·]',n)[0]
        if prefix in basis:return prefix
        if prefix in ['S7.T3','S7.T4']:return 'S7.T2'
    for term,key in [
        ('至善','S1.P2'),('明德','S1.P1'),('西湖拱桥','S2.B'),('拱桥','S2.B'),('罗盘','S2.P'),('东湖折桥','S3.B'),
        ('西湖','S2.L'),('东湖','S3.L'),('田径','S4.T'),('跑道','S4.T'),('足球场','S4.F'),('网球','S4.E'),
        ('红色文化','N3.R'),('问鼎','N3.P'),('新民广场','S7.P'),('管理思想','N3.M'),('商业街西','S7.01'),
        ('和庐字圃','S6.01'),('天窗','S1.02'),('中庭 │','S1.02'),('南门 │','S1.01')]:
        if term in ob.name:return key
    return ''
with (root/f'06_建模/数据/树点_{ver}.csv').open(encoding='utf-8-sig')as f:
    trees={r['对象名']for r in csv.DictReader(f)}
def gamma(x):return max(0,min(255,round(255*(12.92*x if x<.0031308 else 1.055*x**(1/2.4)-.055))))
palette=[];mats={}
for m in bpy.data.materials:
    mats[m.name]=len(palette)
    rgb=[gamma(a)for a in m.diffuse_color[:3]]
    # 色卡第四列标识植被、幕墙或可透视护栏。网页用简化的光照和透光，精确材质见 Cycles。
    feature=1 if m.name.startswith(('叶','篱','blossom','grass','hedge','bark')) else 2 if m.name.startswith(('glass','aqua','lake','frost','azure','玻璃','中庭内衬','中庭反射')) else 0
    if m.diffuse_color[3]<.7:feature=3
    palette.append(rgb+[feature])
# 第四项与 XYZ 一样是无符号 16 位。RGBA8 是每通道的颜色位深，不限制色卡宽度。
assert 0<len(palette)<=65536
ids=[{o.name for o in v.objects if o.type=='MESH' and not o.hide_render and o.visible_get(view_layer=v)}for v in sc.view_layers]
assert [len(v)for v in ids]==[r['visibleMeshes']for r in check['layers']]
objlist=collections.defaultdict(list)
named={};nTree=0;nGrove=0
extents={}
allObjects=[]
for o in sc.objects:
    if o.type!='MESH':continue
    msk=sum(1<<i for i,names in enumerate(ids) if o.name in names)
    if not msk:continue
    key=lookup(o)
    cu=' '.join(c.name for c in o.users_collection)
    if o.name in trees:
        flag=1;nTree+=1
    elif '乔木' in cu or '花木细节' in cu:flag=2
    else:flag=0
    x,y,z=o.matrix_world.translation
    if flag and -132<x<-66 and 136<y<209:
        flag+=2;nGrove+=1
    objlist[o.data.name].append((o,msk,flag,key))
    if key:
        named[key]=named.get(key,0)+1
        bb=np.array(o.bound_box)
        mw=np.array(o.matrix_world)
        w=bb@mw[:3,:3].T+mw[:3,3]
        if key not in extents:extents[key]=np.array((w.min(0),w.max(0)))
        else:
            extents[key][0]=np.minimum(extents[key][0],w.min(0))
            extents[key][1]=np.maximum(extents[key][1],w.max(0))
    allObjects.append(o.name)
print('BROWSER_SOURCE',len(allObjects),len(objlist),len(named),len(trees),nTree,nGrove,flush=True)
assert len(allObjects)==check['meshObjects'] and nTree==len(trees)
def fetch(b,n,typ,prop):
    a=np.empty(len(b)*n,dtype=typ)
    b.foreach_get(prop,a)
    return a.reshape((-1,n)) if n>1 else a
binout=io.BytesIO()
def pack(a):
    if binout.tell()%4:binout.write(b'\0'*(4-binout.tell()%4))
    p=binout.tell()
    binout.write(a.tobytes())
    return p
def vertex_indices(raw,cols,faces):
    # 合并同一材料中坐标相同的点，保留每个面原有的颜色划分。
    vc=np.empty((faces.size,4),dtype='<u2')
    vc[:,:3]=raw[faces.ravel()]
    vc[:,3]=np.repeat(cols,3)
    vals,reverse=np.unique(vc.view('<u8').ravel(),return_inverse=True)
    verts=vals.view('<u2').reshape((-1,4))
    idx=reverse.reshape((-1,3)).astype('<u2' if len(verts)<65535 else '<u4')
    return verts,idx
# 按三角形面积分出供不同比例尺使用的索引段。只在浏览器中跳过远处小面，源模型不改。
levels=np.array([.0005,.002,.007,.025,.08,.25,.7,2.5,8.,24.,80.])
payload=[];nTris=0;nIndex=0;nVert=0;nDropped=0;maxError=0;maxDim=0
for i,(name,items)in enumerate(objlist.items()):
    m=bpy.data.meshes[name];m.calc_loop_triangles()
    xyz=fetch(m.vertices,3,np.float32,'co')
    tris=fetch(m.loop_triangles,3,np.int32,'vertices')
    mi=fetch(m.loop_triangles,1,np.int32,'material_index')
    if not len(tris):continue
    colors=np.array([mats[mm.name] for mm in m.materials],dtype=np.uint16)[mi]
    if version>=13 and '四向塔脚' in name:
        # 简化浏览没有多次反射，灰石内侧与正面容易读成同一片。仅给孔道的侧壁和内踏面使用暗部色卡。
        center=.5*(xyz.max(0)+xyz.min(0))
        mid=xyz[tris].mean(axis=1)-center
        d=np.abs(mid[:,:2])/(xyz.max(0)-xyz.min(0))[:2]
        inside=np.max(d,axis=1)<.485
        assert 0<inside.sum()<len(tris)
        colors[inside]=next(idx for name1,idx in mats.items()if name1.startswith('w13ink · '))
        print('BROWSER_I_SLOT',len(tris),inside.sum(),flush=True)
    lo=xyz.min(0);scale=(xyz.max(0)-lo)/65535
    safe=np.where(scale>0,scale,1.)
    quant=np.array(np.clip(np.rint((xyz-lo)/safe),0,65535),dtype=np.uint16)
    approx=quant*scale+lo
    maxError=max(maxError,float(np.linalg.norm(xyz-approx,axis=1).max()))
    maxDim=max(maxDim,float(np.max(xyz.max(0)-lo)))
    a,b,c=approx[tris[:,0]],approx[tris[:,1]],approx[tris[:,2]]
    areas=np.linalg.norm(np.cross(b-a,c-a),axis=1)*.5
    sel=areas>1.e-9
    nDropped+=int((~sel).sum())
    bins=np.searchsorted(levels,areas[sel])
    nLevels=np.bincount(bins,minlength=len(levels)+1)[::-1].cumsum()[::-1]
    order=np.argsort(-bins,kind='stable')
    vv,ii=vertex_indices(quant,colors[sel][order],tris[sel][order])
    if len(ii)==0:continue
    nTris+=len(ii)*len(items);nIndex+=len(ii);nVert+=len(vv)
    info=[pack(vv),len(vv),pack(ii),ii.dtype.itemsize,nLevels.tolist(),[]]
    for obj,mask,flag,key in items:
        world=np.array(obj.matrix_world,dtype=np.float64)
        f=world[:3,:3]
        # 将解量化变换并入各实例仿射矩阵。着色器直接乘 0–1 归一化的无符号短整数。
        mat=np.column_stack((f*(65535*scale),f@lo+world[:3,3]))
        centre=mat[:,:3].sum(1)*.5+mat[:,3]
        radius=np.linalg.norm(abs(mat[:,:3]).sum(1)*.5)
        size=round(max(.02,min(float(v)for v in np.linalg.norm(f,axis=0))),5)
        info[-1].append([np.round(mat.ravel(),6).tolist(),np.round(centre,4).tolist(),round(radius,4),size,mask,flag,key])
    payload.append(info)
    if i%160==0:print('BROWSER_PART',i,'MB',round(binout.tell()/1e6,1),flush=True)
print('BROWSER_GEOMETRY',len(payload),round(time.time()-start,2),flush=True)
# 读精修台账而非重新生成。位置沿用 Blender 建模基准。
with (root/f'05_核对/{ver}/07_分项台账.csv').open(encoding='utf-8-sig') as f:updated={r['编号']:r for r in csv.DictReader(f)}
targets={}
for key,a in basis.items():
    row=updated[key]
    z=float(row['基底或点位地表相对Z米']) if row['基底或点位地表相对Z米'] else a['z']
    if not isinstance(z,(int,float)):z=5.0
    views=row['建议镜号'].split()
    targets[key]=dict(x=float(row['局部X米']),y=float(row['局部Y米']),z=z,
        title=row['名称'],zone=a['zone'],region=a['region'],kind=a['kind'],views=views,
        status=row['证据限度'],note=row['未核与待完成'],done=row['已建或已记录'],
        bounds=extents[key].round(3).tolist() if key in extents else None,count=named.get(key,0))
# 直接使用重开场景的父级及世界变换，附加快选视点。工程数据不以 HTML 里的硬编码替代。
bronze=next(idx for name,idx in mats.items()if name.startswith('生肖表面 · '))
def statue_meta(o):
    # o.children 遍历所有对象。每尊只取一次，避免与顶点数相乘。
    mesh=o.children[0]
    matrix=mesh.matrix_world.copy()
    return [int(o['序位估计']),o['生肖'],*[round(t,5)for t in o.matrix_world.translation],
            round(max((matrix@v.co).z for v in mesh.data.vertices),4)]
signs=sorted([statue_meta(o)for o in sc.objects if '生肖' in o])
print('BROWSER_STATUES',len(signs),round(time.time()-start,2),flush=True)
assert len(signs)==12
stair=next(o for o in sc.objects if '扶梯组' in o)
landing={k:[round(t,4)for t in stair[k]] for k in ('上口中心','下口中心')}
meta={'tag':ver,'bronzeSlot':bronze,'signs':signs,'stair':landing,'sha':check['sha256'],'colors':palette,'levels':levels.tolist(),'meshes':payload,'features':targets,'groups':len(named),'trees':nTree,'grove':nGrove,'instances':len(allObjects),'bytes':binout.tell(),'bounds':check['bounds']}
if version>=9:
    with (root/(f'05_核对/{ver}/店招定位.csv' if version>=14 else '05_核对/v09/店招定位.csv')).open(encoding='utf-8-sig')as f:panels=list(csv.DictReader(f))
    meta['shops']=[dict(id=r['牌号'],title=r['可读内容'],read=r['识读'],level=r['层位'],face=r['立面'],ref=r['资料ID'],note=r['说明'],
        xy=[float(r[k])for k in ('中心X','中心Y','中心Z')],w=float(r['牌宽']),h=float(r['牌高']),angle=float(r['朝向角'])) for r in panels]
    assert len(meta['shops'])==(114 if version>=14 else 84) and all(targets[q]['count']>0 for q in ['S7.01','S7.02','SB13','R39','S4.04','S1.P1','S1.P2','S7.T1'])
    meta['stair']['上行侧']='暂按面向一食堂右侧上行'
    for key in targets:targets[key]['sources']=updated[key]['资料ID']
# 本地 HTML 无需服务端。分段 gzip 数据只能解出顶点、索引和元数据，不执行解压后的内容。
encoded=jsonb=compact(meta).encode('utf8')
blob=len(jsonb).to_bytes(4,'little')+jsonb
blob+=b' ' * ((-len(blob))%4)
data=blob+binout.getvalue()
print('BROWSER_ENCODE',len(data),round(time.time()-start,2),flush=True)
zipped=gzip.compress(data,compresslevel=5,mtime=0)
chunks=[base64.b64encode(zipped[j:j+589824]).decode('ascii')for j in range(0,len(zipped),589824)]
out=dest/'校区数据.js'
with out.open('w',encoding='utf-8',newline='\n')as w:
    w.write('/* 江西财经大学 · 麦庐园 '+ver+' | 几何来自离线主工程 | 地理数据 © OpenStreetMap contributors，ODbL 1.0 */\nwindow.MAILU_PACK=[\n')
    w.write(',\n'.join(json.dumps(k)for k in chunks))
    w.write('\n];\n')
assert gzip.decompress(b''.join(base64.b64decode(k,validate=True)for k in chunks))==data
assert out.stat().st_size<95*1024*1024
result=dict(版本=ver,网页材质数=len(palette),扶梯位置=landing,十二生肖=signs,主工程=check['path'],原件SHA256=check['sha256'],浏览数据SHA256=hashlib.sha256(out.read_bytes()).hexdigest(),数据文件字节=out.stat().st_size,未压缩几何字节=binout.tell(),网格数=len(payload),原始几何对象=len(allObjects),默认层=len(ids[0]),早期照片层=len(ids[1]),基础三角形=nIndex,实例三角形总数=nTris,基础顶点=nVert,零面积或量化后退化三角形=nDropped,网格局部顶点最大量化位移米=round(maxError,6),可定位项目=len(targets),可直选号=len(named),树木=nTree,隐去山顶遮挡时涉及对象=nGrove,各项可直选号=named,说明='原件两层共享网格。浏览副本为无倒角基础三角网，按画幅与视距简化，材质为近似色卡，不含贴图或参考照片。局部量化位移是编码误差，不能代表实地精度。')
if version>=12:
    result['建筑核对层']=len(ids[2])
    result['旧照核对层']=len(ids[3])
    result['说明']=result['说明'].replace('原件两层共享网格','四个视图层共享同一套网格，按各层可见性单独筛选')
if version>=15:
    result['银杏落叶期']=len(ids[4])
    result['说明']=result['说明'].replace('四个视图层','五个视图层')
(root/f'05_核对/{ver}/三维浏览数据.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf8')
print('BROWSER_OK',len(payload),nTris,len(targets),out.stat().st_size,round(time.time()-start,2),flush=True)

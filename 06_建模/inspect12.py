"""重开场景核对公寓网格与通行、对照机位遮挡。只读重开文件，不依赖建模内存。"""
import csv,json,bpy,statistics,math,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from pathlib import Path
from collections import Counter
from registration12 import samples
from time import time
root=Path(__file__).resolve().parents[1]
def silhouette(sc,cams,ids,ret,sheet,coarse=False):
    # 只取网格中心的第一命中，百分比是覆盖范围的粗估，不是图像语义分割。
    trees={r["对象名"] for r in csv.DictReader((root/"06_建模/数据/树点_v12.csv").open(encoding='utf-8-sig'))}
    measurements=[];raw={};a0=time()
    original=bpy.context.view_layer
    graph=bpy.context.evaluated_depsgraph_get()
    cols=15 if coarse else 23
    for idx,id0 in enumerate(sorted(k for k in cams if k.startswith('V') and k[1:].isdigit())):
        cam=cams[id0];r=sc.render;r.resolution_percentage=100;r.resolution_x=cam['建议宽'];r.resolution_y=cam['建议高']
        layer=sc.view_layers[cam.get('建议视图层',original.name)]
        if layer!=bpy.context.view_layer:
            bpy.context.window.view_layer=layer
            bpy.context.view_layer.update()
            graph=bpy.context.evaluated_depsgraph_get()
        box=cam.data.view_frame(scene=sc)
        lo=[min(v[i]for v in box)for i in range(3)];hi=[max(v[i]for v in box)for i in range(3)]
        rows=round(cols*r.resolution_y/r.resolution_x)
        seen=Counter();grove=Counter();hits=Counter()
        matrix=cam.matrix_world
        for iy in range(rows):
            for ix in range(cols):
                uv=Vector((lo[0]+(hi[0]-lo[0])*(ix+.5)/cols,lo[1]+(hi[1]-lo[1])*(iy+.5)/rows,lo[2]))
                origin=matrix@(uv*(cam.data.clip_start/abs(uv.z)))
                direction=(matrix.to_3x3()@uv).normalized()
                ok,point,normal,fi,o,m=sc.ray_cast(graph,origin,direction,distance=4700)
                if not ok:seen['背景']+=1;continue
                if o.name in trees:
                    seen['树']+=1;grove[o.name]+=1
                else:
                    k=str(o.get('编号',o.parent.get('编号','')if o.parent else ''))
                    n=k if k else o.name[:14]
                    seen[n]+=1
                    if k in ids:hits[k]+=1
        target=ids[idx] if idx<27 else ''
        n=rows*cols
        pct=lambda i:round(100*i/n,1)
        measurement=[id0,target,n,pct(hits[target])if target else '',pct(sum(hits.values())),pct(seen['树']),pct(seen['背景']),
            '；'.join(f'{k} {v}' for k,v in hits.most_common(5)),'；'.join(f'{k} {v}'for k,v in grove.most_common(4))]
        measurements.append(measurement+[layer.name])
        raw[id0]=dict(points=n,facades=dict(hits),trees=dict(grove),objects=dict(seen))
        if (idx+1)%10==0:print('VIEWS',idx+1,round(time()-a0,1),flush=True)
    bpy.context.window.view_layer=original
    bpy.context.view_layer.update()
    sheet('公寓画面抽查.csv','镜号 主体 采样数 主楼首交占比pct 公寓首交占比pct 树冠树干首交占比pct 天空首交占比pct 主要公寓及点数 遮挡树及点数 视图层',measurements)
    ret['镜头首交']={'抽查说明':'按 Blender 摄像机裁切面开始，逐格中心射线的首次命中。低密度结果只作构图告警，不代表立面还原度。','横向样本':cols,
        '视角数':len(measurements),'逐栋最低首交百分比':min(a[3]for a in measurements[:27]),'逐栋中位首交百分比':statistics.median(a[3]for a in measurements[:27])}
    (root/'工作/宿舍12').mkdir(exist_ok=True,parents=True)
    (root/'工作/宿舍12/首交.json').write_text(json.dumps(raw,ensure_ascii=False),encoding='utf8')
    return measurements
if __name__=='__main__':
    q=bpy.context.scene
    def dump(n,fields,data):
        with (root/'工作'/n).open('w',encoding='utf-8-sig',newline='')as f:
            w=csv.writer(f);w.writerow(fields.split());w.writerows(data)
    items=json.loads((root/'工作/构件_v12.json').read_text('utf8'))
    ids=[k for k,v in items.items()if v['ver']==12]
    silhouettes=silhouette(q,{o['镜号']:o for o in q.objects if o.type=='CAMERA'and '镜号'in o},ids,{},dump,True)

def dorms(sc,cams,units,ray,ret,sheet):
    stage=int(sys.argv[sys.argv.index('--')+1])
    folder=root/'工作' if 'draft' in sys.argv else root/f'05_核对/v{stage}'
    items=json.loads((folder/f'构件_v{stage}.json').read_text('utf8'))
    ids=[k for k,v in items.items() if v['ver']==12 or v.get('residence')]
    assert len(ids)==27 and len(set(ids))==27
    rows=[];issues=[];links=Counter();total=0
    def check(test,label):
        if not test:
            issues.append(label)
            print('DORM_CHECK',label,flush=True)
    for idx,k in enumerate(ids):
        u=units[k];item=items[k];b=item['blocks'][0]
        children=[v for v in u.children if v.type=='MESH']
        by_name={v.name:v for v in children}
        info={a[0]:a for a in item['parts']}
        check(set(info)==set(by_name),k+' 明细与对象')
        for name,o in by_name.items():
            val=info.get(name)
            check(val and (len(o.data.vertices),len(o.data.polygons))==tuple(val[-2:]),name+' 点面')
            check(o.get('阶段')=='v'+str(item['ver']) and o.get('参考') and o.get('估算') and not o.hide_render,name+' 依据或可见状态')
            links[o.data.name]+=1
        check(u.get('主楼层数')==b['n'] and u['复查阶段']=='v'+str(item['ver']),k+' 主体楼层')
        z=item['base'];x,y,w,d,a=b['ab']
        corners=[o.matrix_world@Vector(p) for o in children for p in o.bound_box]
        top=max(p.z for p in corners)-z;bottom=min(p.z for p in corners)-z
        check(bottom<-.1 and top>b['n']*2.58,k+' 下埋及包围盒高度')
        if k in ('N2.01','N2.02'):check(abs(top-22.95)<.01,k+' 最高实体与拟用建筑高度')
        first=f'V{idx+1:02d}'
        check(first in cams and first in item['cams'],k+' 首视图')
        poly=sum(len(o.data.polygons)for o in children);total+=poly
        rows.append([k,item['title'],first,b['n'],x,y,round(a,3),w,d,z,round(bottom,3),round(top,3),len(children),poly,
                     ' '.join(str(round(v,2))for v in u.get('梯位估计 X',[])),item['grade']])
        ray(k+' 主楼中心台基',(x,y,z+.68),(x,y,z-.145),True)
    sheet('逐栋尺寸复核.csv','编号 楼名 镜号 主楼层数 中心东m 中心北m 逆时针度 长m 宽m 基准面m 最低相对m 最高相对m 构件数 面数 梯间局部X估计 依据',rows)
    for cy in (180,226):
        for off in (-2,0,2):
            for ht in (1.4,4.8):
                ray(f'和庐 y{cy+off} 通行{ht}',(132,cy+off,7.8+ht),(142.5,cy+off,7.8+ht))
        ray(f'和庐 y{cy} 压梁',(139.8,cy,13.641),(142.55,cy,13.641),True)
        ray(f'和庐 y{cy} 廊板',(136.151,cy,13.203),(136.151,cy,14.425),True)
        for j in range(6):
            for i in range(5):
                y=cy-1.31+3.481*(i-2);z=7.8+18.134-3.125*j
                ray(f'和庐 y{cy} 西窗{j+1}-{i+1}',(33.631,y,z),(33.26,y,z),True)
    for y in (229.67,232.33):
        ray(f'宁庐 y{y} 门柱之间',(-188,y,9.41),(-178,y,9.41))
        ray(f'宁庐 y{y} 上盖',(-183,y,10.712),(-183,y,11.583),True)
    ray('宁庐 门中柱',(-188,231,9.41),(-178,231,9.41),True)
    for k in ['N4.05','N4.09','S5.13','S6.11']:
        item=items[k];hall=item['blocks'][1];x,y,w,d,a=hall['ab']
        z=hall['h']+item['base']
        ray(k+' 过厅顶板',(x,y,z-.5),(x,y,z+.251),True)
        if k.startswith('N4'):
            ray(k+' 过厅入口下部',(x+1.48,y-1,z-5),(x+1.48,y-d/2-2,z-5),True)
            ray(k+' 单层厅上方',(x,y-8.131,z+.629),(x,y+8.131,z+.629))
    ret['公寓复核']=dict(说明='主楼长宽按原始外轮廓参数，不含附属楼、挑板和窗台。标高相对于主楼基面。每个实例单独计面。抽查为模型一致性，不代表现场测量。',
        栋数=len(ids),构件=sum(links.values()),网格数=len(links),复用次数=sum(links.values())-len(links),总面=total,异常=issues)
    print('DORMS',ret['公寓复核'],flush=True)
    probes=silhouette(sc,cams,ids,ret,sheet,coarse=True)
    check(all(v[3]>=12 and v[5]<52 for v in probes[:27]),'逐栋视角覆盖或近景遮蔽')
    check(all(v[4]>0 and v[5]<75 for v in probes[27:]),'对照视角公寓可见性')
    check(all(v[5]==0 for v in probes if v[0] in ('V34','V36','V37')),'核对层不应出现乔木')
    if 'draft' not in sys.argv:assert not issues,issues
    return samples()

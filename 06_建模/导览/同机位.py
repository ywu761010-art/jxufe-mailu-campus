"""把本版 工程记录的 625 台相机导入本机三维页。坐标、米制和 Z 向上与 Blender 一致。
不载入相片。逐条用重开时 Blender 输出的投影点检查视轴、移轴、画幅和横滚。
"""
from pathlib import Path
from math import sin,cos,atan2,hypot,degrees,radians,pi
from statistics import median
from collections import Counter,defaultdict
import csv,json,sys
from 全景 import root,table,read,sha
from 本版总图 import assemble
rev=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdecimal() else 23
audit=root/f'05_核对/v{rev}'
to=lambda p:json.dumps(p,ensure_ascii=False,separators=(',',':'),allow_nan=False)
def saveCSV(path,fields,rows):
    with path.open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def axes(angles):
    a,b,t=map(radians,angles)
    R=[cos(a),sin(a),0]
    U=[-sin(a)*sin(b),cos(a)*sin(b),cos(b)]
    B=[sin(a)*cos(b),-cos(a)*cos(b),sin(b)]
    return [x*cos(t)+y*sin(t) for x,y in zip(R,U)],[y*cos(t)-x*sin(t)for x,y in zip(R,U)],B
def convert(r):
    a,b,c=r['旋转']
    R=(cos(c)*cos(b),sin(c)*cos(b),-sin(b))
    B=(cos(c)*sin(b)*cos(a)+sin(c)*sin(a),sin(c)*sin(b)*cos(a)-cos(c)*sin(a),cos(b)*cos(a))
    yaw=atan2(B[0],-B[1])if hypot(*B[:2])>1e-5 else atan2(R[1],R[0])
    elev=atan2(B[2],hypot(*B[:2]))
    u,v,_=axes((degrees(yaw),degrees(elev),0))
    roll=atan2(dot(R,v),dot(R,u))
    v=[round(degrees(t),9)for t in (yaw,elev,roll)]
    q,_,w=axes(v)
    assert max(abs(x-y) for x,y in zip(R+B,q+w))<2e-5,(r['镜号'],v)
    return v
def project(record,row):
    # 相机感光宽 36 mm，自动按长边贴合。正交画幅同样以长边为准。
    R,U,B=axes(record['a'])
    delta=[float(row[k+'米'])-record['p'][i]for i,k in enumerate('XYZ')]
    depth=-dot(delta,B)
    w,h=(int(row[i])for i in ['原宽','原高'])
    s=max(w,h)
    k=s/record['s']if record['flat']else s*record['s']/(36*depth)
    return w*.5+k*dot(delta,R)-record['x']*s,h*.5-k*dot(delta,U)+record['y']*s
def stats(records,data):
    grouped=defaultdict(list);deltas=[]
    for r in table(audit/'实景对位点.csv'):
        k=r['镜号'];grouped[k].append(r)
        x,y=project(records[k],r)
        deltas.append((hypot(x-float(r['渲染u']),y-float(r['渲染v'])),k,r['手读特征']))
    output=[]
    for k,points in grouped.items():
        g=points[0];measure=lambda q:float(q['偏差像素'])
        a=[q for q in points if float(q['参考权重'])>0];b=[q for q in points if q not in a]
        def metrics(rows):
            if not rows:return ('','','','')
            value=median([measure(v)for v in rows])
            worst=max(rows,key=measure)
            return round(value,2),round(value*100/int(g['原宽']),3),round(measure(worst),2),worst['手读特征']
        output.append([k,records[k]['n'],g['照片'],g['原宽'],g['原高'],len(points),*metrics(points),len(a),*metrics(a),len(b),*metrics(b),
                       data['pairs'][k]['note']])
    output.sort(key=lambda r:(-r[7],r[0]))
    assert len(output)==len(data['stats'])==len(read(audit/'重开复核.json')['取样对位'])
    print('独立投影坐标差最大、次大',sorted(deltas,reverse=True)[:3])
    assert max(deltas)[0]<.1,max(deltas)
    saveCSV(audit/'逐镜偏差.csv','镜号 名称 参考图 宽 高 总点数 全部中位px 全部中位占宽百分比 全部最大px 全部最大点 参照点数 参照中位px 参照中位占宽百分比 参照最大px 参照最大点 留看点数 留看中位px 留看中位占宽百分比 留看最大px 留看最大点 观察与适用范围',output)
    return dict(有参考点镜头数=len(output),点总数=len(deltas),参照点数=sum(r[10]for r in output),留看点数=sum(r[15]for r in output),
                与Blender投影坐标差中位px=round(median(v[0]for v in deltas),6),与Blender投影坐标差最大px=round(max(deltas)[0],6),
                计算说明='按导出角度在参考图的宽高上重新投影，比较的是两种计算的像素坐标。模型与照片的偏差见逐镜偏差.csv，二者意义不同。')
def build():
    data=assemble(rev,draft=True);frames={};targets=defaultdict(list);centres={}
    for r in data['records']:
        for k in r['views'].split():targets[k].append(r['id'])
        if r['views']:centres[r['id']]=r['views'].split()
    for r in read(root/f'05_核对/镜头_v{rev}.json'):
        k=r['镜号'];flat=r['类型']=='ORTHO';info=data['albums'].get(k,{})
        group=targets[k]
        own=info.get('owner') or (group[0]if len(group)==1 else '')
        # 保留原版构图与旋转，不携带拍摄者或拍摄设备信息。
        frames[k]=dict(n=r['名称'],p=r['位置'],a=convert(r),w=r['宽'],h=r['高'],flat=flat,
             s=r['正交画幅m'] if flat else r['焦距mm'],x=r['偏移X'],y=r['偏移Y'],
             layer=1<<(int(r['视图层'][:2])-1),area=own,lookup=info.get('web',''),pair=k in data['pairs'])
    assert len(frames)==625 and sum(v['flat']for v in frames.values())==41
    report=stats(frames,data)
    output=root/'07_三维/原机位.js'
    payload={'frames':frames,'centres':centres}
    output.write_text('window.MAILU_LENSES='+to(payload)+';\n',encoding='utf8',newline='\n')
    report.update(镜头数=len(frames),正交=sum(v['flat']for v in frames.values()),透视=sum(not v['flat']for v in frames.values()),
                  视图层分布=dict(Counter(r['layer']for r in frames.values())),相机源SHA256=sha(root/f'05_核对/镜头_v{rev}.json'),
                  导出SHA256=sha(output),限度='网页以简化材质显示，取景框以 Blender 原始长宽比为准。保留原图局部遮挡和拍摄角度估算，灯光、临时遮挡、远近裁切与静帧有区别。')
    (audit/'原机位复算.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('导出机位',len(frames),report['点总数'],'手读点')
if __name__=='__main__':build()

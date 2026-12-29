"""从 v13 起 对照表和当前工程重开记录生成现场总索引。只接受项目内的模型预览。
python -B -X utf8 06_建模/总索引.py
"""
from pathlib import Path
from collections import defaultdict
import csv,json,re,sys,statistics
here=Path(__file__).resolve().parent
root=next(q for q in here.parents if (q/'06_建模').is_dir())
sys.path.insert(0,str(root/'06_建模'))
from 对照册 import pages,read,table,text,emit
REV=24
part=root/'05_核对'/f'v{REV}'
def image(n):return f'F{n:03}'
def group(n):
    return next(label for cap,label in [
        (9,'钟楼与生肖'),(33,'西段与一食堂'),(37,'教工楼与服务中心'),(46,'图书馆与至善'),(57,'一教'),(63,'二教'),(69,'南门与校训中轴'),
        (78,'荟庐与西湖'),(87,'体育馆'),(101,'西看台与田径场'),(114,'东段与二食堂'),(122,'六七号门与银杏路'),
        (135,'北区宿舍'),(138,'二栋与三教之间'),(149,'三教'),(152,'中至大楼'),(154,'三食堂')] if n<=cap)
# 同一张现场照可能约束不止一个部位，优先把符合行进方向的镜头放在最前。
prefer={
    1:'N09',2:'N10 S45',3:'N11 S46',4:'N12 N26',5:'N13 N27',6:'N14 N26',
    7:'N01 S59',8:'N02',9:'N03',21:'S56',22:'S32 S38',29:'S57 S36',32:'S56',34:'Q31',58:'J33',
    102:'S60',106:'S50',107:'S51',110:'S48',111:'S48 S51 S46',112:'S46',113:'S49',114:'N15 S45',
    120:'D25',122:'D26 D27',132:'D42 D43',134:'B58 D42 B59',135:'D43 D46',136:'D44 B55 B59',137:'B56 D47 B55 B60 B59',138:'B57 B60 B55',140:'B26',
    139:'B21 I23 I24',149:'B33 I34',150:'B39 I22',152:'I33 B41',153:'B45 B47 B48',154:'B46 B49 I25',
}
notes={
    1:'两侧各六尊，街口留空，半圆向钟楼敞开。整体顺序按正反面照片推定，个别辨识和背面细节暂定。',
    4:'蛇位于临街口一端。侧面折叠的厚盘身、抬头前探与背侧线条分开核对，纹样和厚度仍有估计。',
    8:'现场确认围沿内无水。三种球色可辨，背侧总数未数清。模型中背面另一个球座属于估计。',
    15:'从钟楼向一食堂先到低端，暂按右手上行。口述有保留，单张照片不能确定运行方向。',
    33:'使用者确认西段首尾都能上二楼，另有中间扶梯。这里的金属折返梯有照片，钟楼端未完全拍清。',
    41:'使用者确认同一块石头。朝图书馆的面写“至善”，另一面朝旗台。',
    42:'与 F041 是同一块石头。朝旗台的面写“图文信息中心”。',
    49:'靠西湖的入口只在一侧停放两轮车，保留地面层穿行。车数随拍摄时段变化。',
    68:'使用者明确中间为校训草坪，两侧才是下行阶梯和分段干池。',
    86:'已在本机重新打开这一张核对挑檐、挑台与外梯。部分结构被树冠遮住。',
    91:'使用者确认台下为器材间。面向西看台，左边为 2 号出口和男厕，右边为 3 号出口和女厕。',
    107:'东段二楼以封闭窗为主。根据使用者更正及街内照片，不设横跨街口的连桥和外廊。',
    122:'使用者确认从过街处连续到明德广场为银杏路。树种依据口述，拍摄在落叶期，具体分段及树位有估计。',
    124:'使用者对 3、5 栋的对应关系尚无把握。楼号和地理位置应分别核对。',
    127:'使用者区分了 1 与 3 栋之间的停车主路及 1 与 2 栋楼后的灰红砖步道。',
    132:'朝路口看楼后六层窗格、灰砖红带和楼边灌木。开间与层高按透视估计。',
    133:'一栋楼角和侧门，阶前有灰色铺地。D42 看远处窗格，D43 回看侧面。',
    135:'沿楼后步道反向看，墙面在右，草坪和球状灌木在路与楼之间。',
    136:'锥形路灯位于长篱之间。使用者在图上标出东端草地。这里看的是两块草坪的关系，中间的横径已让开。',
    137:'使用者圈定在画面下方横路内侧，题字面朝横路，背对园内。B55 对照原构图，B58 看顶部收边，D47 看手势与袖口。',
    138:'从像旁转身朝二栋看。原来在中间横径的像座和低篱已整组移至东端。',
    139:'三教蓝玻璃端部是近处定位参照，右侧远楼的地块归属根据方向和另外三个视角推定。',
    149:'按路边白线增加三教北侧停车带，树池与方位由邻近照片估计，车辆只用于提示尺度。',
    152:'B41 复核远处三个楼角，I33 从路边绿篱旁看。照片里的绿篱更靠近镜头，现场与底图的相对位置仍有偏差。',
    153:'三食堂左端白色顶框和车棚见前景。最右侧露出的高立肋与 F154 的远楼连续，建筑身份尚缺近景直接证明。',
    154:'沿外梯和红牌比照教学路东端。远楼顶框的可见部分与西立面比较，转角和未拍的面为估绘。',
    151:'使用者确认中至大楼即工商管理学院，按同一栋处理。',
}
def collect():
    cams={r['镜号']:r for r in read(root/f'05_核对/镜头_v{REV}.json')}
    latest={p.stem:p for p in (root/f'04_预览/v{REV}').glob('*.jpg')}
    idx=root/f'05_核对/v{REV}/全景镜头.csv'
    if idx.exists():
        for item in table(idx):
            f=root/item['文件'];assert f.is_relative_to(root/'04_预览') and f.is_file()
            latest.setdefault(item['机位'],f)
    checks={}
    audit=here/'导览'/f'现场复看{REV}.csv'
    if idx.exists() and audit.is_file():
        for item in table(audit):
            fid=item['现场编号']
            assert fid not in checks and item['对照范围'] in {'主体对照','局部对照','区域参考'}
            checks[fid]=item
        assert set(checks)=={image(i)for i in range(1,155)}
    facts=defaultdict(dict);views={};keys=defaultdict(list)
    for v in range(13,REV+1):
        refs=table(root/f'00_资料/v{v}/逐图索引.csv')
        for r in refs:
            k=r['图片ID']
            if not re.fullmatch(r'F[0-9]{3}',k):continue
            assert not any(r.get(x) for x in ('原图','本地','页面','SHA256'))
            facts[k][v]=r
        for r in table(root/f'06_建模/视角{v}.csv'):
            k=r['镜号'];assert k in cams
            if r['同位上版'] not in ('有','随座'):continue
            links=re.findall(r'\bF\d{3}\b',r['对应图'])
            if not links:continue
            path=latest.get(k,root/f'04_预览/v{v}/{k}.jpg')
            prev=root/f'04_预览/v{v}/前版/{k}.jpg'
            assert path.is_file() and prev.is_file()
            # 旧构图 D45/47 是移动前的像座。当前朝向和位置以 B55–B60 为准。
            if k in ('D45','D47','D48') and k not in latest:continue
            for ref in links:
                assert ref in facts and v in facts[ref],(k,v,ref)
                if k not in keys[ref]:keys[ref].append(k)
            # 旧版同一机位引用的其他现场角度继续可检索。
            if k in views:links=list(dict.fromkeys(links+views[k]['rel']))
            name=r['短名'];obs=r['观察项'];limit=r['边界']
            if v<24 and k in ('D44','D45','D46','D47','D48') and k in latest:
                name=cams[k]['名称'];obs='二栋与三教之间的灰红砖路、树篱和东端像座。参看 B55 至 B60。'
                limit='题面朝东侧横路的依据是使用者指认。树位、路宽和草地进深按影像推估。'
            if k=='J24'and k in latest and v<22:
                limit+=' 现版视角已更改，前后图仅供观察同一院落。'
            views[k]=dict(name=name,unit=r['对象'],obs=obs,limit=limit,v=v,edition=REV if k in latest else v,
                path=path.relative_to(root).as_posix(),prev=prev.relative_to(root).as_posix(),
                book=f'{v}_{pages[v][0]}.html#{k}',web='三维浏览.html#'+r['三维位置'],
                rel=links,follow=r['同位上版']=='随座'or (v<24 and k in ('D45','D47','D48')and k in latest))
    m=defaultdict(list)
    for p in table(part/'实景对位点.csv'):
        k=p['镜号'];fid=p['照片']
        if k not in views or fid not in keys:continue
        if k not in keys[fid]:continue
        # 按相片原始宽高归一，显示时叠加在实际画幅上，保留画外点用于统计。
        x,y=int(p['原宽']),int(p['原高'])
        a=[round(float(p[q])/d,6) for q,d in zip(('参考u','参考v','渲染u','渲染v'),(x,y,x,y))]
        m[(fid,k)].append([p['手读特征'],*a,round(float(p['偏差像素']),2),int(float(p['参考权重'])>0)])
    records={};rows=[]
    assert len(keys)==len(facts)==154
    assert all(views[i]['prev']!=views[i]['path']for i in views)
    for n in range(1,155):
        fid=image(n);v0=13 if n<=9 else 14 if 102<=n<=114 else 16 if 136<=n<=138 else min(facts[fid])
        r=facts[fid][v0];chosen=prefer.get(n,'').split()
        assert all(k in keys[fid] for k in chosen),(n,chosen,keys[fid])
        def priority(k):
            if k in chosen:return 0,chosen.index(k)
            if (fid,k) in m:return 1,k
            if views[k]['rel'][0]==fid:return 2,k
            return 3,k
        ks=sorted(keys[fid],key=priority)
        one=dict(area=r['对应区域'],group=group(n),date=r['发布日期或时相'],note=r['边界'],add=notes.get(n,''),shots=ks,
                 points={k:m[(fid,k)]for k in ks if (fid,k) in m},size=r['宽高'])
        records[fid]=one
        rows.append(dict(现场编号=fid,时相=one['date'],区域=one['group'],画面=one['area'],首选镜号=ks[0],关联镜号=' '.join(ks),
            首选渲染版本=f"v{views[ks[0]]['edition']}",有取样的镜号=' '.join(one['points']),逐项来源=' '.join(f"v{v}/{vrow['出处ID']}"for v,vrow in facts[fid].items()),
            照片所见与限制=one['note'],补充说明=one['add'],索引页='../../现场总索引.html#'+fid))
        if checks:
            chk=checks[fid]
            assert chk['首选镜号']==ks[0] and views[ks[0]]['edition']==REV
            one['check']=dict(kind=chk['对照范围'],see=chk['核对内容'],diff=chk['差异与估算'])
            rows[-1].update(对照范围=chk['对照范围'],核对内容=chk['核对内容'],差异与估算=chk['差异与估算'])
    return dict(records=records,views=views,version=REV),rows
def page(data):
    f=here/'导览/现场索引.html' if (here/'导览').is_dir() else here/'现场索引.html'
    template=text(f)
    assert template.count('__INDEX__')==1
    packed=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    return template.replace('__CURRENT__',str(REV)).replace('__INDEX__',packed)
def main():
    data,rows=collect()
    content=page(data)
    assert not re.search(r'file:/{2}|(?<!\w)[a-zA-Z]:[\\/]|libfile[_]|\.jpe?g\?raw=',content)
    (root/'现场总索引.html').write_text(content,encoding='utf8',newline='\n')
    emit(part/'补拍总索引.csv',rows)
    v=data['views'];n=sum(len(x['points']) for x in data['records'].values())
    print(len(rows),'现场编号',len(v),'册内机位',n,'对位组')
if __name__=='__main__':main()

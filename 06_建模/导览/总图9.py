"""从正式渲染与各版台账生成正北索引图。SVG 内只嵌入本版 A01 模型。"""
import csv,json,base64,math,itertools
from pathlib import Path
from xml.sax.saxutils import escape
from xml.etree import ElementTree
root=Path(__file__).resolve().parents[2]
import sys
ver='v'+sys.argv[1]if len(sys.argv)>1 and sys.argv[1].isdigit() else 'v09'
assert ver=='v09' or int(ver[1:]) in (22,23,24)
audit=root/f'05_核对/{ver}'
view=next(v for v in json.loads((root/f'05_核对/镜头_{ver}.json').read_text('utf8'))if v['镜号']=='A01')
assert view['类型']=='ORTHO'and not any(view['旋转'])and not view['偏移X']and not view['偏移Y']
with (audit/'07_分项台账.csv').open(encoding='utf-8-sig',newline='')as f:rows={r['编号']:r for r in csv.DictReader(f)}
buildings=sorted(k for k,r in rows.items() if r['类别']in('建筑','校门'))
sites='S1.P1 S1.P2 SB13 S2.P S2.L S3.L S4.T S4.F S4.W S4.E S5.G S7.G S7.T1 S7.P R39 N3.P N3.M N3.R N3.C N4.Y'.split()
if ver!='v09':
    sites=sites+['R60']
zones=[[k for k in buildings if k.startswith(side)]for side in 'SN']+[sites]
assert list(map(len,zones))==[38,18,len(sites)]
abbr={'S1.01':'南区南门 · 5 号','S7.06':'南区北门 · 6 号','N2.07G':'北区南门 · 7 号','N1.08':'北区北门 · 8 号',
'N1.02':'中至大楼 · 工商管理学院','S7.01':'商业街西段与中桥扶梯','S7.P':'新民广场 · 十二生肖','SB13':'一教西口 · 非机动车','R39':'北区南大道 · 银杏','N4.Y':'东部开敞地块 · 待核'}
if ver!='v09':abbr.update({'R60':'老子像 · 东端朝向横路','N4.01':'数字经济实训大楼','S7.01':'钟楼与商业街西段'})
palette=['#185d4e','#aa4828','#334e71']
W=1660;H=1800;mw=924;mh=mw*view['高']/view['宽'];mx=(W-mw)/2;my=146
scale=mh/view['正交画幅m'];ox=mx+mw/2-view['位置'][0]*scale;oy=my+mh/2+view['位置'][1]*scale
s=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1660" height="1800" viewBox="0 0 1660 1800" xml:lang="zh-CN">']
s.append(f'<title>江西财经大学麦庐园 · 全校定位索引 {ver}</title><desc>正北俯视图，左列南区，右列北区及场地，点击编号可在图册中定位。</desc>')
s.append("""<style>
text{font-family:"Microsoft YaHei UI","Microsoft YaHei",sans-serif;fill:#19352f} .serif{font-family:"STSong","SimSun",serif} .code{font-family:Consolas,monospace}
a{text-decoration:none;cursor:pointer}a:hover .line,a:focus .line{fill:#dfeae2}a:hover .dot,a:focus .dot{fill:#ab2822}
</style>""")
def rect(x,y,w,h,fill,more=''):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {more}/>')
def text(x,y,st,sz=17,weight=400,color='#1d362f',anchor='start',style=''):
    s.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{weight}" text-anchor="{anchor}" style="fill:{color}" {style}>{escape(st)}</text>')
def circle(x,y,i,r,color):
    s.append(f'<circle class="dot" cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#fff" stroke-width="1.6"/>')
    text(x,y+4.6,str(i).zfill(2),13.2,700,'#ffffff','middle')
rect(0,0,W,H,'#f6f6f0')
rect(0,0,W,9,palette[0])
text(34,46,'江西财经大学    /    校园外景研究',18,600,palette[0],style='letter-spacing="2"')
text(32,110,'麦庐园  ·  全校定位索引',48,700,style='class="serif"')
text(W-36,54,f'南北两区     56 组建筑与校门     /     {len(sites)} 处场地与景观',24,600,'#183f35','end')
text(W-36,103,f'A01 正北俯视     ·     模型相对位置     ·     {ver}',18,400,'#49655b','end')
jpg64=base64.b64encode((root/f'04_预览/{ver}/A01.jpg').read_bytes()).decode()
s.append(f'<image x="{mx}" y="{my}" width="{mw}" height="{mh}" preserveAspectRatio="none" xlink:href="data:image/jpeg;base64,{jpg64}"/>')
rect(mx+13,my+12,56,89,'#fcfcf5','rx="8"')
text(mx+41,my+42,'N',24,700,'#19382f','middle')
s.append(f'<path d="M{mx+41} {my+49}l16 40 -16 -8 -16 8Z" fill="#19382f"/>')
rect(mx+mw-156,my+mh-72,144,59,'#fcfcf5','rx="8"')
text(mx+mw-84,my+mh-46,'100 m',16,600,'#19382f','middle')
s.append(f'<path d="M{mx+mw-84-50*scale} {my+mh-35}v8h{100*scale}v-8" stroke="#19382f" stroke-width="3" fill="none"/>')
points=[];num=0
for n,keys in enumerate(zones):
    x=[23,1310,1310][n]
    top=[146,146,882][n]
    color=palette[n]
    rect(x,top,327,44,color,'rx="5"')
    text(x+15,top+30,['南区 · 建筑与校门','北区 · 建筑与校门','两区 · 场地与景观'][n],20,600,'white')
    text(x+309,top+29,str(len(keys)),18,700,'white','end')
    rowh=[39.1,37.75,755/len(sites)][n]
    for j,k in enumerate(keys):
        num+=1;r=rows[k];name=abbr.get(k,r['名称'])
        x0=ox+float(r['局部X米'])*scale;y0=oy-float(r['局部Y米'])*scale
        mr=11.83 if ver!='v09'and k in ('S7.02','S7.P') else 13.3
        points.append((num,x0,y0,mr))
        y=round(top+47+(j+.5)*rowh,2)
        s.append(f'<a xlink:href="../../打开麦庐园.html#map/{k}"><title>{k}　{escape(r["名称"])} · 打开图册</title>')
        rect(x,y-rowh/2,327,rowh-1,'#fff' if j%2==0 else '#eeefe9','class="line"')
        circle(x+20,y,num,13,color)
        text(x+42,y+6.3,name,17.4 if len(name)<=10 else 15.9,500)
        text(x+316,y+5,k,14,500,'#62736c','end','class="code"')
        circle(round(x0,2),round(y0,2),num,mr,color)
        s.append('</a>')
distance=min(math.dist(a[1:3],b[1:3])-a[3]-b[3] for a,b in itertools.combinations(points,2))
assert distance>1.8 and num==56+len(sites),distance
rect(26,1711,1608,1,'#aab7b0')
text(32,1749,'编号指向建筑组或地物中心，部分落在院内。图形、楼名与位置含估算，新建区及附房待核。',18,500)
text(32,1781,'SVG 内可点编号打开同目录结构中的图册。范围以模型工作边界为准，不能用于测量或导航。',16,400,'#53665f')
text(1627,1749,'地理数据 © OpenStreetMap contributors',17,500,'#42564c','end')
text(1627,1781,'ODbL 1.0    ·    www.openstreetmap.org/copyright',15,400,'#53665f','end')
s.append('</svg>')
dest=audit/'全校定位索引.svg'
dest.write_text('\n'.join(s)+'\n','utf8',newline='\n')
assert len(list(ElementTree.parse(dest).getroot().iter('{http://www.w3.org/2000/svg}a')))==num
print('INDEX_MAP',num,round(distance,2),dest.stat().st_size)

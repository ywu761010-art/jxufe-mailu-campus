"""N1.03 / 第三食堂。地图给平面，采购意向给面积量级，二者都没有给出立面与层数。
OSM © OpenStreetMap contributors（ODbL），WGS84 局部米制见 geo.py。
"""
import json, math
from pathlib import Path
from geo import pt,area,root
from plan import ring, rect, pdist

def fit():
    # 沿南外缘取五个依次相邻折点。只用轮廓外弧，不将凹口纳入拟合。
    p=pt(564110054)[:-1]
    assert len(p)==11 and abs(p[0][0]-133.076)<.02, '所用底图已变，须重新选点'
    v=[p[i] for i in (0,-1,-2,-3,-4)]
    a,b=[sum(u)/len(u) for u in zip(*v)]
    q=[(x-a,y-b) for x,y in v]
    aa,bb,cc,dd,ee=[sum(u) for u in zip(*[(x*x,x*y,y*y,(x*x+y*y)*x*.5,(x*x+y*y)*y*.5)for x,y in q])]
    cx=a+(dd*cc-ee*bb)/(aa*cc-bb**2)
    cy=b+(ee*aa-dd*bb)/(aa*cc-bb**2)
    r=sum(math.dist(c,(cx,cy))for c in v)/len(v)
    ends=[math.degrees(math.atan2(y-cy,x-cx))%360 for x,y in (v[0],v[-1])]
    return (round(cx,3),round(cy,3),33.0,round(r,3),*(round(d,3) for d in ends)),v

def replace(u):
    assert u.key=='N1.03'
    shape,_=fit()
    u.blocks.clear()
    u.arc('弧形餐厅',*shape,9.26,2,'rounded','warm')
    u.b('后厅',181.50,716.03,19.64,16.88,5.08,1,2.64,'canteen')
    u.floors='估主楼2层、后厅1层'
    u.note='按 OSM 564110054 外弧五点拟合。采购意向 K91 给出的约 3200 平方米约束面积量级。内弧、后厅、层数、檐高与入口方向均估算，未用餐食照推断外立面。'

def overlap(poly,box):
    # 矩形裁剪计算后厅与弧形主楼重合面积
    for p,q in zip(box,box[1:]+box[:1]):
        def side(t):return (q[0]-p[0])*(t[1]-p[1])-(q[1]-p[1])*(t[0]-p[0])
        out=[]
        for a,b in zip(poly,poly[1:]+poly[:1]):
            s=side(a);w=side(b)
            if (s>=0)!=(w>=0):
                out.append(tuple(t+(h-t)*s/(s-w) for t,h in zip(a,b)))
            if w>=0:out.append(b)
        poly=out
    return abs(area(poly))
def stats(u):
    p=pt(564110054)[:-1]
    b,c=u.blocks
    outer=ring(*b.ab,n=48);box=c.poly
    o=overlap(outer,box)
    floor=abs(area(outer))+abs(area(box))-o
    residual=[round(abs(math.dist(t,b.ab[:2])-b.ab[3]),3) for t in fit()[1]]
    return {'主楼圆弧参数':b.ab,'后厅矩形参数':c.ab,'主楼层数假设':b.n,'后厅层数假设':c.n,
        '模型首层包络近似面积':round(floor,1),'模型按层外包络面积合计':round(abs(area(outer))*b.n+abs(area(box))*c.n-o*min(b.n,c.n),1),
        '地图外侧五点径向差m':residual,
        '最大径向差m':max(residual),'备注':'按外轮廓分层求和，扣重叠，不扣挑空、连廊等，非工程建筑面积。'}
def report(dest):
    from plan import units
    import revisions, copy
    revisions.apply();revisions.finish5()
    u=copy.deepcopy(units['N1.03'])
    old=stats(u);oldpolys=[b.poly for b in u.blocks]
    replace(u)
    new=stats(u);cur=[b.poly for b in u.blocks]
    base=pt(564110054)
    d={'坐标':'geo.py / +X东 +Y北，长度米，面积平方米','地图':'© OpenStreetMap contributors | ODbL | https://www.openstreetmap.org/way/564110054','地图占地':round(abs(area(base)),1),
       '采购意向':'K91 2022-06-02 麦庐园北区第三食堂楼栋建筑面积约 3200 平方米。未给层数。','v08':old,'v09':new,
       '解释':'残差仅反映外弧与同一组底图折点的吻合度。内缘和后厅并未实测，采购意向面积不能直接用来推算实际层数。'}
    dest.mkdir(exist_ok=True,parents=True)
    (dest/'第三食堂平面计算.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    def coords(path):return ' '.join(f'{(x-120)*5:.2f},{(736-y)*5:.2f}' for x,y in path)
    lines=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" font-family="Microsoft YaHei, sans-serif" fill="#173833">',
        '<rect width="1200" height="520" fill="#f7f7ee"/>',
        '<text x="44" y="53" font-size="30" font-weight="700">第三食堂　北区平面校核</text>',
        '<text x="44" y="88" font-size="17">虚线为地图轮廓，实色为模型。圆点仅取南侧五个折点，不能反映全栋测绘精度。</text>',
        '<path d="M1123 84V35l-6 15 6-5 6 5-6-15" fill="#173833" stroke="#173833" stroke-width="2"/><text x="1138" y="53" font-size="16">北</text>']
    for i,(ps,col,st,label) in enumerate([(oldpolys,'#c4673a',old,'08　原估三层'),(cur,'#087763',new,'09　主楼估两层，后厅估一层')]):
        lines.append(f'<g transform="translate({37+i*579},124)"><text x="10" y="18" font-weight="700" fill="{col}" font-size="21">{label}</text>')
        for path in ps:lines.append(f'<polygon points="{coords(path)}" fill="{col}" opacity=".38" stroke-width="2.5" stroke="{col}"/>')
        lines.append(f'<polygon points="{coords(base)}" fill="none" stroke="#112d37" stroke-width="2" stroke-dasharray="7 4"/>')
        for x,y in fit()[1]:lines.append(f'<circle cx="{(x-120)*5:.2f}" cy="{(736-y)*5:.2f}" r="4" fill="#112d37"/>')
        lines.append(f'<text x="10" y="273" font-size="17">外弧最大径向差约 {st["最大径向差m"]:.2f} 米　首层包络约 {st["模型首层包络近似面积"]:.0f} ㎡</text></g>')
    lines+=['<path d="M45 438v-9m0 5h100m0 4v-9" stroke="#173833" stroke-width="2"/><text x="158" y="440" font-size="16">20 米</text>',
        '<text x="287" y="440" font-size="16">楼栋面积约 3,200 ㎡ 见 K91 采购意向。层数、入口、内弧和后厅按面积与图形估计。</text>',
        '<text x="45" y="489" font-size="15">© OpenStreetMap contributors　ODbL　www.openstreetmap.org/way/564110054　·　麦庐园 N1.03</text></svg>']
    (dest/'第三食堂平面对照.svg').write_text('\n'.join(lines)+'\n',encoding='utf8')
    print('FIT',old['模型按层外包络面积合计'],new['模型按层外包络面积合计'],d['地图占地'],old['最大径向差m'],new['最大径向差m'])
if __name__=='__main__':report(root/'05_核对'/'v09')

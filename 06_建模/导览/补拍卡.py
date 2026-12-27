"""根据 v09 已发布的 Blender 预览和立面投影生成手机取景卡，不读取实景、用户照片或私人笔记。
python -X utf8 06_建模/导览/补拍卡.py 将 HTML 写入 工作/相册9。
按 720×1280、2 倍像素保存每页为同名 JPEG，放到 08_便携/补拍卡，再用 --package 打包复核。
"""
from pathlib import Path
from html import escape as esc
from collections import Counter
import csv, hashlib, json, sys, zipfile
root=Path(__file__).resolve().parents[2]
tmp=root/'工作/相册9'
tmp.mkdir(parents=True,exist_ok=True)
out=root/'08_便携/补拍卡'
src=root/'04_预览/v09'
audit=root/'05_核对/v09'
def table(n):
    with (audit/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
model=json.JSONDecoder().raw_decode((root/'09_实地核对.html').read_text('utf-8-sig').split('const data=',1)[1].lstrip())[0]
maps={r['key']:r for r in model['maps']}
plates={r['牌号']:r for r in table('店招定位')}
rects=table('牌面投影')
loose=table('未定位招牌')
assert len(plates)==len(rects)==84 and len(loose)==9
assert [len(maps[q]['targets']) for q in ('A01','K01')]==[16,8]
codes=[];ids=[];flagged=[];gaps=[];files=[]
css="""
*{box-sizing:border-box}body,h1,h2,h3,p,figure{margin:0}
:root{font:22px/1.43 "Microsoft YaHei UI","Microsoft YaHei",sans-serif;color:#143e38;--ink:#143e38;--jade:#16594c;--deep:#104439;--copper:#a94e28;--muted:#41665c;--cream:#f9f8f1;--line:#c9d7cb}
body{background:var(--cream);width:720px;height:1280px;display:flex;flex-direction:column;padding:27px 32px 20px}
header{flex:0 0 auto}header .mast{display:flex;gap:10px;align-items:center;font-size:18px;letter-spacing:1px;margin-bottom:7px}
.logo{display:inline-block;background:var(--jade);height:21px;width:6px;box-shadow:8px -4px var(--jade),16px 0 var(--jade);margin:1px 19px 0 0}
.mast span{color:var(--muted);letter-spacing:2px}.mast b{font-size:20px}
.mast i{flex:1;border-bottom:1.5px solid #a9bfae}.mast em{font:700 22px/1.1 "Segoe UI";color:var(--copper);letter-spacing:1px}
h1{font:700 44px/1.24 "Microsoft YaHei";letter-spacing:1px;color:#113c35}header p{margin-top:5px;font-size:22px;color:#395b50}
main{display:flex;flex-direction:column;flex:1;justify-content:space-between;margin:19px 0 16px;min-height:0} main>*{flex-shrink:0}
footer{border-top:1px solid #a8bdb3;display:flex;justify-content:space-between;align-items:center;color:#426558;font-size:17px;min-height:37px;padding-top:8px}footer b{color:var(--jade)}
h2{font-size:26px;line-height:1.43;color:var(--ink);font-weight:700;margin:0 0 7px;letter-spacing:.3px;display:flex;align-items:center}
h2 span{margin-left:auto;font-size:18px;color:var(--muted);font-weight:500}
h2 i{font:700 20px/1 'Segoe UI';min-width:36px;color:white;background:var(--jade);padding:6px 7px 7px;margin-right:11px;text-align:center;border-radius:5px}
p{color:#2a4742;margin-top:8px;line-height:1.45;font-size:22px}
section>p{font-size:21px}strong{color:var(--copper)}
figure{position:relative;background:#e4e8dd;overflow:hidden;border-radius:8px}img{display:block;width:100%;object-fit:cover}figure b{position:absolute;bottom:8px;left:8px;font:600 18px/1.4 'Microsoft YaHei';background:#113c35ed;color:white;border-radius:4px;padding:3px 8px;letter-spacing:.3px}
.duo{display:grid;gap:12px;grid-template-columns:1fr 1fr}
.note{background:#e1ede6;border-radius:9px;padding:15px 20px;color:#18493b;font-size:21px;line-height:1.55}.note b{color:#104339}
.note.warm{background:#f6e9d5;color:#72391d}.note.warm b{color:#783815}
.directions{background:#fffef9;border:1px solid #c7d5c9;border-radius:8px;padding:7px 18px 9px}
.steps{display:grid;grid-template-columns:1.17fr 1fr 1fr;align-items:center;border-top:1px solid #d5ded6;padding:9px 0;font-size:21px;line-height:1.33}
.steps:first-child{border-top:none;font-size:18px;font-weight:600;color:var(--muted)}.steps b{font-weight:700}.steps span{padding-left:16px}
.map{position:relative;margin:auto;border-radius:8px;overflow:hidden;box-shadow:0 0 0 1px #ced4cb}svg{position:absolute;inset:0;width:100%;height:100%}
.leg{display:flex;align-items:center;gap:15px;background:#e7ede4;padding:10px 15px;border-radius:7px;line-height:1.4;font-size:19px;color:#28493d}
.leg b{display:inline-block;white-space:nowrap}.leg i{display:inline-block;width:21px;height:15px;margin-right:5px;border:2.5px solid #c46e06;background:#ffdc90;vertical-align:-1px}
.leg i.teal{background:#c6f3e6;border:2px dashed #176a57}
.facade{position:relative;border-radius:6px;overflow:hidden;background:#182a27}
.rect{position:absolute;display:block;outline:2.4px solid #ffbd39;box-shadow:0 0 0 3.5px #35230c99;background:#ffb32133}
.rect b{position:absolute;left:50%;transform:translateX(-50%);background:#ffca59;color:#272317;font:700 16px/1.13 "Segoe UI";border-radius:3px;padding:1px 4px 2px;white-space:nowrap;box-shadow:0 0 0 1px #543a1b;letter-spacing:.1px}
.rect.hi b{bottom:calc(100% + 1px)}.rect.lo b{top:calc(100% + 2px)}
.rect.part{outline:2.5px dashed #64ffdf;box-shadow:0 0 0 3px #0c241c7a;background:none}
.sidepair{display:grid;gap:13px;grid-template-columns:414px 229px}
.sidepair h2{font-size:22px}.sidepair .rect b{font-size:14px}
.sidepair .facade{border-radius:6px}
.stage{font-size:19px;color:#386053;padding-top:5px;display:flex;align-items:center;justify-content:space-between}
.stage .cnt{font-size:18px;color:var(--copper);font-weight:700}
.tiny{font-size:19px}.small p{font-size:20px}.small h2{margin-bottom:5px}
.route{font-size:19px;color:var(--muted);display:flex;justify-content:space-between;margin-top:5px}
.pages1 main{justify-content:center;margin:8px 0 9px}
.pages1 .map{margin:0 auto}
.pages3 .note{font-size:20px;padding:11px 16px}
.pages4 section>p{font-size:20px;margin-top:5px}
.pages4 .cutout{overflow:hidden;border-radius:6px}
.pages4 .cutout .facade{margin-top:-8px;margin-bottom:-22px}
.pages4 .cutout.ZA .facade{margin-top:-2px;margin-bottom:-26px}
.pages4 h2{font-size:23px;margin-bottom:6px}.pages4 .sidepair h2{font-size:21px;white-space:nowrap}
.pages4 .leg{padding:8px 12px;font-size:18px}
"""
def image(k,h=None):
    assert (src/(k+'.jpg')).is_file()
    codes.append(k)
    style=f' style="height:{h}px"' if h else ''
    return f'<img src="../../04_预览/v09/{k}.jpg"{style} alt="{k}">'
def fig(k,cap,h=None):
    return '<figure>'+image(k,h)+f'<b>{esc(cap)}</b></figure>'
def two(a,b,h):
    return '<div class="duo">'+fig(*a,h)+fig(*b,h)+'</div>'
def title(n,heading,sub=''):
    return '<h2>'+(f'<i>{n}</i>' if n else '')+heading+f'<span>{sub}</span></h2>'
def row(n,heading,html,caption='',sub=''):
    return '<section>'+title(n,heading,sub)+html+('<p>'+caption+'</p>'if caption else '')+'</section>'
def note(t,warm=False):
    return '<div class="note'+(' warm' if warm else '')+'">'+t+'</div>'
def page(slug,head,desc,items,foot='仅拍公共区域，避开人脸、车牌和个人信息'):
    n=len(files)+1;stem=f'{n:02d}_'+slug
    assert all(p for p in items)
    body=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>{head}</title>
<style>{css}</style><body class="pages{n}"><header><div class="mast"><div class="logo"></div><b>麦庐园</b><span>实地补拍</span><i></i><em>{n:02d} / 07</em></div>
<h1>{head}</h1><p>{desc}</p></header><main>{''.join(items)}</main><footer><b>v09　模型示意图</b><span>{foot}</span></footer></body></html>'''
    (tmp/(stem+'.html')).write_text(body,'utf8',newline='\n')
    files.append(stem)
def svgmap(key,w):
    m=maps[key];campus=key=='A01'
    # 直接用核对页的 24 个三维投影落点。引线末端只是文字标签。
    pages={'G08':'07','R12':'07','P37':'07','P34':'07','G07':'07','G06':'07','K01':'02','K04':'02','D01':'06','W02':'05',
           'R01':'06','T02':'06','P32':'05','H16':'05','M11':'06','G05':'07'}
    color={'07':'#314c67','02':'#8f401e','05':'#114f41','06':'#5b4654'}
    W=m['width'];H=m['height']
    parts=[f'<div class="map" style="width:{w}px">{image(key)}<svg viewBox="0 0 {W} {H}">']
    s=12.4 if campus else 18.5
    for name,link,x,y,u,v in m['targets']:
        if campus:
            tag=pages[link];fill=color[tag];lab=tag+' '+name.replace(' ','');a=lab[3:];hw=17+len(a)*5.9
            if link=='D01':u=68
            if link=='G05':u=240
        else:
            fill='#0c4b3f' if name not in ('广场','扶梯')else '#8f401e'
            lab=name;hw=34
        h=s*.86
        assert u>hw and u+hw<W and v-h>0 and v+h<H,(lab,u,hw)
        line=f'M {x} {y} L {u} {v}'
        parts.append(f'<path d="{line}" stroke="#fffff9" stroke-width="{s*.23}"/><path d="{line}" stroke="{fill}" stroke-width="{s*.11}"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="{s*.29}" fill="#ffe2a3" stroke="#69391e" stroke-width="{s*.12}"/>')
        parts.append(f'<rect x="{u-hw}" y="{v-h}" width="{2*hw}" height="{h*2}" rx="{s*.27}" fill="{fill}" stroke="#fff" stroke-width="{s*.072}"/><text x="{u}" y="{v+s*.347}" text-anchor="middle" fill="white" font-weight="bold" style="font-size:{s}px">{lab}</text>')
    if campus:
        parts.append('<g transform="translate(24 23)"><path d="M0 -12 7 8 0 5 -7 8 Z" fill="#174839" stroke="white" stroke-width="1"/><text x="0" y="22" text-anchor="middle" fill="#10372d" style="font-size:11px;font-weight:bold">北</text></g>')
        parts.append(f'<path d="M18 570 v5 h{m["bar"]} v-5" fill="none" stroke="#14362c" stroke-width="1.75"/><text x="18" y="567" fill="#14362c" style="font-size:10px;font-weight:700">100 m</text>')
    return ''.join(parts)+'</svg></div>'
def face(k):
    rs=[q for q in rects if q['立面']==k]
    assert rs
    s='<div class="facade">'+image(k)
    for q in rs:
        ident=q['牌号'];t=plates[ident];ids.append(ident)
        if t['可读内容'] and t['识读']!='局部可读':continue
        a,b,c,d=[float(q[j])*100 for j in ('左','上','右','下')]
        assert 0<=a<c<=100 and 0<=b<d<=100
        part=t['识读']=='局部可读'
        word=ident if k in ['ZA','ZC']else ident.split('-')[-1]
        above=b<50
        if part:flagged.append(ident)
        else:gaps.append(ident)
        s+=f'''<span class="rect {'hi' if above else 'lo'}{' part' if part else ''}" data-plate="{ident}" style="left:{a:.5f}%;top:{b:.5f}%;width:{c-a:.5f}%;height:{d-b:.5f}%">{'' if part else '<b>'+word+'</b>'}</span>'''
    s+='</div>'
    return f'<div class="cutout {k}">'+s+'</div>' if k in ('S16','S17','ZA')else s
def deck(c,k,head,ends,hint):
    gap=sum(1 for q in rects if q['立面']==k and not plates[q['牌号']]['可读内容'])
    sign=title(c,head,ends)+face(k)
    return '<section>'+sign+'<div class="stage"><span>'+hint+'</span><span class="cnt">'+str(gap)+' 块待辨</span></div></section>'
def key(n):
    return f'<div class="leg"><b><i></i>待辨 {n} 块</b><b><i class="teal"></i>只认出部分字</b><span>编号对应模型牌位，非商户号</span></div>'
page('全校定位','全校补拍位置','图中数字对应卡片页码。先看 02 至 04 页的商业街。',[
    svgmap('A01',610)
], '模型坐标 · 正北向上　© OpenStreetMap contributors')
page('从钟楼出发','商业街，从钟楼出发','沿街先拍一张全景。换位置后，让同一块招牌在两张里出现。',[
 '<section>'+svgmap('K01',656)+'<div class="route"><b>← 第一食堂</b><span>正北向上　图中扶梯在中桥旁</span><b>第二食堂 →</b></div></section>',
 '''<div class="directions">
 <div class="steps"><b>从钟楼看</b><span>左手边</span><span>右手边</span></div>
 <div class="steps"><b>往一食堂走</b><span>C 排 · 麦当劳</span><span>D 排</span></div>
 <div class="steps"><b>过中桥继续走</b><span>E 排 · 天猫</span><span>F 排</span></div>
 <div class="steps"><b>往二食堂走</b><span>B 排 · 北侧</span><span>A 排 · 南侧</span></div></div>''',
 '<section class="small">'+two(('S09','中桥前双扶梯'),('K04','生肖半圆与钟楼'),204)+
 '<div class="duo"><p>站在低端外侧，同时拍到两边方向灯和桥。右手上行待确认。</p><p>从钟楼向东分段拍，带上半圆两端和底座，确认次序和颜色。</p></div></section>',
 note('<b>有过记录，现址待确认</b><br>'+'、'.join(esc(i['读到的店名'].replace(' ',''))for i in loose)+'。<br>如果还在，拍店牌时请带上隔壁店或桥柱。',True)
])
page('西段两层','西段，两层店面','往一食堂走，左右按行进方向。下图分别正对各排店面。',[
 key(25),
 deck('C','S12','左手 · 靠钟楼','图左是钟楼　图右是中桥','先拍整排二楼，再拍一楼 03 至 05。'),
 deck('D','S13','右手 · 靠钟楼','图左是中桥　图右是钟楼','靠钟楼一端，上下两块 08 都要带到。'),
 deck('E','S14','过中桥 · 左手','图左是中桥　图右是一食堂','天猫和楼上快递合拍，留意 04、09 的邻铺。'),
 deck('F','S15','过中桥 · 右手','图左是一食堂　图右是中桥','靠中桥几块牌看不清，上下各拍一张。'),
 note('<b>记法</b>　C-2-03 表示 C 排二楼 03。换牌或空铺也请记录。')
])
page('东段与街口','东段与两处街口','从钟楼向二食堂走。先拍左侧高牌，再进入巷内。',[
 key(19),
 row('01','东段正面 · 站在钟楼一侧',face('ZA'),'重点拍左上 B-BIG。上方深色牌和下方色带要一起入镜。','图左北翼　图右南翼'),
 row('B','左手 · 北侧',face('S17'),'从 1 到 7 拍全一楼，保留上面的二楼窗带。','图左是广场　图右是二食堂'),
 row('A','右手 · 南侧',face('S16'),'面向南侧时，从图右向左走。超市转角与 1 号牌合拍。','图左是二食堂　图右是广场'),
 '<section class="small"><div class="sidepair"><div>'+title('02','回身拍西段街口')+face('ZC')+'</div><div>'+title('03','东段侧挂竖牌')+face('ZB')+'</div></div><p>看西段明旭眼镜上方是否换牌。东段竖招另拍一张侧面。</p></section>'
])
page('湖侧与看台','一教、荟庐与西看台','保留路边、门框或梯脚作参照，方便把照片对回模型。',[
 row('01','一教西口',two(('P33','从湖侧向连廊看'),('P32','从连廊回看湖侧'),169),'从两面各拍一张，带上停车带两头和中间可穿行的步道。','停车只在靠湖一侧'),
 row('02','荟庐东向门厅',two(('H12','两翼与凸出门厅'),('H16','台阶底边与门槛'),163),'一张正面看两组门，一张斜侧面数台阶、看门厅凸出距离。','三级按回忆暂设'),
 row('03','从跑道正对西看台',fig('W02','中间平台、左右台阶与台下器材间',202),'正面拍全挑台和梯段，再分别靠近两边。只拍外观。','图左靠体育馆'),
 two(('W06','左 · 南侧通道门'),('W08','右 · 北侧通道门'),157)
])
page('广场与水塔','两座广场和假山水塔','拍绿篱时请把周围固定参照物也拍进去，方便辨别方向。',[
 row('01','明德广场',fig('M11','左侧一教前 · 中轴校训 · 右侧二教前',258),'从两边可见草坪的公共走廊各拍一张，保留道路边沿。','两幅植坛的现状'),
 two(('M12','一教前 · 中国主题'),('M13','二教前 · 世界主题'),161),
 row('02','至善广场',two(('T05','西侧 · 臻于至善'),('T06','东侧 · 敬业乐群'),156),'从旗杆向两侧拍全首尾两字。再带上图文楼拍一张全景。','字脚朝向旗杆'),
 row('03','假山水塔',two(('D01','商业街与大学生活动中心之间'),('D02','塔冠和山坡'),165),'从公共步道拍到塔顶、坡脚和邻楼层数，方便估计高度。','山形、塔高待核')
])
page('校门与银杏','四处校门与北区银杏','校门从公共步道拍外观就够了。避开车牌、人脸和门禁信息。',[
 row('南','五号门 · 最大的一处',two(('G05','两座门楼与中轴'),('G09','横杆、人行栏与门卫'),152),'拍一张正面通景，能分清人行栏和两边门楼的相对位置。'),
 row('中','过街两端 · 六号门和七号门',two(('G06','六号门 · 南区一侧'),('G07','七号门 · 北区一侧'),146),'在人行道上分别拍两端，核对栏杆样式与入口宽度。'),
 row('北','八号门与第三食堂',two(('G08','八号门'),('R12','三食堂弧形一侧'),141),'顺路拍下门楼与岗亭的关系、三食堂弧面两端和屋檐。'),
 row('路','从七号门到三教前环岛方向',two(('P34','银杏主路'),('P37','问鼎广场方向'),144),'从环岛回看银杏路，记录树种在哪个路口变化。终点仍待核。')
])
assert len(files)==7 and len(ids)==84 and set(ids)==set(plates)
assert len(set(gaps))==44 and len(set(flagged))==11
assert set(gaps)=={k for k,v in plates.items() if not v['可读内容']}
assert sum(x[0]in 'CDEF' and x!='D-HIGH'for x in gaps)==25
assert set(flagged)=={k for k,v in plates.items()if v['识读']=='局部可读'}
info={'图卡':files,'图源':list(dict.fromkeys(codes)),'无可读文字':gaps,'局部可读':flagged,'立面牌位总数':len(ids),'未定位店名线索':len(loose)}
(tmp/'索引.json').write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n','utf8')
print('PLATES',len(ids),'UNKNOWN',len(gaps),'PARTIAL',len(flagged),'VIEWS',len(info['图源']))
if '--package' in sys.argv:
    from PIL import Image
    dest=root/'08_便携/Mailu-v09.1-Photo-Cards.zip'
    info['成品']={}
    staging=tmp/'七张.zip'
    with zipfile.ZipFile(staging,'w',compression=zipfile.ZIP_STORED) as z:
        for stem in files:
            p=out/(stem+'.jpg')
            with Image.open(p)as im:
                im.load()
                assert im.size==(1440,2560)and im.format=='JPEG'and not im.getexif()
                assert min(b-a for a,b in im.getextrema())>140
            z.write(p,arcname=p.name)
            info['成品'][p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
    with zipfile.ZipFile(staging)as z:
        assert z.testzip()is None and len(z.namelist())==7
        for k,hsh in info['成品'].items():assert hashlib.sha256(z.read(k)).hexdigest()==hsh
    staging.replace(dest)
    info['压缩包SHA256']=hashlib.sha256(dest.read_bytes()).hexdigest()
    # 通过 DOM 获取图像实际像素框后复核。该检查只评价排版，不能推定实景的尺寸误差。
    if (tmp/'检查.json').is_file():
        stats=json.loads((tmp/'检查.json').read_text('utf8'))
        assert len(stats)==7 and all(s['free']>=8 and not s['warn'] and s['size']==[720,1280]for s in stats)
        refs={r['牌号']:r for r in rects}
        boxes=[box for entry in stats for box in entry['rects']]
        assert len(boxes)==55 and set(b['id']for b in boxes)==set(gaps+flagged)
        errors=[]
        for box in boxes:
            ref=refs[box['id']]
            assert ref['立面']==box['k'] and (box['id']in flagged)==box['partial']
            for k,key,size in [('l','左','w'),('t','上','h'),('r','右','w'),('b','下','h')]:
                errors.append(abs(box[k]-float(ref[key]))*box[size]*2)
        assert max(errors)<.2
        info['图卡叠框复查']={'模型版本':'v09','取景卡版本':'v09.1','日期':'2026-12-27','成图像素':[1440,2560],
             '实测框数':len(boxes),'边数':len(errors),'最大投影排版误差像素':round(max(errors),5),
             '说明':'取浏览器中的牌框边缘与模型预览的归一化投影作比较。只说明图卡排版精度。'}
    (out/'图卡核对.json').write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n','utf8',newline='\n')
    print('PACKAGE_OK',dest.name,dest.stat().st_size,info['压缩包SHA256'])

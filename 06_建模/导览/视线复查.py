"""生成 Q05 街口照视线对照。内联数据只含网格射线分类和坐标，不包含照片或第三方图像。"""
from pathlib import Path
from PIL import Image
import csv,json,hashlib
base=Path(__file__).resolve().parent
root=base.parents[1]
out=root/'05_核对/v08'
def readcsv(p):
    with p.open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
meta=json.loads((out/'Q05_街口视线.json').read_text('utf8'))
points=readcsv(out/'Q05_街口视线.csv')
photo=next(r for r in readcsv(root/'00_资料/逐图索引.csv')if r['图片ID']=='E83_03')
orig=root/'00_资料'/photo['本地']
assert len(points)==meta['取样数']
if orig.exists():
    assert hashlib.sha256(orig.read_bytes()).hexdigest()==photo['SHA256']
    with Image.open(orig)as im:
        assert im.size==(640,481)
        sample=im.convert('RGB') # 对人工圈定的天空作亮度与颜色复查，不在照片上写入内容
        rgb=[sample.getpixel((int(r['u']),int(r['v'])))for r in points]
        print('本机原图取样范围',[(min(k),max(k))for k in zip(*rgb)])
        assert all(b>=200 and r>=168 and r<=b for r,g,b in rgb)
paths=['../../00_资料/'+photo['本地'],'../../04_预览/v08/旧版同机位/Q05_旧版同机位.png','Q05_仅隐去广场端桥.png','../../04_预览/v08/Q05_沿东段街巷看二食堂.png']
for rel in paths[1:]:
    f=(out/rel).resolve();assert root in f.parents
    with Image.open(f)as im:
        assert abs(im.width/im.height-640/481)<.002,im.size
        im.verify()
def encode(a):
    return {'天空':'S','近桥板':'D','近桥栏框':'R','近桥玻璃':'G','外廊栏框':'L','外廊玻璃':'E','两翼':'W','食堂':'F','远桥':'B','其他':'O'}[a]
keys=['v07首面','v07略过玻璃','仅隐藏近桥','v08略过玻璃']
data=dict(images=paths,photoId=photo['SHA256'],info=meta,points=[[int(p['u']),int(p['v']),''.join(encode(p[k])for k in keys)]for p in points])
values={'@@data@@':json.dumps(data,separators=(',',':'),ensure_ascii=False).replace('</','<\\/'),'@@url@@':photo['页面'],'@@picture@@':photo['原图']}
page=(base/'视线复查.html').read_text('utf8')
for k,v in values.items():
    assert k in page
    page=page.replace(k,v)
assert '@@' not in page
dest=out/'街口视线.html'
dest.write_bytes(page.encode('utf8'))
print(dest.name,dest.stat().st_size)

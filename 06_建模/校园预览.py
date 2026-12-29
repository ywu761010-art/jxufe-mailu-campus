"""转存本项目的总览图，核查相机分辨率比例及亮度。可在机位前加 --also 第二个原图目录。"""
from pathlib import Path
import sys,csv,json,hashlib
from PIL import Image,ImageStat

def main(stage,folder,*ids):
    repo=Path(__file__).resolve().parents[1];tag='v'+stage
    base=(repo/f'04_预览/{tag}')
    data=json.loads((repo/f'05_核对/镜头_{tag}.json').read_text('utf8'))
    shots={s['镜号']:s for s in data}
    dirs=[(repo/folder).resolve()]
    if ids and ids[0]=='--also':
        dirs.append((repo/ids[1]).resolve());ids=ids[2:]
    assert all(repo/'工作' in d.parents and d.is_dir()for d in dirs) and len(ids)==len(set(ids))>0
    rows=[]
    for k in ids:
        meta=shots[k]
        png,=(p for d in dirs for p in d.glob(k+'_*.png'))
        out=base/f'{k}.jpg'
        with Image.open(png)as i:
            assert i.format=='PNG'
            rgb=i.convert('RGB')
            rgb.save(out,quality=94,subsampling=0,optimize=True)
            if int(stage)>=20:
                small=base/'缩略'
                small.mkdir(exist_ok=True)
                rgb.thumbnail((408,268),Image.Resampling.LANCZOS)
                rgb.save(small/out.name,quality=87,optimize=True)
        with Image.open(out)as i:
            i.load();w,h=i.size
            assert abs(w/h-meta['宽']/meta['高'])<.009 and min(w,h)>380
            s=ImageStat.Stat(i.convert('L'))
            assert 10<s.mean[0]<248 and s.stddev[0]>6
            rows.append([k,meta['名称'],w,h,round(s.mean[0],2),round(s.stddev[0],2),out.relative_to(repo).as_posix(),hashlib.sha256(out.read_bytes()).hexdigest()])
    with (repo/f'05_核对/{tag}/校园预览检查.csv').open('w',encoding='utf-8-sig',newline='')as f:
        wr=csv.writer(f);wr.writerow('机位,名称,宽,高,亮度均值,标准差,文件,SHA256'.split(','));wr.writerows(rows)
    print('Verified',tag,[r[:4]for r in rows])


if __name__=='__main__':main(*sys.argv[1:])

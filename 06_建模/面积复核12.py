"""外轮廓尺度抽查。校方分项可能采用管理、建筑或使用面积，计算不代表计容或净面积。
命令 python -X utf8 06_建模/面积复核12.py
"""
import csv,json
from pathlib import Path
base=Path(__file__).resolve().parents[1]
dest=base/'05_核对/v12'
refs=[
 ('宁庐 A、B','S5.01 S5.02',25100,'A20','主楼扣两端低一跨，东廊只按上方两层投影计。'),
 ('静庐 A','S5.11',11459,'A20','按东西不同进深相加，未计共厅。'),
 ('静庐 B','S5.12',9537,'A20','含首层创业空间，阳台和走廊未扣除。'),
 ('静庐 C','S5.13',6480,'A20','未计与 A 栋相连的共厅。'),
 ('静庐 D','S5.14',6622,'A20','六层同投影，阳台和走廊未扣除。'),
 ('静庐 E','S5.15',6622,'A20','六层同投影，阳台和走廊未扣除。'),
 ('祥庐 A、B','S6.11 S6.12',13500,'A20','主体之外只加共厅跨缝段，两侧挑出部分不重复计。'),
 ('和庐 A、B、C','S6.01 S6.02 S6.03',46419,'A20','另列西端六层与东端五层廊带，未扣楼梯空洞、走廊、桥端少量搭接。架空层和地下层未计。'),
 ('北区 1 号','N2.01',6948.95,'TB48','按验收建筑面积。A20 四舍五入至 6949。'),
 ('北区 2 号','N2.02',7375.2,'TB48','按验收建筑面积。A20 四舍五入至 7375。'),
 ('北区 3 号','N2.03',6271,'A20','端部凹凸未做面积加扣。'),
 ('北区 4 号','N2.04',6700,'A20','端部凹凸未做面积加扣。'),
 ('北区 7 号','N2.07',5847,'A20','端部凹凸未做面积加扣。'),
 ('北区 8 号','N2.08',6271,'A20','端部凹凸未做面积加扣。'),
 ('北区新四栋','N4.05 N4.06 N4.09 N4.10',21312.51,'N01','设计地上面积。含共厅两处，未扣门厅接缝，未计地下。')]
def run():
    items=json.loads((dest/'构件_v12.json').read_text('utf8'))
    rows=[];seen=set()
    for label,names,area,source,note in refs:
        core=extra=0
        for k in names.split():
            assert k not in seen
            seen.add(k)
            b,*annex=items[k]['blocks'];x,y,w,d,r=b['ab'];n=b['n']
            s=w*d*n
            if k in ('S5.01','S5.02'):s-=max(0,w-2*38.27)*d
            if k=='S5.11':s=((w/2+7.03)*17.95+(w/2-7.03)*11.87)*n
            core+=s
            for side in annex:
                _,_,l,b,_=side['ab']
                multiple=side['n']
                if k=='S5.13':continue
                if k=='S6.11':
                    other=items['S6.12']['blocks'][0]['ab']
                    l=max(0,x-w/2-other[0]-other[2]/2)
                if side['form']=='bridge':multiple-=2 if k.startswith('S6') else 1
                extra+=l*b*multiple
        pct=(core+extra-area)*100/area
        rows.append([label,names,source,area,round(core,2),round(extra,2),round(core+extra,2),round(pct,2),
                     '优先复测' if abs(pct)>=10 else '仍需复核',note])
    assert seen=={k for k,v in items.items()if v['ver']==12 and not k.startswith('S7.')}
    with (dest/'投影面积抽查.csv').open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('范围 对象 记录ID 记录平方米 主体各层外轮廓和 另列连廊共厅 合计估计平方米 与记录差比百分数 复测提示 口径说明'.split())
        w.writerows(rows)
    print([(r[0],r[7])for r in rows])
if __name__=='__main__':run()

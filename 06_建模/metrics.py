"""松约束量级检查。用楼层数乘轮廓联合面积，严禁当作竣工或可使用面积。"""
from plan import *
from math import floor
import statistics
a20=[
('第一教学楼',10507,'S2.01'),('第二教学楼',11163.9,'S3.01'),('图文信息楼',26439,'S1.02'),('大学生活动中心',3454,'S4.01'),
('体育馆',17785,'S4.03'),('第三教学楼',16265,'N1.01'),('群庐及法庭',11229,'S3.03 S3.04'),('英庐',9703,'S3.02'),
('荟庐',11700,'S2.02'),('萃庐',18250,'S2.03'),('礼堂',9926,'S4.02'),('工商学院楼',10243,'N1.02'),
('宁庐A、B',25100,'S5.01 S5.02'),('静庐A',11459,'S5.11'),('静庐B',9537,'S5.12'),('静庐C',6480,'S5.13'),('静庐D',6622,'S5.14'),('静庐E',6622,'S5.15'),
('祥庐',13500,'S6.11 S6.12'),('和庐',46419,'S6.01 S6.02 S6.03')]+[(f'北区{i}号',s,f'N2.{i:02d}') for i,s in [(1,6949),(2,7375),(3,6271),(4,6700),(7,5847),(8,6271)]]
a20.extend([('北区新宿舍北组',10652.64,'N4.05 N4.06'),('北区新宿舍南组',10659.87,'N4.09 N4.10'),('数字经济实训大楼',21444.66,'N4.01')])
def merge(polys):
    edges=[(p,q) for t in polys for p,q in zip(t,t[1:]+t[:1])]
    l,b,r,t=bbox([p for p,q in edges])
    pass_n=max(1,ceil((t-b)*10))
    total=0;dy=(t-b)/pass_n
    edges=[(a,u,c,v,1 if u>v else -1) for (a,u),(c,v) in edges if u!=v]
    for i in range(pass_n):
        y=b+(i+.5)*dy;events=sorted((x+(q-x)*(y-u)/(v-u),d) for x,u,q,v,d in edges if (u>y)!=(v>y))
        depth=0;s=None
        for x,c in events:
            if depth==0:s=x
            depth+=c
            if depth==0:total+=x-s
    return total*dy
def estimate(keys):
    bl=[b for k in keys for b in units[k].blocks]
    return sum(merge([b.poly for b in bl if b.n>=i+1]) for i in range(max(b.n for b in bl)))
reasons={
'S4.01':'采购项目包含的功能房口径不明。卫星图中庭及礼堂一带的归属边界未定，保留整体轮廓。',
'S4.02':'主厅通高，附房与中庭分界待核。',
'S4.03':'跨度和楼板不等，地下车库未做。不可按三块屋盖满层计算。',
'S1.02':'门架、挑檐、架空层、翼部内外缘和中庭均影响面积。',
'S2.01':'架空连廊及廊柱计入包络，开放走廊使用面积未知。','S3.01':'白模按左右对称整合，校方两栋的实际统计有差别。',
'S2.02':'沿湖弧端与学院间交接估放。','S2.03':'大开间演艺厅、环廊与北翼层数差异。',
'S3.02':'南弧、连廊与圆角简化。','S3.03 S3.04':'法庭、架空和中部天井归并口径未核。',
'S6.01 S6.02 S6.03':'连廊按各层满铺计入，负一层架空未计。',
'N1.02':'九层为办公室楼层旁证，主楼高度及裙房进深待核。',
'N1.01':'错层楼梯、竖向开间与低体量交叠，西门厅取低层。',
'N4.01':'按设计效果图的投影推算，入口挑空、部分裙房及屋顶设备未扣除。'}
def main(path):
    lines=[]
    for name,s,k in a20:
        aa=estimate(k.split())
        source='N02' if k=='N4.01' else 'N01' if k.startswith('N4.') else 'A20'
        lines.append([k,name,source,s,round(aa,1),round((aa/s-1)*100,1),reasons.get(k,'层数与包络乘积，阳台、走廊、门厅、设备层未按计容规则扣补。')])
    with path.open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.writer(fp);w.writerow(['组号','比较对象','文献','资料面积㎡','白模按层合并轮廓㎡','相差%','口径限制，详模外挑与收分另见模型'])
        w.writerows(lines)
    print('m2 sample',len(lines),'median absolute diff %',statistics.median(abs(x[5]) for x in lines))
    for r in lines:print(*r[:2],r[3],r[4],r[5])
if __name__=='__main__':main(root/'05_核对'/'03_面积量级.csv')

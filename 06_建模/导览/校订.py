"""由两次实机出图编译校订页。对照图完全使用本项目的渲染，不上传使用者截图和校方照片。"""
from pathlib import Path
import json
from 生成导览 import root,base
def study(d,portable=False):
    rows={};book=d['cams']
    def add(k,area,label,title,source,txt,limit,metrics,model,pair,start=35):
        c=book[k];old=c['previous']
        assert old['edition']=='v06' and not old.get('moved')
        rows[k]=dict(group=area,short=label,name=title,source=source,text=txt,limit=limit,metrics=metrics,model=model,pair=pair,
            old=old['img'],new=c['img'],thumb=c['thumb'],ratio=f"{c['w']}/{c['h']}",left='v06 旧版',right='v07 本版',l0='修订前',r0='修订后',start=start)
    area='中桥扶梯';zone='生肖半圆'
    spot='U03　·　P24_14–16'
    approx='横桥位置、广场侧先遇上行入口由使用者确认。哪一路上行仍待核，梯段进深、坡角和级数均为估算。'
    sta=[('1 组','上下两路并排'),('4.21 m','模型上下口高差')]
    add('K02',area,'红圈视角','扶梯搬回西段中桥',spot,'从西南上方看十字形连廊。两间店铺屋顶之间的横桥是定位基准。原先设在西段两端的两组扶梯已撤掉，中桥东侧接一组。',approx,sta,'S7.E','J06',31)
    add('K11',area,'正北俯视','上口接桥面，下口向广场',spot,'北向上，左西右东。从新民广场走来先到上行入口，向西上到中桥。桥面东侧的玻璃栏杆在梯口断开，背后保留完整护栏。',approx,[('10.08 m','上口相对标高'),('5.87 m','下口相对标高')],'S7.R','J06',27)
    add('K12',area,'广场方向','从另一侧看上层通道','U03　·　P24_16','上口与横桥衔接，扶手在桥面内收头，留出通向两侧店铺的通道。左右拖动可比较原先挡在梯口的栏杆。','通道检查只针对模型几何。实地平台、桁架与玻璃栏板的构造仍需近照。',[('24 × 2','估计可见梯级'),('7.50 m','模型水平梯段')],'S7.E','K07',28)
    add('K01',area,'街区全段','从第一食堂一侧到东街','I01　·　U02 / U03','左边为商业街西段，钟楼水池在广场西侧，十二生肖在广场东侧。横向拖动白线，对照两个旧落点、中央横桥及广场铺地。','沿用校图与影像的楼间关系。商铺开间、顶部设备、招牌和灯具不是逐店实测。',[('3 座','西段横桥'),('16 处','旧梯位铺地取样')],'S7.01','E02',48)
    arc='U02　·　P25_06'
    alimit='半径、基座间距及顺序为估计。照片可辨马、蛇、龙及一侧部分雕像，不能据此确认整组材质。'
    add('K04',zone,'正北俯视','半圆开口朝西侧钟楼',arc,'旧版的两排分组已改为一个向东拱起的半圆。弧顶靠商业街东段，开口朝钟楼。原来的直排绿篱已撤掉。',alimit,[('180°','首末两座圆心角'),('13.5 m','假定半径')],'S7.N','K04',43)
    add('K03',zone,'广场斜视','钟楼与商业街东段',arc,'按原先浏览页的斜视方向查看。新组雕在广场另一端围合成弧，中间两尊之间保留通行空间。',alimit,[('12 尊','独立雕像'),('12 座','可分开移动的基座')],'S7.P','K05',24)
    add('K08',zone,'钟楼望东','在钟楼一侧看弧顶',arc,'从钟楼向东观察，远处两排店铺之间是商业街东段。十二座均朝弧内，正中是马和蛇之间的间隙。',alimit,[('3.84 m','相邻座中心距'),('2.09 m','中间两座包围盒间隙')],'S7.P','K05',27)
    def extra(k,orig,area,label,name,left,right,source,txt,limit,metrics,model,pair,other=False):
        c=book[orig]
        path='views/'+k+'.jpg' if portable else next((root/'04_预览/v07/补拍').glob(k+'_*.png')).relative_to(root).as_posix()
        rows[k]=dict(group=area,short=label,name=name,left=left,right=right,l0=left,r0=right,source=source,text=txt,limit=limit,metrics=metrics,model=model,pair=pair,old=c['img'],new=path,thumb=path,ratio=f"{c['w']}/{c['h']}",other=other,start=45)
    section='机位与光线'
    extra('L01','B08',section,'弧内补拍','向钟楼走近约九米','原机位','弧内补拍','P21_10　·　B08 / L01','旧机位在组雕东面，马与蛇挡住了部分前景。向西移动约 9.36 米并调短焦距后，遮挡消失，远处两座街角塔的位置偏差增大。','P21_10 不见组雕前景。两张模型图只能展示拍摄位置的影响，不能证明现场机位或雕像绝对坐标。',[('25.46 m','原机位 X'),('16.10 m','弧内机位 X')],'S7.N','B08',True)
    extra('L04','K06',section,'沿街黄昏','上层栏板与檐口灯带','日间','黄昏','P24_14　·　K06 / L04','从二层横桥看向钟楼。黄昏补拍把机位转向对侧屋檐和街角塔，参考 P24_14 的天空明暗、灯带及玻璃反光。','两个视角略有不同。LED 亮度、天空、店面内容与檐下补光均为模拟，未按现场照度标定。',[('2 层','沿街商铺'),('2023','改造投入使用年份')],'S7.01','K06',True)
    metal='雕像试色'
    limit='使用者称铜像，校方对龙使用石像一词。颜色不能证明实物材质。默认值参照照片的浅灰外观。'
    for k,orig,label,title,model in [('L02','K10','马与蛇','马首、盘蛇与方座','S7.A'),('L03','K08','整条半圆','保持位置，只改表面','S7.P')]:
        extra(k,orig,metal,label,title,'浅灰','旧铜',arc,'雕像与方座上层共用可调表面。两图在同一机位、同一光照下渲染。在三维浏览中勾选“生肖铜色”，可以从任意角度查看简化试色。',limit,[('0','浅灰外观'),('1','旧铜试色')],model,'K10')
    s=(base/'校订.html').read_text('utf8').replace('@@STUDY@@',json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
    return s
if __name__=='__main__':
    from 第七版 import collect7
    (root/'商街与生肖.html').write_text(study(collect7()),'utf8')


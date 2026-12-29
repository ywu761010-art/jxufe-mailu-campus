"""按同一栋楼的公开照片重设 R16、R17，保留跨版本镜号。"""
import json
from pathlib import Path
from lenses21 import aim
regs=json.loads(Path(__file__).with_name('对位23.json').read_text('utf8'))
cases={k:(v['ref'],v['dims'],v['obs'])for k,v in regs.items()}
adjust={
'Y13':((179.574,-210.573,6.854),(216.345,-208.479,9.712),22.681,.613),
'Y18':((214.614,-92.226,13.784),(226.379,-95.331,11.437),17.521,.934),
'Y16':((216.185,-149.576,7.373),(170.38,-154.253,12.014),12.473,.503),
'Y17':((179.672,-132.619,7.145),(217.654,-179.24,14.038),33.28,.438),
'F12':((208.687,-164.532,7.036),(208.49,-124.022,11.372),20.646,.362),
'F13':((194.422,-132.521,7.229),(225.094,-179.711,12.894),22.76,.41),
'Y15':((239.919,-161.517,7.206),(195.641,-153.316,10.607),19.188,.463)}
def add(camera,known):
    for k,(a,b,lens,ev)in adjust.items():
        ob=known[k];aim(ob,a,b,lens)
        ob['曝光补偿EV']=ev
        ob['核查范围']='用于补充查看两栋学院楼、东湖折桥与岸线，转角和标高估算。'
    for k,V in regs.items():
        ob=known[k]
        aim(ob,*V['pose'])
        ob['建议宽'],ob['建议高']=[round(t*2100/max(V['dims']))for t in V['dims']]
        ob['照片依据']=V['ref'];ob['核查范围']='投影视角由旧照拟合，机位和建筑尺寸未实测。'
        if k in ('R16','R17'):ob['曝光补偿EV']=.351 if k=='R17'else .508
    # D27 只切换同一条路的落叶与秋色，不算额外实景取样。
    if 'D26' in regs:
        target=known['D27']
        aim(target,*regs['D26']['pose'])
        for key in ['建议宽','建议高']:target[key]=known['D26'][key]

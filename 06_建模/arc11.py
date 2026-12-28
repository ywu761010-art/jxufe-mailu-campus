"""新民广场 v11 的方座定位。与 v07 分开，历史版本仍为原来的大半圆。"""
from math import cos,sin,radians
from s7_layout import FIGURES
# 固定弧顶靠商业街东段，优先保持半圆和场地中心线。实际半径无测量。
RADIUS=9.55
CENTER=(18.25-RADIUS,298.55)
H=1.130*1.04
W=.78*.961
D=.797*.989
SCALE={'鼠':1.022,'牛':1.193,'虎':1.161,'兔':1.173,'龙':1.047,'马':1.071}
# 仅凭正面照无法定绝对比例。结合街角塔、两道弧廊在 P21_10 中的投影二次定标。
# 固定铺地高度，先按相对形状建造，再同步缩放塔身、围墙、镜头及检验点。
FACTOR=.8
PIVOT=(-16.,298.5,5.825)
def scale(point):
    return tuple(c+(v-c)*FACTOR for c,v in zip(PIVOT,point))
def seats():
    for j,animal in enumerate(FIGURES):
        a=-90+180*j/11
        x=CENTER[0]+RADIUS*cos(radians(a));y=CENTER[1]+RADIUS*sin(radians(a))
        yield j+1,animal,x,y,a

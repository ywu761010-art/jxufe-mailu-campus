"""麦庐园商业街和新民广场的 v07 定位。局部坐标为米，X 向东，Y 向北。
U02、U03 确认相对关系。栏杆、落脚点、各基座的半径和分角都是模型参数。
本文件只含平面几何，可独立用于导览与检查。
"""
from math import radians,cos,sin
BRIDGES=(-150.2,-94.63,-46.54)
MID=BRIDGES[1]
WIDTH=3.31
AXIS=298.47
BASE=5.55
UPPER=MID+WIDTH/2
RUN=7.496
LOWER=UPPER+RUN
STREET=BASE+.32
DECK=BASE+4.53
CLOCK=(-16.,298.5)
CENTER=(4.75,298.55)
RADIUS=13.50
FIGURES='鼠牛虎兔龙蛇马羊猴鸡狗猪'
def seats():
    for j,animal in enumerate(FIGURES):
        a=-90.+180.*j/11
        x=CENTER[0]+RADIUS*cos(radians(a))
        y=CENTER[1]+RADIUS*sin(radians(a))
        yield j+1,animal,x,y,a


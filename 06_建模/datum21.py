"""北区教学路东口。米。参数仅用于模型配准，地面定位无实测。"""
from math import sin,cos,radians
# I01 建设区、地图与 F139/152/153/154 合看。坐标取整，不按照片像素精度标注。
X,Y,ANGLE = 255.5,685.75,-8.
HALF=34.
NORTH=27.75
SOUTH=-27.5
RADIUS=4.6
ROOF=29.12
TOP=31.6
LEVELS=(.216,4.762,9.334,14.17,19.112,24.114,ROOF)
# 食堂保留外弧圆心和半径。在西端调整起点。东端和外梯仍用 v16 的角度。
ADD=7.4
START=203.931+ADD
END=317.552
GLYPH=208.298+ADD
PIVOT=262.30
CANTEEN=(179.116,741.646,33.,50.378,START,END)
def mapped(a):
    return a+ADD*max(0.,min(1.,(PIVOT-a)/(PIVOT-208.298)))
def dining(a,r=50.378):
    t=radians(a)
    return (179.116+r*cos(t),741.646+r*sin(t))
def world(x,y,z=0):
    t=radians(ANGLE)
    return (X+x*cos(t)-y*sin(t),Y+x*sin(t)+y*cos(t),5.55+z)
def layout():
    return [('北楼',0,20,68,15.5,ROOF,6),('南楼',0,-19,68,17,ROOF,6),
            ('西翼',-23.75,.875,20.5,22.75,ROOF,6),('东翼',23.75,.875,20.5,22.75,ROOF,6),
            ('中部连体',0,.875,27,22.75,14.17,3),('上层连体',0,.875,14,22.75,ROOF-14.17,3)]

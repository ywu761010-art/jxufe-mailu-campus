"""双排各六尊，保留钟楼侧开口。F001–F007、F114 座心反投影估算。
先按同一高度解各视点，再与东街两角塔、西段弧廊和钟楼分别比对。米制，未经实测。
"""
from math import cos,sin,radians
from s7_layout import FIGURES
CENTER=(21.12,298.5)
# 由街口向两侧数。X 向东，Y 在中轴两侧，a 为底座长向与正东夹角的绝对值。
PROFILE=[(0.,2.49,1.3),(.085,4.90,6.),(-.302,7.365,10.),(-1.032,9.82,15.),(-2.16,12.24,21.),(-3.81,14.49,29.)]
H=.933
Z=5.864
CAP=.797
DEPTH=1.211
WIDTH=.622
TOP=(1.012,.533)
CROWNS=dict(zip('马羊猴鸡狗猪蛇龙兔虎牛鼠',(2.127,2.003,1.889,1.932,1.84,1.761,1.806,1.666,1.693,1.805,1.78,1.523)))
BALL=5.219
BALL_Z=1.323
EDGE=3.966
RC=3.764
R=2.90
WALL_TOP=.841
def seats():
    for j,n in enumerate(FIGURES):
        s=-1 if j<6 else 1
        dx,dy,a=PROFILE[5-j if s<0 else j-6]
        yield j+1,n,CENTER[0]+dx,CENTER[1]+s*dy,a*s
def center(n):
    for _,name,x,y,a in seats():
        if n==name:return x,y,Z,a
    raise KeyError(n)
def shifted(n,dx,dy,dz):
    x,y,z,b=center(n)
    a=radians(b)
    return x+dx*cos(a)-dy*sin(a),y+dx*sin(a)+dy*cos(a),z+dz

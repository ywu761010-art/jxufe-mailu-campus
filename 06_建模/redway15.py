"""北宿舍中路。只修正前一截，不改动 OSM 原始数据或后续路口。"""
from math import cos,radians,tan
delta=10.671
def road(points):
    angle=radians(10.345)
    return [(2,490+delta/cos(angle)),(128,490+delta/cos(angle)-126*tan(angle)),
            (135.27,490+delta/cos(angle)-133.27*tan(angle)),(135.27,466.146)]+list(points[2:])

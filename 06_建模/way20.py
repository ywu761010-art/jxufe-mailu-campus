"""田径场东侧围栏外的步径。树带与墙间距离按本项目画面估算。"""
EAST=[(265,-76),(266,33),(269.667,89.11),(278.051,111.114),(278.248,146.14),
      (278.638,205.165),(278.589,244.091),(278.579,301.117),(286,324)]
def center(y):
    for (a,b),(c,d)in zip(EAST,EAST[1:]):
        if b<=y<=d:return a+(c-a)*(y-b)/(d-b)
    raise ValueError(y)
NORTH=[(168.426,305.755),(173.0,308.7),(274.0,308.7),(round(center(311),4),311)]
def ledger(ways):
    import json,math
    b=next(q for q in ways if q['编号']=='R59')
    b.update(起X=NORTH[0][0],起Y=NORTH[0][1],止X=NORTH[-1][0],止Y=NORTH[-1][1],
             折线长m=round(sum(math.dist(a,c)for a,c in zip(NORTH,NORTH[1:])),2),
             中心线XY米=json.dumps(NORTH,separators=(',',':')),依据='M01 I01 估绘。西端收至乐群大道人行道，东端对接 R38，避让田径场围网。')
    line=next(q for q in ways if q['编号']=='R38')
    line.update(折线长m=round(sum(math.dist(a,b)for a,b in zip(EAST,EAST[1:])),2),
          中心线XY米=json.dumps(EAST,separators=(',',':')),依据='校图、I01、F096 至 F100 的围栏和树带。门外步径估计')

def level(x,y):
    # 二食堂正面保留 v14 下沉广场。场地和后路到北围网保持齐平，再接回旧坡面。
    # 调整仅发生在运动场一侧，避免看台北端外梯下方出现悬空。
    from grade14 import level as old,sat
    base=old(x,y)
    if not (149.6<x<177.001 and 260.<y<340.):return base
    join=sat((x-149.6)/8.545)
    half=sat((x-167)/10)
    delta=2.25*(1-half)*(sat((y-260)/6)-sat((y-301)/29))
    return base*(1-join)+delta*join

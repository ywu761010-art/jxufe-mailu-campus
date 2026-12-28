"""商业街两端台阶与食堂平台的相对高差。仅为局部形态拟合，不能作为标高。"""
from plan import sat
WEST=(-273.6,-264,-157.56,-152.04,265.32,278.,327.6,339.1)
EAST=(63.56,69.27,161.74,174.9,265.26,275.96,323.74,337.98)
def weight(x,y,span):
    a,b,c,d,e,f,g,h=span
    return min(sat((x-a)/(b-a)),sat((d-x)/(d-c)))*min(sat((y-e)/(f-e)),sat((h-y)/(h-g)))
def level(x,y):
    if y<=265 or y>=340:return 0
    if x<-152:return -1.04*weight(x,y,WEST)
    if x>63:return -1.96*weight(x,y,EAST)
    return 0
def knots(xp,yp,grid,l,b,r,t):
    for a in (WEST,EAST):
        if a[0]<r and a[3]>l and a[4]<t and a[7]>b:
            xp=grid(l,r,xp+list(a[:4]))
            yp=grid(b,t,yp+list(a[4:]))
    return xp,yp

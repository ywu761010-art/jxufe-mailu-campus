"""一教、二教、敬业大道西口、明德广场与尚仁路。"""
from fieldtools15 import *
import lecture10 as old
import porch17 as porch,portico17 as port,pools17 as basin,terraces17 as terraces
REPLACE={'S2.01','S3.01'}
def prepare():
    def ids(i,j):return ' '.join('F%03d'%p for p in range(i,j+1))
    def photo(i,j):return ' '.join('J%d'%p for p in range(i,j+1))
    for s,key in ((-1,'S2.01'),(1,'S3.01')):
        if s<0:
            u=update(key,17,ids(47,57)+' U11 U15 U23','西口灰柱与雨棚、上两层蓝栏杆、底层通院。灰砖高墙和竖向蓝玻璃，侧墙圆洞、四银柱、池边四块错角浅石','一教水位未确认。碑文借校印拟合，释字和角度待核。转角用途、踏步、翼楼内墙及柱距估计',photo(21,31)+' J44 J45 J46 J47 J50 J53 J54','本楼现场、航拍及使用者说明')
        else:
            u=update(key,17,ids(58,63)+' U23','四层临池短翼、银长柱、挑台、五层翼端外梯、两组深色刻板，分格蓝池近段拍摄时有浅水','其他池段、季节水量、装饰文字与转角未拍全。内院和背面部分参照一教同型区',photo(32,37)+' J44 J48 J49 J50 J54','本楼外部现场、同型内院与俯拍')
        u.blocks.clear()
        x0,x1,iw,ow,tip,ty=old.values(s)
        def part(n,x,y,X,Y,f,ht,form):
            u.b(n,s*(x+X)/2,(y+Y)/2,X-x,Y-y,ht,f,0,form)
        part('北楼',x0,-131.5,x1,-117.9,5,19.6,'teachN')
        part('端部折返梯',31.25,-131.35,x0,-120.52,5,19.6,'stairs')
        part('南楼',78.55,-176.06,ow-.6,-159.33,4,15.68,'teachS')
        part('临池银柱短翼',55.11 if s<0 else 54.67,-169.432,71.44,-156.744,4,17.154,'teachS')
        part('圆洞侧墙与通廊',70.752,-175.181,78.784,-156.7,4,17.19,'teachE')
        part('临湖端翼',ow-.82,-170.91,ow+10.55,ty,4,15.68,'teachS')
        part('近轴连廊',iw-2.24,-155.82,iw+2.24,-131.46,3,12.867,'bridge')
        part('湖侧连廊',ow-2.22,ty,ow+2.22,-131.45,3,12.867,'bridge')
    spot('SB13','S2','一教西口 · 湖侧单边停车',(-142.69,-138.653),4.8,'U11 U15 F047 F048 F049','从西湖侧向楼内看，左边集中停车，右留坡道，中部穿连廊。林下条石和卵石交替，抵达横向道路后再接前坪','临时车型、数量、排列与地面坡度估计。照片内没有湖岸，林道按相邻实拍和行进顺序定位','J21 J22 J23 J45 P31 P32 P33',17,'照片及使用者定位')
    spot('S1.P1','S1','明德广场',(0,-151),4.8,'F064 F065 F068 F069 P21_07 F93_03 U24 F91_09','保留中央校训字圃、两侧地图植坛、北端铭石。两侧宽阶分平台、外侧独立凹池与四头路灯。分隔池拍摄时无水','级差与灯数、隔池数、字篱修剪和地形未测。旧航拍用于识字与定位，两翼地图的当日轮廓未核','J38 J39 J42 J43 J50 J51 J52 J53 M11 M12 M13 M14 M15 M16 B03',17,'现场有据，布局与高差综合估计')
    spot('R03','R0','尚仁路',(-2.94,-272.79),0.,'F066 F067 F068 M01 I01','五号门内侧向左右两向浅灰路面、树列和白灯杆','按门内向西为左，向东为右。照片未覆盖整段，灯数、间距估计；临时车辆未建','J40 J41 J42 J51',17,'左右向现场及地图','02 校内道路')
def build(u):
    s=-1 if u.key=='S2.01' else 1
    a=old.values(s)
    old.hall(u,s,a);old.steps(u,s,a)
    port.bridge(u,s,a,False);port.bridge(u,s,a,True)
    porch.entrance(u,s,a);porch.wing(u,s,a);old.long_wing(u,s,a)
    port.corner(u,s)
    old.court(u,s,a)
    basin.pool(u,s)
    if s<0:basin.tablets(u)
    else:basin.bamboo(u)
def planting(trees):
    for v in list(trees.plantlog):
        x,y=v[2:4];o=bpy.data.objects[v[-1]]
        if -33< x <-31 and -179<y<-164 or 31<x<33 and -179<y<-164:
            slide(v,(1 if x>0 else -1)*(42.28 if y<-168 else 49.722),-153.77 if y<-168 else -153.183)
        elif -143<x<-139 and -155.6<y<-132:slide(v,x,-158.67 if y<-145 else -132.147)
        elif -190<x<-168 and -146.86<y<-144:slide(v,-177.795,-145.226)
        elif 29.9<x<33 and -153<y<-149:slide(v,52.71,-135.22)
        elif 29.9<x<33 and -145<y<-141:slide(v,36.85,-137.58)
        elif 42<x<43 and -154<y<-153:slide(v,48.71,-148.27)
        elif 31<x<33 and -161<y<-156:slide(v,58.71,-138.27)
        elif abs(x)<8.64 and abs(x)>7.75 and -264<y<-196:
            o.scale.x*=.642;o.scale.y*=.642
            o.scale.z*=.741;v[4]=round(v[4]*.741,2)
        elif 8.5<abs(x)<26 and -264<y<-196 and abs(x)>24.5:
            slide(v,(1 if x>0 else -1)*28.6,y)
        elif (-86<x<-81 or 81<x<86) and -159.6<y<-151.8:slide(v,(-90.416 if x<0 else 90.416),y)
    for j in range(4):
        for sign in (-1,1):
            x=-171.06-j*4.323+sign*.78
            if j>=2 and sign<0:continue
            y=-142.494-(x+168.66)*.2311+sign*(3.262+.528*(j%2))
            trees.plant('S2',x,y,9.41+j*.383,'香樟',4.819,.86,sep=2.18)
    for x,y,h in [(-157.1,-135.78,9.846),(-152.631,-156.85,10.53),(-81.8,-180.024,6.738)]:
        trees.plant('S2',x,y,h,'香樟',4.828,.858,sep=2.22)
    for x in [-16.628,16.65]:
        trees.plant('S1',x,-267.414,7.88,'香樟',.028,1.15,sep=2.)
    # 一教池前与明德广场间不能再插树。二教停车只在架空翼楼内示意。
def finish(sc):
    terraces.paving(stage.newgroups['S1.P1'])
    terraces.road(stage.newgroups['R03'])
    t=Mesh()
    from trees import plantlog
    for row in plantlog:
        x,y=row[2:4]
        if -193<x<-151 and -155<y<-134 or abs(x)<162 and -282<y<-265:
            from mathutils import Vector
            ob=bpy.data.objects[row[-1]];scal=max(ob.scale.x,ob.scale.y)
            if ob.scale.z<.43:continue
            a=ob.matrix_basis@Vector((.002,.001,.051))
            b=ob.matrix_basis@Vector((.027,.021,1.492/ob.scale.z))
            t.rod(a,b,.265*scal,'pearl17',14,.239*scal)
    piece(stage.newgroups['SB13'],t,'03 西湖林下','沿路树干白刷范围',0,'F047 F048','林木树种和白刷高度示意')
    for j in range(10):moto(units['S3.01'],Frame(56.567+1.012*j,-162.447,5.125,-15+j*3),j,'F061 F063','09 二教深色刻板','短翼下方停靠')
    for k,rough,metallic in (('wet17',.041,.34),('alum17',.302,.63),('relief17',.378,.39),('coping17',.232,.111),('canopy17',.314,.22),('schist17',.305,.183)):
        if k not in materials:continue
        shader=materials[k].node_tree.nodes.get('Principled BSDF')
        shader.inputs['Roughness'].default_value=rough;shader.inputs['Metallic'].default_value=metallic
        if k=='wet17':
            shader.inputs['IOR'].default_value=1.334
            shader.inputs['Transmission Weight'].default_value=.45
            shader.inputs['Coat Weight'].default_value=.17
    sc['17 现场核对']='J21–31 一教，J32–37 二教，J38–43 南门中轴，J44–54 补充俯视和细节。F062 和 F063 只证实拍摄当日二教近池有浅水。'

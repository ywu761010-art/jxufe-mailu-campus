"""老子像 F137 所见交领、前垂与袖边。纹样为依大轮廓简画的浮雕。"""
from fieldtools15 import *
palette.update(dict(carving16='929799',cloud16='b6b9ba',flute16='7f8587',plume16='a1a4a4',inkstone16='656b70',
                 sageleaf16='536342',bud16a='704047',bud16b='515a39',bud16c='475637',soil16='686245'))
def decorate(u,r):
    from sage15 import ridge,body
    m,t=Mesh(),Mesh()
    def thread(pts,radius=.005,mat='carving16',n=6):
        ridge(m,r,pts,radius,mat,n)
    def ribbon(path,rise,breadth):
        # 两道压边沿领口在胸前交叠，左手侧的上领跨过胸前。
        for j in range(len(path)-1):
            x,y,z=path[j];a,b,c=path[j+1]
            r.quad(m,[(x,y,z),(a,b,c),(a-breadth,b+.01,c+rise),(x-breadth,y+.01,z+rise)],'cloud16')
        for p in (0,1):thread([(x-breadth*p,y-.005,z+rise*p)for x,y,z in path],.007)
    ribbon([(-.187,-.144,2.077),(-.158,-.238,1.959),(-.087,-.264,1.897),(.067,-.289,1.761)],.082,.027)
    ribbon([(.222,-.16,2.072),(.192,-.244,1.94),(.121,-.265,1.824),(.018,-.304,1.719),(-.123,-.301,1.553),(-.181,-.268,1.487)],.031,.049)
    ribbon([(-.42,-.162,1.816),(-.386,-.221,1.743),(-.208,-.285,1.624),(-.12,-.316,1.559)],.066,0)
    for a in (-1,1):
        for j in range(3):
            thread([(a*(.231+.034*j),-.17,2.041), (a*(.239+.028*j),-.222,1.96),
                    (a*(.278+.025*j),-.249,1.861),(a*(.34+.019*j),-.238,1.806)],.006)
    # 窄幅垂带的四方收边、反复卷纹和流苏。深浅按日照可见沟槽估算。
    r.box(t,0,-.337,.791,.278,.047,.605,'cloud16')
    for side in (-1,1):
        for dx in (0,.016):
            thread([(side*(.138-dx),-.365,.789),(side*(.138-dx),-.365,1.393)],.005)
        for k in range(2):
            thread([(side*.139,-.362,.79+k*.019),(0,-.362,.79+k*.019)],.006)
        for i in range(6):
            x=.011+.0211*i
            thread([(side*x,-.364,.786),(side*x,-.353,.581+x*.43)],.0062,'carving16')
    for i in range(4):
        k=(-1)**i;z=.894+.139*i
        p=[]
        for j in range(21):
            theta=j*.373-.342;rr=.009+.00281*j
            p.append((k*(.026+rr*cos(theta)),-.364,z+rr*sin(theta)))
        p+=[(k*(-.045),-.364,z+.047),(k*(-.089),-.364,z+.087)]
        thread(p,.005,'flute16')
    body(m,r,[(1.819,-.002,-.299,.009,.01),(1.947,.006,-.264,.092,.053),(2.069,.004,-.231,.135,.074),
              (2.155,.002,-.186,.126,.053),(2.192,0,-.167,.062,.043)],'plume16',.017,32)
    for j in range(-6,7):
        thread([(j*.017,-.251+.031*abs(j)/6,2.153),(j*.02,-.302+.031*abs(j)/6,2.082),
           (j*.0145,-.322+.023*abs(j)/6,1.982),(j*.009,-.316,1.907+abs(j)*.003),(j*.002,-.308,1.82+abs(j)*.013)],.0046,'cloud16' if j%3 else 'carving16')
    # 眼窝、上眼睑、嘴角与发髻的竖纹。
    for a in (-1,1):
        thread([(a*.019,-.204,2.272),(a*.054,-.214,2.284),(a*.091,-.202,2.273)],.008,'inkstone16')
        thread([(a*.017,-.227,2.306),(a*.057,-.218,2.323),(a*.103,-.192,2.318),(a*.148,-.159,2.274)],.011,'plume16')
        thread([(a*.027,-.221,2.223),(a*.069,-.21,2.202),(a*.096,-.187,2.17)],.004,'flute16')
        thread([(0,-.235,2.168),(a*.046,-.233,2.168),(a*.074,-.215,2.181)],.006,'inkstone16')
        for i in range(5):
            thread([(a*.018*i,-.12,2.419),(a*(.062+i*.017),-.094,2.395),(a*(.135+i*.009),-.07,2.332)],.008)
        for i in range(4):
            x=(i+.3)*.018*a
            thread([(x,-.057,2.493),(x,-.068,2.549),(x*.684,-.048,2.596),(x*.21,0,2.62)],.0055,'carving16')
    thread([(.301,-.306,2.112),(.326,-.329,2.189),(.337,-.321,2.262)],[.029,.021,.018],'cloud16',9)
    for m0,name in [(m,'交叠宽领、带边卷纹、发须与眉眼'),(t,'前垂带面')]:
        piece(u,m0,'04 石雕',name,.001,'F137 U22','正面看得出交领和卷纹。侧面、沟深、发须细节与重复次数推画。')
def leaves(u,f):
    g=Mesh();rnd=random.Random(66)
    # 压低下部露出的直边，给石座两侧补红叶和叶底。
    for side in (-1,1):
        for i in range(476):
            x=side*rnd.uniform(.806,4.648);z=rnd.uniform(.214,1.523)
            y=-1.095-.122*sin(z*1.924)-.054*cos(x*3.623)
            a=rnd.uniform(0,6.283);w=rnd.uniform(.021,.077);dz=rnd.uniform(.051,.162)
            m=rnd.choice(('bud16a','wine15','sageleaf16')) if z>1.298 else rnd.choice(('holly15','bud16b','bud16c'))
            f.quad(g,[(x,y,z),(x-w*sin(a),y-w,z+dz*.397),(x+.067*cos(a),y-.101,z+dz),(x+w*sin(a),y-w,z+dz*.577)],m)
    for j in range(799):
        x=rnd.uniform(-4.51,4.51);y=rnd.uniform(-3.737,-1.096)
        for k in range(3):
            a=rnd.uniform(0,tau);w=rnd.uniform(.003,.012);h=rnd.uniform(.011,.063)
            d=rnd.uniform(.013,.052)
            f.quad(g,[(x-w,y,0),(x+w,y,0),(x+d*cos(a)+w*.24,y+d*sin(a),h),(x+d*cos(a)-w*.24,y+d*sin(a),h)],rnd.choice(('sageleaf16','verge15','leafB15','soil16')))
    piece(u,g,'02 绿化','压篱外叶和路边草色',0,'F137','修剪高度及红叶数量示意。')

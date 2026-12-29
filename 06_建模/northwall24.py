"""一、二栋面向三教的窗格。F132、F133、F135、F138。仅复原室外可见的部分。"""
from fieldtools15 import *
from frame12 import window,put
from north12 import G,L2
palette.update(dict(
 stoneGrey24='919092',stoneBase24='73767a',jamb24='d7d5cb',sill24='cacac3',seam24='6c6b6d',
 recess24='474d54',damp24='696765',mesh24='25282e',blade24='525358',alum24='303740',
 glassCool24='4f647c',glassDay24='758696',glassShade24='3e5066',glassSheen24='677e97',
 glassFold24='7c8794',glassAmber24='8d8c83',glassTrans24='8294a2',glassOpen24='647d9b'))
def plan():
    for tag,photos,what,limits,cams in [
        ('N2.01','F129 F130 F131 F132 F133 F134 F135 F138 U21',
         '面向三教的重复窗格、交替窄窗、下挂百叶、白竖条和首层横带。东北转角按近照接通玻璃小门、上层窄竖窗和三步石阶。保留南面六缝门廊',
         '角部进退、内侧墙厚、窄窗幕色与楼层分高为估计，侧门和竖窗共轴系按照片推断','D42 B57 B56 D40 D43 D46'),
        ('N2.02','F131 F132 F134 F135 F136 F137 F138 U21',
         '三教侧六层窗格，深灰横带、成对白竖条、细百叶与外推窗扇。靠一栋一端留转角玻璃与端面门牌',
         '西端楼面接角被树挡住，正门借用一栋类型。横窗数量、打开状态、缩进和遮阳板尺寸按同组影像外推','D43 B57 B56 D44 D41 D48')]:
        update(tag,24,photos,what,limits,cams,'实拍侧墙与楼后步道交叉核对，沿用验收资料高度',home=True)

def north_face(u,f,i,peak,first,pitch,num):
    def visual(g):
        narrow_on_left=(i+num)%2==1
        sign=1 if narrow_on_left else -1
        var=(i+num*3)%8
        rear_01=num==1 and i==0
        nf=Frame(0,0)
        h=(peak-2.221-G)/6
        for j in range(first,6):
            base=G+j*h
            if rear_01:
                # Corner wall and glass sit above the same entrance as the canopy.
                g.box(0,.014,base,3.69,1.053,h,'stoneGrey24')
                if j:
                    window(g,nf,1.07,-.552,base+.089,1.435,h-.24,2,'glassShade24','alum24',.725,.052,False)
                    g.box(-.734,-.528,base,2.190,.162,h,'stoneGrey24')
                    g.box(-.012,-.662,base-.126,3.76,.349,.296,'sill24')
                    g.box(-.02,-.679,base+.128,3.752,.368,.062,'damp24')
                continue
            wall='stoneGrey24'
            g.box(0,.61,base,3.665,.439,h,wall)
            # Column on either side of the opening. First floor has no heavy window apron.
            for side in (-1,1):
                g.box(1.741*side,-.025,base,.204,.806,h,wall)
                if j:g.box(1.741*side,-.431,base+.117,.202,.013,.012,'seam24')
            g.box(0,-.032,base-.104,3.68,.788,.239 if j else .39,wall)
            if j==0:g.box(0,-.016,base-.098,3.673,.783,.186,'stoneBase24')
            g.box(0,-.038,base+h-.228,3.676,.786,.227,wall)
            # Paired wide and narrow lights, alternating around the central jamb.
            mid=.466*sign;slot=-1.168*sign;bar=-.678*sign
            glass=('glassCool24','glassShade24','glassDay24','glassSheen24','glassCool24','glassFold24')[(var*5+j*3)%6]
            z0=base+(.79 if j else .832)
            z1=base+h-.271
            z2=z0+(z1-z0)*(.739 if j else .771)
            g.box(mid,.1,base+.088,2.223,.632,z0-base-.087,wall)
            g.box(mid,-.24,z0-.078,2.262,.429,.091,'sill24')
            g.box(mid,.365,z0,2.182,.134,z1-z0,'recess24')
            for a in (-1,1):
                g.box(mid+a*1.086,.181,z0,.071,.179,z1-z0,'alum24')
            for z in (z0,z1,z2):g.box(mid,.166,z-.026,2.187,.174,.052,'alum24')
            for a in (-1,1):
                cx=mid+a*.539
                g.box(cx,.239,z2+.026,1.039,.053,z1-z2-.053,'glassTrans24' if (j+i)%3 else 'glassAmber24')
                g.box(cx,.232,z0+.021,1.04,.061,z2-z0-.041,glass if a<0 else ('glassCool24' if j%3 else 'glassFold24'))
                if (var*3+i*7+j*2+a)%5 in (0,3):
                    # Shallow folds convey the visible variation of curtains without any room detail.
                    width=(.109+((var+j*3)%5)*.059)/4
                    for r in range(4):
                        x=mid+a*(1.014-width*(r+.5))
                        g.box(x,.185,z0+.034,width+.005,.014,z2-z0-.08,'glassFold24' if r%2 else 'glassTrans24')
            g.box(mid,.144,z0,.067,.168,z1-z0,'alum24')
            g.box(mid+.433*sign,.167,z0,.046,.105,z2-z0,'alum24')
            g.box(mid-.541*sign,.171,z0,.037,.106,z2-z0,'alum24')
            # White strip stands forward from the darker concrete and the louvres.
            g.box(bar,-.164,base+.034,.142,.644,h-.054,'jamb24')
            g.box(bar,-.489,base+.092,.138,.009,.044,'sill24')
            g.box(slot,.084,base+.149,.804,.349,.856,'mesh24')
            for k in range(8):
                g.box(slot,-.12,base+.186+.102*k,.816,.197,.058,'blade24')
            g.box(slot,-.108,base+1.017,.862,.41,.071,'sill24')
            glassz=base+1.104;hinge=base+2.357
            g.box(slot,.293,glassz,.86,.061,z1-glassz,'recess24')
            for d in (-.427,.427):g.box(slot+d,.139,glassz,.056,.172,z1-glassz,'alum24')
            for z in (glassz,hinge,z1):g.box(slot,.141,z-.026,.868,.147,.051,'alum24')
            g.box(slot,.198,hinge+.025,.803,.054,z1-hinge-.061,glass)
            dr=.31+.05*((i+j)%3) if (j*5+var*7+num)%11 in (1,3,6) else 0.
            hh=hinge-glassz-.055
            g.box(slot,.2,glassz+.019,.806,.051,hh,'mesh24' if dr else 'glassCool24')
            if dr:
                y1=.081;y0=y1-dr;lo=glassz+.063;hi=hinge-.013
                corners=[(slot-.4,y0,lo),(slot+.4,y0,lo),(slot+.4,y1,hi),(slot-.4,y1,hi)]
                g.plane(corners,'glassOpen24')
                for a,b in zip(corners,corners[1:]+corners[:1]):nf.beam(g,a,b,.043,.045,'alum24')
                for d in (-.383,.383):g.rod((slot+d,.139,lo+.16),(slot+d,y0+.051,lo+.17),.011,'blade24',6)
            if j<5:
                # The pilaster and dark weathered reveal are held common across the window row.
                g.box(0,-.416,base+h-.218,3.656,.045,.046,'damp24')
    put(u,f,L2,f'北{i+1:02} '+('窄竖窗转角' if num==1 and i==0 else '白分隔条与下挂百叶'),
        ('北窗24',num,(i if not (num==1 and i==0) else -1)%8,first,bool(num==1 and i==0)),
        visual,(pitch/3.65,1,1))

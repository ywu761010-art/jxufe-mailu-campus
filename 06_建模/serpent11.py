"""P25_06 盘蛇的实体雕刻。米制非等径扫掠与圆润连接，抬颈和盘体共用一张壳。
用场等值面把盘身、内核和头颈接为连续曲面，避免多圈细圆管相叠。无需附加插件。
"""
import numpy as np
from math import sqrt
class Field:
    def __init__(self,lo,hi,step=.0136):
        self.lo=np.array(lo)
        self.step=step
        self.I=tuple(np.arange(a,b,step,dtype='f')for a,b in zip(lo,hi))
        self.vol=np.full(tuple(len(a)for a in self.I),1,dtype='f')
    def crop(self,a,b,r):
        return tuple(slice(max(0,int((min(x,y)-u-t)/self.step)-3),int((max(x,y)+u-t)/self.step)+4)for x,y,u,t in zip(a,b,r,self.lo))
    def blend(self,idx,delta,k,cut):
        p=self.vol[idx]
        if cut:p=-p
        d=np.minimum(delta,p)
        if k>0:d-=np.maximum(k-np.abs(delta-p),0)**2*(.25/k)
        self.vol[idx]=-d if cut else d
    def oval(self,cen,r,k=.025,cut=False,power=2):
        reg=self.crop(cen,cen,np.array(r)+2*k+.083)
        xyz=np.ix_(*[a[i]for a,i in zip(self.I,reg)])
        d=sum(np.abs((u-x)/s)**power for u,x,s in zip(xyz,cen,r))**(1/power)
        self.blend(reg,(d-1)*min(r),k,cut)
    def sweep(self,seq,scale=(1,1,1),k=.025,cut=False,sub=3):
        pp=np.array(seq,float)
        ss=np.array(scale)
        path=[]
        for j,b in enumerate(pp[:-1]):
            a,c,d=pp[max(0,j-1)],pp[j+1],pp[min(j+2,len(pp)-1)]
            for i in range(sub):
                t=i/sub
                path.append((2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3)*.5)
        path.append(pp[-1])
        # 路径内部先求并，末尾再和石身融合。保持采样密度变化时的粗细稳定。
        S=self.vol
        self.vol=np.full_like(S,2)
        for a,b in zip(path,path[1:]):
            x,y=a[:3],b[:3]
            reg=self.crop(x,y,ss*(max(a[3],b[3])+k*2+.044))
            p=np.ix_(*[v[i]for v,i in zip(self.I,reg)])
            axis=(y-x)/ss
            length=max(np.linalg.norm(axis),1e-6)
            dr=b[3]-a[3]
            q=[(u-x0)/s for u,x0,s in zip(p,x,ss)]
            h=sum(t*u for t,u in zip(axis,q))/length
            rho=np.maximum(0,sum(t*t for t in q)-h*h)
            t=np.clip((h+dr*np.sqrt(rho/max(length**2-dr**2,1e-8)))/length,0,1)
            d=(np.sqrt((t*length-h)**2+rho)-a[3]-dr*t)*min(scale)
            self.vol[reg]=np.minimum(self.vol[reg],d)
        a=self.vol;self.vol=S
        self.blend(np.s_[:,:,:],a,k,cut)
    def extract(self,g,key):
        v=self.vol.copy()
        # 只对接近一个格距的锐边做两轮局部滤波，保留底折、前探吻部和盘间槽。
        for _ in range(2):
            for axis in (0,1,2):v=(np.roll(v,1,axis)+np.roll(v,-1,axis)+v*2)*.25
        # 薄刻线与格点相切时，交错的四个角会导致四面共边。
        # 只在该格面内移动最接近边界的采样点，消除歧义后再提取曲面。
        for _ in range(18):
            changed=0
            for axis in (0,1,2):
                a=np.moveaxis(v,axis,0)
                b=a<0
                f=b[:,:-1,:-1];g1=b[:,:-1,1:];g2=b[:,1:,:-1];h=b[:,1:,1:]
                ix=np.argwhere((f==h)&(f!=g1)&(g1==g2))
                changed+=len(ix)
                for i,j,k in ix:
                    face=a[i,j:j+2,k:k+2]
                    y,x=divmod(np.abs(face).argmin(),2)
                    face[y,x]=(-1 if face[y,x]>0 else 1)*self.step*.305
            if not changed:break
        assert not changed
        inside=v<0
        assert all(not np.take(inside,[0,-1],axis=j).any() for j in range(3))
        dims=np.array(v.shape)-1
        sums=np.zeros((*dims,3),dtype='f')
        n=np.zeros(dims,'i')
        edges=[]
        for j in range(3):
            axis=np.eye(3,dtype='i')
            d,e,f=axis[j],axis[(j+1)%3],axis[(j+2)%3]
            q=np.stack(np.where(np.diff(inside.astype('i1'),axis=j)!=0),axis=1)
            p=q+d
            h=v[tuple(q.T)]/(v[tuple(q.T)]-v[tuple(p.T)])
            point=q+h[:,None]*d
            cells=[q-e-f,q-f,q,q-e]
            for cell in cells:
                s=tuple(cell.T);sums[s]+=point;n[s]+=1
            edges.append((cells,inside[tuple(q.T)]))
        used=n>0
        vert=sums[used]/n[used][:,None]
        numbers=np.full(n.shape,-1,dtype='i')
        numbers[used]=len(g.v)+np.arange(len(vert))
        g.v.extend((vert*self.step+self.lo).tolist())
        for cells,out in edges:
            sides=np.stack([numbers[tuple(cell.T)]for cell in cells],axis=1)
            assert sides.min()>=0
            sides[~out]=sides[~out,::-1]
            for face in sides.tolist():g.face(face,key,True)
def sculpt(g,key):
    # 朝向弧心为局部 -X。按使用者截屏原片约 186 像素宽、169 像素高的可见轮廓设比例。
    s=Field((-.815,-.626,-.144),(.815,.626,1.433),.0124)
    s.oval((.033,0,.244),(.559,.324,.309),power=3.4)
    # 底部的横折与两侧回卷，背面参照正面补足。
    s.sweep([(.344,-.206,.09,.099),(.063,-.267,.112,.11),(-.342,-.235,.088,.124),
             (-.498,-.153,.129,.134),(-.538,.068,.169,.134),(-.447,.219,.202,.119),
             (-.1,.285,.158,.097),(.27,.26,.086,.092),(.524,.174,.126,.119),(.53,-.082,.171,.125),
             (.423,-.249,.181,.114),(.183,-.264,.216,.101)],(1,1,.94),.037)
    s.oval((.015,0,.473),(.447,.276,.228),.049)
    s.sweep([(.431,-.197,.169,.086),(.266,-.316,.197,.11),(-.183,-.331,.304,.127),
             (-.493,-.238,.409,.128),(-.53,-.021,.425,.13),(-.451,.207,.395,.128),
             (-.158,.303,.32,.117),(.197,.304,.197,.123),(.445,.258,.138,.122),
             (.548,.142,.224,.117),(.507,-.087,.309,.117),(.364,-.228,.346,.103)],(1,1,.94),.024)
    # 第二道棱在视图中斜向上，外端折成厚弯，顶层回到中央，而非等螺距螺旋。
    for side in [-1,1]:
        s.sweep([(.501,.073*side,.268,.109),(.414,.247*side,.342,.127),(.269,.313*side,.382,.093),
            (-.116,.321*side,.447,.089),(-.412,.233*side,.492,.118),(-.521,.116*side,.537,.13),
            (-.482,.011*side,.688,.126),(-.41,.077*side,.752,.118),(-.266,.183*side,.723,.109),
            (-.053,.267*side,.632,.106),(.194,.239*side,.568,.099),(.335,.121*side,.609,.113),
            (.301,.023*side,.704,.098),(.19,-.014*side,.742,.107)],(1,.97,1),.033)
    s.sweep([(.264,0,.717,.129),(.103,0,.728,.122),(-.014,0,.784,.137),(-.037,0,.908,.136),
        (-.080,0,1.023,.126),(-.151,0,1.084,.101),(-.233,0,1.093,.078)],(1,1.03,.929),.041)
    # 前探的低平头，略钝的尖吻，眼与口线刻入表面。照片没有吐信或张口。
    s.oval((-.182,0,1.109),(.15,.125,.094),.021,power=2.33)
    s.oval((-.288,0,1.093),(.087,.103,.058),.038)
    for side in (-1,1):
        s.oval((-.238,.118*side,1.131),(.022,.016,.014),.007,True)
        s.sweep([(-.347,side*.065,1.076,.009),(-.292,side*.105,1.077,.009),(-.235,.12*side,1.078,.0075)],k=.006,cut=True)
        s.sweep([(.377,side*.312,.314,.012),(.056,side*.391,.365,.013),(-.184,.38*side,.409,.012),
                 (-.354,.322*side,.453,.009)],k=.007,cut=True)
    s.vol=np.maximum(s.vol,-s.I[2][None,None,:]-.002)
    s.extract(g,key)
    # 参考侧影中两道斜折线。向中央压入表层，不额外贴一条悬空的暗线。
    # 同一 x,z 上单调缩短 y，保留连通性和盘身前后的自然不对称。
    vertices=np.asarray(g.v)
    x,y,z=vertices.T
    def oval(x0,z0,w,h):
        return ((x-x0)/w)**2+((z-z0)/h)**2
    fade=np.clip((.501-np.abs(x+.014))/.147,0,1)
    v=(z-.268+.243*x-.030*x*x)
    u=(z-.511+.219*x+.058*x*x)
    m=np.maximum(0,.058-np.abs(x+.286))/.058
    y*=1-(.239*np.exp(-(v/.033)**2)+.151*np.exp(-(u/.032)**2))*fade
    y*=1-.138*np.exp(-oval(-.236,1.13,.034,.019))-.064*m*np.exp(-((z-1.077)/.013)**2)
    # 折回的下沿向盘身里收，前缘回折处保留轻微亮棱。
    v2=z-.127+.217*x-.051*x*x
    lower=np.clip((.45-np.abs(x+.053))/.103,0,1)*np.clip((z-.018)/.09,0,1)
    y*=1-.111*lower*np.exp(-(v2/.026)**2)
    y*=1+.045*np.exp(-((v+.071)/.044)**2)*fade
    # 照片里的吻端低平，颈根比最宽处窄。
    y*=1-.094*np.exp(-((z-.925)/.111)**2)
    nose=np.clip((-x-.121)/.201,0,1)*np.clip((z-.954)/.103,0,1)
    x-=.026*nose
    z-=.017*nose+.11*nose*(z-1.092)
    g.v=vertices.tolist()
    # 在顶点间插值刻槽阴影，不给一小组四边面硬换色。
    eye=np.exp(-oval(-.252,1.118,.0225,.014))
    lips=np.exp(-((z-1.066+.045*(x+.31))/.0093)**2)*np.clip((.07-np.abs(x+.311))/.026,0,1)
    gap=(.38*np.exp(-(v/.029)**2)+.352*np.exp(-(u/.032)**2))*fade+.225*lower*np.exp(-(v2/.025)**2)
    g.tint=np.asarray(np.clip(.83*eye+.537*lips+gap,0,.97),dtype='f')

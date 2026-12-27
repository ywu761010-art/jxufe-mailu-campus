"""地表几何筛查。检查树干中心、基底高差及主要包络相交，不作为净空或竣工测量。"""
from plan import *
from inspect_plan import diagnostic
import sys
def trees(n):
    ds=list(csv.reader((root/'06_建模'/'数据'/f'树点_v0{n}.csv').open(encoding='utf-8-sig')))[1:]
    shapes=[]
    for u in units.values():
        for b in u.blocks:
            if b.z>2:continue
            shapes.append((u.key+'/'+b.name,b.poly))
    shapes += [(k,v) for k,v in lakes.items()]
    shapes += [(k,rect(x,y,w,h,a)) for k,x,y,w,h,a,_,_ in sports]
    shapes += [('田径',rect(227,210,101,181)),('足球',rect(216,-18,73,101))]
    paths=[]
    for k,(p,w,kind,_) in roads.items():
        wd=strip(p,w-.21)
        for (a,b),(c,d) in zip(wd,wd[1:]):paths.append((k,[a,b,d,c]))
    def batch(shapes):
        return [(name,p,*bbox(p)) for name,p in shapes]
    hard=batch(shapes);way=batch(paths)
    hits=[]
    for z,v,xx,yy,h,name in ds:
        x,y=float(xx),float(yy)
        if not inside((x,y),SOUTH) and not inside((x,y),NORTH):hits.append([name,xx,yy,'界外',''])
        for label,scan in [('实物',hard),('道路',way)]:
            for k,p,l,b,r,t in scan:
                if l<x<r and b<y<t and inside((x,y),p):hits.append([name,xx,yy,label,k]);break
    print('vegetation',len(ds),'trunk warnings',len(hits))
    for i in hits[:18]:print(*i)
    return ds,hits
def foundation():
    r=[]
    for k,u in units.items():
        for b in u.blocks:
            if b.z>2 or b.form in ('pergola','canopy','bridge','pilot'):continue
            t=[surface_h(*p)-u.base for p in b.poly]
            if max(t)>.55 or min(t)<-.75:r.append((k,b.name,round(min(t),2),round(max(t),2)))
    print('grade delta >0.55/-0.75',len(r))
    print(r)
    return r
def run(n):
    if n>=4:
        from revisions import apply
        apply()
        if n>=5:
            from revisions import finish5
            finish5()
    pairs=diagnostic();ds,hits=trees(n);levels=foundation()
    f=root/'工作'/f'地表检测_v0{n}.json'
    f.write_text(json.dumps({'base_hits':pairs,'trunks':len(ds),'suspect':hits,'levels':levels},ensure_ascii=False,indent=1),'utf8')
    return pairs,ds,hits,levels
if __name__=='__main__':run(int(sys.argv[-1]))

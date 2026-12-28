"""将已复核的牌板投到六张正交立面。转角和桥牌另用街景显示，不投影到错误的屋面。"""
from pathlib import Path
import csv,json,hashlib
root=Path(__file__).resolve().parents[1]
def table(f):
    with (root/f).open(encoding='utf-8-sig',newline='')as h:return list(csv.DictReader(h))
def js(f):return json.loads((root/f).read_text('utf8'))
def match(r):
    k=r['牌号'];u=k[0];x=float(r['中心X']);high=r['层位'].startswith('2F')
    if r['层位']=='桥牌':
        if u=='C':return 37 if k=='C-IN'else 21
        return 39 if u=='M'else 33 if r['朝向角']=='90'else 40
    if u=='A':return 46 if x<33 else 48 if x<48 else 49
    if u=='B':return 45 if x<30 else 47 if x<50 else 50
    if u=='C':return 21 if x>-47 else (37 if x<-67 else 57)if high else 28 if x<-83 else 25 if x<-64 else 24
    if u=='D':return (21 if k=='D-FRONT'else 22) if x>-46 else 36 if high else 27 if x<-80 else 26 if x<-61 else 23
    if u=='E':return 40 if x<-151 else (38 if x<-124 else 34)if high else 32 if x<-123 else 29
    if u=='F':return (56 if x<-134 else 35)if high else 56 if x<-140 else 31 if x<-116 else 30
    return 39
def main():
    cams={r['镜号']:r for r in js('05_核对/镜头_v14.json')}
    ledger=table('05_核对/v14/店招定位.csv')
    test=table('05_核对/v14/店招网格复核.csv')
    assert len(test)==len(ledger)==114 and js('05_核对/v14/重开复核.json')['通过']
    rows=[]
    for r,proof in zip(ledger,test):
        k=r['牌号'];u=k[0]
        assert k==proof['牌号']
        shot='S'+str(match(r))
        same=u!='M' and int(r['朝向角'])%360==(180 if u in 'ACE' else 0)
        rect=None;frame=shot
        if same:
            num='S'+str(12+'CDEFAB'.index(u))
            c=cams[num];cx,cy,cz=c['位置'];w=c['正交画幅m'];h=w*c['高']/c['宽']
            x,z,dw,dh=[float(proof[q])for q in ('实际中心X','实际中心Z','实际宽','实际高')]
            px=.5+(x-cx)/w*(-1 if u in 'ACE'else 1);py=.5-(z-cz)/h
            if 0<px<1 and 0<py<1:
                frame=num
                rect=[round(a*100,4)for a in (px-dw/w*.5,py-dh/h*.5,dw/w,dh/h)]
        rows.append(dict(id=k,u=u,read=r['识读'],level=r['层位'],face=r['立面'],src=r['资料ID'],note=r['说明'],title=r['可读内容'],shot=shot,frame=frame,rect=rect))
    template=(root/'06_建模/逐牌14.html').read_text('utf8')
    assert template.count('@@DATA@@')==1
    result=template.replace('@@DATA@@',json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))
    (root/'05_核对/v14/店招逐牌.html').write_text(result,'utf8')
    print('signs',len(rows),'front',sum(bool(r['rect'])for r in rows))
if __name__=='__main__':main()

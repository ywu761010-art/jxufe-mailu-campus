'use strict';
(()=>{
const $=sel=>document.querySelector(sel), $$=sel=>Array.from(document.querySelectorAll(sel));
const data=JSON.parse($('#data').textContent);
const {records,ghost,cams,photos,refs,pairs,stats,marks,editions}=data;
const byId=Object.fromEntries(records.map(r=>[r.id,r]));
const camKeys=Object.keys(cams).sort(),pairKeys=Object.keys(pairs);
const h=str=>String(str??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
const t=(key,s)=>$(key).textContent=s, html=(key,s)=>$(key).innerHTML=s;
t('#pairTotal',pairKeys.length+' 组');
t('#measuredTotal',pairKeys.filter(k=>marks[k]?.length).length);
t('#cameraTotal',camKeys.length);
t('#refTotal',Object.keys(refs).length);
t('#photoTotal',Object.keys(photos).length);
const match=(v,q)=>q.toLowerCase().trim().split(/\s+/).every(word=>String(v).toLowerCase().includes(word));
const located=r=>r && r.xy.every(Number.isFinite);
const tag=(k,n)=>'<option value="'+h(k)+'">'+h(n)+'</option>';
const noRows='<p class="empty">没有匹配项，请调整关键词或筛选条件。</p>';
function toggle(sel,fn){$$(sel).forEach(q=>{const on=!!fn(q); q.classList.toggle('on',on); q.setAttribute('aria-pressed',on)})}
function go(route){if(location.hash==='#'+route)navigate();else location.hash=route}
const tab=(url,title,cls='')=>'<a class="'+cls+'" href="'+h(url)+'" target="_blank" rel="noopener">'+h(title)+'</a>';
const preview=(k,short=false,cls='')=>'<img class="'+cls+'" '+(short?'loading="lazy" src="'+h(cams[k].thumb)+'" data-full="'+h(cams[k].img)+'"':'src="'+h(cams[k].img)+'"')+' alt="'+h(cams[k].n)+'" decoding="async">';
const uniq=a=>[...new Set(a)];
const limit=(x,l,u)=>Math.min(Math.max(x,l),u);
const viewsFor=r=>r.views.trim().split(/\s+/).filter(k=>cams[k]);
let detailPoint=-1;
let selected='S7.T1', chosen='D02', pair='H12',mode='side', theme='',pointOn=true, line=50,viewQueue=[],current='', currentPage='';
const origin=cams.A01.p,F=3000/cams.A01.scale;
const coords=([x,y])=>[900+(x-origin[0])*F,1500+(origin[1]-y)*F];
const points=arr=>arr.map(p=>coords(p).map(x=>x.toFixed(1)).join(',')).join(' ');
const chart=$('#chart'), white='05_核对/v09/正北_去树白模.png',trace='05_核对/v09/底图_轮廓叠加.png';
const clusters=[['N3.M','文化园'],['N1.01','三教'],['N2.04','北区宿舍'],['S5.11','静庐'],['S7.P','十二生肖广场'],['S4.T','田径场'],['S1.02','图文楼'],['S4.01','活动中心'],['S1.P1','明德广场'],['S1.01','南门'],['S2.L','西湖'],['S3.L','东湖'],['N4.01','实训楼方案'],['S4.W','篮球场'],['S7.01','商业街西段'],['S7.02','商业街东段'],['S6.02','和庐'],['N1.02','中至大楼'],['N3.P','问鼎'],['S4.03','体育馆'],['S2.01','一教'],['S3.01','二教'],['S2.02','荟庐'],['S3.02','英庐'],['S3.03','群庐'],['S2.03','萃庐'],['S4.02','大礼堂'],['S5.03','一食堂'],['S6.04','二食堂'],['S7.T1','水塔'],['S1.P2','至善广场'],['S7.03','校医院']];
let ox=900,oy=1500,zoom=1,kpx=1,fitK=1,stageW=0,stageH=0;
let layer='main';
// 在 A01 米制平面中储存落点。图层、缩放和屏幕像素密度均不参与长度计算。
let measuring=false;
const rulers=[];
function measurePlan(){
 const nodes=$('#rulerPath');
 nodes.replaceChildren();
 if(!measuring)return;
 const [a,b]=rulers,fmt=n=>(Math.abs(n)<.05?0:n).toFixed(1);
 function svg(tag,attributes,value){
   const e=document.createElementNS('http://www.w3.org/2000/svg',tag);
   for(const [key,v]of Object.entries(attributes))e.setAttribute(key,v);
   if(value)e.textContent=value;
   nodes.appendChild(e)
 }
 const out=$('#measureLength');
 out.removeAttribute('data-metres');
 if(!a){out.textContent='点选起点和终点';t('#measureDelta','放大后点图更准确 · 只量模型平面');return}
 if(!b){
  out.textContent='A　X '+fmt(a[0])+'　Y '+fmt(a[1])+' m';
  t('#measureDelta','再选一点，可先缩放或拖动')
 }else{
  const x=b[0]-a[0],y=b[1]-a[1],metres=Math.hypot(x,y);
  const [x1,y1]=coords(a),[x2,y2]=coords(b);
  out.dataset.metres=metres.toFixed(4);
  out.textContent='模型平距　'+fmt(metres)+' m';
  t('#measureDelta','ΔX '+fmt(x)+'　ΔY '+fmt(y)+' m · 点图重测');
  for(const [stroke,width]of [['#fff',5],['#ac3823',2.7]])svg('line',{x1,y1,x2,y2,stroke,'stroke-width':width,'vector-effect':'non-scaling-stroke'})
 }
 for(const [i,pt]of rulers.entries()){
  const [cx,cy]=coords(pt);
  svg('circle',{cx,cy,r:4.7/kpx,fill:'#a83e21',stroke:'#fff','stroke-width':2/kpx});
  svg('text',{x:cx+(i?11:-11)/kpx,y:cy-8/kpx,'text-anchor':'middle','paint-order':'stroke',stroke:'#fff','stroke-width':3.5/kpx,'font-size':13/kpx,'font-weight':'700',fill:'#542313'},i?'B':'A')
 }
}
function measurePoint(x,y){
 const px=ox+(x-stageW/2)/kpx,py=oy+(y-stageH/2)/kpx;
 if(px<0||py<0||px>1800||py>3000)return;
 if(rulers.length===2)rulers.length=0;
 rulers.push([origin[0]+(px-900)/F,origin[1]+(1500-py)/F]);
 measurePlan()
}
function toggleMeasure(){
 measuring=!measuring;rulers.length=0;
 $('#mapStage').classList.toggle('measureOn',measuring);
 $('#ruler').setAttribute('aria-pressed',String(measuring));
 t('#ruler',measuring?'结束':'量距');
 $('#measureNote').hidden=!measuring;
 $('#tip').hidden=true;
 measurePlan()
}
$('#ruler').onclick=toggleMeasure;
window.addEventListener('keydown',e=>{if(measuring&&!$('#map').hidden&&e.key==='Escape')toggleMeasure()});
function boost(){
 if(layer!=='main'||!stageH){$('#higher').innerHTML='';return}
 const ids=['A03','A04','Y11','B07'].filter(id=>{
   const c=cams[id],a=coords(c.p);
   return zoom>=(id[0]==='A'?1.52:2.36)&&Math.abs(a[0]-ox)<(c.scale*F+stageW/kpx)/2&&Math.abs(a[1]-oy)<(c.scale*F+stageH/kpx)/2;
 });
 const g=$('#higher');
 if(g.dataset.keys===ids.join()&&g.children.length===ids.length)return;
 g.dataset.keys=ids.join();
 g.innerHTML=ids.map(id=>{
   const c=cams[id],[x,y]=coords(c.p),f=c.scale*F/Math.max(c.baseW,c.baseH),w=c.baseW*f,h0=c.baseH*f;
   return '<image data-src="'+id+'" x="'+(x-w*.5)+'" y="'+(y-h0*.5)+'" width="'+w+'" height="'+h0+'" preserveAspectRatio="none" href="'+h(c.img)+'" />'
 }).join('')
}
function baseMap(){
 $('#plan').insertAdjacentHTML('afterend','<g id="higher" pointer-events="none"></g>');
 html('#boundary',['south','north'].map(side=>'<polygon points="'+points(data[side])+'" fill="none" stroke="#114032" stroke-width="1.3" stroke-dasharray="5 4" stroke-opacity=".46" vector-effect="non-scaling-stroke" />').join(''));
 html('#raw',ghost.map(g=>'<polyline points="'+points(g.points)+'" stroke="'+({'建筑底图':'#ed7817','道路线':'#005bfd','边界':'#d3086c'}[g.cat]||'#009582')+'" stroke-width="1.8" stroke-linejoin="round" vector-effect="non-scaling-stroke" fill="none" opacity=".9" />').join(''));
 html('#hits',records.filter(r=>r.path).map(r=>'<polyline class="hit road" data-id="'+r.id+'" fill="none" stroke="white" stroke-opacity="0" stroke-width="'+(Math.max(r.width,5.4)*F)+'" points="'+points(r.path)+'"/>').join('')+
 records.filter(r=>r.outline).map(r=>r.outline.map(a=>'<polygon class="hit" data-id="'+r.id+'" points="'+points(a)+'" fill="transparent" stroke="transparent"/>').join('')).join('')+
 records.filter(r=>located(r)&&!r.path&&!r.outline&&!['边界','绿化'].includes(r.kind)).map(r=>{const [x,y]=coords(r.xy);return '<circle class="hit" data-id="'+r.id+'" cx="'+x+'" cy="'+y+'" r="'+F*(r.kind==='运动'?24:r.kind==='广场'?16:7)+'" fill="transparent" />'}).join(''));
}
function resizeMap(){
 if($('#map').hidden)return;
 stageW=chart.clientWidth;stageH=chart.clientHeight;
 if(stageH<125||stageW<92){stageW=stageH=0;return}
 fitK=Math.min((stageW-18)/1520,(stageH-100)/2640);
 draw();
}
function draw(){
 if(!stageH||!stageW||fitK<=0)return;
 kpx=fitK*zoom;
 const w=stageW/kpx,H=stageH/kpx;
 ox=limit(ox,Math.min(w*.23,900),Math.max(1800-w*.23,900));
 oy=limit(oy,Math.min(H*.24,1500),Math.max(3000-H*.24,1500));
 chart.setAttribute('viewBox',[ox-w/2,oy-H/2,w,H].join(' '));
 boost();measurePlan();
 const metres=[1,2,5,10,20,25,50,100,200,500].reduce((a,b)=>Math.abs(b*kpx*F-77)<Math.abs(a*kpx*F-77)?b:a);
 t('#scale span',metres+' m');$('#scale i').style.width=(metres*kpx*F)+'px';
 const active=byId[selected], used=[];
 function label(id,name,strong){
  const r=byId[id],[x,y]=coords(r.xy);
  const X=(x-ox)*kpx+stageW/2,Y=(y-oy)*kpx+stageH/2;
  if(X<0||X>stageW||Y<0||Y>stageH)return '';
  const width=name.length*12+17;
  const dx=limit(0,4-X+width/2,stageW-X-width/2-4),dy=Y>91?-28:29;
  const rect=[X+dx-width/2,Y+dy-11,X+dx+width/2,Y+dy+11];
  if(!strong&&(Y<65||Y>stageH-40||used.some(a=>a[0]<rect[2]+6&&rect[0]<a[2]+6&&a[1]<rect[3]+11&&rect[1]<a[3]+11)))return '';
  used.push(rect);
  const color=strong?'#aa4829':'#163d32';
  return '<g class="pin" data-id="'+id+'" transform="translate('+x+','+y+') scale('+1/kpx+')"><path d="M0 0 L'+dx+' '+dy+'" stroke="'+color+'" stroke-width="1.7"/>'+(strong?'<circle r="11" fill="#ffd18866" stroke="white" stroke-width="3"/><circle r="10" fill="none" stroke="'+color+'" stroke-width="2"/>':'')+'<circle r="'+(strong?4.6:3.5)+'" stroke="white" fill="'+color+'" stroke-width="1.7"/><rect x="'+(dx-width/2)+'" y="'+(dy-10.5)+'" width="'+width+'" height="21" rx="5" fill="'+color+'" fill-opacity="'+(strong?1:.9)+'" stroke="white" stroke-opacity=".68"/><text x="'+dx+'" y="'+(dy+4)+'" fill="white" font-size="11.5" text-anchor="middle">'+h(name)+'</text></g>';
 }
 let hi='';
 if(located(active)){
  if(active.outline)hi=active.outline.map(a=>'<polygon points="'+points(a)+'" fill="#fa8e483a" stroke="#bd4322" vector-effect="non-scaling-stroke" stroke-width="1.8"/>').join('');
  else if(active.path)hi='<polyline points="'+points(active.path)+'" fill="none" stroke="#c44c22" vector-effect="non-scaling-stroke" stroke-width="4" stroke-opacity=".88" stroke-linejoin="round" />';
  else if(active.kind==='边界')hi='<polygon points="'+points(data[active.id==='Z0.N'?'north':'south'])+'" fill="none" stroke="#bd4322" vector-effect="non-scaling-stroke" stroke-width="2.5"/>';
  hi='<g pointer-events="none">'+hi+'</g>'+label(selected,active.title.length>12?active.title.substring(0,11)+'…':active.title,true);
 }
 html('#highlight',hi);
 const near=['S7.T1','S7.T2','S4.01','S7.01'].includes(selected);
 const order=near?[['S7.01','商业街'],['S4.01','活动中心'],...clusters.filter(([id])=>!['S7.01','S4.01'].includes(id))]:clusters;
 html('#pins',$('#labels').checked?order.filter(([id])=>id!==selected).map(([id,n],i)=>(zoom<1.6&&i>14&&id!=='S7.T1')?'':label(id,n,false)).join(''):'');
}
function zoomAt(mult,x,y){
 const nx=limit(zoom*mult,.86,20),delta=(1/zoom-1/nx)/fitK;
 ox+=(x-stageW/2)*delta;oy+=(y-stageH/2)*delta;zoom=nx;draw();
}
function action(what){
 if(stageW<92||stageH<125)return;
 if(what==='fit'){ox=900;oy=1500;zoom=1}
 else if(['north','south'].includes(what)){
  const a=data[what].map(coords),xs=a.map(p=>p[0]),ys=a.map(p=>p[1]);
  ox=(Math.min(...xs)+Math.max(...xs))/2;oy=(Math.min(...ys)+Math.max(...ys))/2;
  zoom=limit(Math.min((stageW-80)/(Math.max(...xs)-Math.min(...xs)),(stageH-121)/(Math.max(...ys)-Math.min(...ys)))/fitK,.86,10)
 }else if(what==='focus'){
  const r=byId[selected];if(!located(r))return;
  if(r.kind==='边界')return action(r.id==='Z0.S'?'south':'north');
  [ox,oy]=coords(r.xy);
  const area=r.path||r.outline?.flat()||[r.xy];
  const ext=Math.max(...area.map(p=>Math.max(Math.abs((p[0]-r.xy[0])*F)/(stageW*.4),Math.abs((p[1]-r.xy[1])*F)/(stageH*.38))),F*105/Math.min(stageH,stageW));
  zoom=limit(1/ext/fitK,1,9);
 }else return zoomAt(+what,stageW/2,stageH/2);
 draw()
}
const fingers=new Map();let tap=null;
function touchMid(){
 const a=[...fingers.values()];
 if(a.length===1)return [...a[0],0];
 return [(a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2,Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1])];
}
const local=e=>{const b=chart.getBoundingClientRect();return [e.clientX-b.left,e.clientY-b.top]};
chart.addEventListener('wheel',e=>{e.preventDefault();$('#tip').hidden=true;zoomAt(Math.exp(limit(-e.deltaY,-300,300)*.0018),...local(e))},{passive:false});
chart.onpointerdown=e=>{
 if(e.button!==0)return;
 $('#tip').hidden=true;
 const p=local(e);fingers.set(e.pointerId,p);tap=fingers.size===1?{id:e.target.closest('[data-id]')?.dataset.id,p}:null;
 chart.setPointerCapture(e.pointerId)
};
chart.onpointermove=e=>{
 const [x,y]=local(e);
 if(!fingers.has(e.pointerId)){
  const id=e.target.closest('[data-id]')?.dataset.id,tip=$('#tip');tip.hidden=measuring||!id||e.pointerType==='touch';
  if(!tip.hidden){tip.textContent=id+'　'+byId[id].title;tip.style.left=Math.max(6,Math.min(x+12,stageW-tip.offsetWidth-8))+'px';tip.style.top=Math.max(5,y-53)+'px'}
  return
 }
 if(tap&&Math.hypot(x-tap.p[0],y-tap.p[1])>5)tap=null;
 const [a,b,c]=touchMid();fingers.set(e.pointerId,[x,y]);const [u,v,w]=touchMid();
 ox-=(u-a)/kpx;oy-=(v-b)/kpx;
 if(c>4&&w>4)zoomAt(w/c,u,v);else draw()
};
chart.onpointerleave=()=>$('#tip').hidden=true;
chart.onpointerup=e=>{fingers.delete(e.pointerId);if(tap&&measuring)measurePoint(...tap.p);else if(tap?.id){filterReset();go('map/'+tap.id)}tap=null};
chart.onpointercancel=e=>{tap=null;fingers.delete(e.pointerId)};
chart.onkeydown=e=>{const a={ArrowUp:[0,-55],ArrowDown:[0,55],ArrowLeft:[-55,0],ArrowRight:[55,0]}[e.key];if(a){e.preventDefault();ox+=a[0]/kpx;oy+=a[1]/kpx;draw()}else if('+-=0'.includes(e.key))action(e.key==='0'?'fit':e.key==='-' ? 0.7 : 1.42)};
$$('[data-zoom]').forEach(b=>b.onclick=()=>action(b.dataset.zoom));
$$('[data-layer]').forEach(b=>b.onclick=()=>{toggle('[data-layer]',q=>b===q);layer=b.dataset.layer;$('#plan').setAttribute('href',layer==='main'?cams.A01.img:layer==='trace'?trace:white);$('#ghost').disabled=layer==='trace';$('#ghost').onchange();boost()});
$('#labels').onchange=draw;
$('#ghost').onchange=()=>{$('#raw').toggleAttribute('hidden',layer==='trace'||!$('#ghost').checked);$('#mapNote').hidden=layer!=='trace'&&!$('#ghost').checked};
new ResizeObserver(resizeMap).observe(chart);

function makeRow(id,name,note,on,flag=''){
 return '<button class="row '+(on?'on ':'')+flag+'" data-item="'+id+'" '+(on?'aria-current="true"':'')+'><span class="code">'+id+'</span><span class="txt"><b>'+h(name)+'</b><small>'+h(note)+'</small></span><i class="dot" aria-hidden="true"></i></button>'
}
function reveal(zone){
 const parent=$(zone),el=parent.querySelector('.on'); if(!el)return;
 const a=parent.getBoundingClientRect(),b=el.getBoundingClientRect();
 if(b.top<a.top||b.bottom>a.bottom)parent.scrollTop+=(b.top+b.bottom-a.top-a.bottom)/2;
 if(b.left<a.left||b.right>a.right)parent.scrollLeft+=(b.left+b.right-a.left-a.right)/2;
}
const quickList={'SB13':'park','S4.04':'stand','S2.02':'hui','S7.T1':'tower','S1.02':'axis','S7.02':'east','S7.01':'mall','S7.P':'zodiac'};
const mapFilters=['#zone','#kind','#query'];
function filterReset(){mapFilters.forEach(s=>$(s).value='')}
function showRows(){
 const [z,k,q]=mapFilters.map(s=>$(s).value);
 const list=records.filter(r=>(!z||r.zone===z)&&(!k||r.kind===k)&&match([r.title,r.id,r.region,r.kind,r.refs,r.done].join(' '),q));
 t('#rowCount',list.length+' / '+records.length);
 html('#rows',list.map(r=>makeRow(r.id,r.title,r.region+' · '+r.kind,r.id===selected,r.kind==='待核'?'pending':'')).join('')||noRows);
 toggle('[data-preset]',b=>b.dataset.preset===(k==='待核'?'pending':!q&&!z&&!k?quickList[selected]:''))
}
const zones=new Map(records.map(r=>[r.zone,r.region]));
$('#zone').insertAdjacentHTML('beforeend',[...zones].sort(([a],[b])=>a.localeCompare(b)).map(([id,v])=>tag(id,id+' '+v)).join(''));
$('#kind').insertAdjacentHTML('beforeend',uniq(records.map(r=>r.kind)).map(v=>tag(v,v)).join(''));
mapFilters.forEach(sel=>$(sel).oninput=()=>{showRows();$('#rows').scrollTop=0;$('#rows').scrollLeft=0});
$('#rows').onclick=e=>{const id=e.target.closest('[data-item]')?.dataset.item;if(id)go('map/'+id)};
$$('[data-preset]').forEach(b=>b.onclick=()=>{
 const p=b.dataset.preset;filterReset();
 if(p==='pending'){$('#kind').value='待核';showRows();go('map/Q01')}
 else if(p==='all'){showRows();action('fit')}
 else {go('map/'+(Object.keys(quickList).find(k=>quickList[k]===p)||'S7.T1'));action('fit')}
});
const refTag=k=>{
 const e=photos[k]?.src||k;
 if(refs[e])return '<a class="refTag" href="#archive/'+e+'" title="'+h(refs[e].name+' · '+(photos[k]?.label||refs[e].region))+'">'+h(k)+'</a>';
 if(/^[0-9]+$/.test(k))return tab('https://www.openstreetmap.org/way/'+k,'way '+k,'refTag');
 return '<span class="linkNote">'+h(k)+'</span>'
};
const fmt=v=>Number.isFinite(v)?(+v.toFixed(2)).toString():'—';
const cell=(k,n)=>'<div><small>'+h(k)+'</small><b>'+h(n)+'</b></div>';
function detail(reset=true){
 const r=byId[selected],views=viewsFor(r);
 const head='<div class="eyebrow">'+r.id+'　'+h(r.region)+' / '+r.kind+'</div><h1 class="detailTitle">'+h(r.title)+'</h1><div class="evidence">'+h(r.evidence)+'</div>';
 const ready=located(r);
 if(reset||!views.includes(chosen))chosen=selected==='S7.T1'?'D02':views[0];
 const hero=chosen?'<button class="focusImg" data-view="'+chosen+'" title="点击看大图">'+preview(chosen,false,cams[chosen].w<cams[chosen].h?'vertical':'')+'<span class="over"><span>'+chosen+' · '+h(cams[chosen].n)+'</span><span>放大 ↗</span></span></button>':'';
 const strip=views.length>1?'<div class="filmstrip">'+views.map(k=>'<button data-film="'+k+'" class="'+(chosen===k?'on':'')+'" title="'+h(cams[k].n)+'">'+preview(k,true)+'<span>'+k+'</span></button>').join('')+'</div>':'';
 const related=views.filter(k=>pairs[k]), rel=related.includes(chosen)?chosen:related[0];
 const more=related.length&&!pairs[chosen]?'相关对照':'参考对照';
 const field=views.find(k=>k===chosen&&data.field.includes(k))||views.find(k=>data.field.includes(k));
 const acts='<div class="inlineActions">'+(ready?'<button data-locate>放大定位</button><a class="gl-link" href="三维浏览.html#'+h(selected)+'">三维查看 ↗</a>':'')+(field?'<a href="09_实地核对.html#'+field+'">实地核对 ↗</a>':'')+(rel?'<a href="#compare/'+rel+'">'+more+' '+rel+' ↗</a>':'')+(selected==='S7.01'||selected==='S7.02'?'<a href="09_实地核对.html#stores/'+(selected==='S7.01'?'E':'A')+'">分层店招 ↗</a>':'')+(selected==='S7.T1'?'<a href="05_核对/v08/林地_隐去局部树冠检查.png" target="_blank" rel="noopener">v08 山体 ↗</a>':'')+'</div>';
 const coordsBox=ready?'<div class="coords">'+cell('东向 X · m',fmt(r.xy[0]))+cell('北向 Y · m',fmt(r.xy[1]))+cell('地坪 Z · m',fmt(r.z))+'</div>':'';
 const meta=[r.levels,r.parts?r.parts+' 组成体块':'',r.path?'路径约 '+fmt(r.metres)+' m':''].filter(Boolean);
 const context=selected==='S7.T1'?'<p class="detailSec">校内商业街以南、大学生活动中心以北的假山。按使用者补充定位，塔顶再与和庐、图文楼航拍比对。</p>':'';
 const links=selected==='S7.T1'?'<div class="inlineActions"><a href="#map/S7.01">商业街</a><a href="#map/S4.01">活动中心</a><a href="#map/S7.T2">山体与踏步</a><a href="#compare/Y06">和庐视线 ↗</a></div>':'';
 const intro='<h3>'+(r.kind==='待核'?'当前记录':'模型内容')+'</h3>'+context+'<p>'+h(r.done)+'</p>'+(meta.length?'<p class="facts">'+h(meta.join(' · '))+'</p>':'')+links;
 const tail='<h3>估算与待核</h3><p>'+h(r.left)+'</p><h3>资料编号</h3><div class="refGroup">'+uniq(r.refs.trim().split(/[,\s]+/)).filter(Boolean).map(refTag).join('')+'</div>'+(ready?'<p class="linkNote">坐标为模型中的定位点。放大后可拖动地图，点击轮廓或地名换项。</p>':'');
 const keep=$('#detail').scrollTop;
 html('#detail',head+hero+strip+acts+coordsBox+intro+tail);
 $('#detail').scrollTop=reset?0:keep;
 const bar=$('.filmstrip');if(bar){const a=bar.querySelector('.on');bar.scrollLeft=a.offsetLeft-bar.offsetLeft-bar.clientWidth*.45}
}
$('#detail').onclick=e=>{
 const b=e.target.closest('button');if(!b)return;
 if(b.dataset.film){chosen=b.dataset.film;detail(false)}
 if(b.dataset.view)showLarge(b.dataset.view,viewsFor(byId[selected]));
 if(b.hasAttribute('data-locate')){action('focus');if(innerWidth<=819)$('#mapStage').scrollIntoView({block:'center'})}
};
function selectItem(id){
 if(Object.hasOwn(byId,id))selected=id;
 showRows();detail();draw();reveal('#rows');
 if(located(byId[selected])){
  const [x,y]=coords(byId[selected].xy);
  if(Math.abs(x-ox)*kpx>stageW*.5-47||Math.abs(y-oy)*kpx>stageH*.5-84){ox=x;oy=y;draw()}
 }
}
function pairRows(){
 const q=$('#pairQuery').value;
 const visible=pairKeys.filter(id=>(!$('#pointsOnly').checked||stats[id])&&match([id,cams[id].n,pairs[id].ref,pairs[id].note,pairs[id].how,refs[photos[pairs[id].ref].src]?.name].join(' '),q));
 html('#pairList',visible.map(id=>makeRow(id,cams[id].n,pairs[id].ref+' · '+pairs[id].how,id===pair,stats[id]?'measured':'')).join('')||noRows);
 $('#pairSelect').value=pair;
}
html('#pairSelect',pairKeys.map(k=>tag(k,k+' · '+cams[k].n+' / '+pairs[k].ref)).join(''));
$('#pairSelect').onchange=e=>go('compare/'+e.target.value);
$('#pairQuery').oninput=$('#pointsOnly').onchange=pairRows;
$('#pairList').onclick=e=>{const k=e.target.closest('[data-item]')?.dataset.item;if(k)go('compare/'+k)};
function overlay(id,model){
 const a=stats[id];if(!a||!pointOn)return '';
 const r=Math.max(a.w,a.h)/(marks[id].length>22?155:125);
 const fill=model?'#08795c':'#af3d18';
 return '<svg class="marks" viewBox="0 0 '+a.w+' '+a.h+'" preserveAspectRatio="xMidYMid meet" aria-hidden="true">'+marks[id].map((m,i)=>{
   const [x,y]=model?[m.x,m.y]:[m.u,m.v];
   const dx=x>a.w-r*4?-1.35*r:1.35*r,dy=y<r*3?r*1.9:-r*.62;
   return '<g data-pt="'+i+'"><circle cx="'+x+'" cy="'+y+'" r="'+r*.63+'" stroke="white" stroke-width="'+r*.2+'" fill="'+fill+'"/><text x="'+(x+dx)+'" y="'+(y+dy)+'" font-size="'+r*1.94+'" fill="'+fill+'" paint-order="stroke" stroke="white" stroke-width="'+r*.39+'" text-anchor="'+(dx<0?'end':'start')+'" font-weight="700">'+(i+1)+'</text></g>'
  }).join('')+'</svg>'
}
function isolateMark(i){
 detailPoint=+i;
 $$('.marks').forEach(svg=>{
  svg.toggleAttribute('data-active',detailPoint>=0);
  svg.querySelectorAll('[data-pt]').forEach(el=>el.classList.toggle('selected',+el.dataset.pt===detailPoint))
 });
 $$('[data-mark]').forEach(tr=>tr.classList.toggle('active',+tr.dataset.mark===detailPoint));
 if($('#focusPoint'))$('#focusPoint').value=String(detailPoint)
}
function compareImages(){
 const p=pairs[pair],photo=photos[p.ref],c=cams[pair],src=refs[photo.src];
 const original=tab(src.url,'出处 ↗');
 let reference;
 $('#pairOptions').hidden=false;$('#pairOptions [data-mode=slide]').disabled=false;
 if(photo.local)reference='<img class="comparisonImg" data-photo="'+h(p.ref)+'" alt="'+h(photo.label)+'" src="'+h(p.still||photo.local)+'">'+overlay(pair,false);
 else{
  mode='side';$('#pairOptions').hidden=true;$('#pairOptions [data-mode=slide]').disabled=true;
  const refMarks=overlay(pair,false);
  reference=refMarks?refMarks+'<div class="ghostTarget">仅示原图测点　'+tab(src.url,'查阅照片 ↗')+'</div>':'<div class="miss"><div>本页未附第三方照片<br>'+tab(src.url,'查看出处 ↗')+'</div></div>';
 }
 const rendering='<img class="comparisonImg" data-view="'+pair+'" alt="'+h(c.n)+'" src="'+h(c.img)+'">'+overlay(pair,true);
 const side=mode==='side';
 const left='<strong>参考 · '+p.ref+(p.still?' 帧 '+(p.frame??69):'')+'</strong>',right='<strong>'+c.edition+' 模型 · '+pair+'</strong>';
 const title=(a,b)=>'<div class="lab">'+a+b+'</div>';
 if(side){
  html('#juxtapose','<div class="sides"><div>'+title(left,original)+'<div class="frame">'+reference+'</div></div><div>'+title(right,tab(c.img,'原图 ↗'))+'<div class="frame">'+rendering+'</div></div></div>')
 }else{
  html('#juxtapose','<div class="sliderBox" style="width:'+Math.min(175,52*c.w/c.h)+'vh">'+title(left,right)+'<div class="frame" style="aspect-ratio:'+c.w+' / '+c.h+'">'+rendering+'<div class="clip">'+reference+'</div><div class="divider"></div><input type="range" value="'+line+'" min="0" max="100" aria-label="拖动分界线比较参考与模型"></div></div>');
  const move=()=>{$('.clip').style.clipPath='inset(0 '+(100-line)+'% 0 0)';$('.divider').style.left=line+'%'};
  move();$('.sliderBox input').oninput=e=>{line=+e.target.value;move()}
 }
 toggle('[data-mode]',b=>b.dataset.mode===mode);
 $('#togglePoints').hidden=!stats[pair];toggle('#togglePoints',()=>pointOn);isolateMark(detailPoint)
}

function compareShow(k){
 if(Object.hasOwn(pairs,k))pair=k;
 detailPoint=-1;
 const q=pairs[pair],ph=photos[q.ref],c=cams[pair],src=refs[ph.src],s=stats[pair];
 if(!s)$('#pointsOnly').checked=false;
 t('#pairEyebrow',c.edition+'　·　'+pair+' / '+q.how+'　·　'+(s?(s.validation?'本版留点复查':'含历史测点'):'定性对照'));t('#pairName',c.n);
 pairRows();reveal('#pairList');compareImages();
 const table=!s?'':'<div class="metrics">'+cell('参照点 / 另查',s.n+' / '+s.check.length)+cell('参照中位差',s.median+' px')+cell('参照均方根',s.rms+' px')+cell('中位差占图宽',s.median_perc+' %')+'</div>'+
 '<p class="quiet"><span style="color:#a84220">●  参考</span> 和 <span style="color:#08795c">●  模型</span> 的同号点对应。差值按参考原图 '+s.w+' × '+s.h+' 像素计算。上方统计只含参照点。另查点包含留出、构件、环缘及视线复核，均不等同于独立测量。</p>'+
 '<details><summary>展开 '+marks[pair].length+' 个点的坐标与偏差</summary><div class="compareTable"><table><thead><tr><th>序</th><th>点位</th><th>用途</th><th>参考 (u, v)</th><th>模型 (u, v)</th><th>相距 px</th></tr></thead><tbody>'+marks[pair].map((m,i)=>'<tr data-mark="'+i+'"><td>'+(i+1)+'</td><td>'+h(m.name)+'</td><td>'+m.tag+'</td><td>'+m.u+', '+m.v+'</td><td>'+m.x+', '+m.y+'</td><td>'+m.d+'</td></tr>').join('')+'</tbody></table></div></details>';
 const nouns=records.filter(r=>r.kind!=='道路'&&viewsFor(r).includes(pair)).slice(0,12);
 html('#annotation','<div class="checkText"><strong>核对记录　</strong>'+h(q.note)+'</div>'+table+'<p class="quiet">参考　'+tab(src.url,src.name+' ↗')+'　·　'+h(src.date)+'　·　'+h(ph.label)+'　·　'+ph.dimensions+'<br>模型　'+h(c.layer)+(c.method?'　·　'+h(c.method):'')+'　·　'+c.w+' × '+c.h+'　·　相机 '+c.baseW+' × '+c.baseH+' 的 '+c.pct+'%　·　'+(c.projection==='ORTHO'?'正交画幅 '+fmt(c.scale)+' m':'焦距 '+fmt(c.lens)+' mm')+'。'+(s?'测点是近似对应，不能换算成实地误差。':'选取接近的观察方向或相同构件，保留原画幅。滑动仅供观察，不代表已做几何配准。')+'</p>'+
 '<div class="refGroup"><button data-view="'+pair+'" class="refTag">放大模型 ↗</button><a class="refTag" href="#archive/'+ph.src+'">查看资料记录</a>'+(data.field.includes(pair)?'<a class="refTag" href="09_实地核对.html#'+pair+'">选本机照片对照 ↗</a>':'')+nouns.map(r=>'<a class="refTag" href="#map/'+r.id+'">'+h(r.title)+'</a>').join('')+'</div>');
 if(s){
  $('#annotation .metrics').insertAdjacentHTML('beforebegin','<select id="focusPoint" aria-label="单独显示一个点">'+tag(-1,'显示全部 '+marks[pair].length+' 个测点')+marks[pair].map((m,i)=>tag(i,(i+1)+' · '+m.name+' · '+m.d+' px')).join('')+'</select>');
  const choose=i=>{if(!pointOn){pointOn=true;compareImages()}isolateMark(i)};
  $('#focusPoint').onchange=e=>choose(e.target.value);
  $$('[data-mark]').forEach(tr=>tr.onclick=()=>{choose(tr.dataset.mark);$('#juxtapose').scrollIntoView({block:'center'})})
 }
 $('#comparison').scrollTop=0
}
$('#togglePoints').onclick=()=>{pointOn=!pointOn;compareImages()};
$$('[data-mode]').forEach(b=>b.onclick=()=>{mode=b.dataset.mode;compareImages()});
$('#comparison').onclick=e=>{
 const item=e.target.closest('[data-view],[data-photo]');if(!item)return;
 const {photo,view}=item.dataset;
 if(view)showLarge(view,pairKeys); else if(photo)showLarge(photo,[photo,pair])
};
document.addEventListener('error',e=>{
 const b=e.target;if(!(b instanceof HTMLImageElement))return;
 if(b.dataset.full){const img=b.dataset.full;delete b.dataset.full;b.src=img;return}
 if(!b.dataset.photo||!b.isConnected)return;
 const ph=photos[b.dataset.photo],url=refs[ph.src].url;
 if(pairs[pair]?.ref===b.dataset.photo&&pairs[pair].still){
  delete pairs[pair].still;delete pairs[pair].frame;b.src=ph.local;return
 }
 ph.local=null;
 if(b.closest('.sliderBox')){mode='side';compareImages();return}
 const panel=b.parentNode;
 b.remove();
 if(panel.querySelector('svg'))panel.insertAdjacentHTML('beforeend','<div class="ghostTarget">仅示原图测点　'+tab(url,'查阅照片 ↗')+'</div>');
 else panel.innerHTML='<div class="miss"><div>此副本没有研究用原图<br>'+tab(url,'查看出处 ↗')+'</div></div>';
 $('#pairOptions [data-mode=slide]').disabled=true
},true);
function themeTest(k){
 const n=cams[k].n;
 switch(theme){
 case '现场':return data.field.includes(k);
 case '对位':return !!stats[k]?.validation;
 case '东段':return k.startsWith('Q')||['S07','S08','S16','S17'].includes(k);
 case '精修':return k.startsWith('S')||k.startsWith('Q')||k.startsWith('K')||['E02','E03','J06','E04','Y09','Y10','B08'].includes(k);
 case '对照':return !!pairs[k];
 case '全校':return /^(A|C|E24|X11)/.test(k);
 case '塔':return /水塔|林地|塔冠/.test(n)||['B01','E01','Y12'].includes(k);
 case '核心':return /图文|中庭|装饰灯|门柱|南门|号门正面|教学|中轴|明德|至善|校徽|一教|二教|英庐|群庐|萃庐|荟庐|学院|法庭/.test(n);
 case '运动':return k.startsWith('W')||/球场|八道|体育|文体|田径|看台|活动中心|礼堂|跑道/.test(n);
 case '生活':return /宿舍|庐|商|林荫|医院|食堂|公寓|新民|钟|生肖/.test(n);
 case '湖':return /湖|折桥|罗盘|石拱/.test(n);
 case '北区':return ['P34','P35','P36','P37'].includes(k)||/北区|问鼎|文化|三教|第三|中至|工商|实训|教学区与|环岛/.test(n);
 default:return true
 }
}
let galleryItems=[];
function gallery(){
 galleryItems=camKeys.filter(k=>k.startsWith($('#camArea').value)&&themeTest(k)&&match(k+' '+cams[k].n+' '+cams[k].source,$('#camQuery').value));
 t('#camCount',galleryItems.length+' / '+camKeys.length);
 html('#gallery',galleryItems.map(k=>{
 const c=cams[k];return '<button class="tile" data-view="'+k+'">'+preview(k,true,c.h>c.w?'tall':'')+(pairs[k]?'<span class="badge">'+c.edition+' · '+(stats[k]?'测点':'对照')+'</span>':'')+'<span class="legend"><span class="code">'+k+'</span><span>'+h(c.n)+'</span></span></button>'
 }).join('')||noRows);toggle('[data-theme]',b=>b.dataset.theme===theme);
}
$$('[data-theme]').forEach(b=>b.onclick=()=>{theme=b.dataset.theme;if(!theme){$('#camArea').value='';$('#camQuery').value=''}gallery()});
$('#camArea').onchange=$('#camQuery').oninput=gallery;
$('#gallery').onclick=e=>{const k=e.target.closest('[data-view]')?.dataset.view;if(k)showLarge(k,galleryItems)};
const dialog=$('#viewer');
function showLarge(k,lineup,old=false){
 current=k;viewQueue=lineup;
 const pos=lineup.indexOf(k),active=cams[k],c=old&&active?.previous?{...active,...active.previous}:active,ph=photos[k],url=c?.img||(currentPage==='compare'&&pairs[pair]?.ref===k&&pairs[pair]?.still)||ph.local,info=k+'　'+(c?.n||ph.label)+(c?'　·　'+c.edition:'');
 const flip=$('#flipVersion');
 flip.hidden=!active?.previous;
 flip.classList.toggle('on',old);flip.textContent=old?'回到 '+active.edition:'看 '+(active?.previous?.edition||'旧版')+(active?.previous?.moved?' 旧机位':'');
 flip.onclick=()=>showLarge(k,lineup,!old);
 t('#shotInfo',info);
 $('#large').classList.remove('native');$('#large').alt=info;$('#large').src=url;
 $('#original').href=url;$('#toPair').hidden=!pairs[k]||old;
 t('#viewFoot',(pos+1)+' / '+lineup.length+'　·　'+(c?c.w+' × '+c.h+'　'+(c.projection==='ORTHO'?'正交 '+fmt(c.scale)+' m':fmt(c.lens)+' mm')+'　·　'+c.p.map(fmt).join(', ')+' m'+(c.method?'　·　'+c.method:''):ph.dimensions+'　·　'+refs[ph.src].name)+'　·　点击缩放　← → 翻页　Esc 关闭');
 $$('.arr').forEach(e=>e.hidden=lineup.length<2);
 if(!dialog.open)dialog.showModal();
 const fld=$('#toField');fld.hidden=!data.field.includes(k)||old;if(!fld.hidden)fld.href='09_实地核对.html#'+k;
 $('#viewCanvas').scrollTo(0,0)
}
function step(n){showLarge(viewQueue[(viewQueue.indexOf(current)+n+viewQueue.length)%viewQueue.length],viewQueue)}
$('.prev').onclick=()=>step(-1);$('.next').onclick=()=>step(1);
$('#large').onclick=e=>{
 const b=e.target,box=b.getBoundingClientRect(),u=(e.clientX-box.left)/box.width,v=(e.clientY-box.top)/box.height;
 const a=$('#viewCanvas');b.classList.toggle('native');
 if(b.classList.contains('native')){a.scrollTo(b.clientWidth*u-a.clientWidth/2,b.clientHeight*v-a.clientHeight/2)}else a.scrollTo(0,0)
};
dialog.onkeydown=e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();step(e.key==='ArrowLeft'?-1:1)}};
$('#closeView').onclick=()=>dialog.close();
$('#toPair').onclick=()=>{dialog.close();go('compare/'+current)};
let gesture;
$('#viewCanvas').onpointerdown=e=>gesture=[e.clientX,e.clientY];
$('#viewCanvas').onpointerup=e=>{if(!gesture||e.pointerType!=='touch'||$('#large').classList.contains('native'))return;const d=e.clientX-gesture[0];if(Math.abs(d)>60&&Math.abs(e.clientY-gesture[1])<50)step(d>0?-1:1);gesture=null};
html('#editionList',editions.map(v=>'<a class="edition '+(v.id==='v09'?'active':'')+'" href="'+h(v.path)+'" title="SHA256 · '+v.sha+'"><span class="code">'+v.id+(v.id==='v09'?' / 主工程':'')+'</span><h3>'+v.title+'</h3><p>'+v.objects.toLocaleString('zh-CN')+' 对象　'+v.cams+' 机位</p><div>'+v.size+' MB　.blend ↗</div></a>').join(''));
function sourceList(){
 const q=$('#refQuery').value;
 html('#refList',Object.entries(refs).filter(([k,v])=>match([k,v.name,v.date,v.region,v.note,...Object.keys(photos).filter(pk=>photos[pk].src===k)].join(' '),q)).map(([k,v])=>{
  const images=Object.keys(photos).filter(pk=>photos[pk].src===k);
  const scenes=pairKeys.filter(p=>photos[pairs[p].ref].src===k);
  return '<div class="source" id="ref-'+k+'"><span class="code">'+k+'</span><time>'+h(v.date)+'</time><div class="summary"><b>'+h(v.name)+'</b><p>'+h(v.region)+' · '+h(v.note)+'</p>'+(scenes.length?'<div class="refGroup">'+scenes.map(p=>'<a class="refTag" href="#compare/'+p+'">'+p+' '+h(cams[p].n)+'</a>').join('')+'</div>':'')+'</div><div class="link">'+tab(v.url,k.startsWith('U')?'项目记录 ↗':'查阅来源 ↗')+(images.length?'<p>'+images.length+' 张图</p>':'')+'</div></div>'
 }).join('')||noRows)
}
$('#refQuery').oninput=sourceList;
function navigate(){
 if(dialog.open)dialog.close();
 const [name,id]=location.hash.slice(1).split('/'),page=['map','compare','views','archive'].includes(name)?name:'map';
 const prev=currentPage;currentPage=page;
 $$('.page').forEach(b=>b.hidden=b.id!==page);
 $$('[data-page]').forEach(b=>{if(b.dataset.page===page)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});
 if(page==='map'){
  if(prev&&prev!=='map'&&id)filterReset();
  resizeMap();selectItem(id);
  if(prev!==page&&innerWidth<=819)window.scrollTo(0,0)
 }
 if(page==='compare'){
  if(prev!==page&&id)$('#pairQuery').value='';
  $('#pairOptions [data-mode=slide]').disabled=false;compareShow(id);
 }
 if(page==='views'){
  if(!$('#gallery').children.length)gallery();
  if(Object.hasOwn(cams,id))showLarge(id,camKeys.filter(v=>v[0]===id[0]));
 }
 if(page==='archive'){
  $('#refQuery').value=Object.hasOwn(refs,id)?id:'';sourceList();
  if(Object.hasOwn(refs,id))requestAnimationFrame(()=>$('#ref-'+id)?.scrollIntoView({block:'center'}));
  else $('#archive').scrollTop=0
 }
 if(page!=='map'&&innerWidth<=819)window.scrollTo(0,0)
}
window.addEventListener('hashchange',navigate);baseMap();navigate();
})();


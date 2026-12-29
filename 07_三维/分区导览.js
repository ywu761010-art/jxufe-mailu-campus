/* 分区导览沿用原机位和设定的视图层。平面图仅作模型定位，无实地导航含义。 */
'use strict';
window.createMailuTour=function(frames,jump,version){
 const dataset=window.MAILU_TOURS;
 if(!dataset||dataset.tag!==version)throw new Error('导览与场景版本不一致，请检查文件。');
 const {sections,city}=dataset;
 const $=id=>document.getElementById(id),picker=$('tourPick'),box=$('tourPlayer'),
       queue=$('tourStep'),prev=$('tourPrev'),next=$('tourNext'),peek=$('tourMap'),
       plan=$('tourPlan'),paper=$('tourPaper'),label=$('tourCount'),exit=$('tourExit');
 let group='',j=0,marks=[],opened=false,cache=null;
 const add=(host,name,key)=>host.appendChild(new Option(name,key));
 const options=Object.entries(sections);
 picker.options[0].textContent='分区导览 · '+options.length+' 组';
 for(const [id,g] of options){
  if(!g.ids.every(k=>Object.hasOwn(frames,k)))throw Error('分区导览中有未对应的视角。');
  add(picker,g.title+'　'+g.ids.length+' 镜',id)
 }
 const choose=i=>{if(group)jump('tour/'+group+'/'+(1+i))};
 function clear(){
  if(!group)return;
  group='';box.hidden=plan.hidden=true;picker.value='';opened=false;marks=[];
  document.body.classList.remove('onTour');peek.setAttribute('aria-expanded','false');
 }
 function resolve(key){
  const q=/^tour\/([a-z]+)\/(\d{1,3})$/.exec(key);
  if(!q||!Object.hasOwn(sections,q[1])){clear();return null}
  const name=q[1],s=sections[name],i=Number(q[2])-1;
  if(!s.ids[i]){clear();return null}
  if(group!==name){
   queue.replaceChildren();
   s.ids.forEach((k,n)=>add(queue,k+'　'+frames[k].n.split(' · ').at(-1),n));
   picker.value=name;group=name;
  }
  document.body.classList.add('onTour');box.hidden=false;
  j=i;
  queue.value=j;queue.title=frames[s.ids[j]].n;
  label.textContent=(j+1)+' / '+s.ids.length+'　'+s.title;
  prev.title=(!j?'末镜':'上一镜')+' · '+frames[s.ids[(j+s.ids.length-1)%s.ids.length]].n;
  next.title=(j===s.ids.length-1?'首镜':'下一镜')+' · '+frames[s.ids[(j+1)%s.ids.length]].n;
  box.style.setProperty('--progress',(j+1)*100/s.ids.length+'%');
  cache=null;
  return {id:s.ids[j],title:s.title,note:s.note,index:j,total:s.ids.length}
 }
 function relative(offset){
  if(!group)return false;
  const n=sections[group].ids.length;choose((j+offset+n)%n);return true
 }
 picker.onchange=()=>{
  if(picker.value)jump('tour/'+picker.value+'/1');
  else if(group)jump('cam/'+sections[group].ids[j])
 };
 queue.onchange=()=>choose(Number(queue.value));
 prev.onclick=()=>relative(-1);next.onclick=()=>relative(1);
 exit.onclick=()=>{jump('cam/'+sections[group].ids[j]);picker.focus({preventScroll:true})};
 peek.onclick=()=>{
  opened=!opened;plan.hidden=!opened;peek.setAttribute('aria-expanded',String(opened));
  if(opened&&coords)draw(...coords,true)
 };
 // 写入一次底图。移动或转头时保留底图，按视点重画方向箭头。
 const ctx=paper.getContext('2d'),under=document.createElement('canvas');
 const W=248,H=156;under.width=paper.width=W*2;under.height=paper.height=H*2;
 const base=under.getContext('2d');
 const project=(p,v)=>[(p[0]-v.cx)*v.s+W/2,(v.cy-p[1])*v.s+H/2];
 const mapAt=(x,y,scale)=>{
  const view={cx:x,cy:y,s:scale};
  base.setTransform(2,0,0,2,0,0);
  base.fillStyle='#e4e3d9';base.fillRect(0,0,W,H);
  function path(r,fill,line,width){
   base.beginPath();let i=0;
   for(const p of r){const [x,y]=project(p,view);if(i++)base.lineTo(x,y);else base.moveTo(x,y)}
   if(fill){base.closePath();base.fillStyle=fill;base.fill()}
   if(line){base.strokeStyle=line;base.lineWidth=width;base.stroke()}
  }
  for(const r of city.land)path(r,'#dce6cf','#98ab94',.95);
  base.lineJoin=base.lineCap='round';
  for(const [r,w]of city.roads)path(r,'','#fdfdf7',Math.max(1,w*scale));
  for(const r of city.lakes)path(r,'#8fc2bd','#639e9b',.7);
  for(const r of city.blocks)path(r,'#aab1a7','#778379',.61);
  marks=[];
  sections[group].ids.forEach((k,i)=>{
   const frame=frames[k],p=frame.p;
   if(i===j||frame.flat||p[2]>45)return;
   const [a,b]=project(p,view);
   if(a<4||b<4||a>W-4||b>H-4||Math.hypot(a-W/2,b-H/2)<8)return;
   marks.push([a,b,i]);
   base.beginPath();base.arc(a,b,3,0,2*Math.PI);
   base.fillStyle='#155747';base.fill();base.strokeStyle='#fff';base.lineWidth=1.15;base.stroke();
  });
  base.fillStyle='#fffef7df';base.fillRect(6,H-22,75,16);base.fillRect(W-24,5,18,33);
  const m=scale>1.75?20:scale>.91?30:scale>.44?40:80;
  base.fillStyle='#214039';base.font='600 9px sans-serif';
  base.fillRect(11,H-14,m*scale,2);base.fillText(m+' m',14+m*scale,H-11);
  base.fillText('N',W-18.7,16);
  base.beginPath();base.moveTo(W-15,19);base.lineTo(W-20,33);base.lineTo(W-15,30);base.lineTo(W-10,33);base.closePath();base.fill();
  cache=view
 };
 let coords=null;
 function draw(p,heading,ortho,force=false){
  if(!group)return;
  coords=[p,heading,ortho];
  if(!opened)return;
  const s=ortho ? .292 : p[2]>35 ? .427 : p[2]>23 ? .908 : 1.193;
  if(force||!cache||s!==cache.s||Math.abs(cache.cx-p[0])*s>56||Math.abs(cache.cy-p[1])*s>34)mapAt(p[0],p[1],s);
  const [x,y]=project(p,cache);
  paper.dataset.heading=heading.toFixed(2);paper.dataset.pins=marks.length;
  ctx.setTransform(1,0,0,1,0,0);ctx.drawImage(under,0,0);
  ctx.setTransform(2,0,0,2,2*x,2*y);
  ctx.rotate(-heading*Math.PI/180);
  ctx.fillStyle='#c2662e38';ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,31,-2.08,-1.06);ctx.fill();
  ctx.beginPath();ctx.moveTo(0,-13);ctx.lineTo(7.4,7);ctx.lineTo(0,4);ctx.lineTo(-7.4,7);ctx.closePath();
  ctx.fillStyle='#ba4c22';ctx.fill();ctx.lineWidth=1.6;ctx.strokeStyle='#fff';ctx.stroke();
 }
 function closest(e){
  const r=paper.getBoundingClientRect(),x=(e.clientX-r.left)*W/r.width,y=(e.clientY-r.top)*H/r.height;
  let found=-1,limit=Math.max(11,W*10/r.width);
  for(const [a,b,i]of marks){const d=Math.hypot(a-x,b-y);if(d<limit){limit=d;found=i}}
  return found
 }
 paper.onclick=e=>{const i=closest(e);if(i>=0)choose(i)};
 paper.onpointermove=e=>{
  const i=closest(e);paper.style.cursor=i<0?'default':'pointer';
  paper.title=i<0?'图上为模型中的相机位置，北向上':frames[sections[group].ids[i]].n
 };
 return {resolve,relative,draw}
};

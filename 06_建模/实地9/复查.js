'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const elm=(t,p,text,cls)=>{const n=document.createElement(t);if(text!=null)n.textContent=text;if(cls)n.className=cls;if(p)p.appendChild(n);return n};
const put=(s,v)=>$(s).textContent=v,link=(p,t,url)=>{const a=elm('a',p,t);a.href=url;return a};
function button(p,t,fn,cls){const b=elm('button',p,t,cls);b.onclick=fn;return b}
const toggle=(n,on)=>{n.classList.toggle('on',on);n.setAttribute('aria-pressed',String(on))};
const groups=data.groups,V=data.views,F=data.ref,letters=Object.keys(groups),keys=data.order;
const shots={'A':'S16','B':'S17','C':'S12','D':'S13','E':'S14','F':'S15'},shopLabel={A:'东段南翼',B:'东段北翼',C:'西段南排 · 钟楼至中桥',D:'西段北排 · 钟楼至中桥',E:'西段南排 · 中桥至一食堂',F:'西段北排 · 中桥至一食堂'};
const pic=(k,old=false)=>data.portable?(old?data.old:data.pics)[k]:'04_预览/v09/'+(old?'对照/':'')+k+'.jpg';
const valid=(q,k)=>Object.hasOwn(q,k);
let frame='P31',mode='now',tab='view',row='E',custom=null,ref='',refGood=false;
const go=hash=>{if(location.hash==='#'+hash)show();else location.hash=hash};
const local=()=>!data.portable&&!data.pack;
const cameraJump=k=>{const a=$('#go3');a.hidden=data.portable;if(!data.portable)a.href='三维浏览.html#'+k;else a.removeAttribute('href')};
const exRef=(p,u,txt)=>{const a=link(p,txt,u);a.target='_blank';a.rel='noopener noreferrer';return a};
function expand(url,descr){if(!url)return;const t=$('#big');t.src=url;t.alt=descr;t.classList.remove('full');$('#zoomed').showModal()}
$('#closeZoom').onclick=()=>$('#zoomed').close();
$('#big').onclick=e=>e.target.classList.toggle('full');
$('#zoomed').onclose=()=>$('#big').removeAttribute('src');
$('#mainImg').onclick=$('#magnify').onclick=()=>expand(pic(frame),V[frame].title);
$('#refImg').onclick=()=>{if(refGood)expand($('#refImg').src,ref)};
$('#wipe').oninput=e=>$('#model').style.setProperty('--pos',e.target.value+'%');
function choose(n){mode=n==='wipe'&&!V[frame].old?'now':n;
 $('#stage').className=mode==='side'?'side':mode==='wipe'?'split':'';
 $$('#modes [data-mode]').forEach(b=>{toggle(b,b.dataset.mode===mode);b.disabled=b.dataset.mode==='wipe'&&!V[frame].old});
 if(mode==='wipe')$('#oldImg').src=pic(frame,true);else $('#oldImg').removeAttribute('src');
 if(mode==='side')loadRef();
 put('#caption',frame+' · '+V[frame].title+(mode==='wipe'?'　左为 v08，右为 v09':mode==='side'?'　位置与方向近似':''));
}
$$('[data-mode]').forEach(b=>b.onclick=()=>choose(b.dataset.mode));
function resetCustom(){if(custom)URL.revokeObjectURL(custom);custom=null;$('#file').value=''}
$('#file').onchange=()=>{
 const f=$('#file').files[0];if(!f)return;
 if(!/^image\/(png|jpeg|webp|gif|avif)$/.test(f.type)){alert('请选择常见照片格式');return}
 resetCustom();custom=URL.createObjectURL(f);choose('side')
};
function selectRef(k){
 ref=k;const r=F[k];put('#refSummary',(r.date||'时间未标')+' · '+r.text);
 const a=$('#openRef');a.hidden=!r.url;if(r.url)a.href=r.url;else a.removeAttribute('href');
 put('#refShow',local()&&r.src?'并排查看':'查看说明');
 if(mode==='side')loadRef()
}
$('#refPick').onchange=e=>{resetCustom();selectRef(e.target.value)};
$('#refShow').onclick=()=>{resetCustom();choose('side')};
let issue=0;
function loadRef(){
 const r=F[ref],img=$('#refImg'),empty=$('#noRef'),serial=++issue;
 refGood=false;empty.hidden=false;empty.replaceChildren();img.hidden=true;
 const still=data.gif[frame];
 const useStill=local()&&still?.[0]===ref&&!custom;
 const file=custom||(local()?(useStill?'00_资料/参考/定帧/'+ref+'_'+String(still[1]).padStart(3,'0')+'.png':r.src):'');
 put('#refTag',custom?'自选照片 · 仅在本机查看':ref+' · '+r.date+(useStill?' · 第 '+still[1]+' 帧':''));
 function fallback(){
    if(serial!==issue)return;
    img.hidden=true;empty.hidden=false;empty.replaceChildren();
    elm('h3',empty,custom?'本机照片读取失败':r.title);
    elm('p',empty,custom?'请改用 JPG 或 PNG。':r.text);
    if(!custom&&r.url)exRef(empty,r.url,'查看原始资料 ↗');
    if(!custom)elm('p',empty,(r.src?'发布包仅提供来源链接。':'此条为定位或文字依据。')+'可选本机照片并排看。')
 }
 if(!file){img.onload=null;img.onerror=null;img.removeAttribute('src');fallback();return}
 img.alt=custom?'本机照片':r.title;
 img.onload=()=>{if(serial!==issue)return;refGood=true;img.hidden=false;empty.hidden=true};
 img.onerror=()=>{if(serial!==issue)return;if(useStill){img.onerror=fallback;img.src=r.src}else fallback()};img.src=file
}
const chips={};
for(const [k,g] of Object.entries(groups)){const b=button($('#areas'),g.name,()=>go(g.ids[0]));chips[k]=b}
function reveal(track,b){if(!b)return;const box=b.getBoundingClientRect(),r=track.getBoundingClientRect();if(box.left<r.left||box.right>r.right)track.scrollLeft+=box.left-r.left-r.width/2+box.width/2}
// 使用同一观察方法提取字心周边。照片不写入页面或本地记录。
const marksByRef={},confirmedPictures=new Set();
function drawLetters(image,ref){
 const model=ref==='v08'||ref==='v09';
 for(const [canvas,p]of marksByRef[ref]){
  const {模型图宽:w,模型图高:h}=p;
  const [width,height]=model?[w,h]:p.参考图幅.split('×').map(Number);
  const [u,v,fu,fv,box]=model?[p.模型字心X,p.模型字心Y,w/2,h/2,p.模型裁幅px]:[p.字心X,p.字心Y,p.旗心X,p.旗心Y,p.裁幅px];
  const paint=canvas.getContext('2d');
  paint.resetTransform();paint.clearRect(0,0,canvas.width,canvas.height);
  paint.translate(canvas.width/2,canvas.height/2);
  paint.rotate(Math.PI/2-Math.atan2(fv-v,fu-u));
  paint.scale(canvas.width/box,canvas.height/box);
  paint.drawImage(image,-u,-v,width,height);canvas.hidden=false;canvas.nextElementSibling.hidden=true
 }
 if(!model)confirmedPictures.add(ref)
}
async function readLetterURL(ref,url){
 const im=new Image();im.src=url;await im.decode();drawLetters(im,ref)
}
function letterStatus(msg=''){
 const todo=['P21_08','P21_09'].filter(k=>!confirmedPictures.has(k));
 put('#wordStatus',msg+(todo.length?'未载入 '+todo.join('、')+'。原图由本机选择，按资料索引匹配，替换压缩版或其他照片请使用上方“参考并看”。':'原图已载入 · 只在本次查看时显示。'));
 $('#letters').dataset.verified=String(confirmedPictures.size)
}
$('#wordFile').onchange=async e=>{
 let fail=0;
 for(const f of Array.from(e.target.files||[])){
  if(f.size>12e6||!globalThis.crypto?.subtle){fail++;continue}
  try{
   const sum=new Uint8Array(await crypto.subtle.digest('SHA-256',await f.arrayBuffer()));
   const id=Array.from(sum,m=>m.toString(16).padStart(2,'0')).join('');
   const key=Object.keys(data.words.hashes).find(k=>data.words.hashes[k].toLowerCase()===id);
   if(!key){fail++;continue}
   const url=URL.createObjectURL(f);try{await readLetterURL(key,url)}finally{URL.revokeObjectURL(url)}
  }catch{fail++}
 }
 e.target.value='';letterStatus(fail?fail+' 张文件无法匹配。':'')
};
function renderWords(show){
 $('#letters').hidden=!show;
 if(!show||$('#letterGrid').children.length)return;
 $('#wordSource').href=F.P21_09.url;
 for(const side of ['西','东']){
    const col=elm('section',$('#letterGrid'),null,'letterCol'),sites=data.words.sites.filter(q=>q.侧===side);
    elm('b',col,side+'侧');for(const p of sites)elm('b',col,p.字);
    for(const [version,caption]of [['v08','旧版'],['v09','本版'],['photo','航拍']]){
      elm('span',col,caption);
      for(const p of sites){
        const key=version==='photo'?p.参考:version;
        const cell=elm('div',col),canvas=elm('canvas',cell);canvas.width=canvas.height=224;
        canvas.hidden=true;canvas.setAttribute('role','img');canvas.setAttribute('aria-label',key+' · '+p.字);
        cell.title=key+' · '+p.字+' · 字心至旗心朝下';
        elm('small',cell,key);
        (marksByRef[key]??=[]).push([canvas,p])
      }
    }
 }
 const reads=['v08','v09'].map(k=>readLetterURL(k,pic('T02',k==='v08')));
 if(local())for(const k of ['P21_08','P21_09'])reads.push(readLetterURL(k,F[k].src));
 Promise.allSettled(reads).then(()=>letterStatus())
}

function renderFrame(k){
 const v=V[k],g=groups[v.g];if(k!==frame){resetCustom();$('#estimate').open=false}
 frame=k;document.title=v.title+' · 麦庐园 v09';
 cameraJump(v.jump);for(const [a,b]of Object.entries(chips))toggle(b,a===v.g);
 reveal($('#areas'),chips[v.g]);
 const idx=g.ids.indexOf(k),first=v.ids[0];
 put('#heading',v.title);put('#summary',g.done);put('#code',k+'　/　'+g.name);
 put('#sourceClass',v.old?'可对照 v08':'v09 · '+(v.mode==='ORTHO'?'正交':'透视'));
 put('#remark',v.remark);put('#limits',g.tbd);put('#hint','建议拍法　'+g.shoot);
 put('#counter',(idx+1)+' / '+g.ids.length);$('#mainImg').src=pic(k);$('#mainImg').alt=v.title;
 $('#refPick').replaceChildren();for(const id of v.ids){
  const item=elm('option',$('#refPick'),id+' · '+F[id].title);item.value=id
 }
 selectRef(first);choose(mode);$('#toList').onclick=()=>go('list/'+v.g);
 const film=$('#film');
 if(film.dataset.for!==v.g){film.dataset.for=v.g;film.replaceChildren();
  for(const id of g.ids){
   const b=button(film,'',()=>go(id));b.dataset.key=id;b.title=V[id].title;b.setAttribute('aria-label',id+' '+b.title);
   const image=elm('img',b);image.alt='';image.loading='lazy';image.src=pic(id);elm('span',b,id)
  }}
 for(const a of film.children)toggle(a,a.dataset.key===k);
 reveal(film,film.querySelector('.on'));renderWords(v.g==='T')
}
function turn(d){const a=groups[V[frame].g].ids;go(a[(a.indexOf(frame)+a.length+d)%a.length])}
$('#prev').onclick=()=>turn(-1);$('#next').onclick=()=>turn(1);
document.addEventListener('keydown',e=>{
 if(tab!=='view'||$('#zoomed').open||e.target.closest('input,textarea,select,[contenteditable]')||e.ctrlKey||e.altKey||e.metaKey)return;
 if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();turn(e.key==='ArrowLeft'?-1:1)}
});
const selectors={};
for(const c of ['A','B','C','D','E','F','all','loose']){
 selectors[c]=button($('#rows'),c==='all'?'全部':c==='loose'?'未落位':c+' 排',()=>{ $('#findShop').value='';$('#missing').checked=false;go('stores/'+c)})
}
const byID=Object.fromEntries(data.shops.map(s=>[s.牌号,s]));
let face='',chosen='';
const faceName=k=>({ZA:'东段广场面',ZC:'西段广场面',ZB:'内街竖招'}[k]||'街巷面');
const editHash=hash=>{try{history.replaceState(null,'',location.href.split('#')[0]+'#'+hash)}catch{if(location.hash!=='#'+hash)location.hash=hash}};
const shopTarget=id=>'stores/'+id[0]+'/'+id;
const marked=()=>Object.keys(byID).filter(k=>log[k]?.text?.trim());
function setMark(id){
 const s=byID[id];chosen=id;
 $('#chosen').hidden=!s;
 for(const n of $$('#signMarks button'))toggle(n,n.dataset.id===id);
 for(const n of $$('#shopGrid article'))n.classList.toggle('selected',!!s&&n.dataset.id===id);
 if(!s)return;
 put('#pickLabel',s.牌号+'　/　'+s.层位+' · '+s.识读);
 put('#pickName',s.可读内容||'空牌待拍');put('#pickWhy',s.说明);
 const refs=$('#pickRefs');refs.replaceChildren();
 if(!data.portable)link(refs,'三维近看 ↗','三维浏览.html#sign-'+id);
 for(const key of s.资料ID.split(' ')){
   const a=F[key];if(!a)continue;
   const t=key+' '+a.date;if(a.url)exRef(refs,a.url,t);else elm('span',refs,t)
 }
 const note=$('#shopNote');
 note.value=log[id]?.text||'';put('#shopStatus',writable?'仅在当前浏览器记录':'请及时导出');
 note.oninput=()=>{
  if(note.value.trim())log[id]={text:note.value};else delete log[id];
  tally(true);put('#shopStatus',writable?(note.value.trim()?'已在本机记录':'备注已清空'):'请及时导出');
  for(const el of $$('[data-sign]'))if(el.dataset.sign===id)el.classList.toggle('hasNote',!!log[id]);
 };
 const pick=$('#signMarks .on');
 if(pick)requestAnimationFrame(()=>reveal($('#scrollSigns'),pick));
}
$('#noteList').onclick=()=>go('list/shops');
$('#rects').onchange=()=>{$('#signMarks').hidden=!$('#rects').checked};
function renderFace(key){
 face=key;
 const base=shots[row],cols=[base];
 if('AB'.includes(row))cols.push('ZA');
 if('CD'.includes(row))cols.push('ZC');
 if(row==='B')cols.push('ZB');
 const bar=$('#faces');bar.replaceChildren();
 for(const code of cols){
  const b=button(bar,faceName(code),()=>{
   if(chosen)editHash('stores/'+row);
   chosen='';renderFace(code)
  });toggle(b,code===key)
 }
 const img=$('#storeImg'),big=()=>expand(pic(key),img.alt);
 img.src=pic(key);img.alt=key===base?shopLabel[row]:faceName(key);img.onclick=big;
 $('#projection').classList.toggle('compact',key==='ZB');
 put('#rowText',row+' 排　'+shopLabel[row]);
 put('#rowView',key===base?'核对立面 ↗':'放大立面 ↗');$('#rowView').onclick=key===base?()=>go(key):big;
 const mb=$('#signMarks');mb.replaceChildren();
 for(const [id,[code,x,y,r,b]]of Object.entries(data.plates)){
   const s=byID[id];
   if(code!==key||($('#missing').checked&&s.可读内容))continue;
   const a=button(mb,'',()=>{
    if(row!==id[0]){go(shopTarget(id));return}
    editHash(shopTarget(id));setMark(id);
    if($('#chosen').getBoundingClientRect().bottom>innerHeight&&innerHeight>450)
     $('#elev').scrollIntoView({block:'start'})
   },s.可读内容?'known':'unknown');
   a.dataset.id=id;a.dataset.sign=id;a.title=id+' · '+(s.可读内容||'空牌待拍');
   a.setAttribute('aria-label',a.title);a.classList.toggle('hasNote',!!log[id]);
   Object.assign(a.style,{left:x*100+'%',top:y*100+'%',width:(r-x)*100+'%',height:(b-y)*100+'%'});
 }
 put('#faceHint',key+'　'+mb.children.length+' 块 · 点框记店名，橙色虚线待拍。'+(key==='ZA'||key==='ZC'?'广场面含对排。':'')+'可横向滑动');
 $('#scrollSigns').scrollLeft=0;
 setMark(valid(data.plates,chosen)&&data.plates[chosen][0]===key?chosen:'')
}
function renderShop(){
 const term=$('#findShop').value.trim().toLowerCase(),isLoose=row==='loose',isAll=!!term||row==='all';
 for(const [c,n]of Object.entries(selectors))toggle(n,c===(term?'all':row));
 const active=!isAll&&!isLoose,pose=shots[row];
 $('#elev').hidden=!active;cameraJump(active?pose:'S7.01');
 if(active)renderFace(face||pose);
 const grid=$('#shopGrid');grid.replaceChildren();
 for(const s of [...data.shops,...data.loose]){
   const id=s.牌号,letter=id?.[0],txt=id?s.可读内容:s.读到的店名,reason=id?s.说明:s.未落位原因,ref=s.资料ID;
   if(term?![id||'',txt,ref,id?shopLabel[letter]:'未落位'].join(' ').toLowerCase().includes(term):isLoose?id:id?row!=='all'&&row!==letter:row!=='all')continue;
   if($('#missing').checked&&id&&txt)continue;
   const n=elm('article',grid,null,'signcard'+(txt?'':' blank')),head=elm('div',n,null,'idline');
   if(id){n.dataset.id=id;n.classList.toggle('selected',id===chosen);head.dataset.sign=id;head.classList.toggle('hasNote',!!log[id])}
   elm('span',head,id||'未落位','serial');elm('span',head,id?s.层位+' · '+s.识读:'缺少相邻地标');
   elm('h3',n,txt||'空牌待拍');elm('p',n,reason);
   const ids=ref.split(' ').filter(r=>valid(F,r));const refs=elm('div',n,null,'stamp');
   if(!ids.length)refs.textContent='没有可靠店名或铺位线索';
   for(const r of ids){const a=F[r],v=r+' '+a.date+' ';if(a.url)exRef(refs,a.url,v);else elm('span',refs,v)}
   const bottom=elm('div',n,null,'rowlinks');
   if(!data.portable&&id)link(bottom,'定位牌面 ↗','三维浏览.html#sign-'+id);
   else if(id)elm('span',bottom,shopLabel[letter],'mini');
   button(bottom,id?'立面标记':'记下线索',()=>go(id?shopTarget(id):'list/S'))
 }
 put('#shopCount',grid.children.length+' 条'+(isLoose?'未定位记录':isAll?'结果':'牌面记录'));
 if(!grid.children.length)elm('p',grid,'没有匹配的牌面，可换个关键词或取消筛选。')
}
$('#findShop').oninput=renderShop;$('#missing').onchange=()=>{
 if(chosen&&$('#missing').checked&&byID[chosen]?.可读内容){chosen='';editHash('stores/'+row)}
 renderShop()
};
const cacheKey='mailu-field-09';let log={},writable=true;
try{log=JSON.parse(localStorage.getItem(cacheKey)||'{}')||{};if(typeof log!=='object'||Array.isArray(log))log={}}catch{writable=false}
function tally(write=false){
 if(write)try{localStorage.setItem(cacheKey,JSON.stringify(log));writable=true}catch{writable=false}
 const done=letters.filter(k=>log[k]?.done).length;
 put('#count','已拍 '+done+' / '+letters.length);$('#progress').max=letters.length;$('#progress').value=done;
 put('#storage',writable?'保存在当前浏览器':'当前无法持久保存，请导出记录')
}
function renderNotes(focus){
 const ns=marked(),p=$('#myNotes'),grid=$('#myNoteGrid');
 p.hidden=!ns.length;grid.replaceChildren();p.open=focus==='shops';
 $('#noteCount').hidden=!ns.length;put('#noteCount','店招补记 '+ns.length);
 for(const id of ns){
  const s=byID[id],n=elm('article',grid);button(n,id+'　'+(s.可读内容||'空牌待拍')+' ↗',()=>go(shopTarget(id)),'flat');
  elm('p',n,log[id].text)
 }
 if(focus==='shops'&&ns.length)requestAnimationFrame(()=>p.scrollIntoView({block:'start'}))
}
$('#noteCount').onclick=()=>{const p=$('#myNotes');p.open=true;p.scrollIntoView({block:'start'})};
function renderMaps(){
 const frame=$('#campusMap');
 if(frame.children.length)return;
 const ns='http://www.w3.org/2000/svg';
 function part(par,tag,attrs,text){
    const n=document.createElementNS(ns,tag);
    for(const [k,v]of Object.entries(attrs))n.setAttribute(k,v);
    if(text)n.textContent=text;par.appendChild(n);return n
 }
 for(const [i,def]of data.maps.entries()){
   const {key,width:w,height:h,metres,bar}=def,parent=i?$('#streetMap'):frame;
   const tile=elm('img',parent);tile.alt=i?'商业街两段正北图':'南北两区正北图';tile.width=V[key].w;tile.height=V[key].h;tile.src=pic(key);
   const svg=part(parent,'svg',{viewBox:'0 0 '+w+' '+h,role:'group','aria-label':tile.alt+' · 点击地名'});
   const lines=part(svg,'g',{}),labels=part(svg,'g',{});
   for(const [name,to,px,py,x,y]of def.targets){
     const path='M'+px+' '+py+' L'+x+' '+y;
     for(const [col,thick]of [['#fff',3.7],['#24493e',1.45]])part(lines,'path',{d:path,stroke:col,'stroke-width':thick});
     part(lines,'circle',{cx:px,cy:py,r:i?4.8:4.1,fill:'#b45126',stroke:'#fff','stroke-width':1.8});
     const label=part(labels,'a',{href:'#'+to,'aria-label':name+' · '+(V[to]?V[to].title:'查看店招'),transform:'translate('+x+' '+y+')'});
     const bw=i?63:(name.length>3&&!name.includes('号')?75:62),bh=i?33:27;
     part(label,'rect',{x:-bw*.5,y:-bh*.5,width:bw,height:bh,rx:6});
     part(label,'text',{'text-anchor':'middle',y:i?5.6:4.6,'font-size':i?17:13.5},name)
   }
   const x0=i?312:14,y0=i?13:h-34,bb=Math.max(bar+22,i?76:74);
   const unit=part(svg,'g',{transform:'translate('+x0+' '+y0+')'});
   part(unit,'rect',{width:bb,height:28,rx:3,fill:'white',opacity:'.94'});
   part(unit,'path',{d:'M'+(bb-bar)*.5+' 18 v4 h'+bar+' v-4',stroke:'#20312d','stroke-width':1.5,fill:'none'});
   part(unit,'text',{x:bb*.5,'text-anchor':'middle',y:14,fill:'#182f29','font-size':i?13:11.7},metres+' m')
 }
}
$('#findSite').ontoggle=()=>{if($('#findSite').open)renderMaps()};
let openedBefore=false;
window.addEventListener('beforeprint',()=>{
 if(tab!=='list')checklist();
 openedBefore=$('#myNotes').open;$('#myNotes').open=true;
 if($('#findSite').open)renderMaps()
});
window.addEventListener('afterprint',()=>{$('#myNotes').open=openedBefore});

function checklist(focus){
 renderNotes(focus);
 const target=$('#listGrid');target.replaceChildren();
 for(const id of letters){
  const g=groups[id],note=log[id]||{},n=elm('article',target,null,'task'),lab=elm('label',n);
  n.dataset.id=id;n.classList.toggle('done',Boolean(note.done));n.classList.toggle('active',id===focus);
  const check=elm('input',lab);check.type='checkbox';check.checked=!!note.done;elm('h3',lab,g.name);
  elm('p',n,g.shoot);elm('div',n,'待核　'+g.tbd,'stamp');
  const ta=elm('textarea',n);ta.placeholder='记位置、照片编号或纠正内容';ta.value=note.text||'';ta.maxLength=1600;ta.setAttribute('aria-label',g.name+'备注');
  const record=elm('div',n,ta.value,'paperNote');
  const save=()=>{record.textContent=ta.value;log[id]={done:check.checked,text:ta.value};n.classList.toggle('done',check.checked);tally(true)};
  check.onchange=save;ta.oninput=save;
  const links=elm('div',n,null,'rowlinks');button(links,'看模型角度',()=>go(g.ids[0]));
  if(['S','Q'].includes(id))button(links,'查店招',()=>go('stores/'+(id==='S'?'E':'A')));
  else elm('span',links,g.ids.slice(0,3).join(' / '),'mini')
 }
 tally();
 if(focus&&valid(groups,focus))requestAnimationFrame(()=>target.querySelector('.active').scrollIntoView({block:'center'}))
}
$('#paper').onclick=()=>window.print();
$('#take').onclick=()=>{
 const text=letters.map(id=>{const r=log[id]||{},g=groups[id];return (r.done?'[已拍] ':'[未拍] ')+g.name+'　'+g.ids.join(' ')+'\n'+g.shoot+'\n'+(r.text||'')}).join('\n\n');
 const more=marked().map(id=>id+'　'+shopLabel[id[0]]+'　'+byID[id].层位+'　'+(byID[id].可读内容||'空牌')+'\n'+log[id].text).join('\n\n');
 const url=URL.createObjectURL(new Blob(['\ufeff麦庐园实地补拍记录 · v09\n\n'+text+(more?'\n\n店招补记\n\n'+more:'')+'\n'],{type:'text/plain;charset=utf-8'}));
 const a=link(document.body,'',url);a.download='麦庐园_现场记录_v09.txt';a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),3000)
};
for(const n of $$('[data-tab]'))n.onclick=()=>go(n.dataset.tab==='view'?frame:n.dataset.tab==='stores'?'stores/'+row:'list');
function show(){
 const [item,sub,sign]=location.hash.slice(1).split('/');
 const last=tab;tab=item==='stores'||item==='list'?item:'view';
 for(const n of $$('[data-tab]')){toggle(n,n.dataset.tab===tab);$('#'+n.dataset.tab).hidden=n.dataset.tab!==tab}
 if(tab==='view')renderFrame(valid(V,item)?item:'P31');
 if(tab==='stores'){
  row=valid(selectors,sub)?sub:'E';
  chosen=valid(byID,sign)&&sign[0]===row?sign:'';
  face=chosen?data.plates[chosen][0]:shots[row];
  $('#findShop').value='';
  if(chosen){$('#missing').checked=false;$('#rects').checked=true;$('#signMarks').hidden=false}
  document.title='商业街招牌 · 麦庐园';renderShop();
  if(chosen)requestAnimationFrame(()=>$('#elev').scrollIntoView({block:'start'}))
 }
 if(tab==='list'){document.title='补拍清单 · 麦庐园';cameraJump(valid(groups,sub)?groups[sub].owner:'all');checklist(sub)}
 if(last!==tab||window.scrollY>Math.max(180,innerHeight*.24))scrollTo(0,0)
}
window.addEventListener('hashchange',show);show();

// 所有索引在导出时写入，未附照片时只显示出处、编号和对应点。
const albumText=k=>{
 const a=data.albums[k], r=byId[a?.owner];
 return [a?.refs||'', r?.title||'', r?.id||'',pairs[k]?.ref||''].join(' ');
};
const glFrame=(k,fallback='')=>{
 const a=data.albums[k];
 if(!a||!a.web)return fallback;
 if(fallback&&a.owner!==fallback&&!['R60','R61','R46'].includes(fallback))return fallback;
 return a.web
};
// 保留现场记录的直接关联，另列同一区域、不同年代的参考，不把它们算作投影核对。
function referenceRows(images,query){
 if(!images.length)return '';
 const hit=images.filter(k=>match([k,photos[k].label,...photos[k].views].join(' '),query)),ids=hit.length?hit:images;
 return '<details class="photoShelf"'+(query&&hit.length&&hit.length<=4?' open':'')+'><summary>逐图记录 · '+ids.length+'</summary>'+
 ids.map(k=>{
  const p=photos[k],target=p.first||p.views.find(i=>pairs[i]?.ref===k)||p.views[0]||p.nearby;
  const shot=target?'<a href="#views/'+target+'">'+(p.views.length?'模型 ':'同区 ')+target+' ↗</a>':'<span>仅归档</span>';
  const ref=target&&pairs[target]?.ref===k?'<a href="#compare/'+target+'">对照 ↗</a>':'';
  const entry=p.onsite?'<a href="现场总索引.html#'+k+'">现场记录 ↗</a>':'';
  const file=p.local||dropped.has(k)?'<button data-original-key="'+k+'">本机原图</button>':'';
  return '<div><span><b>'+k+'</b>　'+h(p.label)+'</span><nav>'+shot+ref+entry+file+'</nav></div>'
 }).join('')+'</details>'
}
$('#refList').addEventListener('click',e=>{
 const key=e.target.closest('[data-original-key]')?.dataset.originalKey;
 if(!key)return;
 const lineup=Object.keys(photos).filter(k=>photos[k].src===photos[key].src&&(photos[k].local||dropped.has(k)));
 showLarge(key,lineup)
});

function otherRefs(k){
 const a=data.albums[k],cam='<a class="refTag" href="三维浏览.html#cam/'+k+'">原机位 ↗</a>';
 if(!a)return '<div class="refGroup">'+cam+'</div>';
 const refs=a.refs.split(/\s+/).filter(Boolean);
 const link=a.web?'<a class="refTag" href="三维浏览.html#'+a.web+'">三维定位 ↗</a>':'';
 return '<div class="refGroup">'+cam+link+refs.map(q=>/^F[0-9]{3}$/.test(q)?'<a class="refTag" href="现场总索引.html#'+q+'/'+k+'">'+q+' ↗</a>':refTag(q)).join('')+'</div>';
}
const preferredRef=new Map(), dropped=new Map();
function compareImages(){
 const p=pairs[pair],photo=photos[p.ref],c=cams[pair],src=refs[photo.src];
 const old=c.previous, canFlip=old&&(!old.moved||old.reframed), picked=dropped.get(p.ref),local=picked||photo.local;
 const options=[...(canFlip?[['previous',old.reframed?'旧版近似角度':'旧版模型']]:[]),...(local?[['photo','参考照片']]:[]),
   ...(stats[pair]?[['points','照片测点']]:[]),['index','拍摄记录']];
 const choose=$('#leftMode'),defaultMode=local?'photo':canFlip?'previous':stats[pair]?'points':'index';
 let key=preferredRef.get(pair);
 if(!options.some(t=>t[0]===key))key=defaultMode;
 choose.innerHTML=options.map(([id,name])=>tag(id,name)).join('');
 choose.value=key;choose.hidden=options.length===1;
 choose.onchange=()=>{preferredRef.set(pair,choose.value);compareImages()};
 const original=photo.onsite?'<a href="现场总索引.html#'+p.ref+'/'+pair+'">现场索引 ↗</a>':tab(src.url,'出处 ↗');
 const canSlide=key==='previous'&&!old.reframed||key==='photo';
 $('#pairOptions').hidden=!canSlide;$('#pairOptions [data-mode=slide]').disabled=!canSlide;
 if(!canSlide)mode='side';
 const film=(text,alt,field,url)=>'<img class="comparisonImg" '+field+'="'+h(text)+'" alt="'+h(alt)+'" src="'+h(url)+'">';
 let reference,caption,extra=original,showPts=key!=='previous'&&key!=='index';
 if(key==='previous'){
    caption=old.edition+' 模型 · '+pair+(old.reframed?' · 近似角度':'');reference=film(pair,caption,'data-prior',old.img);
    extra=tab(old.img,'旧图 ↗');
 }else if(key==='photo'){
    caption='参考 · '+p.ref+(picked?' · 本次选图':p.still?' · 帧 '+p.frame:'');
    reference=film(p.ref,photo.label,'data-photo',picked||p.still||photo.local)+overlay(pair,false);
 }else if(key==='points'){
    caption='原图测点 · '+p.ref;
    reference='<div class="pointPaper" aria-hidden="true"></div>'+overlay(pair,false)+'<div class="refCaption">原图未附 · '+h(photo.dimensions)+'</div>';
 }else{
    caption='参考记录 · '+p.ref;
    reference='<div class="briefCard"><span>'+h(photo.onsite?'现场记录':src.date)+'</span><strong>'+h(photo.label)+'</strong><p>'+h(p.note)+'</p>'+original+'</div>';
 }
 const rendering=film(pair,c.n,'data-view',c.img)+(showPts?overlay(pair,true):'');
 const left='<strong>'+caption+'</strong>',right='<strong>'+c.edition+' 模型 · '+pair+'</strong>';
 const title=(a,b)=>'<div class="lab">'+a+b+'</div>';
 if(mode==='side'){
  html('#juxtapose','<div class="sides"><div>'+title(left,extra)+'<div class="frame">'+reference+'</div></div><div>'+title(right,tab(c.img,'原图 ↗'))+'<div class="frame">'+rendering+'</div></div></div>');
 }else{
  html('#juxtapose','<div class="sliderBox" style="width:'+Math.min(175,52*c.w/c.h)+'vh">'+title(left,right)+'<div class="frame" style="aspect-ratio:'+c.w+' / '+c.h+'">'+rendering+'<div class="clip">'+reference+'</div><div class="divider"></div><input type="range" value="'+line+'" min="0" max="100" aria-label="拖动分界线比较左图与模型"></div></div>');
  const move=()=>{$('.clip').style.clipPath='inset(0 '+(100-line)+'% 0 0)';$('.divider').style.left=line+'%'};
  move();$('.sliderBox input').oninput=e=>{line=+e.target.value;move()}
 }
 toggle('[data-mode]',b=>b.dataset.mode===mode);
 $('#togglePoints').hidden=!stats[pair]||!showPts;toggle('#togglePoints',()=>pointOn);
 $('#loadLabel').textContent=picked?'移除选图':'选本机照片';
 t('#compareNote',key==='previous'?'左图是较早的模型。'+(old.oldNote||'')+(old.reframed?'旧镜头只作外观比照。':'')+'下方测点只比较照片与本版模型。'+(pair==='K23'?'旧版的玻璃门挡住了视线。':''):key==='points'?'左侧按参考照片的比例显示手读点位。可选择本机原图核对，选图仅在当前页面显示。':key==='photo'?'已显示本机参考。拍摄角度和光照有差异。':'只显示图像索引。可以在本机选择对应的原图。');
 isolateMark(detailPoint)
}
function revealMarks(){
 if(!['points','photo'].includes($('#leftMode').value)){
    const key=pairs[pair].ref;
    preferredRef.set(pair,photos[key].local||dropped.has(key)?'photo':'points');pointOn=true;compareImages()
 }
}
$('#loadLabel').onclick=()=>{
 const ref=pairs[pair].ref;
 if(dropped.has(ref)){URL.revokeObjectURL(dropped.get(ref));dropped.delete(ref);preferredRef.delete(pair);compareImages();return}
 $('#localReference').click();
};
$('#localReference').onchange=async event=>{
 const input=event.target,file=input.files[0];input.value='';if(!file)return;
 const which=pair,ref=pairs[pair].ref;
 if(!/^(image\/(jpeg|png|webp|gif))$/.test(file.type)){t('#compareNote','请选 JPG、PNG、GIF 或 WebP 图片。');return}
 const u=URL.createObjectURL(file),im=new Image();im.src=u;
 try{await im.decode()}catch{URL.revokeObjectURL(u);t('#compareNote','这张图片无法显示，请检查文件。');return}
 if(which!==pair){URL.revokeObjectURL(u);return}
 const sz=stats[pair];
 if(sz&&Math.abs(im.naturalWidth*sz.h/(im.naturalHeight*sz.w)-1)>.018){
    URL.revokeObjectURL(u);t('#compareNote','画幅与 '+ref+' 不同，测点会错位。请选未裁剪的对应原图。');return
 }
 if(dropped.has(ref))URL.revokeObjectURL(dropped.get(ref));
 dropped.set(ref,u);preferredRef.set(pair,'photo');compareImages()
};
$('#comparison').addEventListener('click',e=>{
 const old=e.target.closest('[data-prior]');if(old)showLarge(old.dataset.prior,[old.dataset.prior],true)
});
function gardenFocus(active,zoom,scale){
 // 同一条台账涵盖像座和中径。题名法线转为屏幕方向，标注箭头长度不参与比例尺。
 if(zoom<3)return '';
 const [x,y]=coords(active.xy),[east,north]=data.inscription;
 const a=Math.atan2(-north,east)*180/Math.PI;
 const road='<polyline points="'+points(active.path)+'" fill="none" stroke="#10665d" stroke-dasharray="5 4" stroke-width="3" vector-effect="non-scaling-stroke"/>';
 return road+'<g id="inscriptionArrow" transform="translate('+x+' '+y+') rotate('+a+') scale('+1/scale+')"><title>题名正向 · 朝东口横路</title><path d="M12 0H33 M25 -6L33 0L25 6" stroke-width="6" stroke="white" stroke-linejoin="round" fill="none"/><path d="M12 0H33 M25 -6L33 0L25 6" stroke-width="3" stroke="#aa4829" stroke-linejoin="round" fill="none"/></g>';
}

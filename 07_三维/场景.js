'use strict';
/* 仅本地运行。依赖 WebGL 2 和内置的 gzip 解码，不使用网页地图或网络字体。 */
(async()=>{
const $=s=>document.querySelector(s),$$=s=>Array.from(document.querySelectorAll(s)),el=(tag,parent,cls,value)=>{
 const a=document.createElement(tag);if(cls)a.className=cls;if(value!=null)a.textContent=value;if(parent)parent.appendChild(a);return a
};
const lightMode=new URL(location.href).searchParams.get('lite')==='1';
const lighter=$('#lightMode');
function switchDisplay(lite){
 const next=new URL(location.href);
 if(lite)next.searchParams.set('lite','1');else next.searchParams.delete('lite');
 // 保留当前楼组、相机编号和导览步骤。已经是节省模式时只作一次手动重试。
 if(next.href===location.href)location.reload();else location.replace(next.href)
}
lighter.checked=lightMode;
lighter.onchange=()=>switchDisplay(lighter.checked);
// 先检查本机能否绘制，再读取网格。图册链接沿用导览步骤、相机编号或楼组定位。
const stillLink=$('#stillLink');
function stillRoute(key){
 const match=/^(?:tour|stills)\/([a-z]+)\/([1-9][0-9]?)$/.exec(key);
 const steps=match&&window.MAILU_TOURS?.sections?.[match[1]]?.ids;
 const id=match?steps?.[Number(match[2])-1]:key.replace(/^cam\//,'');
 const views=window.MAILU_LENSES?.frames,centres=window.MAILU_LENSES?.centres;
 if(views&&/^[A-Z][0-9]{2}$/.test(id)&&Object.prototype.hasOwnProperty.call(views,id)){
  return ['views/'+id,'查看 '+id+(staticTour?' 大图 ↗':' 静帧 ↗'),id,steps&&match]
 }
 const generic={all:'A02',north:'A04',south:'A03'};
 if(Object.prototype.hasOwnProperty.call(generic,key))return ['views/'+generic[key],'查看分区图 ↗',generic[key]];
 if(centres&&Object.prototype.hasOwnProperty.call(centres,key)){
  return ['map/'+key,'在图册中定位 '+key+' ↗',key==='S7.T1'?'D02':centres[key][0]]
 }
 return ['map','打开离线图册 ↗','A02']
}
// 从图册直接进入静帧导览时，沿用同一条路线，按需打开一张已渲染的图。
const staticTour=location.hash.startsWith('#stills/');
const stillPicker=$('#stillPicker');
if(staticTour){
 for(const [key,g]of Object.entries(window.MAILU_TOURS?.sections||{}))stillPicker.add(new Option(g.title,key));
 stillPicker.onchange=()=>{location.hash='stills/'+stillPicker.value+'/1'}
}
function syncStillLink(){
 if(staticTour!==location.hash.startsWith('#stills/')){location.reload();return}
 const [where,label,id,match]=stillRoute(location.hash.slice(1)||'all');
 stillLink.href='打开麦庐园.html#'+where;
 stillLink.textContent=label;
 if(!document.body.classList.contains('staticView'))return;
 const still=$('#stillImage'),caption=$('#stillName'),bar=$('#stillSteps');
 const meta=window.MAILU_LENSES?.frames?.[id],guide=window.MAILU_TOURS;
 bar.hidden=true;still.hidden=true;caption.hidden=true;
 if(!meta||!guide?.mainViews)return;
 const ext=still.dataset.ext;
 const dir=guide.mainViews.includes(id)||(!staticTour&&ext==='webp')?'':'全景/';
 still.onload=()=>{still.hidden=false};
 still.src='04_预览/'+guide.tag+'/'+dir+(staticTour?'':'缩略/')+id+'.'+ext;
 caption.hidden=false;caption.textContent=id+' · '+meta.n;
 if(match){
  const [,group,num]=match,g=guide.sections[group],i=Number(num);
  bar.hidden=false;
  if(staticTour){
   stillPicker.value=group;
   $('#walk3d').href='#tour/'+group+'/'+i;
   $('#walk3d').hidden=false
  }
  $('#stillCount').textContent=(staticTour?'':g.title+'　')+i+' / '+g.ids.length;
  for(const [sel,step]of [['#stillPrev',i-1],['#stillNext',i+1]]){
   const btn=$(sel);
   btn.disabled=step<1||step>g.ids.length;
   btn.onclick=()=>{location.hash=(staticTour?'stills/':'tour/')+group+'/'+step}
  }
 }
}
syncStillLink();
window.addEventListener('hashchange',syncStillLink);
async function bringGeometry(){
 if(window.MAILU_PACK)return;
 await new Promise((resolve,reject)=>{
  const script=document.createElement('script');
  script.src='07_三维/校区数据.js';
  script.onload=()=>{script.remove();resolve()};
  script.onerror=()=>{script.remove();reject(new Error('缺少校区网格。请先完整解压，保留“07_三维”目录。'))};
  document.body.appendChild(script)
 });
 if(!window.MAILU_PACK)throw Error('未读到校区网格。请核对文件版本或先查看图册。')
}
let suspended=false;
function fail(err,canRetry=true){
 $('#status').hidden=false;$('.spinner').hidden=true;
 document.body.classList.add('staticView');
 $('#waitTitle').textContent='暂时无法显示三维场景';
 $('#waitText').textContent=err.message||String(err);
 const retry=$('#retryDisplay');
 retry.hidden=!canRetry;retry.textContent=lightMode?'重试当前视角':'节省显存并重试';
 retry.onclick=()=>switchDisplay(true);
 syncStillLink();
 if(!suspended&&canRetry)console.error(err)
}
try {
if(staticTour&&stillPicker.options.length){
 document.body.classList.add('staticView','slideShow');
 $('.spinner').hidden=true;$('#waitTitle').textContent='静帧导览';
 $('#waitText').hidden=true;stillPicker.hidden=false;
 if(!stillRoute(location.hash.slice(1))[3])location.replace('#stills/highlights/1');
 syncStillLink();
 return
}
if(!window.DecompressionStream){fail(new Error('当前浏览器不支持解压校区数据，可在离线图册查看同一视角。'),false);return}
const cv=$('#campus'),gl=cv.getContext('webgl2',{alpha:true,antialias:!lightMode,depth:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});
if(!gl){fail(new Error('此浏览器未能启用 WebGL 2。下方的静帧图册无需三维加速。'),false);return}
cv.addEventListener('webglcontextlost',e=>{
 e.preventDefault();suspended=true;
 cv.dataset.quality='paused';
 fail(new Error(lightMode?'图形设备已暂停。请稍后重试，或先查阅离线图册。':'图形设备已暂停。恢复后将保留机位，改用较低的显示分辨率。'))
});
cv.addEventListener('webglcontextrestored',()=>{if(!lightMode)switchDisplay(true)});
const delay=()=>new Promise(r=>requestAnimationFrame(r));
await delay();
if(suspended)return;
await bringGeometry();
if(suspended)return;
// 解压后按导出顺序上传。只复用一块工作区，不同时保留整个压缩包与全校解压副本。
async function openMeshStream(chunks){
 const invalid=()=>{throw Error('校区数据不完整或与浏览器版本不符，请重新解压整个离线包。')};
 const decode=s=>{
  if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);
  const text=atob(s),bytes=new Uint8Array(text.length);
  for(let i=0;i<text.length;i++)bytes[i]=text.charCodeAt(i);
  return bytes
 };
 let next=0;
 const reader=new ReadableStream({
  pull(controller){
   if(next===chunks.length){chunks.length=0;controller.close();return}
   const part=decode(chunks[next]);
   chunks[next++]=null;
   controller.enqueue(part)
  }
 }).pipeThrough(new DecompressionStream('gzip')).getReader();
 let block=new Uint8Array(0),used=0,pos=0,work=new Uint8Array(4);
 async function take(size){
  if(!Number.isSafeInteger(size)||size<0||size>work.length)invalid();
  let start=0;
  while(start<size){
   if(used===block.length){
    const {done,value}=await reader.read();
    if(done)invalid();
    block=value;used=0
   }
   const count=Math.min(block.length-used,size-start);
   work.set(block.subarray(used,used+count),start);
   used+=count;start+=count
  }
  return work.subarray(0,size)
 }
 const n=new DataView((await take(4)).buffer).getUint32(0,true);
 if(!n||n>16*1024*1024)invalid();
 work=new Uint8Array(n+3);
 const src=JSON.parse(new TextDecoder().decode(await take(n)));
 await take((4-n%4)%4);
 if(src.tag!=='v24'||!Number.isSafeInteger(src.bytes)||!src.meshes.length)invalid();
 let cursor=0,largest=0;
 for(const [vo,nv,io,width,counts]of src.meshes){
  const v=nv*8,i=width*counts[0]*3;
  if(!Number.isSafeInteger(v)||!Number.isSafeInteger(i)||v<=0||i<=0||
     (width!==2&&width!==4)||vo!==Math.ceil(cursor/4)*4||io!==vo+v)invalid();
  cursor=io+i;largest=Math.max(largest,v,i)
 }
 if(cursor!==src.bytes||largest>64*1024*1024)invalid();
 work=new Uint8Array(largest);
 return {src,
  async bytes(offset,size){
   const pad=offset-pos;
   if(pad<0||pad>3||pos+pad+size>src.bytes)invalid();
   if(pad)await take(pad);
   pos=offset+size;
   return take(size)
  },
  async finish(){
   if(pos!==src.bytes||used!==block.length||!(await reader.read()).done)invalid();
   reader.releaseLock();block=work=null
  }
 }
}
const reading=openMeshStream(window.MAILU_PACK);
window.MAILU_PACK=null;
const stream=await reading,src=stream.src;
$('#waitText').textContent='在本机装配 '+src.instances.toLocaleString('zh-CN')+' 个几何对象';
await delay();
const features=src.features,keys=['',...Object.keys(features)],keyID=new Map(keys.map((k,i)=>[k,i]));
const clamp=(x,a,b)=>Math.max(a,Math.min(x,b)),rad=Math.PI/180,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
 add=(a,b,k=1)=>[a[0]+k*b[0],a[1]+k*b[1],a[2]+k*b[2]],
 sub=(a,b)=>add(a,b,-1);
function basis(yaw,elev){
 const a=yaw*rad,b=elev*rad,c=Math.cos(a),s=Math.sin(a),u=Math.sin(b),v=Math.cos(b);
 return [[c,s,0],[-s*u,c*u,v],[s*v,-c*v,u]]
}
function ortho(at,axes,w,h,cut=0){
 const R=axes[0].map(x=>x*2/w),U=axes[1].map(x=>x*2/h),B=axes[2].map(x=>-x/(cut?(1850+cut)/2:1850));
 return new Float32Array([R[0],U[0],B[0],0,R[1],U[1],B[1],0,R[2],U[2],B[2],0,-dot(at,R),-dot(at,U),-dot(at,B)+(cut?(cut-1850)/(1850+cut):0),1])
}
function program(vertex,fragment){
 const prog=gl.createProgram();
 for(const [kind,str]of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,fragment]]){
  const stage=gl.createShader(kind);
  gl.shaderSource(stage,'#version 300 es\nprecision highp float;\n'+str);gl.compileShader(stage);
  if(!gl.getShaderParameter(stage,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(stage));
  gl.attachShader(prog,stage);gl.deleteShader(stage)
 }
 gl.linkProgram(prog);if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog));
 return {p:prog,u:Object.fromEntries(Array.from({length:gl.getProgramParameter(prog,gl.ACTIVE_UNIFORMS)},(_,i)=>{const k=gl.getActiveUniform(prog,i).name;return [k,gl.getUniformLocation(prog,k)]}))}
}
const vsrc=[
'layout(location=0) in highp uvec4 a;',
'layout(location=1) in vec4 m0;layout(location=2) in vec4 m1;layout(location=3) in vec4 m2;',
'layout(location=4) in vec2 item;',
'uniform mat4 vp; out vec3 world; flat out vec3 meta;',
'void main(){vec4 q=vec4(vec3(a.xyz)/65535.,1.);world=vec3(dot(q,m0),dot(q,m1),dot(q,m2));meta=vec3(float(a.w),item);gl_Position=vp*vec4(world,1.);}'
].join('\n');
const depth=program(vsrc,'void main(){}');
// 剖切图要同步裁掉光源下的屋面和相机前的遮挡，剖面内的门窗才不会被隐去的部分投影盖住。
const sectionDepth=program(vsrc,'in vec3 world;uniform vec4 clipPlane;void main(){if(dot(world,clipPlane.xyz)>clipPlane.w)discard;}');
const picking=program(vsrc,'flat in vec3 meta;out vec4 color;void main(){float id=meta.y;color=vec4(mod(id,256.),floor(id/256.),0.,255.)/255.;}');
const view=program(vsrc,[
'in vec3 world; flat in vec3 meta;out vec4 color;',
'uniform mat4 lamp;uniform vec3 sun,eye,eyePos;uniform bool perspective;uniform sampler2D card,shadowMap;uniform bool shadow,white;uniform float texel,bias;',
'float occult(vec3 at,float d){',
' vec3 s=(lamp*vec4(at,1.)).xyz*.5+.5;',
' if(any(lessThan(s.xy,vec2(.006)))||any(greaterThan(s.xy,vec2(.994))))return 1.;',
' float soft=0.;float t=s.z-bias*(1.1+2.2*(1.-d));',
' for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){vec2 p=s.xy+vec2(i,j)*texel;soft+=step(t,texture(shadowMap,p).r);}',
' return soft/9.;}',
'void main(){',
' vec3 N=normalize(cross(dFdx(world),dFdy(world)));',
' vec3 toEye=perspective?normalize(eyePos-world):eye;if(dot(N,toEye)<0.)N=-N;',
' vec4 sampleColor=texelFetch(card,ivec2(int(meta.x+.5),0),0);',
' vec3 base=sampleColor.rgb;float opt=floor(sampleColor.a*255.+.5);',
' if(white&&meta.z>.5){base=mix(vec3(.83,.83,.79),base,.09);opt=0.;}',
' float d=max(0.,dot(N,sun));float up=clamp(.5+.5*N.z,0.,1.);',
' float v=shadow?occult(world,d):1.;float lit=d*v;',
' vec3 sky=mix(vec3(.549,.573,.571),vec3(.834,.858,.905),up);',
' vec3 finalColor=base*(sky+vec3(.376,.335,.265)*lit);',
' if(opt==1.)finalColor=base*(.79+.16*up+.15*v+.15*d);',
' if(opt==2.||opt==3.){float rim=pow(1.-clamp(dot(N,toEye),0.,1.),2.);finalColor=mix(finalColor,vec3(.59,.773,.83),.13+.37*rim);}',
' if(opt==3.){vec2 cells=mod(floor(gl_FragCoord.xy),2.);if(cells.x+cells.y>.5)discard;}',
' color=vec4(clamp(finalColor,0.,1.),1.);}'
].join('\n'));
function texture(fmt,w,h,type,data=null){
 let t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
 gl.texImage2D(gl.TEXTURE_2D,0,fmt,w,h,0,fmt===gl.RGBA8?gl.RGBA:gl.DEPTH_COMPONENT,type,data);return t
}
if(src.colors.length>gl.getParameter(gl.MAX_TEXTURE_SIZE))throw Error('当前设备的色卡纹理宽度不足，请改用图册。');
const lut=texture(gl.RGBA8,src.colors.length,1,gl.UNSIGNED_BYTE,new Uint8Array(src.colors.flat()));
const lightSize=Math.min(lightMode?1024:2048,gl.getParameter(gl.MAX_TEXTURE_SIZE)),lightAxes=basis(-38,56);
function target(size,withColor){
 const fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fb);
 const z=texture(gl.DEPTH_COMPONENT24,size,size,gl.UNSIGNED_INT);
 gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,z,0);
 if(withColor){
  const rgb=texture(gl.RGBA8,size,size,gl.UNSIGNED_BYTE);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,rgb,0);
 }else{gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE)}
 if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('无法建立场景深度缓存，请打开离线图册。');
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);
 return {fb,z}
}
const shade=target(lightSize,false),cursor=target(1,true);
const batches=[];let total=0;
function buffer(type,values,usage){
 let b=gl.createBuffer();gl.bindBuffer(type,b);gl.bufferData(type,values,usage);return b
}
// 所有组共用顶点、索引和实例缓冲，各自保留偏移。一次提交一帧中的实例，
// 让校区鸟瞰和局部相机共用同一份几何，避免为数千组网格反复分配存储。
const vertexBytes=src.meshes.reduce((n,a)=>n+a[1]*8,0);
const indexBytes=src.meshes.reduce((n,a)=>n+Math.ceil(a[3]*a[4][0]*3/4)*4,0);
const vert=buffer(gl.ARRAY_BUFFER,vertexBytes,gl.STATIC_DRAW);
const indices=buffer(gl.ELEMENT_ARRAY_BUFFER,indexBytes,gl.STATIC_DRAW);
const placement=new Float32Array(src.instances*14);
const attrs=buffer(gl.ARRAY_BUFFER,placement.byteLength,gl.DYNAMIC_DRAW);
let vAt=0,iAt=0;
for(const [vo,nv,io,width,counts,instances]of src.meshes){
 const vao=gl.createVertexArray();gl.bindVertexArray(vao);
 gl.bindBuffer(gl.ARRAY_BUFFER,vert);
 gl.bufferSubData(gl.ARRAY_BUFFER,vAt,await stream.bytes(vo,nv*8));
 gl.enableVertexAttribArray(0);gl.vertexAttribIPointer(0,4,gl.UNSIGNED_SHORT,8,vAt);
 gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,indices);
 gl.bufferSubData(gl.ELEMENT_ARRAY_BUFFER,iAt,await stream.bytes(io,width*counts[0]*3));
 const work=placement.subarray(total*14,(total+instances.length)*14);
 for(const [m,center,radius,scale,mask,flag,k]of instances){
  const item=features[k],isB=item&&['建筑','校门'].includes(item.kind)||k==='S7.T1';
  m.push(keyID.get(k)||0,isB?1:0)
 }
 gl.bindBuffer(gl.ARRAY_BUFFER,attrs);
 for(let j=0;j<4;j++){
  gl.enableVertexAttribArray(j+1);
  gl.vertexAttribPointer(j+1,j===3?2:4,gl.FLOAT,false,56,work.byteOffset+j*16);
  gl.vertexAttribDivisor(j+1,1)
 }
 batches.push({vao,work,instances,counts,idx:width===2?gl.UNSIGNED_SHORT:gl.UNSIGNED_INT,first:iAt,used:0,size:0});
 total+=instances.length;vAt+=nv*8;iAt+=Math.ceil(width*counts[0]*3/4)*4;
 if(batches.length%128===0){
  if(gl.getError()!==gl.NO_ERROR)throw Error('图形设备暂时无法装入校区数据，可先查看离线图册。');
  $('#waitText').textContent='正在装配三维网格　'+Math.floor(batches.length*100/src.meshes.length)+'%';
  await delay()
 }
}
await stream.finish();
if(total!==src.instances||vAt!==vertexBytes||iAt!==indexBytes)throw Error('实例统计与网格数据不符。');
gl.bindVertexArray(null);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.disable(gl.DITHER);
gl.clearColor(0,0,0,0);gl.clearDepth(1);
const opt={leaves:true,hill:false,white:false,early:false,shadows:true,tags:true,bronze:false,animal:false};
let current='all',name='',zoom=1,yaw=-66,elev=52,at=[6,193,12],h0=1080,aspect=1,W=1,H=1,scale=1,queued=false,timer=0,quick=false,wasFast=false;
// 体育馆入口的三个正交近景剖到外梯前，忽略被剖开的近排树冠。转动时恢复完整实景布局。
const nearGym=()=>/^(W21|W23|W26)$/.test(current)&&inRange(stops.get(current));
function drawScene(axes,center,w,h,meter,fast,pass,film=null){
 const trim=nearGym();
 const bit=compareLayer()||(opt.early?2:1);let visible=0,tri=0;
 const lvls=src.levels,halfW=w*.5,halfH=h*.5;
 // 近景以各自座心隔离邻像，旋转时保留完整轮廓。退出近景立即恢复整组。
 const fig=activeFigure||(/^(?:Z09|N19|N20)$/.test(current)?src.signs[5]:/^N(?:2[1-9]|3[0-2])$/.test(current)?src.signs[Number(current.slice(1))-21]:stops.get(current)?.group===zAnimals?src.signs[Number(current.slice(1))-11]:null);
 const solo=fig&&zoom>.5&&Math.hypot(at[0]-fig[2],at[1]-fig[3])<1.82;
 for(const group of batches){
  let n=0,sc=Infinity,trees=false;group.used=0;
  for(const [m,pos,radius,size,mask,flag,k]of group.instances){
   if(!(bit&mask)||(!opt.leaves&&flag&&bit<=2)||(opt.hill&&flag>=3))continue;
   if(concealed.has(k))continue;
   if(trim&&flag&&pos[0]>148.3&&pos[0]<161.6&&Math.abs(pos[1]-at[1])<19.6)continue;
   if(solo&&k==='S7.P'&&radius<2.45&&Math.hypot(pos[0]-fig[2],pos[1]-fig[3])>1.39)continue;
   const delta=sub(pos,film?film.pos:center);
   let pixel=meter;
   if(film){
    const d=dot(delta,film.D);
    if(d+radius<film.near||d-radius>film.far)continue;
    if(film.planes.some(([v,c,l])=>dot(v,delta)+c < -radius*l))continue;
    if(!film.flat&&pass!=='pick')pixel=film.scale*Math.max(.4,d-radius);
   }else if(Math.abs(dot(delta,axes[0]))>halfW+radius||Math.abs(dot(delta,axes[1]))>halfH+radius)continue;
   if(radius<pixel*(fast?1.3:.17))continue;
   trees=flag>0;sc=Math.min(sc,film&&pixel>0?size*meter/pixel:size);
   group.work.set(m,n*14);n++
  }
  if(!n)continue;
  const limit=Math.pow(meter/sc,2)*(trees?(fast?1.8:.161):(fast ? .21 : .004));
  let level=0;
  if(pass!=='pick')while(level<lvls.length&&lvls[level]<limit)level++;
  if(trees)while(level&&group.counts[level]<(fast?13:50))level--;
  const count=group.counts[level]*3;if(!count)continue;
  group.used=n;group.size=count;
  visible+=n;tri+=n*count/3
 }
 gl.bindBuffer(gl.ARRAY_BUFFER,attrs);
 gl.bufferSubData(gl.ARRAY_BUFFER,0,placement);
 for(const group of batches){
  if(!group.used)continue;
  gl.bindVertexArray(group.vao);
  gl.drawElementsInstanced(gl.TRIANGLES,group.size,group.idx,group.first,group.used)
 }
 gl.bindVertexArray(null);return [visible,tri]
}
const refNames={
 'S1.01':'南门','S1.02':'图文信息大楼','S2.01':'一教','S3.01':'二教','S4.01':'大学生活动中心','S4.02':'大礼堂','S4.03':'体育馆','S4.T':'田径场',
 'S7.01':'商业街西段','S7.02':'商业街东段','S7.T1':'假山水塔','S7.P':'十二生肖广场','S6.01':'和庐 A','S6.02':'和庐 B','S6.03':'和庐 C',
 'N1.01':'三教','N1.02':'中至大楼','N4.01':'实训大楼','N3.M':'管理思想文化园','N3.R':'红色文化广场','S7.06':'6 号门','N2.07G':'7 号门','N1.08':'8 号门'
};
const major=['S7.T1','S4.01','S7.01','S1.02','N1.01','S4.T','S1.01','N1.02','S2.01','S3.01','N4.01','S4.03','S6.02','N3.R','N2.03','S5.11','S7.P','S2.L','S3.L','N1.08','N2.07G','S4.02','S7.02','S7.06'];
const near=Object.keys(features).filter(k=>['校门','广场','水景','运动','建筑'].includes(features[k].kind));
const pins=$('#pins');
const isStair=k=>['S7.E','S7.R','S7.U'].includes(k);
const isEast=k=>['S7.02','S7.Q2','S7.Q8'].includes(k);
const subviews={'S7.Q2':'S7.02','S7.Q8':'S7.02','S7.U':'S7.01','S7.E':'S7.01','S7.A':'S7.P','S7.N':'S7.P','S7.R':'S7.01'};
// 每个近景都关联可选对象、离线复查图和固定的局部坐标。只在近处作相机剖切。
const stops=new Map(),signsAt=new Map();
const album=$('#stops');
function preset(group,k,owner,title,pos,y,e,span,tall,cut,frame,note){
 if(!features[owner]||stops.has(k))throw Error('需要检查近景 '+k);
 subviews[k]=owner;
 stops.set(k,{group,k,owner,title,pos,y,e,span,tall,cut,frame,note});
 let optGroup=Array.from(album.children).find(a=>a.label===group);
 if(!optGroup){optGroup=el('optgroup',album);optGroup.label=group}
 const a=el('option',optGroup,'',title);a.value=k
}
const fieldRows=window.MAILU_SCENES,fieldBooks=window.MAILU_BOOKS;
if(!fieldRows?.length||fieldRows.length!==Object.keys(fieldBooks).length)throw Error('缺少现场视角，请检查 07_三维 目录。');
for(const row of fieldRows)preset(...row);
const exhibit=id=>fieldBooks[id]||(/^L\d\d$/.test(id)?'10_教学楼核对.html#'+id:/^Z\d\d$/.test(id)?'11_生肖与钟楼.html#'+id:/^V\d\d$/.test(id)?'12_宿舍逐栋核对.html#'+id:null);
const dwellings=window.MAILU_HOUSING;
if(dwellings?.length!==52)throw Error('缺少公寓视角数据，请检查 07_三维 目录。');
const homes=new Set(dwellings.map(r=>r[1]));
for(const row of dwellings)preset(...row);
const zTower='新民广场 · 钟楼与围沿',zArc='十二生肖 · 街口与盘蛇',zAnimals='十二生肖 · 逐尊检查';
preset(zTower,'Z01','S7.01','钟楼 · 东望西正面',[-16,298.5,10.77],90,3.2,26.1,14.5,10,'Z01','以 P21_10 正面复看蓝钟、双圆端框、拱窗与叠檐。钟塔估高约 11 米，后方商街以更新照片为主。');
preset(zTower,'Z02','S7.01','钟楼 · 表盘与拱窗',[-16,298.5,13.44],87,10.3,8.13,8.05,5.2,'Z02','按 TA28_10 区分柱头、双刻度、分针和檐边细栏。照片的装饰性白圈不在模型中。');
preset(zTower,'Z03','S7.01','钟楼 · 东南斜看',[-16,298.5,10.83],49,18,19,15.8,12.4,'Z03','对照 P20_06。两个相邻方向可见表盘，其余面按对称补齐。');
preset(zTower,'Z04','S7.01','塔脚 · 方折与球座',[-13.88,298.37,7.05],58.57,16,11.3,5.34,5.3,'Z04','看矮墙转角、曲线压顶和独立的球座。照片中活动花盆未作为固定构件。');
preset(zTower,'Z05','S7.01','围沿 · 看四向弧墙',[-16,298.5,9.322],47,43,17.6,15.1,13.5,'Z05','侧照可见圆弧和直段相接，内铺地较低。背面、平面转角和球数为估计。');
preset(zTower,'Z06','S7.01','围沿 · 正上方',[-16,298.5,6.5],0,90,14.52,13.11,0,'Z06','四段外凸圆弧用短直墙折接。依据斜照估测，缺垂直俯视图。');
preset(zTower,'Z07','S7.01','塔座 · 工字形通孔',[-16,298.5,8.13],108,5,7.45,5.6,6,'Z07','检查下部十字贯通和上面的凹框。侧墙有开口，洞内交接形状和线脚估制。');
preset(zArc,'Z08','S7.P','沿弧 · 马蛇龙',[20.91,297.66,7.01],-133,13,10.97,5.3,5.45,'Z08','原片只拍到部分生肖。此处方便旋转观察，照片对应的透视视图见 Z08 对照页。');
preset(zArc,'Z09','S7.P','盘蛇 · 两折与抬颈',[src.signs[5][2],src.signs[5][3],7.22],-163,19.7,2.64,2.23,1.62,'Z09','用同一个曲面连接盘绕躯体和抬起的颈部。近景隐去邻像。眼、嘴和背部细节属估算。');
preset(zArc,'Z10','S7.P','两列浅弧 · 从钟楼向东',[20.24,298.55,7.02],-90,38,36.94,15.92,16,'Z10','左北右南，两列各六，马和蛇夹着通往东段的街口。弧线朝钟楼展开。');
for(const [n,animal,x,y,z,top]of src.signs){
 const k='Z'+(10+n),cx=(src.signs[0][2]+src.signs.at(-1)[2])*.5,cy=(src.signs[0][3]+src.signs.at(-1)[3])*.5;
 const a=Math.atan2(y-cy,x-cx)/rad;
 const view=stops.get('N'+(n+20)),desc=view.note;
 preset(zAnimals,k,'S7.P',String(n).padStart(2,'0')+' · '+animal,[x,y,.5*(z+top)],view.y,16,2.37,top-z+.87,1.67,k,desc+' 近景隐去邻像，名称与次序部分推定。')
}
const ac='教学楼 · 明德广场两翼',bc='教学楼 · 北区';
preset(ac,'L01','S3.01','二教 · 楼翼与方庭',[93.5,-145,14],0,90,153,101,0,'L01','F91_22 双翼投影。比对北楼、南翼和两处穿院连廊的错位，楼号根据水池与广场推定。');
preset(ac,'L02','S1.P1','明德 · 两翼和蓝砖池',[0,-153,10],0,71.33,297,153,0,'L02','从南面俯看两座教学楼在校训草坪两侧的错位。俯角参考 F91_09，内院、碑列和蓝砖分池见现场对照。');
preset(ac,'L03','S2.01','一教 · 西湖侧穿堂',[-108.84,-145.53,12.4],-75,31,94,60,0,'L03','临西湖一侧非机动车带保持在通行轴外。地砖、车位、坡度和树位为估计。');
preset(ac,'L04','S2.01','一教 · 连廊透景',[-122.12,-141.36,11.08],71.8,12.2,28.7,14.86,8.25,'L04','剖开前景斜看连廊，点照片与模型可进入廊内。蓝栏杆、暗踢脚和顶灯有照片，实际拍摄跨间未核。');
preset(ac,'L05','S2.01','一教 · 圆洞与水池',[-67,-169,12.8],48,17,57,33,39,'L05','按 P21_07 开通侧墙圆洞，墙厚、园路转角与石材拼缝未实测。');
preset(ac,'L07','S3.01','二教 · 端梯与门廊',[46,-130,16],-38,26,59,37,37,'L07','对照 P21_14。按侧影拆出梯段、平台及薄挑檐，背面和梯段数量推定。');
preset(ac,'L10','S3.01','二教 · 南楼与池岸',[76,-162,11],-36,24,112,68,69,'L10','查看临池短翼、灰廊和方池折角。两侧教学楼同型，未把一侧所有细节作为另一侧的证据。');
preset(bc,'L11','N1.01','三教 · 问鼎广场侧',[65,632,16],-84,14,84,42,42,'L11','照片依次可见格栅厅、灰色连桥、挑窗塔和两片端墙。横向连接段有局部遮挡。');
preset(bc,'L12','N1.01','三教 · 西侧格栅厅',[56.4,651.1,11.85],-101,12,33,20,16,'L12','参考 G32_07 检查蓝色窗面前的红褐竖肋与下部高窗带。片数和墙缝估画。');
preset(bc,'L13','N1.01','三教 · 连桥及挑窗',[68.43,627.37,16.871],-96,8,38,30.1,22,'L13','连桥下部、玻璃挑窗和开敞楼梯间。TA08_08 为巡查报道，以格栅和门窗对应判断。');
preset(bc,'L14','N1.01','三教 · 南面侧门',[99.694,607.516,11.91],-9,6,16.3,13.7,10,'B25','按现场 F144 改为前后错进的凹门，撤回 P22_23 在南面中段的推定。');
preset(bc,'L15','N1.01','三教 · 主楼与内院',[102.6,632.3,15],-25,55,160,107,0,'L15','西侧按地面照片校正，向东各翼、内院及屋面依据较少，主要为估计。');
preset(bc,'L16','N1.02','中至 · 门架与玻璃檐',[81.43,706.6,10.278],16,13.2,31,16.54,14.27,'B42','门楣和两侧立柱按 G28_07 和 F151。门框进深、台阶高度未测。');
preset(bc,'L17','N1.02','中至 · 南侧挑窗与裙楼',[95.236,715.11,21.56],-8.6,8.6,94,49,23.49,'B43','高层白色挑板和深色裙楼。与 P20_18 和 G28_07 对照，背立面和楼层为估计。');
const p0='南门与两侧教学楼',p1='西湖及文体区',p2='商街、新民广场与假山',p3='校门与北区',p4='商业街六排立面';
preset(p0,'G11','S1.01','五号南门 · 双门楼',[0,-327,6.2],10,20,135,63,74,'G11','四处校门中规模最大。门楼间距由影像与道路宽度估计。');
preset(p0,'G09','S1.01','五号门 · 栏杆与门卫',[7,-310.16,1.71],-19,19,16.5,8.8,12,'G09','车行横杆与门卫之间有人行栏。黄黑引导栏按旧照示意，闸机道数未核。');
preset(p0,'M11','S1.P1','明德 · 两片地图绿篱与校训',[1,-226.6,2.9],0,90,268,104,0,'M11','正北朝上，西侧一教前是中国主题植坛，东侧二教前是世界主题植坛。色块与草隙据历史航拍估画。');
preset(p0,'M12','S1.P1','一教前 · 中国主题植坛',[-80,-227,3.8],16,61,106,86,0,'M12','保留紫叶与绿色块相间的园艺轮廓。修剪和草隙见旧航拍，现状待确认。');
preset(p0,'M13','S1.P1','二教前 · 世界主题植坛',[80,-227.8,3.8],16,61,107,86,0,'M13','植坛叶色与冠缘有季节差异。这个图案只用于景观比对。');
preset(p0,'T01','S1.P2','至善 · 按截图复看八个字',[4.51,11,18.89],16.47,36,74.48,45.2,52,'T01','与指正截图同向。西侧臻于至善逐字转正，东侧敬业乐群保持原向。字脚均朝中央旗杆。');
preset(p0,'T05','S1.P2','至善西侧 · 臻于至善',[-22.71,14,8.5],90,90,48,22,0,'T05','从旗杆向西看，北边在右。按北到南读。');
preset(p0,'T06','S1.P2','至善东侧 · 敬业乐群',[22.71,14,8.5],-90,90,48,22,0,'T06','从旗杆向东看，北边在左。按照片中的原位和方向保留。');
preset(p1,'P31','S2.01','一教 · 从西湖一侧看连廊',[-103.2,-145.37,14.64],-89.39,29.76,87,86.8,94,'P31','靠西湖的场地西边一条停车带，中央为穿廊步道。树木开关可用于检查遮挡。');
preset(p1,'P32','SB13','一教 · 临湖单侧停车',[-144.42,-145.54,5.2],90,43,23.6,14.6,11.7,'P32','沿湖侧排成一条带，中间留通道。电动车与自行车各 6 辆，仅为表现。');
preset(p1,'P33','SB13','一教 · 中间可穿行',[-125,-145.53,7.43],-90,5,21.78,11.5,29,'P33','由西向东，从停车带中间穿过一层连廊。');
preset(p1,'H11','S2.02','荟庐 · 西湖侧双翼与入口',[-262,-184,13.7],82,12,85.9,44,76,'H11','门厅从两翼之间的西楼向院内凸出，朝东开门。北楼临院柱廊和两端弧窗按旧照调整。');
preset(p1,'H16','S2.02','荟庐 · 两组门与三级台阶',[-275.24,-192.36,8.95],82,8.8,21.7,11.8,6.4,'H16','门前暂排三级，台阶数依据回忆。对照正面照片可以继续修正。');
preset(p1,'W01','S4.04','西看台 · 双梯和中央平台',[173.68,210,12.87],86.5,10.14,66.97,26.3,55,'W01','跑道侧平台前伸，两边上台。台下中央有器材间，两端间隔各设有门的通道。');
preset(p1,'W09','S4.04','田径场 · 西看台全长',[173.1,208.37,12.18],70,22,135,61,77,'W09','对读影像和田径场照片。两翼连中央平台暂取 112 米，阶座数量、端部和后墙仍为估计。');
preset(p1,'W10','S4.04','西看台 · 台下前廊',[174.79,210,11.651],90,5.2,26.2,11.2,14,'W10','器材门前廊可横向穿过。平台后部阶座与背墙参照闭幕式及新生活动照片。');
preset(p1,'W11','S6.02','和庐 · 东端挑架',[142.82,226.45,26.26],111,6.88,81,30.43,26,'W11','和庐 B、C 的透空格架和白色连廊。挑出距离、低层和格数估建，A 栋按同组外推。');
preset(p1,'W06','S4.04','西看台南侧 · 靠体育馆的门',[174.96,194.85,9.97],90,5,11.9,7.2,8,'W06','面向看台左手。沿梯段旁的入口可穿至看台后方。');
preset(p1,'W08','S4.04','西看台北侧 · 靠和庐的门',[174.96,225.19,9.97],90,5,11.9,7.2,8,'W08','面向看台右手。门扇示意为打开状态。');
preset(p1,'W07','S4.04','台下剖视 · 器材间与两条通道',[171.74,210,9.4],90,90,40,18,.734,'W07','剖掉屋面和平台，图左为南侧。中间房间放体育器材，两端各一条通道。器材种类和分隔数量待拍。');
preset(p2,'D01','S7.T1','假山水塔 · 与商街、大活的位置',[-94,178,17],-89,45,360,208,0,'D01','水塔位于商业街与大学生活动中心之间的假山上。方位按现场说明，塔高及山形为估计。');
preset(p2,'K04','S7.P','十二生肖 · 朝钟楼展开的两列',[-1.55,298.52,7],0,90,71,47,0,'K04','向西边钟楼展开，马、蛇分处东段入口两侧。各六尊，次序和造型按补拍推定。');
preset(p2,'Q01','S7.02','东段 · 二楼窗带和敞开街口',[39.5,297.18,9.63],-85.66,16.03,53.88,36.24,24,'S44','东段从广场至二食堂，上层没有沿店走廊，两个街口也没有横桥。');
preset(p2,'S09','S7.01','西段 · 从钟楼看双扶梯',[-89.69,298.45,9.34],90,14,17.7,10.2,13.63,'S27','面向第一食堂，先到下口。暂按右手边上行至中桥。');
preset(p2,'S02','S7.01','西段 · 超市、菜鸟与顺丰',[-123,291.43,10.37],180,0,35,13.2,3.9,'S34','由钟楼向一食堂走，过中桥在左手边，与麦当劳同侧。识读依据是各拍摄日期的招牌，营业情况未逐店核准。');
preset(p3,'P37','N3.P','问鼎广场 · 向南看组雕',[3,628.94,8.9],181,14,48,21.5,34,'P37','从北区问鼎广场向南看组雕与环路。以 2024 年迎春跑照片复核，雕塑字形及绿化修剪未量测。');
preset(p3,'G10','N2.07G','过街 · 六号门与七号门',[1,409.5,5.6],0,90,84,76,0,'G10','南区北口与北区南口隔菊圃路相对。');
for(const [k,key,n,x,y,yaw] of [['G06','S7.06',6,1,390,171],['G07','N2.07G',7,2,435,-9],['G08','N1.08',8,20,770,171]]){
 preset(p3,k,key,n+' 号门 · 车杆、人行栏与门卫',[x,y,7.13],yaw,17,26.68,14,18,k,'按本处门楼与道路各自布置。车行杆和门卫之间有人行分隔，闸机形式、道数和最新外观待补拍。')
}
preset(p3,'P35','R39','北区 · 从过街口到三教环岛',[2,511.7,8.8],-54,48,181,146,0,'P35','七号门向北，止于北区三教前的环岛。该处按校图记为问鼎广场，明德广场在南区。按秋景示意。');
preset(p3,'P34','R39','北区 · 银杏大道近景',[2,484,10.72],-12,16,42.2,30,32,'P34','道路两侧为银杏。树距、株数和树冠尺寸尚未实测。');
const rowKeys={};
const shopPage='05_核对/v14/店招逐牌.html#';
const shopViews={A:'S48',B:'S47',C:'S25',D:'S26',E:'S34',F:'S35',M:'S39'};
function nearSign(r){
 const u=r.id[0],x=r.xy[0],high=r.level.startsWith('2F');
 if(r.level==='桥牌')return u==='C'?(r.id==='C-IN'?'S37':'S21'):u==='M'?'S39':r.angle===90?'S33':'S40';
 if(u==='A')return x<33?'S46':x<48?'S48':'S49';
 if(u==='B')return x<30?'S45':x<50?'S47':'S50';
 if(u==='C')return x>-47?'S21':high?(x<-67?'S37':'S57'):x<-83?'S28':x<-64?'S25':'S24';
 if(u==='D')return x>-46?(r.id==='D-FRONT'?'S21':'S22'):high?'S36':x<-80?'S27':x<-61?'S26':'S23';
 if(u==='E')return x<-151?'S40':high?(x<-124?'S38':'S34'):x<-123?'S32':'S29';
 if(u==='F')return high?(x<-134?'S56':'S35'):x<-140?'S56':x<-116?'S31':'S30';
 return shopViews[u];
}
for(const [j,c,x,y,a,w] of [[12,'C',-68.5,291.37,180,52.7],[13,'D',-68.5,305.46,0,52.7],[14,'E',-124.87,291.37,180,55.01],[15,'F',-124.87,305.46,0,55.01],[16,'A',45,291,180,38.1],[17,'B',45,306,0,38.1]]){
 const k='S'+j;rowKeys[c]=k;
 preset(p4,k,c<'C'?'S7.02':'S7.01',c+' 排 · '+(c<'C'?'东段':c<'E'?'西段靠钟楼':'西段靠一食堂')+(a?'南侧':'北侧'),[x,y,10.56],a,0,w,13.8,3.58,shopViews[c],'平视店面时临时剖去对面一排。点下方牌号可检查文字、楼层及来源。')
}
rowKeys.M='S18';
preset(p4,'S18','S7.01','中桥 · 扶梯上口',[-96.35,298.415,10.31],-90,6,13.26,8.96,4.62,'S39','西口桥上回看挡板。没有看清的文字保留单色。');
for(const r of src.shops){
 const k='sign-'+r.id,wide=Math.max(9.5,r.w*1.63),p=stops.get(rowKeys[r.id[0]]);
 subviews[k]=p.owner;signsAt.set(k,r);
 stops.set(k,{...p,k,title:r.title||'未识别牌面',pos:r.xy,y:r.angle,e:0,span:wide,tall:Math.max(r.h*1.9,5.98),cut:3.46,note:r.note,frame:nearSign(r)})
}
const jumpLabel=st=>homes.has(st.k)?'整栋':st.group===zTower?'钟楼与西段':st.owner==='S7.01'?'西段':st.owner==='S7.02'?'东段':'';
let activeFigure=null;
// 仅在住区正交书签的原始朝向整栋暂隐前排，避免截出邻楼的内部截面。
const inRange=(s)=>!!s&&s.cut&&zoom>.34&&Math.cos((s.y-yaw)*rad)>.972&&Math.abs(s.e-elev)<12;
const concealed=new Set();
function filterForeground(axes){
 concealed.clear();
 const s=stops.get(current);
 if(!homes.has(current)||!inRange(s))return;
 for(const [k,v]of Object.entries(features)){
  if(k===s.owner||!v.bounds||!['建筑','校门'].includes(v.kind))continue;
  const p=v.bounds[0].map((x,i)=>(x+v.bounds[1][i])*.5);
  const front=dot(sub(p,at),axes[2]);
  const a=Number(current.slice(1));
  if(front>s.cut*.862||((a<=27||a===51||a===52)&&front>11.95))concealed.add(k);
 }
}
const cutFor=k=>{
 if(homes.has(k)&&!['V31','V32','V38','V40','V41','V47','V51','V52'].includes(k))return 0;
 if(activeFigure&&zoom>.42&&Math.hypot(at[0]-activeFigure[2],at[1]-activeFigure[3])<3)return 2.45;
 const s=stops.get(k);return s&&s.cut&&zoom>.34&&Math.cos((s.y-yaw)*rad)>.972&&Math.abs(s.e-elev)<12?s.cut:0};
function fieldMeta(node,k){
 const a=stops.get(k),r=signsAt.get(k),key=a.owner;
 el('div',node,'id',(r?r.id+'　/　'+r.level+'　·　'+r.face:a.frame+'　/　'+a.group));
 el('h2',node,'',a.title);
 if(r)el('div',node,'sourceLine',r.read+'　'+(r.ref||'无可定位近照'));
 el('p',node,'',a.note);
 if(r&&r.title)el('p',node,'note','按拍摄时可读内容显示。楼层为招牌所在高度，不能据此断定营业楼层和现状。');
 if(a.cut)el('span',node,'cutstate','');
 const l=el('div',node);l.id='links';
 if(r){link(l,'在立面标记本牌 ↗',shopPage+r.id);link(l,'相近视角 ↗',exhibit(a.frame))}
 else link(l,'分区对照 ↗',exhibit(a.frame)||('打开麦庐园.html#views/'+a.frame));
 const currentShot=exhibit(a.frame)?.split('#')[1]||a.frame;
 if(/^[A-Z][0-9]{2}$/.test(currentShot))link(l,'本版大图 ↗','打开麦庐园.html#views/'+currentShot);
 const gardenRef={B55:'F137',B56:'F137',B57:'F138',B58:'F134',B59:'F136',B60:'F137',D42:'F132',D43:'F135',D44:'F136',D45:'F137',D46:'F138',D47:'F137',D48:'F136'};
 if(gardenRef[k])link(l,(k==='D42'||k==='D43'?'楼后步道':'三教南园')+'现场对照 ↗','现场总索引.html#'+gardenRef[k]+'/'+k);
 action(l,'回到'+(jumpLabel(a)||'全景'),()=>goto(key));
 if(r)action(l,'整排立面',()=>goto(rowKeys[r.id[0]]));
 else for(const [id,alt] of stops){
  if(id!==k&&!signsAt.has(id)&&alt.owner===key&&alt.group===a.group)action(l,alt.title.split(' · ').at(-1),()=>goto(id))
 }
 if(gardenRef[k]){
  for(const [other,label] of [['B55','整园看雕像'],['B56','题名正面'],['B58','环岛路口'],['B59','俯视中径'],['B60','像前横路'],['D47','手势与袖口'],['D42','宿舍窗格'],['D44','锥灯和低篱']]){
   if(k!==other&&stops.get(other)?.owner!==key)action(l,label,()=>goto(other))
  }
 }
 if(homes.has(k)){
  for(const [id,alt] of stops){
   if(id!==k&&homes.has(id)&&alt.owner===key&&alt.group!==a.group)action(l,alt.title.split(' · ').at(-1),()=>goto(id));
  }
  if(['V34','V36','V37'].includes(k)){
   const cta={'V34':['含林木的 2 号楼','V14'],'V36':['看四栋与林木','V43'],'V37':['看现状与林木','V46']}[k];
   action(l,cta[0],()=>goto(cta[1]));
  }
  const n=Number(k.slice(1)),field=j=>'V'+String(j).padStart(2,'0');
  if(n<=27){
   action(l,'← 上一栋',()=>goto(field(n===1?27:n-1)));
   action(l,'下一栋 →',()=>goto(field(n===27?1:n+1)));
  }
 }
 if(/^N\d\d$/.test(k)){
   for(const [id,desc] of [['N01','看钟楼'],['N03','矮墙转角'],['N18','两列俯视'],['N19','蛇侧面'],['N20','蛇背面'],['N21','逐尊检查']])if(id!==k)action(l,desc,()=>goto(id));
 }
 if(a.group===zAnimals||a.group===zArc||a.group===zTower){
  if(k!=='Z09')action(l,'看盘蛇',()=>goto('Z09'));
  if(k!=='K04')action(l,'十二尊俯视',()=>goto('K04'));
  if(a.group!==zTower)action(l,'钟楼与塔座',()=>goto('Z01'));
  if(a.group!==zAnimals)action(l,'逐尊检查',()=>goto('Z11'))
 }
 if(k==='K04'){
   const panel=el('details',node,'zodiacList');panel.open=true;el('summary',panel,'','逐尊查看 · 顺序暂拟');
   const grid=el('div',panel);
   for(const sign of src.signs){
    const btn=action(grid,sign[1],()=>closeUp(sign));btn.dataset.zodiac=sign[1];btn.title='近看'+sign[1]+'，顺序暂拟';
   }
   const note=el('p',panel,'note','点选生肖看正侧面，点复位返回两列。');note.id='selectedAnimal';
  }
  if(k==='W11')action(l,'西看台',()=>goto('W01'));
 if(k==='W09'||k==='W01')action(l,'和庐东端',()=>goto('W11'));
 if(k==='P37')action(l,'银杏主路',()=>goto('P35'));
 if(k==='P35')action(l,'问鼎组雕',()=>goto('P37'));
 if(key==='S2.01')action(l,'靠湖停车',()=>goto('P32'));
 if(key==='SB13')action(l,'一教与连廊',()=>goto('P31'));
 if(a.group!==zTower&&['S7.01','S7.02'].includes(key)){
  const row=Object.keys(rowKeys).find(c=>rowKeys[c]===k)||r?.id[0]||(k==='S02'?'E':null);
  if(row&&!r)link(l,'核对这一排招牌 ↗',shopPage+row);
  if(!row){for(const [c,id] of Object.entries(rowKeys))if(stops.get(id).owner===key)action(l,c+' 排',()=>goto(id))}
  else{
   const panel=el('details',node,'rowGrid');panel.open=true;el('summary',panel,'',row+' 排全部牌面');
   for(const z of src.shops.filter(b=>b.id[0]===row)){
    const btn=action(panel,'',()=>goto('sign-'+z.id));btn.classList.toggle('picked',r?.id===z.id);
    el('i',btn,'',z.id);el('span',btn,'',z.title||'只留底板')
   }
  }
 }
}
album.onchange=()=>{if(album.value)goto(album.value)};

const parentKey=k=>Object.hasOwn(subviews,k)?subviews[k]:k;
const stairEnds=[src.stair['上口中心'],src.stair['下口中心']];
function tint(on){
 gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,lut);
 gl.texSubImage2D(gl.TEXTURE_2D,0,src.bronzeSlot,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(on?[140,100,64,0]:src.colors[src.bronzeSlot]));
 cv.dataset.toned=String(on)
}
function closeUp(sign){
 activeFigure=sign;
 // 使用重排后各像的实际近景方位。
 const cx=(src.signs[0][2]+src.signs.at(-1)[2])*.5,cy=(src.signs[0][3]+src.signs.at(-1)[3])*.5;
 at=[sign[2],sign[3],(sign[4]+sign[5])/2];h0=Math.max(4.36,3.84/aspect);zoom=1;
 yaw=stops.get('N'+(20+sign[0])).y;elev=19;
 for(const b of $$('[data-zodiac]'))b.setAttribute('aria-pressed',String(b.dataset.zodiac===sign[1]));
 const note=$('#selectedAnimal');
 if(note)note.textContent=sign[1]+' · '+stops.get('N'+(20+sign[0])).note+' 单尊近景隐去邻像，点复位返回两列。';
 request()
}
function labels(axes,width,height){
 if(!opt.tags&&!opt.animal){pins.replaceChildren();return}
 const boxes=[],list=new Set([name,...major,...(height<390?near:[])]),children=[];
 // 与三维位置同步投影。只在原始剖视附近标记，离开画面、工具条或标注拥挤处自动隐藏。
 if(opt.tags&&stops.has(current)&&width<128&&cutFor(current)){
  const notes={
    W07:[[171.5,210-15.211,8.02,'南侧通道',.04,-.23],[171.5,210+15.211,8.02,'北侧通道',-.04,-.23],[173.97,210+2.04,8.02,'器材间门',-.052,.20,1]],
    P32:[[-145.42,-150.72,5.65,'湖侧停车',-.06,-.18],[-145.42,-140.34,5.65,'湖侧停车',.06,-.18],[-141.36,-145.54,5.12,'通往连廊',.068,.136,1]],
    H16:[[-274.51,-192.36,5.28,'三级（暂）',.096,.117,1],[-276.07,-188.32,7.42,'玻璃门',.073,-.19]],
    S09:stairEnds.map(([x,y,z],i)=>[x,y+.87,z,i?'右侧上行（暂）':'中桥上口',i ? .154 : -.163,i ? .054 : -.062,i])
  };
  for(const [px,py,pz,title,ax,ay,copper] of notes[current]||[]){
    const d=sub([px,py,pz],at),x=W*(.5+dot(axes[0],d)/width),y=H*(.5-dot(axes[1],d)/height);
    if(x<6||x>W-6||y<10||y>H-24||dot(axes[2],d)>cutFor(current))continue;
    const radius=title.length*6.6+12,tx=clamp(x+ax*W,radius+3,W-radius-4),ty=clamp(y+ay*H,37,H-54);
    if(ty<85&&tx<246||ty>H-130&&tx>W-76||Math.hypot(tx-x,ty-y)<28||boxes.some(([a,b,r])=>Math.abs(a-tx)<r+radius+6&&Math.abs(b-ty)<37))continue;
    const node=el('div',null,'landing'+(copper?' start':''));
    node.style.left=x+'px';node.style.top=y+'px';
    const line=el('i',node);line.style.width=Math.hypot(tx-x,ty-y)+'px';line.style.transform='rotate('+Math.atan2(ty-y,tx-x)+'rad)';
    const lab=el('span',node,'',title);lab.style.left=tx-x+'px';lab.style.top=ty-y+'px';
    children.push(node);boxes.push([tx,ty,radius]);
  }
 }
 if(opt.tags&&isStair(current)&&width<135){
  // 运行侧依 U13 暂定。下端标注挪至右手上行梯的中心。
  const pos=stairEnds.map(q=>{
    const v=[q[0],q[1]+.87,q[2]];
    const p=sub(v,at);
    return [W*(.5+dot(axes[0],p)/width),H*(.5-dot(axes[1],p)/height)]
  });
  const span=Math.hypot(pos[0][0]-pos[1][0],pos[0][1]-pos[1][1]);
  if(span>8)pos.forEach(([x,y],idx)=>{
    if(x<9||x>W-9||y<21||y>H-10)return;
    const [dx,dy]=pos[1-idx],s=(Math.abs(x-dx)>6?Math.sign(x-dx):idx?1:-1);
    const tx=clamp(x+s*(W<620?48:65),43,W-43),ty=clamp(y+(y-dy>12?1:-1)*(W<620?35:44),46,H-57);
    if(ty<86&&tx<230||ty>H-120&&tx>W-76)return;
    const node=el('div',null,'landing'+(idx?' start':''));
    node.style.left=x+'px';node.style.top=y+'px';
    const line=el('i',node);line.style.width=Math.hypot(tx-x,ty-y)+'px';line.style.transform='rotate('+Math.atan2(ty-y,tx-x)+'rad)';
    const lab=el('span',node,'',idx?'右侧上行（暂）':'中桥上口');
    lab.style.left=tx-x+'px';lab.style.top=ty-y+'px';
    children.push(node);boxes.push([tx,ty,42]);
  })
 }
 if(opt.animal&&width<117&&Math.min(width,height)>6.6){
  // 正俯视时从模型首尾两尊反算弧心，名称沿径向排在弧外。旋转后回到逐点标注。
  const arc=src.signs[0].slice(2,5).map((v,j)=>.5*(v+src.signs.at(-1)[j+2]));
  const center=sub(arc,at),cx=W*(.5+dot(axes[0],center)/width),cy=H*(.5-dot(axes[1],center)/height);
  const topView=['K04','S7.N'].includes(current)&&elev>89.9&&Math.cos(yaw*rad)>.999;
  for(const q of src.signs){
   const p=sub([q[2],q[3],q[5]+.1],at),x=W*(.5+dot(axes[0],p)/width),y=H*(.5-dot(axes[1],p)/height)-3;
   if(topView&&x>4&&x<W-4&&y>4&&y<H-4){
    const px=x-cx,py=y+3-cy,r=Math.hypot(px,py);
    const radius=Math.min(W-cx-15,cy-69,H-cy-48,Math.max(105,r+(W<660?25:37)));
    if(r>10&&radius>r+13&&radius>=96){
     const tx=cx+px*radius/r,ty=cy+py*radius/r;
     if(tx>13&&ty>58&&tx<W-13&&ty<H-42&&!(tx>W-53&&ty>H-145)){
      const line=el('i',null,'zodiac-link');
      line.style.left=x+'px';line.style.top=(y+3)+'px';line.style.width=(radius-r)+'px';line.style.transform='rotate('+Math.atan2(py,px)+'rad)';
      const btn=el('button',null,'pin zoo linked',q[1]);btn.style.left=tx+'px';btn.style.top=ty+'px';
      btn.title='近看'+q[1]+' · 排序为估计';btn.onclick=()=>closeUp(q);children.push(line,btn);boxes.push([tx,ty,15]);continue
     }
    }
   }
   if(x<16||x>W-17||y<39||y>H-19||(y<85&&x<250)||(x>W-79&&y>H-145))continue;
   if(boxes.some(([a,b])=>Math.abs(a-x)<26&&Math.abs(b-y)<29))continue;
   const btn=el('button',null,'pin zoo',q[1]);btn.style.left=x+'px';btn.style.top=y+'px';
   btn.title='近看'+q[1]+' · 排序为估计';btn.onclick=()=>closeUp(q);children.push(btn);boxes.push([x,y,15]);
  }
 }
 if(!opt.tags||(stops.has(current)&&width<128)){pins.replaceChildren(...children);return}
 for(const k of list){
  if(concealed.has(k))continue;
  if(compareLayer()===8&&['N4.05','N4.06','N4.09','N4.10'].includes(k))continue;
  const a=features[k];if(!a)continue;
  if(isStair(current)&&k==='S7.01')continue;
  if(isEast(current)&&['S7.01','S7.02','S7.P','S6.04'].includes(k))continue;
  if((current==='S7.N'||current==='S7.A'||width<44)&&k==='S7.P')continue;
  const z=k==='S7.T1'?42:(a.bounds&&a.kind!=='道路'?Math.min(a.bounds[1][2],54):a.z+2);
  const p=sub([a.x,a.y,z],at);
  let x=W*(.5+dot(axes[0],p)/width),y=H*(.5-dot(axes[1],p)/height)-6;
  let t=refNames[k]||a.title;if(t.length>15)t=t.slice(0,14)+'…';
  const radius=t.replace(/[\x00-\xff]/g,'').length*3.6+t.length*3.25+13;
  if(x<radius||x>W-radius||y<33||y>H-12||(y<87&&(x<270||x>W-89))||(y>H-145&&x>W-80))continue;
  if(boxes.some(([a,b,r])=>Math.abs(x-a)<radius+r+11&&Math.abs(y-b)<48))continue;
  if(y>H-53&&(x<215||x>W-226))continue;
  const btn=el('button',null,'pin'+(k===name?' chosen':''),t);
  btn.dataset.key=k;btn.style.left=x.toFixed(1)+'px';btn.style.top=y.toFixed(1)+'px';
  btn.title='定位 '+a.title;btn.onclick=()=>goto(k);
  children.push(btn);boxes.push([x,y,radius]);
  if(boxes.length>=(W<650?7:18))break
 }
 pins.replaceChildren(...children)
}
// v22 · 原机位。两种浏览共用同一套网格、图层、材质和阴影贴图。
// 取景框内可与静帧逐点对照。画幅以外仍渲染周边，方便从一栋楼转向另一栋楼。
const lenses=window.MAILU_LENSES;
if(!lenses||Object.keys(lenses.frames).length!==625)throw Error('原机位数据不完整，请检查 07_三维 文件夹。');
const nativeSelect=$('#nativeShots'),shotKeys=Object.keys(lenses.frames).sort(),guide=$('#printFrame'),
      nativeButton=$('#original'),hint=$('#hint'),hint0=hint.textContent;
let shot=null;
const tour=window.createMailuTour(lenses.frames,goto,src.tag);
const clusters='A 总图与鸟瞰|B 轴线与北区|C 片区总览|D 宿舍与地标|E 建筑与街道|F 景观与校园生活|G 校门|H 荟庐与西湖|I 实训楼一带|J 一二教与中轴|K 商街与教学区|L 教学楼与中至|M 明德广场|N 钟楼与生肖|P 停车与银杏|Q 商街、图书馆与公寓|R 楼宇近景|S 商街与食堂|T 至善广场|V 宿舍与教工公寓|W 看台与体育馆|X 高位查验|Y 林地与地标|Z 钟楼与生肖近景';
for(const title of clusters.split('|')){
 const group=el('optgroup',nativeSelect);group.label=title;
 for(const id of shotKeys.filter(k=>k[0]===title[0]))el('option',group,'',id+'　'+lenses.frames[id].n).value=id
}
nativeSelect.onchange=()=>{if(nativeSelect.value)goto('cam/'+nativeSelect.value)};
const lookupShot=k=>Object.hasOwn(lenses.frames,k)?lenses.frames[k]:null;
const recenter=(k,fallback='all')=>stops.has(k)||Object.hasOwn(features,k)||['north','south'].includes(k)?k:fallback;
function chooseFrame(k){
 const target=stops.get(k)?.frame,group=lenses.centres[parentKey(k)]||[];
 const preset=({all:'B55',north:'B55',south:'J42','S7.T1':'D02','S3.03':'R17','S3.02':'R16','S3.L':'R16','S3.B':'F12','R60':'B55','S7.P':'N19','S7.01':'S09','S7.02':'S51','S7.U':'S09','S7.E':'S09','S7.R':'S09','S4.T':'W32','S1.02':'T01'})[k];
 return [target?.split('#').at(-1),k,preset,...group,at[1]>390?'B55':'J42'].find(id=>lookupShot(id))
}
function edgeFrame(k){
 if(tour.relative(k))return;
 const i=shotKeys.indexOf(shot.id);
 goto('cam/'+shotKeys[(i+k+shotKeys.length)%shotKeys.length])
}
function toggleMode(on){
 document.body.classList.toggle('originalShot',on);
 $('#tags').disabled=on;$('#animal').disabled=on;
 $('#tags').checked=!on&&opt.tags;$('#animal').checked=!on&&opt.animal;
 nativeButton.textContent=on?'回鸟瞰':'原机位';nativeButton.title=on?'回到这个地点的自由旋转视图':'按工程取景，转头和前后移动';
 nativeButton.setAttribute('aria-pressed',String(on));guide.hidden=!on;
 if(!on){
  shot=null;nativeSelect.value='';hint.textContent=hint0;delete cv.dataset.original;delete cv.dataset.pose;
  $('#spin').textContent='旋转';$('#pickNote').hidden=true;
 }
}
nativeButton.onclick=()=>goto(shot?shot.home:'cam/'+chooseFrame(current));
function original(id,q,k='cam/'+id,section=null){
 const home=shot?.id===id?shot.home:recenter(q.lookup,recenter(id,recenter(q.area,q.p[1]>390?'north':'south')));
 current=k;activeFigure=null;name='';at=q.p.slice();[yaw,elev]=q.a;zoom=1;h0=q.s;
 // 对正交机位设置旋转中心。沿观察方向平移不改变正交投影。
 const dist=q.flat?(/^S1[2-7]$/.test(id)?56:clamp((at[2]-7)/Math.max(.025,Math.sin(elev*rad)),8,3000)):0;
 shot={...q,id,home,dist};if(dist)at=add(at,shotAxes()[2],-dist);
 toggleMode(true);switchBook(k);
 nativeSelect.value=id;album.value='';$('#pickNote').hidden=true;
 $('#spin').textContent=q.flat?'旋转':'转头';
 hint.textContent=q.flat?'拖动旋转　右键平移　滚轮缩放':'拖动转头　WASD 移动　Q 降 E 升　R 复位';
 $('#back').href='打开麦庐园.html#views/'+id;
 $('#pairedBook').href='打开麦庐园.html#'+(q.pair?'compare/':'views/')+id;
 const node=$('#info');node.replaceChildren();
 el('div',node,'id',id+'　/　'+(q.flat?'正交画幅 '+Number(q.s.toFixed(2))+' m':'透视机位 '+Number(q.s.toFixed(1))+' mm')+'　·　'+q.w+' × '+q.h);
 el('h2',node,'',q.n);
 if(section)el('p',node,'walkNote',section.note);
 const nav=el('div',node,'filmKeys');
 action(nav,'‹ 上一镜',()=>edgeFrame(-1));
 action(nav,'复位',()=>goto(k));action(nav,'下一镜 ›',()=>edgeFrame(1));
 const l=el('div',node);l.id='links';
 link(l,'本版大图 ↗','打开麦庐园.html#views/'+id);
 if(q.pair)link(l,'参考对照 ↗','打开麦庐园.html#compare/'+id);
 const topic=window.MAILU_TOURS.review?.[id];
 if(topic)link(l,'逐项回看 ↗','05_核对/'+src.tag+'/修订回看.html#'+topic);
 action(l,'切回自由旋转',()=>goto(home));
 if(q.area&&features[q.area])action(l,features[q.area].title,()=>goto(q.area));
 const near=[...(q.area&&lenses.centres[q.area]||[])].filter(j=>j!==id);
 if(near.length){
  const line=el('div',node,'nearKeys');el('span',line,'','同区');
  for(const j of near.slice(0,10)){const btn=action(line,j,()=>goto('cam/'+j));btn.title=lenses.frames[j].n}
 }
 if(!q.flat){
  const panel=el('div',node,'moveKeys');
  for(const [key,title]of [['a','向左'],['w','向前'],['d','向右'],['q','降低'],['s','向后'],['e','升高']]){
   const b=action(panel,title,()=>stepEye(key,1));b.dataset.step=key;b.title=key.toUpperCase()+' '+title;
  }
 }
 el('p',node,'note',(q.flat?(/^(W0[57]|S1[2-7])$/.test(id)?'原始角度为剖视。转动恢复遮挡。':'正交画幅可绕中心旋转。'):'可自由移镜，不模拟台阶高度或碰撞。')+
 '亮框为原始画幅。按 R 恢复构图。网页采用简化材质与光照，前景遮挡可能和静帧不同。'+
 (q.layer>1?'本镜采用'+({2:'横臂灯旧景',4:'隐去乔木的建筑核对层',8:'隐去新楼的旧照核对层',16:'银杏落叶期对照层'})[q.layer]+'。':''));
 $$('[data-place]').forEach(b=>b.classList.remove('on'));
 $('#panel').scrollTop=0;$('#find').value='';$('#matches').hidden=true;
 if(location.hash.slice(1)!==k)location.hash=k;
 request()
}
function shotAxes(){
 const a=basis(yaw,elev),t=shot.a[2]*rad,c=Math.cos(t),s=Math.sin(t);
 return [a[0].map((x,i)=>x*c+a[1][i]*s),a[1].map((x,i)=>x*c-a[0][i]*s),a[2]]
}
function lensGeometry(axes){
 const q=shot,s=Math.min(W/q.w,H/q.h),long=Math.max(q.w,q.h)*s;
 const lens=q.flat?1/q.s:q.s/36;
 const sx=2*long*q.x/W,sy=2*long*q.y/H,fx=2*long*lens*zoom/W,fy=2*long*lens*zoom/H;
 guide.style.width=(q.w*s)+'px';guide.style.height=(q.h*s)+'px';
 const pos=q.flat?add(at,axes[2],q.dist):at;
 // 与 stand9、detail9 和 render 中的正交剖视近裁面一致，转动视角恢复顶棚和对面店铺。
 const section={W05:72.4-14.7,W07:72.4-10.134,S12:52.42,S13:52.42,S14:52.42,S15:52.42,S16:54.17,S17:54.17}[q.id];
 const near=q.flat?(section&&Math.abs(yaw-q.a[0])<1&&Math.abs(elev-q.a[1])<1?section:.8)
                   :q.id==='S02'?1.15:q.id==='S09' ? .086:Math.max(.15,(pos[2]-48)*.28);
 const far=7800;
 const [R,U,B]=axes,D=B.map(x=>-x),w=q.flat?[0,0,0]:D,u=q.flat?1:0;
 const X=R.map((v,i)=>v*fx-sx*w[i]),Y=U.map((v,i)=>v*fy-sy*w[i]);
 const Z=D.map(v=>v*(q.flat?2:far+near)/(far-near)),z=-((q.flat?far+near:2*far*near)/(far-near));
 // 右、上、前 3 个局部基向量。Blender 的 shift_x 和 shift_y 都相对感光长边。
 const vp=new Float32Array([X[0],Y[0],Z[0],w[0],X[1],Y[1],Z[1],w[1],X[2],Y[2],Z[2],w[2],
        -dot(pos,X)-sx*u,-dot(pos,Y)-sy*u,-dot(pos,Z)+z,-dot(pos,w)+u]);
 // 近似围球先测六个平面，避免把视野外的几千株乔木逐个提交给显卡。
 const planes=[];
 for(const [normal,size,shift] of [[R,fx,sx],[U,fy,sy]])for(const e of [-1,1]){
  const m=normal.map((v,i)=>size*e*v+(1-shift*e)*w[i]);
  planes.push([m,u*(1-shift*e),Math.hypot(...m)])
 }
 // 更新时远处用低精度，近处保留窗框、字和栏杆。近景缩放不改变相机站位。
 const span=q.flat?1:Math.max(5,(pos[2]-8)*.46);
 const meter=span/(long*lens*zoom*scale);
 return {vp,pos,planes,D,near,far,meter,width:2*span/fx,height:2*span/fy,flat:q.flat,scale:meter/span}
}
function stepEye(key,amt=1){
 const step=Math.max(1.25,Math.min(18,(at[2]-10)*.12))*amt;
 const axes=basis(yaw,0);
 const vec={a:[axes[0],-1],d:[axes[0],1],s:[axes[1],-1],w:[axes[1],1],q:[[0,0,1],-1],e:[[0,0,1],1]}[key];
 at=add(at,vec[0],vec[1]*step);boundEye();request(true)
}
function boundEye(){
 at[0]=clamp(at[0],-1750,1750);at[1]=clamp(at[1],-1900,2100);at[2]=clamp(at[2],.2,1900);
 $('#pickNote').hidden=true;
}
function rotateShot(dx,dy){
 const sense=shot.flat ? .29:clamp(55*36/shot.s/Math.min(W,H)/zoom,.012,.4);
 yaw-=dx*sense;elev=clamp(elev+dy*sense,-89.9,90);request(true)
}
function grabShot(x,y){
 const axes=shotAxes(),r=lensGeometry(axes),st=r.meter*scale;
 at=add(add(at,axes[0],-x*st),axes[1],y*st);boundEye();request(true)
}
function identify(id,centerOn){
 const b=$('#pickNote');b.hidden=!id;
 if(!id)return;
 if(centerOn){goto(id);return}
 b.textContent=(refNames[id]||features[id]?.title||id)+'　转到鸟瞰 ↗';b.onclick=()=>goto(id)
}

const sizeRatios=[1,2,5,10,20,50,100,200,500];
function render(fast){
 if(W<1||H<1||suspended||gl.isContextLost())return;
 const axes=shot?shotAxes():basis(yaw,elev),film=shot?lensGeometry(axes):null;
 const h=film?film.height:h0/zoom,w=film?film.width:h*aspect,ppm=film?film.meter:w/cv.width;
 filterForeground(axes);
 const eyeView=film&&!film.flat;
 const focus=eyeView?clamp((at[2]-6)/Math.max(.08,axes[2][2]),18,1280):0;
 const shadeCentre=eyeView?add(at,axes[2],-focus):at;
 const shadeWidth=Math.min(1990,Math.max(95,eyeView?Math.max(112,focus*Math.min(2,Math.max(.57,52/shot.s/zoom))):Math.hypot(w,h)+65));
 const sunVP=ortho(shadeCentre,lightAxes,shadeWidth,shadeWidth);
 if(!fast&&opt.shadows){
  gl.bindFramebuffer(gl.FRAMEBUFFER,shade.fb);gl.viewport(0,0,lightSize,lightSize);gl.clear(gl.DEPTH_BUFFER_BIT);
  const cut=film&&film.flat&&film.near>1?shot.dist-film.near:cutFor(current),caster=cut?sectionDepth:depth;
  gl.useProgram(caster.p);gl.uniformMatrix4fv(caster.u.vp,false,sunVP);
  if(cut)gl.uniform4f(caster.u.clipPlane,...axes[2],dot(at,axes[2])+cut);
  gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1.2,1.6);
  drawScene(lightAxes,shadeCentre,shadeWidth,shadeWidth,Math.max(shadeWidth/lightSize,ppm)*1.23,false,'depth');
  gl.disable(gl.POLYGON_OFFSET_FILL)
 }
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.useProgram(view.p);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,lut);gl.uniform1i(view.u.card,0);
 gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,shade.z);gl.uniform1i(view.u.shadowMap,1);
 gl.uniformMatrix4fv(view.u.vp,false,film?film.vp:ortho(at,axes,w,h,cutFor(current)));
 gl.uniform1i(view.u.perspective,Number(!!eyeView));gl.uniform3fv(view.u.eyePos,at);
 const note=$('.cutstate');if(note){const text=nearGym()?'为看清门和楼梯，正交近景暂隐前排行道树，转动视角可恢复。':homes.has(current)?(inRange(stops.get(current))?(cutFor(current)?'近景已裁切前景并暂隐前排建筑，转动可恢复。':'正交核对暂隐前排遮挡建筑，转动可恢复。'):'当前显示周围建筑，复位可再看原角度。'):cutFor(current)?'近景已剖开前方遮挡，转动视角可看全景。':'已离开剖视角度，可点复位恢复。';if(note.textContent!==text)note.textContent=text}gl.uniformMatrix4fv(view.u.lamp,false,sunVP);
 gl.uniform3fv(view.u.sun,lightAxes[2]);gl.uniform3fv(view.u.eye,axes[2]);
 gl.uniform1i(view.u.shadow,Number(!fast&&opt.shadows));gl.uniform1i(view.u.white,Number(opt.white));
 gl.uniform1f(view.u.texel,1/lightSize);gl.uniform1f(view.u.bias,.52*shadeWidth/(lightSize*3700));
 const [visible,tri]=drawScene(axes,at,w,h,ppm,fast,'display',film);
 // 小图北向上，橙色箭头随目视方位逆转。这里的指北针相对视线顺转。
 // 不能用北向量在成像平面上的投影。水平仰视时它会反转，俯仰本身不应改变方位。
 $('#needle').style.transform='rotate('+yaw+'deg)';
 const bearing=((Math.round(-yaw)%360)+360)%360;
 const compass=$('#compass'),direction='朝向 '+bearing+'°（正北为 0°），点击朝北';
 if(compass.title!==direction){compass.title=direction;compass.setAttribute('aria-label',direction)}
 const length=sizeRatios.filter(k=>k*H/h<Math.min(W*.2,106)).at(-1)||1;
 $('#scale b').textContent=length+' m';$('#scale i').style.width=(length*H/h)+'px';
 $('#readout').textContent='X '+Math.round(at[0])+'　Y '+Math.round(at[1])+'　'+Math.round(elev)+'°';
 $('#runtime').textContent=(tri/1e4).toFixed(1)+' 万面';
 $('#qualityText').textContent=fast?'旋转与平移中':compareLayer()===16?'05 · 银杏落叶期':compareLayer()===8?'04 · 旧照核对':compareLayer()===4?'03 · 建筑核对':opt.early?'02 · 横臂灯':'01 · 装饰灯';
 cv.dataset.layer=String(compareLayer()||(opt.early?2:1));
 if(shot){
  pins.replaceChildren();
  cv.dataset.original=shot.id;
  cv.dataset.pose=[yaw,elev,shot.a[2]].map(v=>v.toFixed(4)).join(',');
  $('#readout').textContent=shot.id+'　'+(shot.flat?'正交画幅 '+(shot.s/zoom).toFixed(1)+' m':'机位高程 '+at[2].toFixed(1)+' m')+'　'+zoom.toFixed(2)+'×';
 }else labels(axes,w,h);
 if(gl.isContextLost())return;
 if(!wasFast&&!fast&&gl.getError()!==gl.NO_ERROR)throw Error('图形设备无法显示模型，请尝试图册或 Blender。');
 wasFast=fast;
 cv.dataset.items=visible;cv.dataset.triangles=tri;cv.dataset.quality=fast?'moving':'still';
 if(shot)tour.draw(at,yaw,shot.flat);
 cv.dataset.viewpoint=current;cv.dataset.zoom=zoom.toFixed(3);cv.dataset.center=at.map(v=>v.toFixed(1)).join(',');
 if(!$('#status').hidden)$('#status').hidden=true
}
function request(moving=false){
 quick=moving;clearTimeout(timer);
 if(moving)timer=setTimeout(()=>request(false),240);
 if(queued)return;
 queued=true;requestAnimationFrame(()=>{queued=false;try{render(quick)}catch(err){fail(err)}})
}
function fit(){
 const box=cv.getBoundingClientRect();if(box.width<80||box.height<80)return;
 W=box.width;H=box.height;
 scale=lightMode?Math.min(1,1536/W,1024/H):Math.min(window.devicePixelRatio||1,1.6,2380/W,1680/H);
 const nextW=Math.round(W*scale),nextH=Math.round(H*scale);if(cv.width!==nextW)cv.width=nextW;if(cv.height!==nextH)cv.height=nextH;aspect=W/H;
}
function camera(key){
 activeFigure=null;
 const st=stops.get(key);
 if(st){at=st.pos.slice();yaw=st.y;elev=st.e;h0=Math.max(st.tall,st.span/aspect);zoom=1;return}
 const f=features[key];
 if(isEast(key)){
  // Q01 为用户旧图方向，Q02 与 Q08 分别从北向正投影和东侧复核。机位由世界坐标确定。
  zoom=1;
  if(key==='S7.Q2'){at=[38.6,298.54,7];yaw=0;elev=90;h0=Math.max(55.55,78.2/aspect)}
  else if(key==='S7.Q8'){at=[41.6,298.14,9.7];yaw=115.21;elev=25.26;h0=Math.max(48.5,66./aspect)}
  else{at=[39.5,297.18,9.63];yaw=-85.66;elev=16.03;h0=Math.max(36.24,53.88/aspect)}
  return
 }
 if(['S7.U','S7.E','S7.P','S7.A','S7.N','S7.R'].includes(key)){
  zoom=1;
  if(isStair(key)){
   at=stairEnds[0].map((v,i)=>(v+stairEnds[1][i])*.5);
   if(key==='S7.E'){yaw=-55;elev=69;h0=Math.max(27,44/aspect);at[2]=8.6}
   else if(key==='S7.U'){yaw=87;elev=28;h0=Math.max(14,22/aspect);at[2]=8.3}
   else{yaw=0;elev=90;h0=Math.max(20,34/aspect)}
  }else if(key==='S7.N'){at=[-3,298.55,7];yaw=0;elev=90;h0=Math.max(42,63/aspect)}
  else if(key==='S7.A'){at=[20.97,298.52,6.97];yaw=-51;elev=20;h0=Math.max(6.1,10.2/aspect)}
  else{at=[-1.5,298.55,8];yaw=-102;elev=47;h0=Math.max(52,65/aspect)}
  return
 }
 let bounds=[-372,-440,0,403,867,52];yaw=aspect>=1.12?-69:-12;elev=56;
 if(key==='south'){bounds=[-372,-440,0,403,376,50];yaw=-18;elev=61}
 if(key==='north'){bounds=[-303,348,0,295,867,52];yaw=-16;elev=60}
 if(f){
  yaw=-28;elev=35;
  if(f.bounds&&['建筑','校门'].includes(f.kind))bounds=f.bounds.flat();
  else{
   let span=f.kind==='运动'?168:f.kind==='道路'?176:f.kind==='绿化'?162:94;
   bounds=[f.x-span/2,f.y-span/2,f.z,f.x+span/2,f.y+span/2,f.z+13]
  }
  if(key==='S7.T1'){bounds=[-147,132,8,-46,226,46];yaw=-67;elev=28}
  if(key==='S7.T2'){bounds=[-123,155,5,-69,201,45];yaw=25;elev=25}
  if(key==='S1.02'){bounds=[-74,-21,7,74,109,54];yaw=19;elev=36}
  if(key==='S7.01'){yaw=-52;elev=47}
  if(key==='S4.01'){yaw=69;elev=43}
  if(key==='S4.T'){yaw=-21;elev=63}
  if(key==='S7.G'){bounds=[-168,22,5,-35,325,48];yaw=-75;elev=52}
 }
 at=bounds.slice(0,3).map((x,i)=>(x+bounds[i+3])/2);
 const dims=bounds.slice(0,3).map((x,i)=>bounds[i+3]-x);
 const axes=basis(yaw,elev),size=i=>dot(axes[i].map(Math.abs),dims);
 h0=clamp(Math.max(size(0)/aspect,size(1))*(f?1.17:1.035),50,3400);zoom=1;
}
function link(host,title,url){let a=el('a',host,'',title);a.href=url;return a}
function action(host,label,fn){let b=el('button',host,'',label);b.onclick=fn;return b}
function explain(key){
 const raw=key;key=parentKey(key);
 const f=features[key],node=$('#info');node.replaceChildren();name=f?key:'';
 $('#back').href='打开麦庐园.html#map'+(f?'/'+key:'');
 album.value=stops.has(raw)?(signsAt.has(raw)?rowKeys[signsAt.get(raw).id[0]]:raw):'';
 if(stops.has(raw))fieldMeta(node,raw);
 else if(f){
  el('div',node,'id',key+'　/　'+f.region+'　·　'+f.kind);
  el('h2',node,'',isStair(raw)?'西段中桥双扶梯':f.title);
  el('p',node,'',key==='S7.T1'?'据位置补充记录 U01，水塔位于商业街与大学生活动中心之间的假山上。塔高约 28 m，山体高差约 5.65 m。高度和具体坐标均为估算。':f.done);
  const stepView=isStair(raw);
  el('div',node,'',stepView?'模型标高　上口 '+stairEnds[0][2]+' m　下口 '+stairEnds[1][2]+' m':'X '+f.x+'　Y '+f.y+'　Z '+Number(f.z).toFixed(2)+' m').id='coord';
  el('p',node,'note',key==='S7.T1'?'点“查看三者关系”从西侧看全景。勾选“移开山顶树冠”可直接查看塔基、山石和上山踏步。':f.note||f.status);
  const l=el('div',node);l.id='links';
  for(const [k,st]of stops)if(st.owner===key&&!signsAt.has(k))action(l,st.group===p4?st.title:st.title.split(' · ').at(-1),()=>goto(k));
  if(key==='S2.01')action(l,'临湖停车',()=>goto('P32'));
  if(key==='N2.07G'||key==='N1.01')action(l,'银杏大道',()=>goto('P35'));
  if(key==='S7.T1')action(l,'查看三者关系',()=>{camera('S7.G');at=[-94,178,17];yaw=-89;elev=45;h0=Math.max(234,385/aspect);zoom=1;request()});
  if(key==='S7.T1'||key==='S7.T2')action(l,'近看塔基',()=>{camera('S7.T2');$('#hill').checked=true;opt.hill=true;request()});
  if(key==='S7.02'){
   if(raw!=='S7.02')action(l,'从钟楼看东街',()=>goto('S7.02'));
   if(raw!=='S7.Q2')action(l,'俯视东段',()=>goto('S7.Q2'));
   if(raw!=='S7.Q8')action(l,'从二食堂回看',()=>goto('S7.Q8'));
   const studyCode=raw==='S7.Q2'?'Q02':raw==='S7.Q8'?'Q08':'Q01';
   link(l,'本版大图 ↗','打开麦庐园.html#views/'+studyCode);
   link(l,raw==='S7.Q2'?'校图对照 ↗':'照片对照 ↗','打开麦庐园.html#compare/'+(studyCode==='Q01'?'Q05':studyCode));
   link(l,'走进东街 ↗','打开麦庐园.html#views/Q07');
   action(l,'生肖两列',()=>goto('S7.N'));
   action(l,'西段中桥',()=>goto('S7.E'));
  }
  if(key==='S7.P'||key==='S7.01')action(l,'商业街东段',()=>goto('S7.02'));
  if(key==='S7.01'){
   action(l,'钟楼与围沿',()=>goto('N01'));
   if(raw!=='S7.E')action(l,'中桥扶梯',()=>goto('S7.E'));
   if(raw!=='S7.U')action(l,'从广场看上行',()=>goto('S7.U'));
   if(raw!=='S7.R')action(l,'俯视上下口',()=>goto('S7.R'));
   if(raw!=='S7.01')action(l,'看商业街西段',()=>goto('S7.01'));
   action(l,'十二生肖广场',()=>goto('S7.P'))
  }
  if(key==='S7.P'){
   action(l,'盘蛇细节',()=>goto('N19'));action(l,'逐尊检查',()=>goto('N21'));
   if(raw!=='S7.N')action(l,'俯视两列',()=>goto('S7.N'));
   if(raw!=='S7.P')action(l,'从钟楼看',()=>goto('S7.P'));
   if(raw!=='S7.A')action(l,'近看马与蛇',()=>goto('S7.A'));
   action(l,'中桥扶梯',()=>goto('S7.E'));
   link(l,'生肖照片对照 ↗','13_现场钟楼与生肖.html#N12')
  }
  const northBook={'S7.06':'D21','N2.07G':'D23',R39:'D26',R44:'D34',R46:'D43',R47:'D30','N2.01':'D37','N2.02':'D41','N2.03':'D31','N2.04':'D49','N2.07':'D29','N2.08':'D49'};
  const schoolBook={'N1.01':'B31','N1.02':'B40','N1.03':'B45',R46:'B59',R60:'B56',R61:'B60'};
  const roadBook={'N4.01':'I23','N1.01':'I34','N1.02':'I33','N1.03':'B45','N4.05':'I31','N4.06':'I31','N4.09':'I32','N4.10':'I32'};
  if(roadBook[key])link(l,'实训楼与北区教学路 ↗',exhibit(roadBook[key]));
  if(schoolBook[key])link(l,'北区教学与三教南园 ↗',exhibit(schoolBook[key]));
  if(northBook[key])link(l,'北区宿舍与道路 ↗',exhibit(northBook[key]));
  const parkBook={'N2.01':'D42','N2.02':'D43',R44:'D42',R46:'B57',R60:'B56',R61:'B60','N1.01':'D44'};
  if(parkBook[key])link(l,'楼后步道与石像 ↗',exhibit(parkBook[key]));
  if(['S7.01','S7.02','S5.03','S6.04'].includes(key))link(l,'商街与食堂 ↗','14_商街和食堂实景.html#'+({'S7.01':'S21','S7.02':'S44','S5.03':'S41','S6.04':'S53'})[key]);
  if(key==='S7.P'||key==='S7.01')link(l,'v09 对照 ↗','09_实地核对.html#'+({'S7.N':'K04','S7.A':'K05','S7.P':'K08','S7.R':'K11','S7.01':'S09'}[raw]||'K02'));
  link(l,'图册与资料 ↗',$('#back').href);
  const id=f.views[0];
  if(exhibit(id))link(l,'逐项对照 ↗',exhibit(id));
  if(id&&!exhibit(id)&&['S','W','M','H','P','T','G','R'].includes(id[0])&&Number(id.slice(1))>=1)link(l,'本版大图 ↗','打开麦庐园.html#views/'+id);
  if(key==='S1.02')link(l,'中庭照片对照 ↗','打开麦庐园.html#compare/J01');
  if(key==='S7.01')link(l,'扶梯照片对照 ↗','打开麦庐园.html#compare/S09');
  if(key==='S7.T1')link(l,'塔冠视线 ↗','打开麦庐园.html#compare/Y06');
 }else{
  const meta={all:['麦庐园南北区','沿菊圃路分为南北两区。点选建筑或地名可查看对应条目，双击建筑可以靠近。'],south:['南区','从南门沿明德广场、至善广场到图文信息大楼。西侧为林地与商业街，东侧可见和庐与田径场。'],north:['北区','北区教学、文化广场和生活区。西南侧缺口为校园用地外。新建宿舍的编号次序仍需核实。']}[key];
  el('div',node,'id','江西财经大学　/　'+(key==='all'?'全校鸟瞰':'区域鸟瞰'));el('h2',node,'',meta[0]);
  el('p',node,'',meta[1]);
  el('p',node,'note',key==='north'?'校方已提及实训楼暑期交付。西面按远景推定，南面入口按公开方案估绘。':'52 组建筑、4 组校门，另含道路、湖泊、运动场与林木。边界和高度按资料估算。');
  const l=el('div',node);l.id='links';
  for(const k of key==='north'?['P35','P34','G07','G08']:['P32','W01','H16','M11','T01','S09','S02','P35'])action(l,({P32:'一教停车',W01:'西看台',H16:'荟庐入口',M11:'地图植坛',T01:'至善篱字',S09:'双扶梯',S02:'快递店招',P35:'银杏大道',P34:'行道树',G07:'七号门',G08:'八号门'})[k],()=>goto(k));
  link(l,'钟楼与生肖 ↗','11_生肖与钟楼.html');link(l,'教学楼与中至 ↗','10_教学楼核对.html');link(l,'校门与商街 ↗','现场总索引.html#F119');
 }
 $$('[data-place]').forEach(b=>b.classList.toggle('on',b.dataset.place===(isStair(raw)?'S7.E':key)));
 $('#panel').scrollTop=0;$('#find').value='';$('#matches').hidden=true
}
// 第三、四层直接使用 Blender 已验证的可见组合，退出后保留原先的显示选择。
const winter15=new Set([21,22,23,24,25,26,28,29,30,31,32,33,50,51,52,53,54].map(n=>'D'+n));
function compareLayer(){return shot&&shot.layer>1?shot.layer:winter15.has(current)?16:current==='V37'?8:current==='V36'||current==='V34'?4:0}
function switchBook(k){
 const view=compareLayer();
 for(const id of ['leaves','hill','early']){
  const input=$('#'+id);input.disabled=!!view||(id==='hill'&&!opt.leaves);
  input.checked=view?false:opt[id];
 }
 const take=stops.get(k);
 const paired=exhibit(take?.frame||'')||(take?'打开麦庐园.html#views/'+take.frame:null);
 $('#pairedBook').href=paired||(['S3.B','S3.L','S3.02','S3.03'].includes(k)?'23_群庐与英庐东湖.html':['R46','R60','R61'].includes(k)?exhibit(({R46:'B57',R60:'B56',R61:'B60'})[k]):['S2.C','S2.03','S2.01','S3.01'].includes(k)?'22_教学区院落与连廊.html':['N4.01','N4.05','N4.06','N4.09','N4.10'].includes(k)?'21_实训大楼与机位对照.html':['S7.01','S7.02','S5.03','S6.04'].includes(k)?'14_商街和食堂实景.html':k==='S7.P'?'13_现场钟楼与生肖.html':['N1.01','N1.02','N1.03'].includes(k)?'16_北区教学与餐饮.html':['SB13','R03','S1.P1'].includes(k)?'17_一二教与中轴核对.html':['S7.15','R20','S4.01','S1.02','S1.P2'].includes(k)?'18_至善广场与校园步道.html':['S2.02','S2.L','S2.P','S2.B','R15','R19'].includes(k)?'19_荟庐西湖实景.html':k==='S7.T1'?'打开麦庐园.html#compare/Y06':['S4.03','S4.04','S4.T','S4.F','S4.W','S4.E'].includes(k)?'20_体育馆与田径场核对.html':k==='R39'||k==='N2.07G'||k==='S7.06'?'15_北区宿舍沿路核对.html':k.startsWith('N2.')||homes.has(k)?'12_宿舍逐栋核对.html':features[k]?'打开麦庐园.html#map/'+k:'打开麦庐园.html#map');
}
function goto(k,move=true){
 const section=tour.resolve(k);
 if(section)return original(section.id,lookupShot(section.id),k,section);
 if(k.startsWith('cam/')&&lookupShot(k.slice(4)))return original(k.slice(4),lookupShot(k.slice(4)));
 if(shot){toggleMode(false);move=true}
 if(!['all','north','south'].includes(k)&&!Object.hasOwn(features,parentKey(k)))k='all';
 activeFigure=null;current=k;switchBook(k);if(move)camera(k);explain(k);
 if(location.hash.slice(1)!==k)location.hash=k;
 request()
}
function pick(x,y,centerOn=false){
 const axes=shot?shotAxes():basis(yaw,elev),h=h0/zoom,step=h/H;
 const here=add(add(at,axes[0],(x-W/2)*step),axes[1],(H/2-y)*step);
 gl.bindFramebuffer(gl.FRAMEBUFFER,cursor.fb);gl.viewport(0,0,1,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.useProgram(picking.p);
 if(shot){
  const film=lensGeometry(axes),p=film.vp.slice();
  // 从同一投影矩阵取光标下的一点，保留深度与剖切。
  for(let i=0;i<16;i+=4){
   p[i]=(p[i]-(2*x/W-1)*p[i+3])*W;
   p[i+1]=(p[i+1]-(1-2*y/H)*p[i+3])*H
  }
  gl.uniformMatrix4fv(picking.u.vp,false,p);
  drawScene(axes,at,W,H,0,false,'pick',film)
 }else{
  gl.uniformMatrix4fv(picking.u.vp,false,ortho(here,axes,step,step,cutFor(current)));
  drawScene(axes,here,step*2,step*2,0,false,'pick')
 }
 const p=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
 const id=keys[p[0]+256*p[1]];
 if(shot){identify(id,centerOn);return}
 if(id){goto(id,centerOn);return}
 if(centerOn){translate(W/2-x,H/2-y);magnify(1.65)}
}
let panning=false,points=new Map(),down=null,travel=false;
function translate(x,y){
 if(shot)return grabShot(x,y);
 const axes=basis(yaw,elev),st=h0/zoom/H;
 at=add(at,axes[0],-x*st);
 // 看招牌等正立面时在成像平面中移动，保持裁切深度；地面导览仍随路面平移。
 if(stops.has(current)||elev<17||h0/zoom<12){
  at=add(at,axes[1],y*st);
  at[0]=clamp(at[0],-500,530);at[1]=clamp(at[1],-575,990);at[2]=clamp(at[2],-6,125);
  request(true);return
 }
 at[0]=clamp(at[0]-Math.sin(yaw*rad)*y*st/Math.max(.28,Math.sin(elev*rad)),-500,530);
 at[1]=clamp(at[1]+Math.cos(yaw*rad)*y*st/Math.max(.28,Math.sin(elev*rad)),-575,990);
 request(true)
}
function magnify(f,x=W/2,y=H/2){
 if(shot){zoom=clamp(zoom*f,shot.flat ? .08 : Math.min(1,10.5/shot.s),shot.flat?36:12);request(true);return}
 const before=zoom;zoom=clamp(before*f,Math.min(1,h0/3400),Math.max(1,h0/Math.max(2.4,1.68/aspect)));
 translate((x-W/2)*(1-zoom/before),(y-H/2)*(1-zoom/before))
}
cv.oncontextmenu=e=>e.preventDefault();
cv.onpointerdown=e=>{
 cv.setPointerCapture(e.pointerId);cv.classList.add('grab');cv.focus({preventScroll:true});points.set(e.pointerId,[e.clientX,e.clientY]);
 if(points.size===1){down=[e.clientX,e.clientY,!!(e.shiftKey||e.button===2||e.button===1||panning)];travel=false}else travel=true
};
cv.onpointermove=e=>{
 const a=points.get(e.pointerId);if(!a||!down)return;
 const dx=e.clientX-a[0],dy=e.clientY-a[1];
 if(Math.hypot(e.clientX-down[0],e.clientY-down[1])>3)travel=true;
 if(!travel)return;
 if(points.size===2){
  const b=Array.from(points.entries()).find(([k])=>k!==e.pointerId)[1];
  let dist=Math.hypot(a[0]-b[0],a[1]-b[1]);
  if(dist>14)magnify(Math.hypot(e.clientX-b[0],e.clientY-b[1])/dist);
  translate(dx*.5,dy*.5)
 }else if(down[2])translate(dx,dy);
 else if(shot)rotateShot(dx,dy);
 else{yaw-=dx*.31;elev=clamp(elev+dy*.23,7,90);request(true)}
 points.set(e.pointerId,[e.clientX,e.clientY])
};
cv.onpointerup=e=>{
 if(points.has(e.pointerId)&&points.size===1&&!travel&&e.button===0){
  const rect=cv.getBoundingClientRect();pick(e.clientX-rect.left,e.clientY-rect.top)
 }
 points.delete(e.pointerId);if(!points.size){cv.classList.remove('grab');down=null;if(travel)request()}
};
cv.onpointercancel=()=>{points.clear();down=null;cv.classList.remove('grab');request()};
cv.ondblclick=e=>{const b=cv.getBoundingClientRect();pick(e.clientX-b.left,e.clientY-b.top,true)};
cv.addEventListener('wheel',e=>{e.preventDefault();const b=cv.getBoundingClientRect();magnify(Math.exp(-clamp(e.deltaY*(e.deltaMode===1?19:1),-490,490)*.00156),e.clientX-b.left,e.clientY-b.top)},{passive:false});
$('#mode').onclick=()=>{panning=!panning;$('#spin').classList.toggle('on',!panning);$('#pan').classList.toggle('on',panning)};
$('#birds').onclick=()=>{if(shot)goto(shot.home);if(isEast(current)&&zoom===1){goto('S7.Q2');return}if(current==='S7.P'&&zoom===1){goto('S7.N');return}if(isStair(current)&&zoom===1){goto('S7.R');return}yaw=0;elev=90;if(['all','south','north'].includes(current)&&zoom===1)h0=Math.max(current==='all'?1395:current==='south'?890:577,837/aspect);request()};
$('#compass').onclick=()=>{yaw=0;request()};
$('#reset').onclick=()=>goto(current);
$('#plus').onclick=()=>magnify(1.45);$('#minus').onclick=()=>magnify(1/1.45);
$('#expand').onclick=()=>{document.body.classList.toggle('wide');$('#expand').title=document.body.classList.contains('wide')?'展开侧栏':'收起侧栏';fit();request()};
for(const k in opt){
 const b=$('#'+k);b.checked=opt[k];b.onchange=()=>{
  opt[k]=b.checked;if(k==='bronze')tint(opt[k]);if(k==='leaves')$('#hill').disabled=!b.checked;request()
 }
}
const search=$('#find'),results=$('#matches');
function find(){
 const norm=v=>v.replace(/\s/g,'').toLowerCase(),s=norm(search.value);
 const rank=Array.from(new Set([...major,...keys.slice(1)])).filter(k=>{
  const a=features[k];return a&&norm([k,a.title,a.kind,a.region,refNames[k]||'',k==='S7.01'?'横桥双扶梯自动扶梯电梯上行入口中桥':k==='S7.02'?'东段敞开街口二食堂东街走廊商业街AB栋':k==='S7.P'?'铜像雕像新民广场生肖十二生肖广场':''].join(' ')).includes(s)
 });
 results.replaceChildren();
 let take=0;
 if(s){
  for(const [k,st] of stops){
   const card=signsAt.get(k);
   if(!norm(card?[card.id,card.title,card.face,card.level,card.ref].join(' '):k+' '+st.title).includes(s))continue;
   const btn=el('button',results);btn.dataset.key=k;el('b',btn,'',card?card.id:st.frame);btn.append(st.title);
   btn.onclick=()=>{goto(k);search.blur();if(innerWidth<=800)window.scrollTo(0,0)};
   if(++take>=18)break
  }
 }
 for(const k of rank.slice(0,28-take)){
  const btn=el('button',results);btn.dataset.key=k;el('b',btn,'',k);btn.append(features[k].title);
  btn.onclick=()=>{goto(k);search.blur();if(innerWidth<=800)window.scrollTo(0,0)}
 }
 if(!take&&rank.length===0)el('span',results,'label','暂无可定位条目，待核记录见图册');
 results.hidden=false
}
search.oninput=find;search.onfocus=find;
search.onkeydown=e=>{
 if(e.key==='Escape'){results.hidden=true;search.blur()}
 if(e.key==='Enter')results.querySelector('button')?.click();
 if(e.key==='ArrowDown'){e.preventDefault();results.querySelector('button')?.focus()}
};
results.onkeydown=e=>{
 if(e.key==='Escape'){results.hidden=true;cv.focus()}
 if(e.key==='ArrowDown'){e.preventDefault();e.target.nextElementSibling?.focus()}
 if(e.key==='ArrowUp'){e.preventDefault();(e.target.previousElementSibling||search).focus()}
};
document.addEventListener('pointerdown',e=>{if(!e.target.closest('#search'))results.hidden=true});
document.addEventListener('keydown',e=>{
 if(e.target.closest('input,summary,select,#matches')||e.ctrlKey||e.metaKey||e.altKey)return;
 const press=e.key.toLowerCase();
 if(shot){
  if('wasdqe'.includes(press)&&press.length===1&&!shot.flat){stepEye(press,e.shiftKey?3:e.repeat ? .24:1);e.preventDefault();return}
  if(press==='escape'){e.preventDefault();goto(shot.home);return}
  if(press==='['||press===']'){e.preventDefault();edgeFrame(press===']'?1:-1);return}
  if(press==='arrowup'||press==='arrowdown'){
   elev=clamp(elev+(press==='arrowup'?-5:5),-89.9,90);e.preventDefault();request(true);return
  }
 }
 switch(press){
  case 'arrowleft':yaw+=8;break;case 'arrowright':yaw-=8;break;case 'arrowdown':elev=clamp(elev-6,7,90);break;case 'arrowup':elev=clamp(elev+6,7,90);break;
  case 'w':translate(0,46);break;case 's':translate(0,-46);break;case 'a':translate(46,0);break;case 'd':translate(-46,0);break;
  case 'r':$('#reset').click();break;case 'f':$('#birds').click();break;case '+':case '=':magnify(1.3);break;case '-':magnify(1/1.3);break;
  case 'escape':if(document.body.classList.contains('wide'))$('#expand').click();break;default:return
 }
 e.preventDefault();request(true)
});
$$('[data-place]').forEach(b=>b.onclick=()=>goto(b.dataset.place));
const keyFromURL=()=>location.hash.slice(1)||'all';
window.addEventListener('hashchange',()=>{if(keyFromURL()!==current)goto(keyFromURL())});
new ResizeObserver(()=>{const old=aspect;fit();if(!shot&&Math.abs(old-aspect)>.2&&zoom===1)camera(current);request()}).observe($('#field'));
fit();goto(keyFromURL());
}catch(e){fail(e)}
})();


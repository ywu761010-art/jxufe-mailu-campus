'use strict';
/* 仅本地运行。依赖 WebGL 2 和内置的 gzip 解码，不使用网页地图或网络字体。 */
(async()=>{
const $=s=>document.querySelector(s),$$=s=>Array.from(document.querySelectorAll(s)),el=(tag,parent,cls,value)=>{
 const a=document.createElement(tag);if(cls)a.className=cls;if(value!=null)a.textContent=value;if(parent)parent.appendChild(a);return a
};
function fail(err){$('#status').hidden=false;$('.spinner').hidden=true;$('#waitTitle').textContent='暂时无法显示三维场景';$('#waitText').textContent=err.message||String(err);console.error(err)}
try {
if(!window.MAILU_PACK)throw Error('请保留同一目录下的“07_三维”文件夹和校区数据。');
if(!window.DecompressionStream)throw Error('当前浏览器无法解压本地数据，请用本机新版 Edge 或直接查看图册。');
const cv=$('#campus'),gl=cv.getContext('webgl2',{alpha:true,antialias:true,depth:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});
if(!gl)throw Error('此浏览器未开启 WebGL 2。可使用图册中的照片对照或打开 Blender 主工程。');
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();fail(new Error('图形设备已暂停。请等待其他出图任务结束后刷新，或直接打开图册。'))});
cv.addEventListener('webglcontextrestored',()=>location.reload());
const delay=()=>new Promise(r=>requestAnimationFrame(r));
await delay();
const parts=window.MAILU_PACK.map(x=>{let str=atob(x),arr=new Uint8Array(str.length);for(let i=0;i<str.length;i++)arr[i]=str.charCodeAt(i);return arr});
window.MAILU_PACK=null;
let packed=await new Response(new Blob(parts).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();parts.length=0;
const n=new DataView(packed).getUint32(0,true),offset=Math.ceil((4+n)/4)*4;
const src=JSON.parse(new TextDecoder().decode(new Uint8Array(packed,4,n)));
if(src.tag!=='v08'||packed.byteLength!==offset+src.bytes)throw Error('数据不完整，请检查下载的项目。');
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
function ortho(at,axes,w,h){
 const R=axes[0].map(x=>x*2/w),U=axes[1].map(x=>x*2/h),B=axes[2].map(x=>-x/1850);
 return new Float32Array([R[0],U[0],B[0],0,R[1],U[1],B[1],0,R[2],U[2],B[2],0,-dot(at,R),-dot(at,U),-dot(at,B),1])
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
'layout(location=0) in vec4 a;',
'layout(location=1) in vec4 m0;layout(location=2) in vec4 m1;layout(location=3) in vec4 m2;',
'layout(location=4) in vec2 item;',
'uniform mat4 vp; out vec3 world; flat out vec3 meta;',
'void main(){vec4 q=vec4(a.xyz/65535.,1.);world=vec3(dot(q,m0),dot(q,m1),dot(q,m2));meta=vec3(a.w,item);gl_Position=vp*vec4(world,1.);}'
].join('\n');
const depth=program(vsrc,'void main(){}');
const picking=program(vsrc,'flat in vec3 meta;out vec4 color;void main(){float id=meta.y;color=vec4(mod(id,256.),floor(id/256.),0.,255.)/255.;}');
const view=program(vsrc,[
'in vec3 world; flat in vec3 meta;out vec4 color;',
'uniform mat4 lamp;uniform vec3 sun,eye;uniform sampler2D card,shadowMap;uniform bool shadow,white;uniform float texel,bias;',
'float occult(vec3 at,float d){',
' vec3 s=(lamp*vec4(at,1.)).xyz*.5+.5;',
' if(any(lessThan(s.xy,vec2(.006)))||any(greaterThan(s.xy,vec2(.994))))return 1.;',
' float soft=0.;float t=s.z-bias*(1.1+2.2*(1.-d));',
' for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){vec2 p=s.xy+vec2(i,j)*texel;soft+=step(t,texture(shadowMap,p).r);}',
' return soft/9.;}',
'void main(){',
' vec3 N=normalize(cross(dFdx(world),dFdy(world)));',
' if(dot(N,eye)<0.)N=-N;',
' vec4 sampleColor=texelFetch(card,ivec2(int(meta.x+.5),0),0);',
' vec3 base=sampleColor.rgb;float opt=floor(sampleColor.a*255.+.5);',
' if(white&&meta.z>.5){base=mix(vec3(.83,.83,.79),base,.09);opt=0.;}',
' float d=max(0.,dot(N,sun));float up=clamp(.5+.5*N.z,0.,1.);',
' float v=shadow?occult(world,d):1.;float lit=d*v;',
' vec3 sky=mix(vec3(.549,.573,.571),vec3(.834,.858,.905),up);',
' vec3 finalColor=base*(sky+vec3(.376,.335,.265)*lit);',
' if(opt==1.)finalColor=base*(.79+.16*up+.15*v+.15*d);',
' if(opt==2.||opt==3.){float rim=pow(1.-clamp(dot(N,eye),0.,1.),2.);finalColor=mix(finalColor,vec3(.59,.773,.83),.13+.37*rim);}',
' if(opt==3.&&mod(floor(gl_FragCoord.x)+floor(gl_FragCoord.y),2.)<1.)discard;',
' color=vec4(clamp(finalColor,0.,1.),1.);}'
].join('\n'));
function texture(fmt,w,h,type,data=null){
 let t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
 gl.texImage2D(gl.TEXTURE_2D,0,fmt,w,h,0,fmt===gl.RGBA8?gl.RGBA:gl.DEPTH_COMPONENT,type,data);return t
}
if(src.colors.length>gl.getParameter(gl.MAX_TEXTURE_SIZE))throw Error('当前设备的色卡纹理宽度不足，请改用图册。');
const lut=texture(gl.RGBA8,src.colors.length,1,gl.UNSIGNED_BYTE,new Uint8Array(src.colors.flat()));
const lightSize=Math.min(2048,gl.getParameter(gl.MAX_TEXTURE_SIZE)),lightAxes=basis(-38,56);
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
for(const [vo,nv,io,width,counts,instances]of src.meshes){
 const vao=gl.createVertexArray();gl.bindVertexArray(vao);
 buffer(gl.ARRAY_BUFFER,new Uint16Array(packed,offset+vo,nv*4),gl.STATIC_DRAW);
 gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,4,gl.UNSIGNED_SHORT,false,8,0);
 let I=width===2?Uint16Array:Uint32Array;
 buffer(gl.ELEMENT_ARRAY_BUFFER,new I(packed,offset+io,counts[0]*3),gl.STATIC_DRAW);
 const work=new Float32Array(instances.length*14),use=gl.ARRAY_BUFFER;
 for(const [m,center,radius,scale,mask,flag,k]of instances){
  const item=features[k],isB=item&&['建筑','校门'].includes(item.kind)||k==='S7.T1';
  m.push(keyID.get(k)||0,isB?1:0)
 }
 const attrs=buffer(use,work.byteLength,gl.DYNAMIC_DRAW);
 for(let j=0;j<4;j++){gl.enableVertexAttribArray(j+1);gl.vertexAttribPointer(j+1,j===3?2:4,gl.FLOAT,false,56,j*16);gl.vertexAttribDivisor(j+1,1)}
 batches.push({vao,attrs,work,instances,counts,idx:width===2?gl.UNSIGNED_SHORT:gl.UNSIGNED_INT});
 total+=instances.length
}
if(total!==src.instances)throw Error('实例统计与网格数据不符。');
packed=null;
gl.bindVertexArray(null);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.disable(gl.DITHER);
gl.clearColor(0,0,0,0);gl.clearDepth(1);
const opt={leaves:true,hill:false,white:false,early:false,shadows:true,tags:true,bronze:false,animal:false};
let current='all',name='',zoom=1,yaw=-66,elev=52,at=[6,193,12],h0=1080,aspect=1,W=1,H=1,scale=1,queued=false,timer=0,quick=false,wasFast=false;
function drawScene(axes,center,w,h,meter,fast,pass){
 const bit=opt.early?2:1;let visible=0,tri=0;
 const lvls=src.levels,halfW=w*.5,halfH=h*.5;
 for(const group of batches){
  let n=0,sc=Infinity,trees=false;
  for(const [m,pos,radius,size,mask,flag,k]of group.instances){
   if(!(bit&mask)||(!opt.leaves&&flag)||(opt.hill&&flag>=3))continue;
   const delta=sub(pos,center);
   if(Math.abs(dot(delta,axes[0]))>halfW+radius||Math.abs(dot(delta,axes[1]))>halfH+radius)continue;
   if(radius<meter*(fast?1.3:.17))continue;
   trees=flag>0;sc=Math.min(sc,size);
   group.work.set(m,n*14);n++
  }
  if(!n)continue;
  const limit=Math.pow(meter/sc,2)*(trees?(fast?1.8:.161):(fast ? .21 : .004));
  let level=0;
  if(pass!=='pick')while(level<lvls.length&&lvls[level]<limit)level++;
  if(trees)while(level&&group.counts[level]<(fast?13:50))level--;
  const count=group.counts[level]*3;if(!count)continue;
  gl.bindVertexArray(group.vao);gl.bindBuffer(gl.ARRAY_BUFFER,group.attrs);
  gl.bufferSubData(gl.ARRAY_BUFFER,0,group.work,0,n*14);
  gl.drawElementsInstanced(gl.TRIANGLES,count,group.idx,0,n);visible+=n;tri+=n*count/3
 }
 gl.bindVertexArray(null);return [visible,tri]
}
const refNames={
 'S1.01':'南门','S1.02':'图文信息大楼','S2.01':'一教','S3.01':'二教','S4.01':'大学生活动中心','S4.02':'大礼堂','S4.03':'体育馆','S4.T':'田径场',
 'S7.01':'商业街西段','S7.02':'商业街东段','S7.T1':'假山水塔','S7.P':'十二生肖广场','S6.01':'和庐 A','S6.02':'和庐 B','S6.03':'和庐 C',
 'N1.01':'三教','N1.02':'中至大楼','N4.01':'实训楼 · 方案','N3.M':'管理思想文化园','N3.R':'红色文化广场','S7.06':'6 号门','N2.07G':'7 号门','N1.08':'8 号门'
};
const major=['S7.T1','S4.01','S7.01','S1.02','N1.01','S4.T','S1.01','N1.02','S2.01','S3.01','N4.01','S4.03','S6.02','N3.R','N2.03','S5.11','S7.P','S2.L','S3.L','N1.08','N2.07G','S4.02','S7.02','S7.06'];
const near=Object.keys(features).filter(k=>['校门','广场','水景','运动','建筑'].includes(features[k].kind));
const pins=$('#pins');
const isStair=k=>['S7.E','S7.R','S7.U'].includes(k);
const isEast=k=>['S7.02','S7.Q2','S7.Q8'].includes(k);
const subviews={'S7.Q2':'S7.02','S7.Q8':'S7.02','S7.U':'S7.01','S7.E':'S7.01','S7.A':'S7.P','S7.N':'S7.P','S7.R':'S7.01'};
const parentKey=k=>Object.hasOwn(subviews,k)?subviews[k]:k;
const stairEnds=[src.stair['上口中心'],src.stair['下口中心']];
function tint(on){
 gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,lut);
 gl.texSubImage2D(gl.TEXTURE_2D,0,src.bronzeSlot,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(on?[140,100,64,0]:src.colors[src.bronzeSlot]));
 cv.dataset.toned=String(on)
}
function closeUp(sign){
 at=[sign[2],sign[3],(sign[4]+sign[5])/2];h0=Math.max(9,15/aspect);zoom=1;yaw=-72;elev=26;request()
}
function labels(axes,width,height){
 if(!opt.tags){pins.replaceChildren();return}
 const boxes=[],list=new Set([name,...major,...(height<390?near:[])]),children=[];
 if(isStair(current)&&width<135){
  // 两个点始终跟随 Blender 上下口，刻意不标单侧运行方向。
  const pos=stairEnds.map(v=>{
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
    const lab=el('span',node,'',idx?'上行入口':'中桥上口');
    lab.style.left=tx-x+'px';lab.style.top=ty-y+'px';
    children.push(node);boxes.push([tx,ty,42]);
  })
 }
 if(opt.animal&&width<117){
  for(const q of src.signs){
   const p=sub([q[2],q[3],q[5]+.1],at),x=W*(.5+dot(axes[0],p)/width),y=H*(.5-dot(axes[1],p)/height)-3;
   if(x<16||x>W-17||y<39||y>H-19||(y<85&&x<250)||(x>W-79&&y>H-145))continue;
   if(boxes.some(([a,b])=>Math.abs(a-x)<26&&Math.abs(b-y)<29))continue;
   const btn=el('button',null,'pin zoo',q[1]);btn.style.left=x+'px';btn.style.top=y+'px';
   btn.title='近看'+q[1]+' · 排序为估计';btn.onclick=()=>closeUp(q);children.push(btn);boxes.push([x,y,15]);
  }
 }
 for(const k of list){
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
const sizeRatios=[1,2,5,10,20,50,100,200,500];
function render(fast){
 const axes=basis(yaw,elev),h=h0/zoom,w=h*aspect,ppm=w/cv.width;
 if(W<1||H<1)return;
 const shadeWidth=Math.min(1910,Math.max(95,Math.hypot(w,h)+65));
 const sunVP=ortho(at,lightAxes,shadeWidth,shadeWidth);
 if(!fast&&opt.shadows){
  gl.bindFramebuffer(gl.FRAMEBUFFER,shade.fb);gl.viewport(0,0,lightSize,lightSize);gl.clear(gl.DEPTH_BUFFER_BIT);
  gl.useProgram(depth.p);gl.uniformMatrix4fv(depth.u.vp,false,sunVP);
  gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1.2,1.6);
  drawScene(lightAxes,at,shadeWidth,shadeWidth,Math.max(shadeWidth/lightSize,ppm)*1.23,false,'depth');
  gl.disable(gl.POLYGON_OFFSET_FILL)
 }
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.useProgram(view.p);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,lut);gl.uniform1i(view.u.card,0);
 gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,shade.z);gl.uniform1i(view.u.shadowMap,1);
 gl.uniformMatrix4fv(view.u.vp,false,ortho(at,axes,w,h));gl.uniformMatrix4fv(view.u.lamp,false,sunVP);
 gl.uniform3fv(view.u.sun,lightAxes[2]);gl.uniform3fv(view.u.eye,axes[2]);
 gl.uniform1i(view.u.shadow,Number(!fast&&opt.shadows));gl.uniform1i(view.u.white,Number(opt.white));
 gl.uniform1f(view.u.texel,1/lightSize);gl.uniform1f(view.u.bias,.52*shadeWidth/(lightSize*3700));
 const [visible,tri]=drawScene(axes,at,w,h,ppm,fast,'display');
 $('#needle').style.transform='rotate('+Math.atan2(axes[0][1],axes[1][1])+'rad)';
 const length=sizeRatios.filter(k=>k*H/h<Math.min(W*.2,106)).at(-1)||1;
 $('#scale b').textContent=length+' m';$('#scale i').style.width=(length*H/h)+'px';
 $('#readout').textContent='X '+Math.round(at[0])+'　Y '+Math.round(at[1])+'　'+Math.round(elev)+'°';
 $('#runtime').textContent=(tri/1e4).toFixed(1)+' 万面';
 $('#qualityText').textContent=fast?'旋转与平移中':(opt.early?'02 · 横臂灯':'01 · 装饰灯');
 labels(axes,w,h);
 if(!wasFast&&!fast&&gl.getError()!==gl.NO_ERROR)throw Error('图形设备无法显示模型，请尝试图册或 Blender。');
 wasFast=fast;
 cv.dataset.items=visible;cv.dataset.triangles=tri;cv.dataset.quality=fast?'moving':'still';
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
 scale=Math.min(window.devicePixelRatio||1,1.6,2380/W,1680/H);
 const nextW=Math.round(W*scale),nextH=Math.round(H*scale);if(cv.width!==nextW)cv.width=nextW;if(cv.height!==nextH)cv.height=nextH;aspect=W/H;
}
function camera(key){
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
  else if(key==='S7.A'){at=[18.1,298.52,7.27];yaw=-51;elev=20;h0=Math.max(6.1,10.2/aspect)}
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
 if(f){
  el('div',node,'id',key+'　/　'+f.region+'　·　'+f.kind);
  el('h2',node,'',isStair(raw)?'西段中桥双扶梯':f.title);
  el('p',node,'',key==='S7.T1'?'据位置补充记录 U01，水塔位于商业街与大学生活动中心之间的假山上。塔高约 28 m，山体高差约 5.65 m。高度和具体坐标均为估算。':f.done);
  const stepView=isStair(raw);
  el('div',node,'',stepView?'模型标高　上口 '+stairEnds[0][2]+' m　下口 '+stairEnds[1][2]+' m':'X '+f.x+'　Y '+f.y+'　Z '+Number(f.z).toFixed(2)+' m').id='coord';
  el('p',node,'note',key==='S7.T1'?'点“查看三者关系”从西侧看全景。勾选“移开山顶树冠”可直接查看塔基、山石和上山踏步。':f.note||f.status);
  const l=el('div',node);l.id='links';
  if(key==='S7.T1')action(l,'查看三者关系',()=>{camera('S7.G');at=[-94,178,17];yaw=-89;elev=45;h0=Math.max(234,385/aspect);zoom=1;request()});
  if(key==='S7.T1'||key==='S7.T2')action(l,'近看塔基',()=>{camera('S7.T2');$('#hill').checked=true;opt.hill=true;request()});
  if(key==='S7.02'){
   if(raw!=='S7.02')action(l,'从钟楼看东街',()=>goto('S7.02'));
   if(raw!=='S7.Q2')action(l,'俯视东段',()=>goto('S7.Q2'));
   if(raw!=='S7.Q8')action(l,'从二食堂回看',()=>goto('S7.Q8'));
   const studyCode=raw==='S7.Q2'?'Q02':raw==='S7.Q8'?'Q08':'Q01';
   link(l,'前后对照 ↗','商街与生肖.html#'+studyCode);
   link(l,raw==='S7.Q2'?'校图对照 ↗':'照片对照 ↗','打开麦庐园.html#compare/'+(studyCode==='Q01'?'Q05':studyCode));
   link(l,'走进东街 ↗','打开麦庐园.html#views/Q07');
   action(l,'生肖半圆',()=>goto('S7.N'));
   action(l,'西段中桥',()=>goto('S7.E'));
  }
  if(key==='S7.P'||key==='S7.01')action(l,'商业街东段',()=>goto('S7.02'));
  if(key==='S7.01'){
   if(raw!=='S7.E')action(l,'中桥扶梯',()=>goto('S7.E'));
   if(raw!=='S7.U')action(l,'从广场看上行',()=>goto('S7.U'));
   if(raw!=='S7.R')action(l,'俯视上下口',()=>goto('S7.R'));
   if(raw!=='S7.01')action(l,'看商业街西段',()=>goto('S7.01'));
   action(l,'十二生肖广场',()=>goto('S7.P'))
  }
  if(key==='S7.P'){
   if(raw!=='S7.N')action(l,'俯视半圆',()=>goto('S7.N'));
   if(raw!=='S7.P')action(l,'从钟楼看',()=>goto('S7.P'));
   if(raw!=='S7.A')action(l,'近看马与蛇',()=>goto('S7.A'));
   action(l,'中桥扶梯',()=>goto('S7.E'));
   link(l,'生肖照片对照 ↗','打开麦庐园.html#compare/K05')
  }
  if(key==='S7.P'||key==='S7.01')link(l,'前后对照 ↗','商街与生肖.html#'+({'S7.N':'K04','S7.A':'L02','S7.P':'K08','S7.R':'K11','S7.01':'K01'}[raw]||'K02'));
  link(l,'图册与资料 ↗',$('#back').href);
  if(key==='S1.02')link(l,'中庭照片对照 ↗','打开麦庐园.html#compare/J01');
  if(key==='S7.01')link(l,'扶梯照片对照 ↗','打开麦庐园.html#compare/J06');
  if(key==='S7.T1')link(l,'塔冠视线 ↗','打开麦庐园.html#compare/Y06');
 }else{
  const meta={all:['麦庐园南北区','沿菊圃路分为南北两区。点选建筑或地名可查看对应条目，双击建筑可以靠近。'],south:['南区','从南门沿明德广场、至善广场到图文信息大楼。西侧为林地与商业街，东侧可见和庐与田径场。'],north:['北区','北区教学、文化广场和生活区。西南侧缺口为校园用地外。新建宿舍的编号次序仍需核实。']}[key];
  el('div',node,'id','江西财经大学　/　'+(key==='all'?'全校鸟瞰':'区域鸟瞰'));el('h2',node,'',meta[0]);
  el('p',node,'',meta[1]);
  el('p',node,'note',key==='north'?'数字经济实训大楼按公开方案建模，施工进度及落成外观没有足够依据。':'52 组建筑、4 组校门，另含道路、湖泊、运动场与林木。边界和高度按资料估算。');
  const l=el('div',node);l.id='links';action(l,'定位假山水塔',()=>goto('S7.T1'));link(l,'正北总图 ↗','打开麦庐园.html#map');
 }
 $$('[data-place]').forEach(b=>b.classList.toggle('on',b.dataset.place===(isStair(raw)?'S7.E':key)));
 $('#panel').scrollTop=0;$('#find').value='';$('#matches').hidden=true
}
function goto(k,move=true){
 if(!['all','north','south'].includes(k)&&!Object.hasOwn(features,parentKey(k)))k='all';
 current=k;if(move)camera(k);explain(k);
 if(location.hash.slice(1)!==k)location.hash=k;
 request()
}
function pick(x,y,centerOn=false){
 const axes=basis(yaw,elev),h=h0/zoom,step=h/H;
 const here=add(add(at,axes[0],(x-W/2)*step),axes[1],(H/2-y)*step);
 gl.bindFramebuffer(gl.FRAMEBUFFER,cursor.fb);gl.viewport(0,0,1,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.useProgram(picking.p);gl.uniformMatrix4fv(picking.u.vp,false,ortho(here,axes,step,step));
 drawScene(axes,here,step*2,step*2,0,false,'pick');
 const p=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
 const id=keys[p[0]+256*p[1]];
 if(id){goto(id,centerOn);return}
 if(centerOn){translate(W/2-x,H/2-y);magnify(1.65)}
}
let panning=false,points=new Map(),down=null,travel=false;
function translate(x,y){
 const axes=basis(yaw,elev),st=h0/zoom/H;
 at=add(at,axes[0],-x*st);
 at[0]=clamp(at[0]-Math.sin(yaw*rad)*y*st/Math.max(.28,Math.sin(elev*rad)),-500,530);
 at[1]=clamp(at[1]+Math.cos(yaw*rad)*y*st/Math.max(.28,Math.sin(elev*rad)),-575,990);
 request(true)
}
function magnify(f,x=W/2,y=H/2){
 const before=zoom;zoom=clamp(before*f,h0/2800,h0/12);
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
$('#birds').onclick=()=>{if(isEast(current)&&zoom===1){goto('S7.Q2');return}if(current==='S7.P'&&zoom===1){goto('S7.N');return}if(isStair(current)&&zoom===1){goto('S7.R');return}yaw=0;elev=90;if(['all','south','north'].includes(current)&&zoom===1)h0=Math.max(current==='all'?1395:current==='south'?890:577,837/aspect);request()};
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
 for(const k of rank.slice(0,28)){
  const btn=el('button',results);btn.dataset.key=k;el('b',btn,'',k);btn.append(features[k].title);
  btn.onclick=()=>{goto(k);search.blur();if(innerWidth<=800)window.scrollTo(0,0)}
 }
 if(rank.length===0)el('span',results,'label','暂无可定位条目，待核记录见图册');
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
 if(e.target.closest('input,summary,#matches')||e.ctrlKey||e.metaKey||e.altKey)return;
 switch(e.key.toLowerCase()){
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
new ResizeObserver(()=>{const old=aspect;fit();if(Math.abs(old-aspect)>.2&&zoom===1)camera(current);request()}).observe($('#field'));
fit();goto(keyFromURL());
}catch(e){fail(e)}
})();


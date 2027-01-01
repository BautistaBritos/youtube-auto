// Personajes de bloques (diseño propio): cuerpo de cajas redondeadas, brazos y piernas rígidos, cara dibujada que actúa. Miran a +Z; su izquierda es +X.
// Todo es función del tiempo. Alto ≈ 2,3. pose() en grados: brazos/piernas [adelante, afuera]; cabeza [arriba/abajo, giro, inclinación].
import {T,V,clamp,lerp,inv,smooth,back,hash,noise,mat,mesh,group,canvas,D2R} from './lib.mjs';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const PI=Math.PI;
export const plast=(c,r=.5,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,envMapIntensity:.55,...o});
export const cub=(w,h,d,c,p=[0,0,0],o={})=>mesh(new RoundedBoxGeometry(w,h,d,o.seg||4,Math.min(o.rad??.05,w/2.01,h/2.01,d/2.01)),c.isMaterial?c:plast(c,o.k),{p,r:o.r,cast:o.cast});
// mechón: pirámide facetada con la punta doblada
const mechon=(r,h,c,dob=.35)=>{const g=new T.ConeGeometry(r,h,5,5);const p=g.attributes.position;for(let i=0;i<p.count;i++){const u=(p.getY(i)+h/2)/h;p.setZ(i,p.getZ(i)*.72+dob*h*u*u);p.setY(i,p.getY(i)+h/2)}g.computeVertexNormals();return mesh(g.toNonIndexed(),plast(c,.42,{flatShading:true}))};
const HW=.72,HH=.68,HD=.68; // cabeza
function pelo(o){const g=group(),c=o.color,k=o.tipo;const cap=(h=.2,y=HH/2,s=1.08)=>cub(HW*s,h,HD*s,plast(c,.42),[0,y,-.01],{rad:.09});
 if(k==='puntas'){g.add(cap(.2,.31));for(let i=0;i<30;i++){const a=i*2.4,r=.34*Math.sqrt((i+.5)/30),m=mechon(.11+.03*hash(i),.24+.12*hash(i+3),c,.45);m.position.set(Math.cos(a)*r,.33,Math.sin(a)*r-.01);m.rotation.set(1.15*r/.34,PI/2-a,0,'YXZ');g.add(m)}
  for(let i=0;i<7;i++){const m=mechon(.085,.21+.06*hash(i+9),c,.12);m.position.set((i-3)*.108,.35,HD/2);m.rotation.set(PI*.93,(hash(i)-.5)*.7,(i-3)*-.09,'YXZ');g.add(m)}
  for(const e of[-1,1])for(let i=0;i<4;i++){const m=mechon(.09,.27,c,.1);m.position.set(e*(HW/2+.01),.31,.18-i*.15);m.rotation.set(PI*.97,0,e*.05);g.add(m)}g.add(cub(HW*1.04,.42,.1,plast(c,.42),[0,.08,-HD/2-.01],{rad:.04}))}
 if(k==='largo'){g.add(cap(.24,.3,1.12),cub(HW*1.12,1.02,.16,plast(c,.42),[0,-.18,-HD/2-.02],{rad:.07}));for(const e of[-1,1])g.add(cub(.13,.86,.3,plast(c,.42),[e*(HW/2+.035),-.1,-.08],{rad:.06}),cub(.11,.6,.13,plast(c,.42),[e*(HW/2+.0),.0,HD/2-.02],{rad:.05,r:[0,0,e*.03]}));
  for(let i=0;i<5;i++)g.add(cub(.17,.2+.05*(i%2),.08,plast(c,.42),[(i-2)*.145,.265-.02*(i%2),HD/2+.03],{rad:.035,r:[0,0,(i-2)*-.05]}))}
 if(k==='director'){for(const e of[-1,1])g.add(cub(.09,.3,.42,plast(c,.42),[e*(HW/2+.02),.08,-.06],{rad:.045}));g.add(cub(HW*1.06,.34,.1,plast(c,.42),[0,.06,-HD/2-.02],{rad:.045}));for(let i=0;i<4;i++)g.add(cub(HW*(.9-.04*i),.035,.055,plast(c,.42),[.01,HH/2+.006,-.2+i*.105],{rad:.017,r:[0,(i-1.5)*.05,0]}))}
 if(k==='rodete'){g.add(cap(.22,.3,1.1),cub(HW*1.08,.5,.12,plast(c,.5),[0,.1,-HD/2-.01],{rad:.05}),mesh(new T.SphereGeometry(.23,20,14),plast(c,.5),{p:[0,.52,-.16]}));for(const e of[-1,1])g.add(cub(.12,.4,.42,plast(c,.5),[e*(HW/2+.02),.16,-.08],{rad:.05}));for(let i=0;i<4;i++)g.add(cub(.2,.15,.09,plast(c,.5),[(i-1.5)*.18,.29,HD/2+.01],{rad:.04,r:[0,0,(i-1.5)*-.16]}))}
 if(k==='corto'){g.add(cap(.2,.31,1.07),cub(HW*1.05,.4,.1,plast(c,.42),[0,.12,-HD/2-.01],{rad:.04}));for(let i=0;i<5;i++)g.add(cub(.17,.16+.05*hash(i+4),.12,plast(c,.42),[(i-2)*.14,.29+.02*(i%2),HD/2-.01],{rad:.045,r:[0,0,(hash(i)-.5)*.5]}));for(const e of[-1,1])g.add(cub(.08,.26,.5,plast(c,.42),[e*(HW/2+.015),.2,-.06],{rad:.035}))}
 if(k==='gorra'){g.add(cub(HW*1.1,.26,HD*1.1,plast(o.tela||'#e8202f',.6),[0,.33,-.01],{rad:.1}),cub(HW*.86,.05,.34,plast(o.tela||'#e8202f',.6),[0,.235,HD/2+.15],{rad:.025}),cub(HW*1.05,.22,.1,plast(c,.42),[0,.13,-HD/2-.01],{rad:.04}));for(const e of[-1,1])g.add(cub(.07,.22,.42,plast(c,.42),[e*(HW/2+.01),.13,-.06],{rad:.03}))}
 return g}
// criatura propia: cuerpo-caja con la misma cara que actúa. o: {w,h,d,color,panza,cuernos,pelos,alas,pico,cresta,patas}
export class Bicho{constructor(o={}){this.o={cejota:16,ceja:'#2a1c14',...o};const w=o.w||1.5,h=o.h||1.8,d=o.d||1.15,c=plast(o.color||'#8a5cff',.7);this.g=new T.Group();this.up=new T.Group();this.g.add(this.up);this.pt=o.pata??.28;this.up.position.y=this.pt;this.cu=group(cub(w,h,d,c,[0,h/2,0],{rad:Math.min(w,h,d)*.24,seg:7}));this.up.add(this.cu);if(o.panza)this.cu.add(cub(w*.66,h*.36,.1,o.panza,[0,h*.23,d/2-.015],{rad:.05}));
  this.cc=canvas(512,512,()=>{});this.cx=this.cc.getContext('2d');this.ct=new T.CanvasTexture(this.cc);this.ct.colorSpace=T.SRGBColorSpace;this.ct.anisotropy=8;const f=Math.min(w,h)*(o.cara||.82);this.cu.add(mesh(new T.PlaneGeometry(f,f),new T.MeshStandardMaterial({map:this.ct,transparent:true,roughness:.6}),{p:[0,h*(o.cy||.64),d/2+.012],cast:false}));
  if(o.pelos)for(let i=0;i<o.pelos;i++){const a=i*2.4,q=Math.sqrt((i+.5)/o.pelos),m=mechon(.13,.3+.12*hash(i),o.color,.2);m.position.set(Math.cos(a)*q*w*.44,h-.05,Math.sin(a)*q*d*.42);m.rotation.set(.9*q,PI/2-a,0,'YXZ');this.cu.add(m)}
  if(o.cuernos)for(const e of[-1,1]){const g=group(cub(.2,.34,.2,o.cuernos,[0,.15,0],{rad:.06}),cub(.15,.26,.15,o.cuernos,[e*.06,.38,0],{rad:.05,r:[0,0,e*-.35]}));g.position.set(e*w*.36,h-.03,0);g.rotation.z=e*-.3;this.cu.add(g)}
  if(o.cresta)for(let i=0;i<3;i++)this.cu.add(cub(.13,.26+.08*(i===1),.2,o.cresta,[0,h+.08,(i-1)*.2*d],{rad:.05,r:[(i-1)*.3,0,0]}));
  if(o.pico)this.cu.add(cub(w*.24,w*.13,.3,o.pico,[0,h*(o.cy||.64)-f*.17,d/2+.12],{rad:.05}),cub(w*.18,w*.07,.2,'#e0701a',[0,h*(o.cy||.64)-f*.17-w*.09,d/2+.08],{rad:.03}));
  const br=e=>{const g=new T.Group();g.position.set(e*(w/2+.02),h*.52,0);g.add(o.alas?cub(.14,h*.4,d*.62,o.alas,[e*.05,-h*.16,-.03],{rad:.06}):cub(w*.22,h*.44,w*.24,c,[e*w*.09,-h*.17,0],{rad:.09}));this.cu.add(g);return g};this.aL=br(1);this.aR=br(-1);const pn=e=>{const g=new T.Group();g.position.set(e*w*.24,.06,0);g.add(cub(w*.27,this.pt+.1,w*.3,o.patas||o.color,[0,-this.pt/2,0],{rad:.06}),cub(w*.3,.1,w*.4,o.patas||o.color,[0,-this.pt+.0,w*.05],{rad:.04}));this.up.add(g);return g};this.lL=pn(1);this.lR=pn(-1);
  const q=new Bloque.Som();q.scale.set(w*1.15,d*1.25,1);this.som=q;this.g.add(q);this.pose({});this.cara({})}
 pose(p={}){const r=(g,a=[0,0],s)=>g.rotation.set(-a[0]*D2R,0,a[1]*D2R*s,'YXZ');r(this.aL,p.aL||[0,8],1);r(this.aR,p.aR||[0,8],-1);r(this.lL,p.lL||[0,0],1);r(this.lR,p.lR||[0,0],-1);const s=p.sq||0;this.cu.scale.set(1+s*.6,1-s,1+s*.6);this.cu.rotation.set((p.lean||0)*D2R,(p.tw||0)*D2R,(p.lado||0)*D2R);this.up.position.y=this.pt+(p.y||0);return this}
 cara(c){return Bloque.prototype.cara.call(this,c)}}
export class Bloque{
 constructor(o={}){this.o=o;const e=o.esc||1,pi=plast(o.piel||'#ffd9b8',.55),ca=plast(o.camisa||'#f4f4f4',.6),ma=plast(o.manga||o.camisa||'#f4f4f4',.6),pa=plast(o.pantalon||'#2f4f9a',.65),za=plast(o.zapato||'#22242c',.5);
  this.g=new T.Group();this.up=new T.Group();this.g.add(this.up);this.g.scale.set(e*(o.ancho||1),e,e*(o.ancho||1));this.up.position.y=.86;
  this.torso=group(cub(.86,.84,.44,ca,[0,.42,0],{rad:.055}));this.up.add(this.torso);
  this.h=new T.Group();this.h.position.y=.84;const hc=this.hc=group(cub(HW,HH,HD,pi,[0,0,0],{rad:.13,seg:6}));hc.position.y=HH/2+.035;this.h.add(hc,mesh(new T.CylinderGeometry(.13,.13,.1,20),pi,{p:[0,.02,0]}));this.torso.add(this.h);
  if(o.pelo)hc.add(pelo(o.pelo));
  this.cc=canvas(512,512,()=>{});this.cx=this.cc.getContext('2d');this.ct=new T.CanvasTexture(this.cc);this.ct.colorSpace=T.SRGBColorSpace;this.ct.anisotropy=8;
  const fg=new T.PlaneGeometry(HW*.98,HH*.98,12,12),fp=fg.attributes.position;for(let i=0;i<fp.count;i++){const X=Math.abs(fp.getX(i))/(HW/2),Y=Math.abs(fp.getY(i))/(HH/2);fp.setZ(i,-.1*Math.pow(Math.max(0,X-.55)/.45,2.2)*.9-.1*Math.pow(Math.max(0,Y-.55)/.45,2.2)*.9)}
  this.fm=new T.MeshStandardMaterial({map:this.ct,transparent:true,roughness:.6,envMapIntensity:.4,polygonOffset:true,polygonOffsetFactor:-2});hc.add(mesh(fg,this.fm,{p:[0,0,HD/2+.006],cast:false}));
  const br=s=>{const g=new T.Group();g.position.set(s*(.43+.19),.74,0);const a=group(cub(.37,o.corta?.42:.62,.41,ma,[0,o.corta?-.13:-.23,0],{rad:.05}),cub(.355,o.corta?.62:.4,.395,pi,[0,o.corta?-.42:-.52,0],{rad:.055}));if(o.puno)a.add(cub(.385,.07,.425,o.puno,[0,-.5,0],{rad:.025}));g.add(a);g.mano=new T.Group();g.mano.position.set(0,-.7,.0);g.add(g.mano);this.torso.add(g);return g};this.aL=br(1);this.aR=br(-1);
  const pn=s=>{const g=new T.Group();g.position.set(s*.215,0,0);g.add(cub(.415,.72,.42,pa,[0,-.35,0],{rad:.045}),cub(.425,.17,.5,za,[0,-.775,.03],{rad:.05}),cub(.43,.045,.51,o.suela||'#f2f2f2',[0,-.84,.03],{rad:.02}));this.up.add(g);return g};this.lL=pn(1);this.lR=pn(-1);
  const m=new T.MeshBasicMaterial({map:Bloque.mancha||(Bloque.mancha=new T.CanvasTexture(canvas(128,128,(x)=>{const g=x.createRadialGradient(64,64,6,64,64,64);g.addColorStop(0,'rgba(0,0,0,.75)');g.addColorStop(.5,'rgba(0,0,0,.35)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,128,128)}))),transparent:true,depthWrite:false,toneMapped:false});this.som=mesh(new T.PlaneGeometry(1.7,1.2),m,{r:[-PI/2,0,0],p:[0,.012,0],cast:false,recv:false});this.g.add(this.som);
  o.extra?.(this);this.pose({});this.cara({})}
 pose(p={}){const r=(g,a=[0,0],s)=>g.rotation.set(-a[0]*D2R,(a[2]||0)*D2R*s,a[1]*D2R*s,'YXZ');const q=p.head||[0,0,0];this.h.rotation.set(-q[0]*D2R,q[1]*D2R,(q[2]||0)*D2R,'YXZ');r(this.aL,p.aL||[4,3],1);r(this.aR,p.aR||[4,3],-1);for(const [g,k,e] of [[this.aL,p.aL,1],[this.aR,p.aR,-1]]){const q=Math.max(0,Math.sin((k?.[1]||0)*D2R))*Math.cos((k?.[2]||0)*D2R);g.position.x=e*(.62-.13*q*q)}/* brazo muy abierto: entra hacia el hombro, sin hueco */r(this.lL,p.lL||[0,1],1);r(this.lR,p.lR||[0,1],-1);this.torso.rotation.set((p.lean||0)*D2R,(p.tw||0)*D2R,(p.lado||0)*D2R);this.up.position.y=.86+(p.y||0);this.som.visible=!p.sinSombra;const s=p.sq||0;this.up.scale.set(1+s*.5,1-s,1+s*.5);return this}
 // ojos: normal | feliz | cerrado | medio | susto | loco; boca 0..1 (apertura), sonrie -1..1, ceja: >0 sube, <0 enojo; sudor/rubor/sombra 0..1
 cara(c={}){if(Bloque.sonda)return this;const x=this.cx,o=this.o;x.clearRect(0,0,512,512);const t=c.t||0,[mx,my]=c.mira||[0,0],cy=232,sx=o.sx||102;x.lineCap=x.lineJoin='round';
  if(c.rubor){x.fillStyle=`rgba(255,90,90,${.42*c.rubor})`;for(const e of[-1,1]){x.beginPath();x.ellipse(256+e*150,308,44,24,0,0,7);x.fill()}}
  if(c.sombra){const g=x.createLinearGradient(0,20,0,330);g.addColorStop(0,`rgba(40,40,110,${.8*c.sombra})`);g.addColorStop(1,'rgba(40,40,110,0)');x.fillStyle=g;x.beginPath();x.roundRect(6,6,500,330,60);x.fill()}
  for(const e of[-1,1]){const X=256+e*sx,Y=cy,ti=(e>0&&c.ojo2)||c.ojos||'normal';x.save();x.translate(X,Y);x.strokeStyle=x.fillStyle='#17131a';
   const pest=c.pest||0;
   if(ti==='feliz'){x.lineWidth=17;x.beginPath();x.arc(0,18,38,PI*1.12,PI*1.88);x.stroke()}
   else if(ti==='cerrado'||pest>.6){x.lineWidth=15;x.beginPath();x.arc(0,-14,38,PI*.14,PI*.86);x.stroke()}
   else if(ti==='susto'||ti==='loco'){const R=ti==='loco'?62:54;x.fillStyle='#fff';x.lineWidth=11;x.beginPath();x.ellipse(0,0,R*.86,R*(1-.8*pest),0,0,7);x.fill();x.stroke();x.fillStyle='#17131a';x.beginPath();x.arc(mx*20,my*18,ti==='loco'?9:14,0,7);x.fill()}
   else{const h=52*(1-.85*pest);x.beginPath();x.ellipse(mx*13,my*10,29,h,0,0,7);x.fill();if(h>20){if(o.iris){const g=x.createLinearGradient(0,-h,0,h);g.addColorStop(.35,'rgba(0,0,0,0)');g.addColorStop(1,o.iris);x.fillStyle=g;x.beginPath();x.ellipse(mx*13,my*10,23,h*.9,0,0,7);x.fill()}x.fillStyle='#fff';x.beginPath();x.ellipse(mx*13-8+mx*3,my*10-20,10.5,14,0,0,7);x.fill();x.beginPath();x.arc(mx*13+9,my*10+17,6,0,7);x.fill()}
    if(ti==='medio'){x.clearRect(-50,-64,100,54);x.lineWidth=14;x.beginPath();x.moveTo(-38,-8);x.lineTo(38,-8);x.stroke()}
    if(o.pestanas){x.lineWidth=9;for(let i=0;i<3;i++){x.beginPath();x.moveTo(e*(20+i*6)+mx*13,-34+i*13);x.lineTo(e*(38+i*8)+mx*13,-50+i*15);x.stroke()}}}
   const k=c.ceja||0;x.lineWidth=o.cejota||14;x.strokeStyle=o.ceja||o.pelo?.color||'#2a1c14';x.beginPath();const by=-88-Math.max(0,k)*20;x.moveTo(-e*34,by+(k<0?-k*26:-k*8));x.quadraticCurveTo(0,by-10,e*36,by+(k<0?k*10:k*12));x.stroke();x.restore()}
  const a=clamp(c.boca||0),s=c.sonrie??.25,w=(c.ancho||58)*(1-.25*a),Y=372+(o.bigote?14:0);x.strokeStyle='#17131a';x.lineWidth=13;
  if(c.tiembla){x.beginPath();for(let i=0;i<=8;i++)x[i?'lineTo':'moveTo'](256+(i-4)*w/4,Y+(i%2?9:-9));x.stroke()}
  else if(a<.07){x.beginPath();x.moveTo(256-w,Y-s*14);x.quadraticCurveTo(256,Y+s*46,256+w,Y-s*14);x.stroke()}
  else{const h=14+66*a,b=new Path2D();b.moveTo(256-w,Y-6-s*12);b.quadraticCurveTo(256,Y-6-s*12+(s<0?34*s:6),256+w,Y-6-s*12);b.bezierCurveTo(256+w*.95,Y+h*1.05,256-w*.95,Y+h*1.05,256-w,Y-6-s*12);b.closePath();x.fillStyle='#5a1420';x.fill(b);x.save();x.clip(b);x.fillStyle='#ff6f7d';x.beginPath();x.ellipse(256,Y+h*.86,w*.62,h*.42,0,0,7);x.fill();if(c.dientes!==0){x.fillStyle='#fff';x.fillRect(256-w,Y-24-s*12,w*2,16+10*a)}x.restore();x.stroke(b)}
  if(o.bigote){x.fillStyle=o.bigote;x.beginPath();x.moveTo(256,326);x.bezierCurveTo(300,300,360,326,384,366);x.bezierCurveTo(340,356,290,372,256,352);x.bezierCurveTo(222,372,172,356,128,366);x.bezierCurveTo(152,326,212,300,256,326);x.fill()}
  if(o.lentes){x.strokeStyle=o.lentes;x.lineWidth=13;for(const e of[-1,1]){x.beginPath();x.arc(256+e*sx,cy,70,0,7);x.stroke()}x.beginPath();x.moveTo(256-34,cy-10);x.quadraticCurveTo(256,cy-26,256+34,cy-10);x.stroke()}
  if(c.lagrima)for(const e of[-1,1])for(let i=0;i<2;i++){const u=((t*.75+i*.5+(e>0?.2:0))%1);x.save();x.globalAlpha=c.lagrima*Math.min(1,u*6)*(1-u**3);x.translate(256+e*(sx+14),290+u*150);x.fillStyle='#6fd0ff';x.strokeStyle='#2f8fd8';x.lineWidth=6;x.beginPath();x.moveTo(0,-34);x.quadraticCurveTo(28,8,0,20);x.quadraticCurveTo(-28,8,0,-34);x.fill();x.stroke();x.restore()}
  if(c.sudor)for(let i=0;i<2;i++){const u=((t*.9+i*.5)%1);x.save();x.globalAlpha=c.sudor*(1-u*u);x.translate(i?92:430,110+u*150);x.fillStyle='#8fd8ff';x.strokeStyle='#3a9ad8';x.lineWidth=5;x.beginPath();x.moveTo(0,-30);x.quadraticCurveTo(24,6,0,16);x.quadraticCurveTo(-24,6,0,-30);x.fill();x.stroke();x.restore()}
  this.ct.needsUpdate=true;return this}}
// boca y acentos con la voz real
export function habla(voz){const b=voz.boca,at=(L,x)=>{const i=Math.floor(x);return i<0||i>=L.length-1?0:lerp(L[i],L[i+1],x-i)/100},P=voz.palabras;
 const boca=t=>b?at(b.abre,t*b.hz):P.some(w=>t>=w[0]&&t<w[1])?.35+.3*Math.sin(t*26):0;
 const ac=[];P.forEach(w=>{if(w[2].replace(/[^\p{L}]/gu,'').length>=4&&(!ac.length||w[0]-ac.at(-1)>.42))ac.push(w[0]+.03)});
 return{boca,golpe:t=>ac.reduce((s,a)=>{const u=t-a;return u<-.09||u>.36?s:s+(u<0?smooth(1+u/.09):1-smooth(u/.36))},0)}}
Bloque.Som=class extends T.Mesh{constructor(){super(new T.PlaneGeometry(1.4,1.4),new T.MeshBasicMaterial({map:Bloque.mancha||new Bloque().som.material.map,transparent:true,depthWrite:false,toneMapped:false}));this.rotation.x=-PI/2;this.position.y=.012}};
export const pestaneo=(t,s=0)=>{const u=(t+hash(s)*2.6)%2.7;return u<.13?Math.sin(u/.13*PI):0};
// subtítulo de a una palabra, como se usa en este rubro: grande, blanco, borde negro; en rojo las palabras clave
export function palabra(m,t,pal,claves=/$^/,y=.695){const i=pal.findLastIndex(w=>t>=w[0]-.03);const j=Math.max(0,i),w=pal[j];if(t>w[1]+.5&&j<pal.length-1&&t<pal[j+1][0]-.03&&t>w[1]+.55)return;const s=w[2].replace(/^[¡¿"«.]+|[.,:;"»]+$/g,''),k=j?lerp(.72,1,back((t-w[0]+.03)/.13)):1;m.texto(s,m.W/2,m.H*y,122,{f:'Montserrat',k,c:claves.test(s)?'#ff2a36':'#fff',borde:.3,max:m.W*.9,bc:'#0a0a0d'})}

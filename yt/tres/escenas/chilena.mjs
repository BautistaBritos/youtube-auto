// La chilena de Cristiano a la Juventus (Turín, 3/4/2018) en 3D. Bilingüe: los textos dependen de voz.lang y los tiempos salen de las líneas.
import {T,V,clamp,lerp,inv,smooth,easeOut,easeIn,back,key,hash,noise,mat,mesh,tex,glowTex,sprite} from '../lib.mjs';
import {Motor,proy} from '../motor.mjs';import {Figura,POSES,mezcla,correr,patada} from '../figura.mjs';import {ELENCO} from '../elenco.mjs';
import {cesped,Pasto,Arco,Publico,Papelitos,Polvo,pelota,cielo} from '../estadio.mjs';
export async function crear(voz,w0,h0){const EN=voz.lang==='en',tr=(a,b)=>EN?b:a;
 const L=voz.lineas.map(l=>[l[0][0],l[l.length-1][1]]),pal=voz.palabras,n=L.length,dur=L[n-1][1]+.1,l=L.map((q,i)=>i?q[0]-.06:0);
 const pw=(li,re)=>{const w=voz.lineas[li].find(w=>re.test(w[2].toLowerCase()));return w?w[0]:L[li][0]};
 const m=new Motor(w0,h0),r=m.r,W=m.W,H=m.H;r.setClearColor(0,0);
 const s=new T.Scene();s.environment=m.env;s.environmentIntensity=.34;
 // noche de Champions: reflectores fríos + contraluz
 const sol=new T.DirectionalLight('#f3f6ff',3.1);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:70});sol.shadow.bias=-.0005;sol.shadow.normalBias=.025;s.add(sol,sol.target);s.add(new T.HemisphereLight('#9db8ff','#2f5d2c',.55));
 const contra=new T.DirectionalLight('#6fa6ff',2.2);s.add(contra,contra.target);
 const fondo=new T.Group(),campo=cesped({}),pub=new Publico({colores:['#f4f4f4','#17171a','#e9e9e9','#2a2a2e','#ffffff','#111114','#d9d9d9','#3a3a40'],franja:'#8d8d92',carteles:tr(['GOLAZO','3D','LEYENDAS','FÚTBOL OCULTO','2018'],['GOLAZO','3D','LEGENDS','FOOTBALL UNCOVERED','2018'])}),cl=cielo('#02040d','#0a1330','#1c2c58');fondo.add(pub.g,cl);
 const gt=glowTex(),focos=[];for(const[x,z]of[[-46,-58],[0,-62],[46,-58],[-46,58],[0,62],[46,58],[84,-22],[84,22],[-84,-22],[-84,22]])for(let i=0;i<4;i++){const p=sprite(gt,'#eaf1ff',{s:9,a:.85,fog:false});p.position.set(x+(Math.abs(x)<80?(i-1.5)*3.2:0),33,z+(Math.abs(x)<80?0:(i-1.5)*3.2));fondo.add(p);focos.push(p)}
 // teléfonos del público
 const tel=Array.from({length:150},(_,i)=>{const p=sprite(gt,'#ffffff',{s:.9,a:0,fog:false}),a=hash(i)*6.283,k=hash(i+3)*24;p.position.set(Math.cos(a)*(63+k),3+k*.62+(k>14?3.6:0),Math.sin(a)*(44+k));fondo.add(p);return p});
 const pasto=new Pasto(26000,6.5),arco=new Arco(52.5,1);s.add(fondo,campo,pasto.m,arco.g);fondo.traverse(o=>o.layers.set(1));sol.layers.enable(1);
 const F={};for(const k of['cristiano','carvajal','juve1','juve2','buffon']){F[k]=new Figura(ELENCO[k]);F[k].g.scale.setScalar(k==='cristiano'?1.12:k==='buffon'?1.15:1.1);s.add(F[k].g)}
 const bal=pelota();s.add(bal);const pol=new Polvo(gt,26),pap=new Papelitos(500,['#ffffff','#141416','#ffd21f']);s.add(pol.g,pap.m);
 // estela de la pelota
 const est=Array.from({length:16},()=>{const p=sprite(gt,'#cfe4ff',{s:.3,a:0});s.add(p);return p});
 // ---- jugada en "tiempo real" q (s): 0 centro, 1.35 impacto, 1.72 red ----
 const IMP=1.35,RED=1.74,CX=44.2,CZ=.6,PB=[43.98,2.42,.6],C0=[47.6,.14,-17.5],G0=[53.5,1.35,-2.75];
 const pelotaEn=q=>{if(q<=0)return C0;if(q<IMP){const u=q/IMP;return[lerp(C0[0],PB[0],u),lerp(C0[1],PB[1],u)+Math.sin(u*Math.PI)*3.1,lerp(C0[2],PB[2],u)]}if(q<RED){const u=(q-IMP)/(RED-IMP);return[lerp(PB[0],G0[0],u),lerp(PB[1],G0[1],u)+Math.sin(u*Math.PI)*.35,lerp(PB[2],G0[2],u)]}const e=q-RED;return[G0[0]+.25*Math.min(1,e*3),Math.max(.14,G0[1]-4.4*e*e),G0[2]]};
 const CARR={lean:6,head:[-26,8],aL:[30,30,60],aR:[-20,34,50],lL:[24,6,40],lR:[-12,6,30]},IMPULSO={lean:0,head:[-14,0],aL:[120,34,40],aR:[96,40,46],lL:[74,8,88],lR:[-8,6,10]},
  AIRE1={head:[26,0],aL:[40,72,24],aR:[34,78,30],lL:[92,6,58],lR:[34,8,78]},GOLPE={head:[34,0],aL:[12,84,16],aR:[6,88,20],lL:[28,8,72],lR:[112,2,4],pie:[0,26]},CAE={head:[38,0],aL:[-28,62,24],aR:[-32,62,26],lL:[86,14,44],lR:[70,12,36]};
 function cristiano(q,t){const f=F.cristiano;f.g.rotation.set(0,-Math.PI/2,0);f.g.position.set(CX,0,CZ);const S=IMP-.44;let p,ang=0,h=null;
  if(q<S-.32){const u=inv(-1.6,S-.32,q),x=lerp(CX-1.9,CX-.1,u);f.g.position.x=x;p=correr(x/1.9*6.283*-1,.35);p={...p,head:[-24,12]};f.g.rotation.y=-Math.PI/2+lerp(Math.PI*.55,0,smooth(inv(.45,1,u)))}
  else if(q<S){const u=inv(S-.32,S,q);p=mezcla({lean:20,head:[-34,0],aL:[-40,24,30],aR:[-44,24,30],lL:[36,8,64],lR:[30,8,58]},IMPULSO,smooth(inv(.45,1,u)))}
  else{const u=inv(S,IMP,q),d=inv(IMP,IMP+.46,q);h=q<IMP?lerp(.74,1.42,easeOut(u)):lerp(1.42,.2,Math.pow(d,1.8));ang=q<IMP?lerp(0,-1.62,smooth(inv(0,.86,u))):lerp(-1.62,-1.42,d);
   p=q<IMP?(u<.55?mezcla(IMPULSO,AIRE1,smooth(u/.55)):mezcla(AIRE1,GOLPE,easeIn(inv(.55,1,u)))):mezcla(GOLPE,CAE,smooth(inv(.12,.9,d)))}
  if(q>IMP+.9){const u=inv(IMP+.9,IMP+1.45,q);p=mezcla({lean:0,head:[10,0],aL:[-28,50,24],aR:[-32,50,26],lL:[80,14,70],lR:[74,12,60]},{...POSES.puno},smooth(u));h=lerp(.2,.74,smooth(u));ang=lerp(-1.42,0,smooth(u));if(u>=1)h=null}
  f.pose(p,{enojo:q<IMP?.7:0,boca:q>IMP-.1&&q<IMP+.3?.55:q>RED?.9:.15,sonrie:q>RED?1:.1,ceja:q>RED?.8:0,mira:[0,.4],t});if(h!==null){f.root.rotation.x=ang;f.root.position.y=h}
  return f}
 function mira(f,x,z){f.g.rotation.y=Math.atan2(x-f.g.position.x,z-f.g.position.z)}
 function jugada(q,t,vis){for(const k in F)F[k].g.visible=!vis||vis.includes(k);const B=pelotaEn(q);bal.visible=true;bal.position.set(...B);bal.rotation.set(q*5,q*3,-q*13);cristiano(q,t);
  // Carvajal manda el centro
  {const f=F.carvajal,u=clamp((q+.38)/.85);f.g.position.set(47.2,0,-18.1);f.g.rotation.y=-.25;f.pose(q<-.38?mezcla(correr(q*14,.8),POSES.parado,.1):patada(u,false),{enojo:.6,boca:.3,t});if(q<-.38)f.g.position.z=-18.1+(q+.38)*4.6}
  // marcas y arquero mirando
  {const f=F.juve1;f.g.position.set(46.3,0,-1.9);mira(f,q<IMP?PB[0]:53,q<IMP?.4:-2);const u=smooth(inv(IMP-.3,IMP+.15,q));f.pose(mezcla({...POSES.listo,head:[-26,0]},{lean:-10,head:[-16,0],aL:[52,40,70],aR:[60,36,80],lL:[26,10,34],lR:[-14,10,12]},u),{boca:.2+.6*u,ceja:u,sonrie:-.6,mira:[0,.6],t})}
  {const f=F.juve2;f.g.position.set(48,0,-2.7);mira(f,q<RED?B[0]:53,q<RED?B[2]:-2.7);f.pose(q<RED?{...POSES.listo,head:[-20,0]}:mezcla(POSES.listo,POSES.lamento,smooth(inv(RED,RED+.5,q))),{boca:.6*smooth(inv(IMP,IMP+.2,q))+.1,ceja:1,sonrie:-.7,t})}
  {const f=F.buffon;f.g.position.set(51.3,0,.75);f.g.rotation.y=lerp(-Math.PI/2-.1,-Math.PI/2-.9,smooth(inv(IMP+.1,RED+.2,q)));const u=smooth(inv(RED,RED+.5,q));f.pose(mezcla({lean:18,head:[-14,0],aL:[34,56,40],aR:[34,56,40],lL:[30,18,50],lR:[30,18,50]},{lean:2,head:[0,-34],aL:[8,26,24],aR:[8,26,24],lL:[4,9,6],lR:[-2,9,6]},u),{boca:.15+.6*smooth(inv(IMP,RED,q)),ceja:1,sonrie:-.5,mira:[-.7*u,.2],t})}
  arco.red(q-RED,G0[1],G0[2]);const v=clamp((q-IMP)/.05)*(1-inv(RED,RED+.25,q));est.forEach((p,i)=>{const b=pelotaEn(Math.max(IMP,q-i*.013));p.position.set(...b);p.material.opacity=v*.42*(1-i/16);p.scale.setScalar(.36*(1-i/22))});
  pol.g.visible=true;pol.en(q-IMP-.42,{x:CX,z:CZ},[0,0],1);const fx=[CX,CZ];sol.position.set(fx[0]-6,26,fx[1]+15);sol.target.position.set(fx[0],0,fx[1]);contra.position.set(fx[0]+14,9,fx[1]-15);contra.target.position.set(fx[0],1.4,fx[1]);pasto.en(CX+.4,CZ);pap.m.visible=false;return B}
 // ---- escenario: la firma con la Juve ----
 const s2=new T.Scene();s2.environment=m.env;s2.environmentIntensity=.2;s2.background=new T.Color('#0b0b0e');s2.fog=new T.Fog('#0b0b0e',7,17);const foc=(c,i,p,a)=>{const z=new T.SpotLight(c,i,30,a||.5,.6,1.4);z.position.set(...p);z.castShadow=true;z.shadow.mapSize.set(1024,1024);z.shadow.bias=-.0008;z.shadow.normalBias=.02;s2.add(z,z.target);z.target.position.set(0,1,0)};foc('#fff6e6',58,[2,4.8,4]);foc('#ffffff',70,[-3.4,3.6,-2.6],.6);foc('#dfe8ff',22,[-2.4,3.2,3.8]);
 s2.add(mesh(new T.CircleGeometry(20,48),new T.MeshStandardMaterial({color:'#17171b',roughness:.22,metalness:.4}),{r:[-Math.PI/2,0,0]}));for(let i=-7;i<8;i++)s2.add(mesh(new T.BoxGeometry(.52,7,.1),mat(i%2?'#e9e9ea':'#0f0f12',.7),{p:[i*.52,3.5,-2.6]}));
 const cj=new Figura(ELENCO.cristianoJuve);cj.g.scale.setScalar(1.12);s2.add(cj.g);const fl=[0,1,2,3,4,5].map(i=>{const p=sprite(gt,'#ffffff',{s:3,a:0,fog:false});p.position.set((hash(i+2)-.5)*5,.7+hash(i+6)*1.8,-1.9);s2.add(p);return p}),conf=new Papelitos(420,['#ffffff','#1a1a1d','#ffd21f']);s2.add(conf.m);
 {const f=cristiano(IMP,0),v=V(0,0,0);f.g.updateMatrixWorld(true);f.pR.getWorldPosition(v);const d=V(0,-1,0).applyQuaternion(f.pR.getWorldQuaternion(new T.Quaternion()));PB[0]=v.x+d.x*.1-.12;PB[1]=v.y+.2;PB[2]=v.z}
 const cam=new T.PerspectiveCamera(34,W/H,.05,900);
 function mirar(px,py,pz,lx,ly,lz,fov,roll,t,tem=0){const k=.01+tem;cam.fov=fov;cam.position.set(px+noise(t*1.6,1)*k*2+noise(t*22,4)*tem,py+noise(t*1.4,2)*k*2+noise(t*24,5)*tem,pz+noise(t*1.7,3)*k*2);cam.up.set(0,1,0);cam.lookAt(lx,ly,lz);cam.rotateZ(roll+noise(t*19,7)*tem*.25);cam.updateProjectionMatrix()}
 const pega=pw(3,EN?/^bicycle/:/^pega/),salta=pw(3,EN?/^jumps/:/^salta/),gol=pw(4,EN?/^goal/:/^¡?golazo/),pie=pw(5,EN?/^stadium/:/^estadio/),mts=pw(3,EN?/^more/:/^más/),firma=pw(6,EN?/^signed/:/^firmó/);
 // relato -> tiempo de jugada: cámara lenta en el golpe
 const TQ=[[l[2],-.9],[l[2]+.75,0],[l[3]-.05,.62],[salta+.25,IMP-.4],[pega,IMP-.13],[pega+.5,IMP-.015],[l[4]-.12,IMP+.02],[gol+.12,RED],[gol+.75,RED+.55],[l[5],RED+1.2]];const qde=t=>key(t,TQ,u=>u);
 const orb=(t,a,R,y,ly,fov,ro,tem)=>mirar(CX+Math.cos(a)*R,y,CZ+Math.sin(a)*R,CX+.3,ly,CZ,fov,ro,t,tem);
 function campoCuadro(t,des,exp){const x=m.x;cam.layers.set(1);campo.layers.enable(1);m.escena(s,cam,{filtro:`blur(${des}px) saturate(1.05)`,vin:0,exp});cam.layers.set(0);campo.layers.set(0);cl.visible=false;m.escena(s,cam,{brillo:.22,umbral:.62,vin:.38,exp});cl.visible=true}
 const telef=(t,k)=>tel.forEach((p,i)=>{p.material.opacity=k*Math.pow(Math.max(0,Math.sin(t*(3+hash(i)*5)+i*2.1)),14)});
 function dibujar(t){t=clamp(t,0,dur);const x=m.x;let des=6,exp=.92;telef(t,.7);
  if(t<l[1]||t>=l[8]){ // gancho y puente: la chilena congelada en el aire, la cámara la rodea (el puente termina donde arranca el gancho)
   const a0=2.05,u=t<l[1]?t/l[1]:0,b=t>=l[8]?inv(l[8],dur,t):1;const q=t<l[1]?lerp(IMP-.06,IMP+.035,u):lerp(IMP-.42,IMP-.06,smooth(b));jugada(q,t,['cristiano','juve1','buffon']);
   if(t<l[1])orb(t,lerp(a0,.62,smooth(u)),lerp(5.1,4.5,u),lerp(1.1,.75,u),1.42,42,lerp(-.05,.04,u),.004);else orb(t,lerp(3,a0,smooth(b)),lerp(5.8,5.1,b),lerp(1.5,1.1,b),lerp(1.25,1.42,b),42,-.05,.004);pub.anima(t,1.1);des=7;campoCuadro(t,des,exp)}
  else if(t<l[2]){const u=inv(l[1],l[2],t);jugada(-1.5,t,['cristiano','juve1','juve2','buffon']);const a=lerp(2.5,2.05,u);mirar(lerp(6,30,smooth(u)),lerp(15,3.4,smooth(u)),lerp(30,9,smooth(u)),lerp(40,CX,smooth(u)),lerp(6,1.4,smooth(u)),lerp(-8,CZ,u),lerp(58,40,smooth(u)),0,t);pub.anima(t,.35);campoCuadro(t,lerp(0,5,u),1)}
  else if(t<l[5]-.02){const q=qde(t),B=jugada(q,t,0);
   if(t<l[2]+1.15){const u=inv(l[2],l[2]+1.15,t);mirar(lerp(49.8,49.2,u),lerp(.6,.9,u),lerp(-21.4,-20.6,u),lerp(47.1,46.6,u),lerp(1.1,2.1,easeIn(u)),-17.2,46,.04,t,.006)}
   else if(t<l[3]-.04){const u=inv(l[2]+1.15,l[3],t);mirar(CX-3.6+.4*u,1.5,CZ+2.6-.3*u,CX-.6+.4*u,1.35,CZ-.1,40,-.03,t,.004)}
   else if(t<l[4]-.14){const u=inv(l[3]-.04,l[4]-.14,t);orb(t,lerp(2.5,.95,smooth(u)),lerp(5.6,4.5,smooth(u)),lerp(1.15,.62,smooth(u)),lerp(1.1,1.45,smooth(inv(0,.4,u))),42,lerp(0,-.06,u),.004)}
   else if(t<gol+.1){const u=inv(l[4]-.14,gol+.1,t);mirar(CX-3.6,2.1,CZ+2.7,lerp(CX+1,B[0],.55),lerp(1.8,B[1],.6),lerp(CZ,B[2],.6),44,.03,t,.01)}
   else if(t<gol+.95){const u=inv(gol+.1,gol+.95,t);mirar(55.7,1.25,lerp(-4.1,-3.8,u),51.6,1.25,-.9,58,.05,t,.012+.07*Math.exp(-(t-gol-.12)*7));des=5}
   else{const u=inv(gol+.95,l[5],t),b=F.buffon;mirar(48.6,1.75,-.95+.25*u,51.3,1.62,.72,30-3*u,-.02,t,.004)}
   pub.anima(t,t>gol?1.1:.25);campoCuadro(t,des,exp)}
  else if(t<l[6]){ // ovación: Cristiano con la mano en el pecho y la tribuna de pie
   const u=inv(l[5],l[6],t);jugada(-9,t,['cristiano']);bal.visible=false;const f=F.cristiano,c=smooth(inv(pie+.2,pie+.8,t));f.g.position.set(40,0,6);f.g.rotation.y=.35;const inc=Math.max(0,Math.sin(inv(pie+1.4,pie+2.7,t)*Math.PI));f.pose(mezcla({...POSES.parado,aR:[4,9,14,8]},{lean:4+20*inc,head:[-6+8*inc,0],aL:[4,12,16],aR:[24,16,92,-64],lL:[3,6,3],lR:[-3,6,3]},c),{sonrie:.7,boca:.12,ceja:.6,mira:[0,.3],t});sol.position.set(34,26,21);sol.target.position.set(40,0,6);contra.position.set(52,9,-9);contra.target.position.set(40,1.4,6);pasto.en(40,6);
   if(t<pie+.35){const k=inv(l[5],pie+.35,t);mirar(18+4*k,3.4,-20,lerp(14,22,k),lerp(9,7.6,k),-52,40,0,t);cam.layers.set(1);m.escena(s,cam,{brillo:.2,umbral:.62,vin:.4,exp:1.05});cam.layers.set(0)}
   else{const k=inv(pie+.35,l[6],t);mirar(40.6+lerp(.9,-.5,smooth(k)),lerp(1.25,1.45,k),lerp(9.4,11.2,smooth(k)),40,lerp(1.42,1.62,k),6,lerp(33,40,k),0,t);campoCuadro(t,lerp(5,3.4,k),exp)}pub.anima(t,1.1);telef(t,1)}
  else if(t<l[7]){const u=inv(l[6],l[7],t),g=key(t,[[l[6]-.1,-Math.PI*1.05],[firma,-.0],[l[7],.22]],easeOut),c=smooth(inv(firma-.05,firma+.35,t));cj.g.rotation.y=g;cj.pose(mezcla(POSES.parado,{...POSES.puno,lL:[6,8,6],lR:[-6,8,6]},c),{sonrie:.9,boca:.35*c,ceja:.6*c,t});conf.en(t-firma,V(0,0,-1.5),1.5,5);fl.forEach((p,i)=>{const T0=l[6]+.25+i*.33;p.material.opacity=t>T0?Math.exp(-(t-T0)*9)*.8:0});cam.fov=36;cam.up.set(0,1,0);cam.position.set(Math.sin(t*.5)*.25,1.35,lerp(5.2,4.4,smooth(u)));cam.lookAt(0,1.12,0);cam.updateProjectionMatrix();m.escena(s2,cam,{brillo:.2,umbral:.64,vin:.5,exp:.95})}
  else{const u=inv(l[7],l[8],t);jugada(lerp(IMP-.16,IMP+.02,u),t,['cristiano']);orb(t,lerp(4.1,3,smooth(u)),lerp(4.7,5.4,u),lerp(.5,1.4,u),lerp(1.7,1.4,u),42,lerp(.08,0,u),.004);pub.anima(t,1.1);campoCuadro(t,7,exp)}
  // ---- textos ----
  const sale=(a,b,d=.2)=>back((t-a)/d)*(1-easeIn(inv(b-.18,b,t)));
  if(t<l[1]-.02)m.texto(tr('¿APLAUSOS AL RIVAL?','APPLAUSE FOR THE RIVAL?'),W/2,H*.155,104,{c:'#ffd21f',k:Math.max(.01,sale(-.12,l[1]-.02)),rot:-.03,borde:.13,max:W*.88});
  if(t>=l[1]+.15&&t<l[2]-.02){const k=Math.max(.01,sale(l[1]+.15,l[2]-.02));x.save();x.translate(W/2,H*.165);x.scale(k,k);x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=20;x.fillStyle='#0d1530';x.beginPath();x.roundRect(-420,-62,840,124,20);x.fill();x.shadowColor='transparent';x.fillStyle='#ffd21f';x.fillRect(-90,-62,180,124);x.textBaseline='middle';x.textAlign='center';x.font='900 58px Anton';x.fillStyle='#0d1530';x.fillText('0 - 1',0,4);x.fillStyle='#fff';x.font='900 50px Anton';x.fillText('JUVENTUS',-255,4);x.fillText('REAL MADRID',255,4);x.restore();m.texto(tr('TURÍN · 3 DE ABRIL DE 2018','TURIN · APRIL 3, 2018'),W/2,H*.222,40,{caja:'#ffffff',c:'#111',borde:0,sombra:0,k})}
  if(t>l[2]+.25&&t<l[2]+1.1)m.texto('CARVAJAL',W/2,H*.17,70,{caja:'#ffffff',c:'#1b2a4a',borde:0,sombra:0,k:Math.max(.01,sale(l[2]+.25,l[2]+1.1))});
  if(t>=mts-.1&&t<l[4]-.16){const k=easeOut(inv(mts-.1,mts+.35,t)),A=proy(V(CX-.95,.02,CZ),cam,W,H),B=proy(V(CX-.95,2.35*k,CZ),cam,W,H);x.save();x.strokeStyle='#ffd21f';x.lineWidth=9;x.lineCap='round';x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=12;x.beginPath();x.moveTo(A[0],A[1]);x.lineTo(B[0],B[1]);for(const q of[A,B]){x.moveTo(q[0]-26,q[1]);x.lineTo(q[0]+26,q[1])}x.stroke();x.restore();m.texto(tr('+2 METROS','OVER 2 METERS'),W/2,H*.165,112,{c:'#ffd21f',k:Math.max(.01,sale(mts,l[4]-.16)),rot:-.03,borde:.13})}
  if(t>gol+.1&&t<gol+.97)m.texto(tr('¡GOOOL!','GOOOAL!'),W/2,H*.19,270,{c:'#ffd21f',k:back((t-gol-.1)/.2)*(1+.03*Math.sin(t*22)),rot:-.05,borde:.1});
  if(t>=gol+1.02&&t<l[5]-.04)m.texto('BUFFON',W/2,H*.17,84,{caja:'#2f9e63',c:'#fff',borde:0,sombra:0,k:Math.max(.01,sale(gol+1.02,l[5]-.04))});
  if(t>pie+.1&&t<pie+1.9)m.texto(tr('OVACIÓN DE PIE','STANDING OVATION'),W/2,H*.165,112,{c:'#fff',k:Math.max(.01,sale(pie+.1,pie+1.9)),borde:.13});
  if(t>=l[6]+.1&&t<l[7]-.04)m.texto(tr('3 MESES DESPUÉS','3 MONTHS LATER'),W/2,H*.165,104,{caja:'#ffd21f',c:'#111',borde:0,sombra:0,k:Math.max(.01,sale(l[6]+.1,l[7]-.04))});
  if(t>=l[7]+.08&&t<l[8]-.02)m.texto(tr('¿LA MEJOR CHILENA?','BEST BICYCLE KICK?'),W/2,H*.165,104,{c:'#ffd21f',k:Math.max(.01,sale(l[7]+.08,l[8]-.02)),borde:.13,rot:-.03});
  for(const e of[pega+.52,gol+.1,l[6]]){const u=t-e;if(u>=0&&u<.14){x.fillStyle=`rgba(255,255,255,${.6*(1-u/.14)})`;x.fillRect(0,0,W,H)}}
  m.subs(t,pal,{y:H*.715,size:96})}
 const S=(t,f,v=1)=>({t,f,v}),sonidos=[S(0,'estadio',.5),S(0,'golpe_grave',.9),S(l[1],'zas',.5),S(l[2]+.72,'patada',.9),S(l[2]+.8,'subida',.7),S(salta,'zas',.6),S(salta+.3,'latido',.9),S(pega+.5,'patada',1),S(pega+.5,'golpe_grave',.9),S(gol+.12,'red',.9),S(gol+.15,'rugido_estadio',1),S(gol+.3,'ohh',.8),S(l[5]+.1,'aplauso',.6),S(pie,'aplauso',.8),S(pie+1.5,'aplauso',.7),S(l[6]-.05,'zas',.7),S(firma,'brillo',.8),...[0,1,2,3,4,5].map(i=>S(l[6]+.25+i*.33,'camara',.4)),S(l[7],'zas',.5),S(l[8]-.05,'subida_corta',.8)];
 return{motor:m,dur,sonidos,musica:{tipo:'epica',cortes:[0,l[1],l[2],l[3],gol,l[5],l[6],l[7],dur]},dibujar}}

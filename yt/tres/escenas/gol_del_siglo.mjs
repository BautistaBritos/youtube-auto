// El gol del siglo (Maradona a Inglaterra, México 86) en 3D. El partido corre en "tiempo de jugada" (tau) y el relato manda el ritmo.
import {T,V,clamp,lerp,inv,smooth,easeOut,easeIn,back,key,hash,noise,mat,mesh,tex,group,Path,glowTex,sprite,D2R} from '../lib.mjs';
import {ancla,texto as trad} from '../ingles.mjs';import {Motor,proy} from '../motor.mjs';import {Figura,POSES,mezcla,correr,patada} from '../figura.mjs';import {ELENCO} from '../elenco.mjs';
import {cesped,Pasto,Arco,Publico,Papelitos,Polvo,pelota,cielo} from '../estadio.mjs';
const PASO=2.05; // metros por ciclo de carrera
export async function crear(voz,w0,h0){
 const L=voz.lineas.map(l=>[l[0][0],l[l.length-1][1]]),pal=voz.palabras,dur=L[9][1]+.12;
 const pw=(li,re)=>{re=ancla(voz,'gol_del_siglo',li,re);const w=voz.lineas[li].find(w=>re.test(w[2].toLowerCase()));return w?w[0]:L[li][0]};
 const m=new Motor(w0,h0),r=m.r,W=m.W,H=m.H;m.tr=q=>trad(voz,q);r.setClearColor(0,0);
 const s=new T.Scene();s.environment=m.env;s.environmentIntensity=.42;
 const sol=new T.DirectionalLight('#fff0d2',3.5);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:70});sol.shadow.bias=-.0005;sol.shadow.normalBias=.025;s.add(sol,sol.target);s.add(new T.HemisphereLight('#bcd9ff','#4c8a3c',.75));
 const contra=new T.DirectionalLight('#a9d0ff',1.1);s.add(contra,contra.target);
 const fondo=new T.Group(),campo=cesped({sombra:(x,X,Z,k)=>{x.save();x.translate(X(0),Z(0));x.fillStyle='rgba(8,34,12,.5)';x.beginPath();x.ellipse(0,0,4.2*k,2.6*k,.2,0,7);x.fill();x.strokeStyle=x.fillStyle;x.lineWidth=.5*k;for(let i=0;i<7;i++){const a=i/7*6.283;x.beginPath();x.moveTo(Math.cos(a)*3*k,Math.sin(a)*2*k);x.lineTo(Math.cos(a)*10*k,Math.sin(a)*6*k);x.stroke()}x.restore()}});
 const pub=new Publico(),cl=cielo('#2f7fd6','#8cc4f2','#e6eef2');fondo.add(pub.g,cl);const pasto=new Pasto(26000,6.5);const arco=new Arco(52.5,1);s.add(fondo,campo,pasto.m,arco.g);
 fondo.traverse(o=>o.layers.set(1));sol.layers.enable(1);
 const F={};for(const k of['maradona','beardsley','reid','butcher','fenwick','shilton']){F[k]=new Figura(ELENCO[k]);F[k].g.scale.setScalar(k==='maradona'?1.04:1.12);s.add(F[k].g)}
 const bal=pelota();s.add(bal);const gt=glowTex(),polvo=[0,1,2].map(()=>{const p=new Polvo(gt,28);s.add(p.g);return p}),pap=new Papelitos(900);s.add(pap.m);
 // ---- jugada (tau, x, z) ----
 const DM=new Path([[-1.2,-10.6,11.2],[0,-9.6,12],[.7,-9,12.7],[1.5,-6.4,13.4],[2.4,.2,14],[3.6,10,14],[4.7,19.4,13.6],[5.3,24.2,11.6],[5.9,28.4,10.2],[6.9,35.6,9.6],[7.35,38.6,8],[8,42.6,5.6],[8.6,46,4.3],[9,48,5.3],[9.45,49.9,5.5],[10,51.2,5.6],[11,51.8,5.9]]);
 const T_TIRO=9.32,T_RED=9.72;
 const P={beardsley:new Path([[-1.2,-5.4,10.4],[.3,-7,11.6],[1.05,-7.7,12.2],[1.6,-6.7,12.1],[2.6,-1.6,12.6],[4,5.4,12.8],[8,20,12]]),
  reid:new Path([[-1.2,-6.6,15.8],[.6,-7.2,14.9],[1.3,-6.6,14.7],[2.2,-1.8,14.9],[3.4,6.2,15],[4.8,16.6,14.6],[6,22,13.6],[9,30,11]]),
  butcher:new Path([[2,30,8.6],[3.6,27,10.4],[4.6,24.4,12],[5.1,23.4,13.2],[5.45,23.1,14.4],[6.3,23.2,14.8],[7,26,13],[8.5,39,8.6],[9.3,48,6.7],[9.9,51,6.4]]),
  fenwick:new Path([[3,40,5],[5.4,38.6,6.6],[6.5,37.4,8.2],[7,37,9.1],[7.5,37.9,9.4],[8.4,41,8.6],[9.6,45,7.4]]),
  shilton:new Path([[5,51.6,1.4],[7.4,49.8,2.4],[8.3,47.7,3.5],[8.75,47.1,3.3],[9.4,46.9,3],[11,46.9,2.9]])};
 // ---- relato -> tau ----
 const l2=L[2][0],l3=L[3][0],l4=L[4][0],l5=L[5][0],l6=L[6][0],l7=L[7][0],l8=L[8][0],l9=L[9][0],gira=pw(1,/^gira/),paLargo=pw(3,/^¡?pasa/),tamp=pw(4,/tampoco/),amaga=pw(5,/amaga/),piso=pw(5,/^piso/),gol=pw(6,/^gol/);
 const TA=[[L[1][0]-.1,-1.1],[gira,.25],[gira+.75,1.12],[l2+.7,1.75],[l2+1.9,3.1],[l3-.05,4.35],[paLargo-.15,4.95],[paLargo+.55,5.45],[l4,6.05],[tamp-.2,6.75],[tamp+.6,7.35],[l5+.1,7.75],[amaga,8.22],[piso-.35,8.68],[piso+.15,8.98],[l6-.12,9.24],[gol-.18,9.42],[gol+.25,9.85],[gol+1.2,10.6],[l7,11]];
 const tau=t=>key(t,TA,u=>u);
 const cam=new T.PerspectiveCamera(34,W/H,.05,900);
 const poseCorre=(f,p,ta,vv,k0)=>{const v=p.vel(ta),sp=Math.hypot(v[0],v[1]);const k=clamp((sp-1)/7);const q=correr(p.dist(ta)/PASO*Math.PI*2+(k0||0),k);return[sp<.5?mezcla(POSES.listo,q,sp/.5):q,sp,Math.atan2(v[0],v[1])]};
 const giro=(p,ta)=>{const v=p.vel(ta);return Math.atan2(v[0],v[1])};
 const st={};
 function jugada(t,ta,o={}){const M=DM.at(ta),D=F.maradona,vis=o.vis;for(const k in F)F[k].g.visible=!vis||vis.includes(k);
  // Maradona
  {let[q,sp,a]=poseCorre(D,DM,ta);const g=smooth(inv(.05,.95,ta));if(ta<1.1)a=lerp(-Math.PI/2-.25,Math.PI/2-Math.PI*2+Math.PI*2,g)+Math.sin(g*Math.PI)*.4;
   const dr=[5.15,7.1,8.75].reduce((b,c)=>b+Math.exp(-Math.pow((ta-c)/.24,2)),0);q={...q,roll:(q.roll||0)+dr*(ta<6?14:ta<8?-16:14),lean:q.lean+dr*6};
   if(ta>T_TIRO-.2)q=mezcla(q,patada(clamp((ta-T_TIRO+.2)/.5),true),smooth(inv(T_TIRO-.2,T_TIRO-.08,ta)));if(ta>9.85)q=mezcla(patada(1,true),{...POSES.festejo,fly:Math.abs(Math.sin(t*7))*.16},smooth(inv(9.85,10.15,ta)));
   D.g.position.set(M[0],0,M[1]);if(ta>9.8)a=lerp(a,-.7,smooth(inv(9.8,10.3,ta)));D.g.rotation.y=a;D.pose(q,{enojo:ta<9.8?.65:0,sonrie:ta>9.6?1:.05,boca:ta>9.6?.95:.12+.12*Math.abs(Math.sin(ta*5)),ceja:ta>9.6?.9:0,mira:[0,ta<9?-.5:0],t})}
  // pelota
  const y=giro(DM,ta),ciclo=(DM.dist(ta)/(PASO*1.0))%1,ade=.5+.42*Math.sin(Math.min(1,ciclo/.75)*Math.PI),fw=[Math.sin(y),Math.cos(y)];let B;const pie=ta0=>{const p=DM.at(ta0),yy=giro(DM,ta0),c=(DM.dist(ta0)/PASO)%1,a=.5+.42*Math.sin(Math.min(1,c/.75)*Math.PI);return[p[0]+Math.sin(yy)*a+Math.cos(yy)*.1,.135,p[1]+Math.cos(yy)*a-Math.sin(yy)*.1]};
  if(ta<.9){const u=smooth(inv(-1.1,-.1,ta)),q=pie(.9),z=[-9.95,.135,12.25];B=ta<-.1?[lerp(-16,z[0],u),.135+.25*Math.sin(u*Math.PI),lerp(7,z[2],u)]:[0,1,2].map(i=>lerp(z[i],q[i],smooth(inv(0,.9,ta))));if(ta>0&&ta<.9)B[0]-=Math.sin(inv(0,.9,ta)*Math.PI)*.35}
  else if(ta<T_TIRO)B=pie(ta);else{const b0=pie(T_TIRO),u=inv(T_TIRO,T_RED,ta),e=[53.75,.42,1.2];B=[lerp(b0[0],e[0],u),lerp(b0[1],e[1],u)+Math.sin(u*Math.PI)*.12,lerp(b0[2],e[2],u)];if(ta>T_RED)B[1]=Math.max(.14,.42-Math.pow(ta-T_RED,2)*4)}
  bal.position.set(...B);bal.rotation.set(0,0,0);const di=ta<T_TIRO?DM.dist(ta):DM.dist(T_TIRO)+(ta-T_TIRO)*22;bal.rotateOnWorldAxis(V(fw[1],0,-fw[0]).normalize(),di/.135*.55);st.B=B;st.M=M;st.fw=fw;arco.red(ta-T_RED,B[1]+.25,2>1?B[2]:0);
  // rivales
  for(const k in P){const f=F[k],p=P[k],A=p.at(ta);let[q,sp,a]=poseCorre(f,p,ta,0,1.7);const aM=Math.atan2(M[0]-A[0],M[1]-A[1]);let c={enojo:.7,sonrie:-.5,boca:.2,t,mira:[0,-.2]};
   if(k==='beardsley'||k==='reid'){const u=smooth(inv(k==='beardsley'?1.35:1.15,k==='beardsley'?2:1.75,ta));if(ta<1.2)a=aM;if(sp<3.4)q=mezcla(POSES.listo,q,clamp(sp/3.4));if(ta>1.3&&ta<2.6)c={boca:.75,ceja:1,sonrie:-.4,t}}
   if(k==='butcher'){if(ta<4.7)a=lerp(aM,a,.4);const u=smooth(inv(4.72,5,ta))-smooth(inv(6.3,6.8,ta));if(ta>4.7&&ta<6.8){a=lerp(aM,Math.atan2(-.4,1),smooth(inv(4.72,4.95,ta)));if(ta>5)a=Math.atan2(-.4,1);q=mezcla(q,POSES.barrida,u);c={boca:.8,ceja:ta>5.1?1:0,enojo:ta>5.1?0:1,sonrie:-.9,t}}if(ta>9)q=mezcla(q,POSES.barrida,smooth(inv(9.1,9.35,ta))),a=Math.PI/2+.4}
   if(k==='fenwick'){if(ta<7)a=aM;q=mezcla(q,POSES.listo,ta<6.4?.7:0);if(ta>6.75&&ta<8)q=mezcla(q,{lean:26,head:[-20,0],aL:[88,14,16],aR:[96,10,12],lL:[34,10,40],lR:[-26,8,34]},smooth(inv(6.75,7,ta))-smooth(inv(7.6,8,ta)));if(ta>7.05){c={boca:.8,ceja:1,sonrie:-.8,t}}}
   if(k==='shilton'){a=aM;q=mezcla(q,{lean:20,head:[-14,0],aL:[34,62,34],aR:[34,62,34],lL:[34,22,56],lR:[34,22,56]},.85);const u=smooth(inv(8.42,8.72,ta));if(u>0){a=lerp(aM,Math.atan2(.2,-1),clamp(u*1.4));q=mezcla(q,{...POSES.estira,lean:66,alto:.2,fly:.35*Math.sin(clamp(u)*Math.PI)},u);c={boca:.9,ceja:1,sonrie:-.8,t}}}
   f.g.position.set(A[0],0,A[1]);f.g.rotation.y=a;f.pose(q,c)}
  const ev=[[4.98,P.butcher.at(5.1),[0,1.2]],[8.72,P.shilton.at(8.8),[0,-.6]],[T_TIRO,DM.at(T_TIRO),[.8,0]]];ev.forEach(([a,p,d],i)=>polvo[i].en((ta-a)*(i?1:1.1),{x:p[0],z:p[1]},d,i===2?.7:1.15));
  const fx=o.foco||[M[0],M[1]];sol.position.set(fx[0]-9,30,fx[1]+13);sol.target.position.set(fx[0],0,fx[1]);contra.position.set(fx[0]+12,7,fx[1]-14);contra.target.position.set(fx[0],1,fx[1]);pasto.en(o.pasto?o.pasto[0]:M[0],o.pasto?o.pasto[1]:M[1]);pap.m.visible=false}
 // gancho: Maradona viene de frente en pique, cinco ingleses lo persiguen
 function gancho(t,t0){const u=t-t0,x=20+u*6.2,z=4;const v={at:0};for(const k in F)F[k].g.visible=true;const pos={maradona:[0,0],beardsley:[-1.75,-1.05],reid:[-2.1,1.15],butcher:[-3.3,-.05],fenwick:[-3.9,-1.75],shilton:[-4.4,1.7]};let i=0;
  for(const k in F){const f=F[k],p=pos[k],q=correr((x+p[0])/PASO*Math.PI*2+i*1.3,1);f.g.position.set(x+p[0]+Math.sin(u*2+i)*.12,0,z+p[1]);f.g.rotation.y=Math.PI/2;f.pose(k==='maradona'?q:{...q,aR:i%2?[95+q.aR[0]*.15,8,12]:q.aR,lean:20},k==='maradona'?{enojo:.75,boca:.2+.15*Math.abs(Math.sin(u*9)),sonrie:.25,mira:[0,.1],t}:{enojo:1,boca:.65,sonrie:-.7,mira:[i%2?-.4:.4,0],t});i++}
  const c=((x/PASO))%1,ad=.72+.35*Math.sin(Math.min(1,c/.75)*Math.PI);bal.position.set(x+ad,.135,z+.12);bal.rotation.set(0,0,-x/.135*.6);polvo.forEach(p=>p.g.visible=false);pap.m.visible=false;arco.red(-1);sol.position.set(x+9,26,z+12);sol.target.position.set(x-1.5,0,z);contra.position.set(x-14,8,z-9);contra.target.position.set(x,1,z);pasto.en(x+1,z);
  return{x,z,u}}
 // ---- segunda escena: la camiseta ----
 const s2=new T.Scene();s2.environment=m.env;s2.environmentIntensity=.16;s2.background=new T.Color('#0a0d1c');s2.fog=new T.Fog('#0a0d1c',7,16);
 const foc=(c,i,p,a)=>{const l=new T.SpotLight(c,i,30,a||.5,.6,1.4);l.position.set(...p);l.castShadow=true;l.shadow.mapSize.set(1024,1024);l.shadow.bias=-.0008;l.shadow.normalBias=.02;s2.add(l,l.target);l.target.position.set(0,1.15,0);return l};foc('#fff1d6',46,[1.8,4.6,3.6]);const az=foc('#4d8dff',60,[-3.4,3.4,-2.4],.6);const s2f=foc('#cfe0ff',16,[-2.2,3.4,3.4]);
 s2.add(mesh(new T.CircleGeometry(20,48),new T.MeshStandardMaterial({color:'#1a2036',roughness:.28,metalness:.35}),{r:[-Math.PI/2,0,0]}));s2.add(mesh(new T.CylinderGeometry(.62,.72,.5,48),mat('#20263f',.35),{p:[0,.25,0]}),mesh(new T.TorusGeometry(.63,.018,10,64),new T.MeshBasicMaterial({color:'#ffcf5a'}),{p:[0,.5,0],r:[Math.PI/2,0,0]}));
 const cam86=new Figura({...ELENCO.maradona});const gir=new T.Group();s2.add(gir);gir.add(cam86.g);cam86.h.visible=cam86.lL.m.visible=cam86.lR.m.visible=cam86.pL.visible=cam86.pR.visible=cam86.mL.visible=cam86.mR.visible=cam86.cad.visible=false;cam86.up.children.forEach(c=>{if(c.geometry?.type==='CylinderGeometry')c.visible=false});
 // brazos cortos: solo mangas
 for(const a of[cam86.aL,cam86.aR])a.m.geometry.setDrawRange(0,26*6*4);
 const polv=[];for(let i=0;i<46;i++){const p=sprite(gt,'#ffe2a6',{s:.02+hash(i)*.03,a:.5});s2.add(p);polv.push(p)}
 const flashes=[0,1,2,3,4,5,6,7].map(i=>{const p=sprite(gt,'#ffffff',{s:2.4,a:0,fog:false});p.position.set((hash(i)-.5)*7,.7+hash(i+3)*2.2,-4-hash(i+5)*2);s2.add(p);return p});
 function camiseta(t){const a=t-l7;cam86.pose({aL:[4,26,8],aR:[4,26,8],lL:[0,4,0],lR:[0,4,0],lean:0},{});cam86.root.position.y=.62+Math.sin(t*1.6)*.035;const num=pw(7,/^números/);gir.rotation.y=key(t,[[l7-.2,-1.9],[l7+1.6,.25],[num-.7,.45],[num+.15,Math.PI],[l8,Math.PI+.25],[l8+1.1,Math.PI*2+.1],[l9-.2,Math.PI*2+.35],[l9+.75,Math.PI*3]]);
  polv.forEach((p,i)=>{p.position.set((hash(i+1)-.5)*3.4,(hash(i+2)*3+t*.12*(.5+hash(i)))%3.2,(hash(i+3)-.5)*3);p.material.opacity=.25+.3*Math.sin(t*2+i)});
  flashes.forEach((p,i)=>{const T0=l8+.1+i*.43;p.material.opacity=t>T0?Math.exp(-(t-T0)*9)*.95:0});
  const z=key(t,[[l7-.2,2.5],[num-.2,2.7],[num+.6,2.15],[l8-.1,2.3],[l8+.9,3.1],[l9-.1,2.9],[dur,.95,0,easeIn]]);cam.fov=34;cam.position.set(Math.sin(t*.4)*.12,key(t,[[l7,1.1],[l8,1.2],[l9,1.1],[dur,.96]]),z);cam.lookAt(0,key(t,[[l7,.78],[l8,.78],[l8+.9,.72],[l9,.8],[dur,.93]]),0);cam.updateProjectionMatrix()}
 // ---- cámara ----
 const sac=(t,ev)=>ev.reduce((a,[e,k])=>t>e?a+k*Math.exp(-(t-e)*7):a,0);
 function mirar(px,py,pz,lx,ly,lz,fov,roll,t,tem=0){const n=.012+tem;cam.fov=fov;cam.position.set(px+noise(t*1.6,1)*n*2+noise(t*22,4)*tem,py+noise(t*1.4,2)*n*2+noise(t*24,5)*tem,pz+noise(t*1.7,3)*n*2);cam.up.set(0,1,0);cam.lookAt(lx,ly,lz);cam.rotateZ(roll+noise(t*19,7)*tem*.25);cam.updateProjectionMatrix()}
 const NOM=[['beardsley',gira+.62,'BEARDSLEY'],['reid',l2+.42,'REID'],['butcher',paLargo+.12,'BUTCHER'],['fenwick',tamp+.1,'FENWICK'],['shilton',piso-.1,'SHILTON']];
 const cam0=t=>{ // devuelve parámetros de cámara de cada toma de la jugada
  const ta=tau(t),M=DM.at(ta),mz=M[1],mx=M[0];
  if(t<l2-.12){const u=inv(L[1][0],l2,t),a=lerp(-2.5,-.62,smooth(inv(.1,.98,u))),R=lerp(5.6,4.7,u);return[mx+Math.cos(a)*-R*.95,lerp(2.3,1.05,smooth(u)),mz+Math.sin(-a)*R*-.0+R*Math.sin(a+Math.PI)*.9+0,mx+.5,.98,mz,38,0]}
  if(t<l3-.12){const u=inv(l2-.12,l3-.12,t);return[mx+lerp(4.6,3.4,u),lerp(.55,.8,u),mz+lerp(1.9,2.7,u),mx-.7,1.02,mz-.05,40,-.05]}
  if(t<l4-.1){const u=inv(l3-.12,l4-.1,t),b=P.butcher.at(5);return[mx+lerp(-3.4,1.5,smooth(inv(.05,.6,u))),lerp(1.5,.5,smooth(inv(.1,.6,u))),mz+lerp(1.5,4.9,smooth(inv(.05,.5,u))),mx+lerp(1.4,.42,smooth(inv(0,.45,u))),.86,mz+lerp(-.4,.3,u),45,.04]}
  if(t<l5-.05){const u=inv(l4-.1,l5-.05,t);return[mx+lerp(4.9,2.6,smooth(u)),lerp(1.7,1,u),mz-lerp(2.2,4.6,smooth(u)),mx+.35,.95,mz+.1,40,-.04]}
  if(t<l6-.2){const u=inv(l5-.05,l6-.2,t),e=smooth(u);return[mx+lerp(-3.7,-2.7,e),lerp(1.75,.75,e),mz+lerp(1.7,2.9,e),mx+lerp(1.6,.7,e),lerp(.95,.85,e),mz-lerp(.9,.55,e),43,.03]}
  const u=inv(l6-.2,l7,t);return null};
 function dibujar(t){t=clamp(t,0,dur);const m2=m,x=m.x;r.shadowMap.autoUpdate=true;let foco=5,des=3,exp=.86,shake=0;
  if(t>=l7-.1){camiseta(t);m.escena(s2,cam,{brillo:.22,umbral:.62,vin:.5,exp:.8});const n=smooth(inv(l9+.35,dur,t));
   if(t>l7+.9&&t<l8-.05){const u=t-l7-.9,num=pw(7,/^números/);if(t<num-.25)m.texto('TIENDA EN MÉXICO, 1986',W/2,H*.2,70,{k:back(u/.25),caja:'#ffcf21',c:'#15110a',borde:0,sombra:0});else m.texto('NÚMEROS DE FÚTBOL AMERICANO',W/2,H*.2,74,{k:back((t-num+.25)/.25),caja:'#ffffff',c:'#0b2a7a',borde:0,sombra:0,max:W*.84})}
   if(t>=l8-.05&&t<l9){const u=easeOut(inv(l8+.1,pw(8,/^millones/)+.35,t)),v=Math.round(9284536*u).toString().replace(/\B(?=(\d{3})+$)/g,'.');m.texto('SUBASTA · MAYO 2022',W/2,H*.155,54,{caja:'#ffffff',c:'#111',borde:0,sombra:0,k:back((t-l8)/.2)});m.texto('US$ '+v,W/2,H*.225,128,{c:'#ffd743',k:1+.05*Math.sin(clamp(u)*Math.PI*8)*(u<1?1:0)+(u>=1?.08*Math.exp(-(t-pw(8,/^millones/)-.35)*6):0)})}
   if(n>0){x.fillStyle=`rgba(255,255,255,${Math.pow(n,6)*.55})`;x.fillRect(0,0,W,H)}}
  else{let desen=7;
   if(t<L[1][0]-.1){const g=gancho(t,0),u=inv(0,L[1][0]-.1,t);const d=lerp(3.5,4.3,u);mirar(g.x+d,lerp(.62,.5,u),g.z+lerp(1.5,-1.3,smooth(u)),g.x-1.1,lerp(1.12,1.05,u),g.z-.02,42,lerp(.05,-.05,u),t,.012);pub.anima(t,.55);desen=9;exp=.86}
   else{const ta=tau(t),c=cam0(t);jugada(t,ta,{vis:t>l5-.05?['maradona','shilton','fenwick']:t>l3-.12&&t<l4-.1?['maradona','butcher','fenwick','shilton']:0});if(c){c[4]-=.13;mirar(...c,t,.006+sac(t,[[TA[6][0]+.05,.05],[piso-.25,.05]]))}
    else{const go=gol-.12;if(t<go){const M=st.M;mirar(M[0]-1.5,.55,M[1]+3.5,M[0]+.35,.72,M[1]-.4,45,0,t,.01)}
     else if(t<gol+.62){mirar(56.1,1.25,-1,52.4,.45,2.5,54,.05,t,.02+sac(t,[[gol+.06,.09]]));desen=5}
     else{const u=inv(gol+.62,l7,t),M=st.M;mirar(M[0]-lerp(2.9,3.6,u),lerp(.5,.95,u),M[1]+lerp(3.4,2.6,u),M[0],lerp(1.25,1.1,u),M[1],38,-.06,t,.02);pap.en(t-gol-.45,V(M[0],0,M[1]),6,7)}}
    pub.anima(t,t>gol?1.1:lerp(.12,.5,inv(L[1][0],l6,t)))}
   // fondo desenfocado + primer plano nítido
   cam.layers.set(1);campo.layers.enable(1);x.filter='none';m.escena(s,cam,{filtro:`blur(${desen}px) saturate(1.08)`,vin:0,exp:exp});cam.layers.set(0);campo.layers.set(0);cl.visible=false;m.escena(s,cam,{brillo:.2,umbral:.6,vin:.36,exp});cl.visible=true;
   // marcador de ingleses eliminados
   if(t>L[1][0]+.4&&t<l7-.15){const n=NOM.map(q=>t-q[1]),w=118,x0=W/2-w*2,y0=H*.115,en=back((t-L[1][0]-.4)/.3);
    if(t<gol-.05)NOM.forEach((q,i)=>{const px=x0+i*w,k=en*(1+.35*(n[i]>0?Math.exp(-n[i]*7):0));x.save();x.translate(px,y0);x.scale(k,k);x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=14;x.fillStyle=n[i]>0?'#8b909a':'#ffffff';x.beginPath();x.moveTo(-20,-38);x.lineTo(-50,-20);x.lineTo(-38,6);x.lineTo(-26,0);x.lineTo(-26,42);x.lineTo(26,42);x.lineTo(26,0);x.lineTo(38,6);x.lineTo(50,-20);x.lineTo(20,-38);x.quadraticCurveTo(0,-22,-20,-38);x.fill();x.shadowColor='transparent';x.fillStyle='#24407c';x.font='900 40px Anton';x.textAlign='center';x.textBaseline='middle';x.fillText(['20','16','6','14','1'][i],0,12);if(n[i]>0){const u=clamp(n[i]/.16);x.strokeStyle='#ff2d2d';x.lineWidth=13;x.lineCap='round';x.beginPath();x.moveTo(-42,-38);x.lineTo(lerp(-42,42,clamp(u*2)),lerp(-38,38,clamp(u*2)));if(u>.5){x.moveTo(42,-38);x.lineTo(lerp(42,-42,u*2-1),lerp(-38,38,u*2-1))}x.stroke()}x.restore()});
    NOM.forEach((q,i)=>{if(n[i]>0&&n[i]<1.05){const f=F[q[0]],h=V(0,0,0);f.h.getWorldPosition(h);h.y+=.5;const p=proy(h,cam,W,H);if(p[2])m.texto(q[2],clamp(p[0],190,W-190),clamp(p[1],H*.2,H*.62),62,{caja:'#e3262e',borde:0,sombra:0,k:back(n[i]/.18)*(1-easeIn(inv(.85,1.05,n[i]))),rot:-.04})}});
    if(t>gol&&t<l7-.15)m.texto('¡GOL!',W/2,H*.2,330,{c:'#ffd21f',k:back((t-gol)/.22)*(1+.03*Math.sin(t*22)),rot:-.05+.012*Math.sin(t*15),borde:.1})}
   for(const[e,a]of[[0,.5],[gol,.75]]){const u=t-e;if(u>=0&&u<.16&&e>0){x.fillStyle=`rgba(255,255,255,${a*(1-u/.16)})`;x.fillRect(0,0,W,H)}}}
  if(t<L[1][0]-.1){const k=back((t-.02)/.2)*(1-easeIn(inv(L[1][0]-.35,L[1][0]-.1,t)));if(k>0)m.texto('1 VS 5',W/2,H*.15,230,{c:'#ffd21f',k:Math.max(.01,k)*(1+.02*Math.sin(t*9)),rot:-.04,borde:.12})}m.subs(t,pal,{y:H*.715,size:96})}
 const pasos=[];for(let t=L[1][0];t<l6;t+=.01){const a=Math.floor(DM.dist(tau(t))/PASO*2),b=Math.floor(DM.dist(tau(t-.01))/PASO*2);if(a!==b&&tau(t)>1.2)pasos.push(t)}
 const S=(t,f,v=1)=>({t,f,v});
 const sonidos=[S(0,'estadio',.5),S(0,'golpe_grave',.9),S(0,'subida_corta',.0),...pasos.map((t,i)=>S(t,i%2?'toque':'paso',i%2?.55:.3)),S(gira-.05,'zas',.6),...NOM.map(q=>S(q[1],'tachado',.75)),S(paLargo-.1,'barrida',.8),S(paLargo-.1,'ohh',.7),S(tamp-.1,'zas',.6),S(amaga,'latido',.9),S(piso-.35,'barrida',.7),S(l6-1.6,'subida',.8),S(gol-.14,'patada',1),S(gol+.05,'red',.8),S(gol,'golpe_grave',1),S(gol+.05,'rugido_estadio',1),S(l7-.1,'zas',.7),S(pw(7,/^números/)-.35,'zas',.5),S(pw(7,/^números/)-.2,'brillo',.6),...Array.from({length:16},(_,i)=>S(l8+.15+i*.09,'tic',.35)),S(pw(8,/^millones/)+.3,'martillo',1),S(pw(8,/^millones/)+.32,'aplauso',.6),...[0,2,4,6].map(i=>S(l8+.1+i*.43,'camara',.4)),S(dur-1.25,'subida_corta',.7)];
 return{motor:m,dur,sonidos,musica:{tipo:'epica',cortes:[0,L[1][0],l3,l5,gol,l7,l8,dur]},dibujar}}

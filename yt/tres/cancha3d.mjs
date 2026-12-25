// Estadio reutilizable: césped, tribunas, arco, luces, pelota y ayudas de cámara. Cada escena agrega sus jugadores y objetos.
// La acción va en X1=40 mirando a la tribuna (+X); O = mirar a cámara. El arco está en X=52.5.
import {T,V,clamp,lerp,inv,smooth,noise,mat,mesh,sprite} from './lib.mjs';
import {Figura,patada} from './figura.mjs';
import {cesped,Pasto,Arco,Publico,Papelitos,Polvo,pelota,cielo} from './estadio.mjs';
export const O=-Math.PI/2,X1=40,PA=[34,44,98];
export function estadio(B,{carteles,publicos,cielos=['#101a40','#26408a','#5a78c0'],cielos2,papeles=['#ffffff','#ffd21f','#7cc4f0'],sombra=9}){
 const {m,cam,gt}=B;m.r.setClearColor(0,0);const s=new T.Scene();s.environment=m.env;s.environmentIntensity=.34;
 const sol=new T.DirectionalLight('#fff4e2',3.0);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-sombra,right:sombra,top:sombra,bottom:-sombra,near:1,far:70});sol.shadow.bias=-.0005;sol.shadow.normalBias=.025;const contra=new T.DirectionalLight('#8ab4ff',2);s.add(sol,sol.target,contra,contra.target,new T.HemisphereLight('#c8d4ff','#3a6a2c',.62));
 const pubs=publicos.map(p=>new Publico({...p,carteles})),fondo=new T.Group(),campo=cesped({}),cls=[cielos,cielos2].filter(Boolean).map(q=>{const c=cielo(...q);c.layers.set(1);s.add(c);return c});pubs.forEach(p=>fondo.add(p.g));
 for(const[X,Z]of[[-46,-58],[0,-62],[46,-58],[84,-22],[84,22],[-84,-22],[-84,22],[0,62]])for(let i=0;i<4;i++){const p=sprite(gt,'#f4f6ff',{s:8,a:.25,fog:false});p.position.set(X+(Math.abs(X)<80?(i-1.5)*3.2:0),33,Z+(Math.abs(X)<80?0:(i-1.5)*3.2));fondo.add(p)}
 const pasto=new Pasto(24000,6.5),arco=new Arco(52.5,1);s.add(fondo,campo,pasto.m,arco.g);fondo.traverse(o=>o.layers.set(1));sol.layers.enable(1);
 const bal=pelota(),pap=new Papelitos(420,papeles),polv=new Polvo(gt,26),imp=sprite(gt,'#fff4c0',{s:1.2,a:0,fog:false});s.add(bal,polv.g,pap.m,imp);
 const figs=[],cosas=[],mk=o=>{const f=new Figura(o);s.add(f.g);figs.push(f);return f},cosa=g=>{s.add(g);cosas.push(g);return g};
 const E={s,sol,pubs,pasto,arco,bal,pap,polv,imp,mk,cosa,
  dia:0,limpia(p=0){E.dia=0;figs.forEach(f=>f.g.visible=false);cosas.forEach(q=>q.visible=false);[bal,polv.g,pap.m].forEach(q=>q.visible=false);imp.material.opacity=0;arco.red(-1);arco.g.visible=false;pasto.m.visible=true;pubs.forEach((q,i)=>q.g.visible=i===p)},
  luces(X,Z){sol.position.set(X-13,20,Z+11);sol.target.position.set(X,0,Z);contra.position.set(X+13,9,Z-13);contra.target.position.set(X,1.4,Z);pasto.en(X,Z)},
  pone(f,X,Z,ry,p,c,y=0){f.g.visible=true;f.g.position.set(X,y,Z);f.g.rotation.set(0,ry,0);f.pose(p,c)},
  C(p,q,fov,t,o={}){const k=.012+(o.s||0);cam.fov=fov;cam.position.set(p[0]+noise(t*1.6,1)*.02+noise(t*22,4)*k,p[1]+noise(t*1.4,2)*.02+noise(t*24,5)*k,p[2]+noise(t*1.7,3)*.02);cam.up.set(0,1,0);cam.lookAt(...q);cam.rotateZ((o.r||0)+noise(t*.7,7)*.01);cam.updateProjectionMatrix();cam.updateMatrixWorld()},
  cuadro(des=6,exp=1){const cl=cls[E.dia]||cls[0];cls.forEach(c=>c.visible=c===cl);cam.layers.set(1);campo.layers.enable(1);m.escena(s,cam,{filtro:`blur(${des}px) saturate(1.12)`,vin:0,exp});cam.layers.set(0);campo.layers.set(0);cl.visible=false;m.escena(s,cam,{brillo:.2,umbral:.82,vin:.36,exp});cl.visible=true},
  mano(f,k){f.g.updateMatrixWorld(true);return f[k].getWorldPosition(V(0,0,0))},
  // remate: r = segundos desde el impacto; a la red en .32 s (Zf = palo, Yf = altura)
  remate(f,arq,r,o={}){const Zf=o.z??-1.9,Yf=o.y??.6,t=o.t??r,xa=o.x??47;arco.g.visible=true;E.pone(f,xa-.85,.0,Math.PI/2+.15,patada(clamp(.2+(r+.45)/.45*.42+Math.max(0,r)*.6)),{t,enojo:.7,boca:.5});const e=Math.sign(Zf);if(arq)E.pone(arq,51.4,.2,O,r<0?{lean:14,aL:[34,50,30],aR:[34,50,30],lL:[24,14,42],lR:[20,14,40]}:{lean:4,roll:-48*e*smooth(r*4),aL:[130,4,20],aR:[150,30,10],lL:[-6,14,46],lR:[6,14,20],fly:.2*Math.sin(clamp(r*2.5)*Math.PI)},{t,boca:.7,ceja:1.6});bal.visible=true;const a=V(xa,.14,.2),b=V(53,Yf,Zf),k=clamp(r/.32);bal.position.lerpVectors(a,b,k);bal.position.y+=.5*Math.sin(k*Math.PI)*(o.arc??.4);if(r>.32){bal.position.y=Math.max(.14,Yf-(r-.32)*3);arco.red(r-.32,Yf,Zf)}bal.rotation.z=-t*12;if(r>0&&r<.4){imp.position.copy(a);imp.material.opacity=.8-2*r;imp.scale.setScalar(1+3*r)}E.luces(xa+.5,0)}};
 return E}

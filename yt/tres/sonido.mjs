// Sonido que sale del movimiento (automático en todas las historias de bloques; lo usa `arma` de roblox.mjs):
//  · recorre la historia ya animada, sin dibujarla, y anota qué pasa: pasos, saltos, caídas, pisadas, globos de chat que aparecen, carteles, contadores,
//    cosas que aparecen y el botón de suscripción. Cada cosa lleva su efecto suave, con volumen según lo cerca que está y del lado en que se ve;
//  · lee las caras y las poses de cada toma y le pasa a la música el ánimo del momento (alegre, fiesta, acción, misterio, susto, triste, tierno);
//  · pone pajaritos de día y grillos de noche cuando la toma es al aire libre.
// No cambia la imagen. Los efectos escritos a mano en la escena mandan: si hay uno cerca, el automático se calla. Se apaga con `R.arma(TO,{sonido:0})`.
import {T,V,clamp,hash,D2R} from './lib.mjs';import {Bloque} from './bloques.mjs';
const PASO=.04,AN=['alegre','fiesta','accion','misterio','susto','triste','tierno'];
const CARA={feliz:{alegre:1},contento:{alegre:.9},normal:{alegre:.25},picaro:{alegre:.6,misterio:.25},ternura:{tierno:1.1,alegre:.2},triste:{triste:1},lloro:{triste:1.5},susto:{susto:.9,misterio:.25},loco:{susto:1.1},grito:{susto:1,accion:.5},cierra:{susto:.7},duda:{misterio:1},duerme:{tierno:.9},enojo:{accion:.5,misterio:.5}};
const POS={festeja:{fiesta:3},corre:{accion:3},tiembla:{susto:.9},triste:{triste:.8},susto:{susto:.7},saluda:{alegre:.4},cae:{accion:1.5},camina:{alegre:.2}};
// una cara hecha a mano (objeto) se reconoce por sus rasgos
const deCara=c=>typeof c==='string'?CARA[c]||{}:!c?{}:c.lagrima>.2?CARA.lloro:c.tiembla||c.ojos==='loco'?CARA.loco:c.ojos==='susto'?CARA.susto:(c.sonrie??.25)<-.45&&(c.ceja||0)<-.3?CARA.enojo:(c.sonrie??.25)<-.45?CARA.triste:(c.rubor||0)>.8?CARA.ternura:(c.sonrie??.25)>.55||c.ojos==='feliz'?CARA.contento:c.ojos==='cerrado'?CARA.duerme:{};
const suma=(a,b,k=1)=>{for(const q in b)a[q]=(a[q]||0)+b[q]*k};
// cuánto cuesta pasar de un ánimo a otro: menos si son parientes
const CAMBIO={};for(const[a,b,c]of[['alegre','fiesta',.4],['accion','susto',.5],['accion','alegre',.7],['misterio','susto',.7],['triste','tierno',.6],['alegre','tierno',.8]])CAMBIO[a+b]=CAMBIO[b+a]=c;
// un ánimo por toma, sin saltar de uno a otro a cada rato: se elige el recorrido que mejor acompaña a todas, y cambiar cuesta
function animos(P,TO){const n=TO.length,C=[],D=[];for(let i=0;i<n;i++){C.push(AN.map((a,j)=>{let m=-1e9,k=0;if(!i)m=0;else AN.forEach((_,q)=>{const v=C[i-1][q]-(q===j?0:CAMBIO[AN[q]+a]??1);if(v>m){m=v;k=q}});(D[i]||=[])[j]=k;return m+(P[i][a]||0)}))}
 const r=Array(n);let j=C[n-1].indexOf(Math.max(...C[n-1]));for(let i=n-1;i>=0;i--){r[i]=AN[j];j=D[i][j]}if(n>3&&TO[n-1].b-TO[n-1][0]<4)r[n-1]=r[0];return r} // la última toma empalma con la primera
export function escucha({R,TO,act,obj,mapas,dur,arma,mano=[]}){const{cam}=R,N=Math.ceil(dur/PASO),fot=[],luz=[],aire=[],P=TO.map(()=>({})),v=V(0,0,0),ev=[],on=(t,f,vol,o={})=>ev.push({t:Math.max(0,+t.toFixed(3)),f,v:+vol.toFixed(4),...o});
 const medio=act.map(b=>b.h?1.3:(b.o.h||1.8)*.5);Bloque.sonda=1;
 try{let ti=-1;for(let k=0;k<N;k++){const t=Math.min(k*PASO,dur-1e-3);while(ti<TO.length-1&&TO[ti+1][0]<=t+1e-6)ti++;const q=TO[ti];R.luz=null;const r=arma(q,t),post=typeof r==='function'?r:r.post;cam.updateMatrixWorld();const tan=Math.tan(cam.fov*D2R/2);
   const F={t,ti,a:act.map((b,i)=>{if(!b.g.visible)return null;const g=b.g;v.set(g.position.x,g.position.y+medio[i]*g.scale.y,g.position.z).applyMatrix4(cam.matrixWorldInverse);const d=-v.z;if(d<.2)return null;const x=v.x/(d*tan*cam.aspect),y=v.y/(d*tan),tam=medio[i]*g.scale.y/(d*tan);return{y:g.position.y+b.up.position.y*g.scale.y,x,tam:Math.abs(x)>1.25||Math.abs(y)>1.5?0:clamp(tam,0,1.2),s:b.lL.rotation.x-b.lR.rotation.x,pie:Math.cos(g.rotation.x)*Math.cos(g.rotation.z)>.8,pos:b.pos_}}),o:obj.map(g=>g.visible),hud:[]};
   // lo que se escribe en pantalla: se pide sin dibujar
   if(post){R.oye=F.hud;const x=R.x,ga=x.globalAlpha;x.save();try{post()}finally{x.restore();x.globalAlpha=ga;R.oye=null}}
   fot.push(F);if(!(ti in luz)){luz[ti]=R.luz;aire[ti]=mapas.find(M=>M.g.visible&&M.libre)?.libre}act.forEach((b,i)=>{const a=F.a[i];if(!a||!a.tam||!b.gest_)return;const w=a.tam*a.tam*(1.1-.4*Math.min(1,Math.abs(a.x)))*PASO*3;suma(P[ti],deCara(b.gest_),w);suma(P[ti],POS[b.pos_]||{},w)})}
 }finally{Bloque.sonda=0;R.oye=null}
 // cada toma pesa lo que dura, no lo grande que se ve el muñeco
 P.forEach((p,i)=>{const d=TO[i].b-TO[i][0],s=Object.values(p).reduce((a,b)=>a+b,0)||1;for(const k in p)p[k]*=Math.min(d,4)/s;const L=luz[i];if(L&&osc(L)<.09&&!(p.fiesta>.3*d))suma(p,{misterio:.35*d})});
 const mismo=(a,b)=>a&&b&&a.ti===b.ti,pan=x=>+clamp(x*.55,-.5,.5).toFixed(2),cerca=a=>clamp(.35+.75*a.tam,0,1);
 act.forEach((b,i)=>{let ulB=-9,ulP=-9,sg=0,cae=null;const A=k=>mismo(fot[k],fot[ref])?fot[k]?.a[i]:null;let ref=0;
  for(let k=1;k<fot.length-1;k++){ref=k;const a=A(k-1),c=A(k),d=A(k+1);if(!c?.tam){cae=null;continue}if(!a||!d)continue;const v1=(c.y-a.y)/PASO,v2=(d.y-c.y)/PASO,t=fot[k].t;
   if(Math.abs(v1)>16||Math.abs(v2)>16){cae=null;continue}
   // caída larga: silbido que baja, del largo de la caída
   if(v1<-2.4){cae||={t:t-PASO,y:a.y};}else if(cae){const D=t-cae.t;if(cae.y-a.y>2.2&&D>.3)on(cae.t,'silbido_baja',.042*cerca(c),{r:+clamp(.6/D,.6,1.5).toFixed(2),p:pan(c.x)});cae=null}
   const dv=v2-v1;if(dv>1.1){if(v1<-1.45){/* menos que eso es el vaivén de correr */const f=clamp(-v1/7,.15,1);if(t-ulP>.28){on(t,'pisada',(.045+.08*f)*cerca(c)*(t-ulB<1.1&&f<.5?.6:1),{r:+(1.2-.4*f).toFixed(2),p:pan(c.x)});ulP=t}}
     if(v2>1.1){let m=c.y;for(let j=k+1;j<Math.min(k+26,fot.length);j++){const e=A(j);if(!e||e.y<m-.1)break;m=Math.max(m,e.y)}const h=m-c.y;if(h>.28&&t-ulB>1.3)on(t,'brinco',(.042+.02*clamp(h/2))*cerca(c),{r:+clamp(1.25-.16*h,.8,1.25).toFixed(2),p:pan(c.x)});ulB=h>.28?t:ulB}}
   // pasos: cada vez que las piernas llegan a abrirse del todo, de un lado y del otro
   if(Math.abs(c.s)>.42&&Math.abs(c.s)>=Math.abs(a.s)&&Math.abs(c.s)>Math.abs(d.s)&&Math.sign(c.s)!==sg&&c.pie&&c.pos!=='cae'&&Math.abs(v1)<2.6){if(sg)on(t,'pasito',(.036+.03*clamp(Math.abs(c.s)-.6))*cerca(c),{r:+((sg>0?1:1.13)*(1.08-.12*Math.min(1,b.g.scale.y))).toFixed(2),p:pan(c.x),paso:1});sg=Math.sign(c.s)}}});
 // globos, carteles, contadores, cosas que aparecen y botón
 const num=s=>s.replace(/[\d.,:]+/g,'#');for(let k=1;k<fot.length;k++){const A=fot[k-1],B=fot[k],t=B.t,corte=A.ti!==B.ti;
  for(const[tipo,s]of B.hud){const an=A.hud.filter(q=>q[0]===tipo);if(tipo==='boton'){if(s==='1'&&an.some(q=>q[1]==='0')){on(t,'clic',.09);on(t+.1,'plin',.03)}else if(!an.length)on(t,'globo',.04,{r:.8});continue}
   if(an.some(q=>q[1]===s))continue;if(tipo==='chat')on(t,'globo',.05,{r:+(.92+.25*hash(s.length+k)).toFixed(2)});else if(an.some(q=>num(q[1])===num(s)))on(t,'tictac',.045);else on(t,'plin',corte?.032:.044)}
  if(!corte){let n=0,f=0;B.o.forEach((q,i)=>{if(q&&!A.o[i])n++;else if(!q&&A.o[i])f++});B.a.forEach((q,i)=>{if(q?.tam&&!A.a[i])n++;else if(!q&&A.a[i])f++});if(n&&!f)on(t,'aparece',.045,{r:+(.9+.3*hash(k)).toFixed(2)})}}
 // orden y aire: nada encima de un efecto de la escena, y pocos a la vez
 const M=mano.filter(e=>e.v>0&&e.f!=='zas'),ult={},sal=[];let pasoT=-9;ev.sort((a,b)=>a.t-b.t||b.v-a.v);for(const{paso,...e}of ev){if(M.some(q=>Math.abs(q.t-e.t)<(paso?.05:.17)))continue;if(paso){if(e.t-pasoT<.13)continue;pasoT=e.t}else if(e.t-(ult[e.f]??-9)<({tictac:.19,pisada:.2,aparece:1}[e.f]||.3))continue;if(!paso&&sal.filter(q=>q.f!=='pasito'&&q.t>e.t-1).length>=5)continue;ult[e.f]=e.t;sal.push(e)}
 // aire libre: pajaritos de día, grillos de noche, tramos seguidos unidos
 const amb=[];TO.forEach((q,i)=>{const f=aire[i]==='mar'?'mar':aire[i]?(luz[i]&&osc(luz[i])<.09?'grillos':'pajaritos'):null,z=amb.at(-1);if(!f)return;if(z&&z.f===f&&Math.abs(z.hasta-q[0])<1.2)z.hasta=q.b;else amb.push({t:+q[0].toFixed(3),f,v:VOL[f],hasta:q.b})});
 return{sonidos:[...sal,...amb],animos:animos(P,TO)}}
const VOL={grillos:.05,pajaritos:.06,mar:.06},kc=new T.Color(),osc=L=>{kc.set(L.a);return .2*kc.r+.7*kc.g+.1*kc.b};

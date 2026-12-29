// Vida de los muñecos (automática en todas las escenas): el que está en primer plano mueve la boca con la voz real y acompaña los acentos
// con la cabeza y las cejas; todos respiran, pestañean y mueven la mirada. El Motor la aplica justo antes de cada render y después deja
// todo como estaba, así cada cuadro sigue siendo función pura del tiempo. Se apaga por muñeco: `quieto:1` (nada) o `mudo:1` (no habla).
import {V,clamp,lerp,inv,smooth,hash,D2R} from './lib.mjs';import {apoyo} from './apoyo.mjs';
const PI2=Math.PI*2,FIGS=[];export const registra=f=>FIGS.push(f);
// caras a la vista: posición en pantalla (-1..1), alto (fracción del cuadro) y peso (tamaño, de frente, cerca del centro, con la boca en uso)
export function rostros(s,cam){const cp=cam.getWorldPosition(V(0,0,0)),p=V(0,0,0),d=V(0,0,0),fov=Math.tan(cam.fov*D2R/2),L=[];for(const f of FIGS){let o=f.g;for(;o&&o.visible&&o!==s;o=o.parent);if(o!==s||!f.cf||(f.sk&&f.h.children[0].material!==f.sk))continue;
  const e=f.h.matrixWorld.elements,k=Math.hypot(e[4],e[5],e[6]);p.set(e[12],e[13],e[14]);d.copy(cp).sub(p);const D=d.length(),fr=(d.x*e[8]+d.y*e[9]+d.z*e[10])/D/Math.hypot(e[8],e[9],e[10]);p.project(cam);if(p.z>1||Math.abs(p.x)>.8||Math.abs(p.y)>.9||fr<-.35)continue;
  const alto=.25*k/(D*fov);if(alto>.03)L.push({x:p.x,y:p.y,alto,peso:alto*(.55+.45*clamp(fr))*(1-.3*Math.abs(p.x))*((f.cf.boca||0)>=.08&&!f.o.mudo?1.35:1)})}return L}
// curva de la voz: `boca` la calcula audio.py desde el sonido; si falta (voces viejas), se arma con las sílabas de cada palabra
function curva(voz){const b=voz.boca,at=(L,x)=>{const i=Math.floor(x);return i<0||i>=L.length-1?null:lerp(L[i],L[i+1],x-i)/100};
 if(b)return{abre:t=>at(b.abre,t*b.hz)??0,forma:t=>at(b.forma,t*b.hz)??.5};
 const P=voz.palabras.map(([a,z,s])=>[a,z,s.toLowerCase().match(/[aeiouyáéíóú]+/g)||['a']]),en=t=>{const w=P.find(w=>t>=w[0]&&t<w[1]);if(!w)return null;const u=(t-w[0])/(w[1]-w[0])*w[2].length;return[w[2][Math.floor(u)],Math.sin(Math.PI*(u%1))]};
 return{abre:t=>{const q=en(t);return q?q[1]*(/[aáoó]/.test(q[0])?.95:.65):0},forma:t=>{const q=en(t);return q?.5+(/[eiéí]/.test(q[0])?.4:/[oóuú]/.test(q[0])?-.45:0)*q[1]:.5}}}
export function vida(voz){const L=voz.lineas,dur=L.at(-1).at(-1)[1]+.1,C=curva(voz),
 // acentos: comienzo de las palabras con peso, separados al menos 0,55 s
 ac=[];for(const l of L)l.forEach((w,i)=>{if((w[2].replace(/[^\p{L}\p{N}]/gu,'').length>=5||i===l.length-1)&&(!ac.length||w[0]-ac.at(-1)[0]>.55))ac.push([w[0]+.04,.6+.4*hash(ac.length)])});
 const golpe=t=>ac.reduce((s,[a,k])=>{const u=t-a;return u<-.12||u>.5?s:s+k*(u<0?smooth(1+u/.12):1-smooth(u/.5))},0);
 const nH=Math.max(3,Math.round(dur*.27)),nM=Math.max(4,Math.round(dur/1.25)),nP=Math.max(3,Math.round(dur/2.9)),mod=(a,n)=>((a%n)+n)%n; // ciclos enteros: el video sigue en bucle sin salto
 const fija=(n,s)=>hash(n)<.42?[0,0]:[(hash(n+s)-.5)*1.5,(hash(n+s+31)-.5)*.6],mirada=(t,s)=>{const x=t/dur*nM,i=Math.floor(x),c=(x-i)*dur/nM-.35*hash(mod(i,nM)+s),k=smooth(c/.07),a=fija(mod(i-1,nM)+s*3.1,s),b=fija(mod(i,nM)+s*3.1,s);return[lerp(a[0],b[0],k),lerp(a[1],b[1],k)]};
 const pest=(t,s)=>{const x=t/dur*nP+hash(s*1.7),i=Math.floor(x),n=mod(i,nP)+s*2.3,c=(x-i)*dur/nP-.25-1.7*hash(n),p=u=>u<0||u>.17?0:u<.06?smooth(u/.06):1-smooth((u-.06)/.11);return Math.max(p(c),hash(n+5)>.8?p(c-.24):0)};
 return{aplica(s,cam,t){const vis=FIGS.filter(f=>{if(!f.cf||f.o.quieto||(f.sk&&f.h.children[0].material!==f.sk))return false;for(let o=f.g;o;o=o.parent){if(!o.visible)return false;if(o===s)return true}return false});if(!vis.length)return()=>{};
  // ¿quién habla? el de la cara más grande que mira a cámara, con la boca ya entreabierta por la escena y los ojos abiertos
  const cp=cam.getWorldPosition(V(0,0,0)),p=V(0,0,0),d=V(0,0,0);let mx=0;s.updateMatrixWorld();const ap=apoyo(s,vis);const fov=Math.tan(cam.fov*D2R/2);
  const pts=vis.map((f,i)=>{const c=f.cf;if(f.o.mudo||c.dientes||(c.boca||0)<.08||(c.cierra??0)>.6)return 0;const e=f.h.matrixWorld.elements,k=Math.hypot(e[4],e[5],e[6]);p.set(e[12],e[13],e[14]);d.copy(cp).sub(p);const D=d.length(),frente=(d.x*e[8]+d.y*e[9]+d.z*e[10])/D/Math.hypot(e[8],e[9],e[10]);p.project(cam);if(frente<.25||p.z>1||Math.abs(p.x)>1.05||Math.abs(p.y)>1.05)return 0;
   const q=k/(D*fov)*(1-.25*Math.abs(p.x))*(1-.03*i);if(q>mx)mx=q;return q});
  const ab=C.abre(t+.03),fo=(C.forma(t+.03)-.5)*2,go=golpe(t),des=[];
  vis.forEach((f,i)=>{const c=f.cf,se=(f.o.semilla||i*7+3)%97,tl=c.t??t,dormido=(c.cierra??0)>.6,hab=mx?smooth(inv(.86,.98,pts[i]/mx))*smooth(inv(.12,.2,mx)):0;
   // boca: la escena marca cuánto (y con qué gesto) y la voz la abre y la cierra; los gritos quedan más abiertos
   let o=c.boca||0,w=c.ancho||.07,so=c.sonrie??.2;if(hab){const v=Math.min(1,lerp(o*.38+(.36+.55*o)*ab,o*(.72+.33*ab),.75*smooth(inv(.75,1,o)))),fz=fo*Math.min(1,.3+ab)*hab;w*=1+(fo<0?.32:.16)*fz;so*=1+.4*Math.min(0,fz);o=lerp(o,v,hab)}
   const g=c.mira||[0,0],m=dormido?[0,0]:mirada(tl,se),am=.42*(1-.55*Math.min(1,Math.hypot(g[0],g[1])));
   f.cara({...c,boca:o,ancho:w,sonrie:so,mira:[g[0]+m[0]*am,g[1]+m[1]*am],ceja:(c.ceja||0)+.5*go*hab*(1-.7*Math.min(1,c.enojo||0)),pest:dormido||t<.9?0:pest(tl,se)});f.cf=c;
   // cabeza y respiración: gira apenas alrededor del cuello
   const h=f.h,r=f.up,R=h.rotation.clone(),P=h.position.clone(),y=r.position.y,ts=f.torso?.scale.clone(),cu=f.torso?.2:.165,N=d.set(0,cu,0).applyEuler(R),wv=(n,k)=>Math.sin(PI2*(Math.round(dur*n)*tl/dur+hash(se+k))),b=Math.sin(PI2*(nH*tl/dur+hash(se)));
   if(!dormido){h.rotation.x+=D2R*(.7*wv(.23,1)+.5*wv(.41,2)+3.4*go*hab);h.rotation.y+=D2R*(1.5*wv(.17,3)+.8*wv(.37,4));h.rotation.z+=D2R*(.9*wv(.19,5));h.position.sub(N).add(V(0,cu,0).applyEuler(h.rotation))}
   if(ts)f.torso.scale.set(ts.x*(1+.012*b),ts.y,ts.z*(1+.03*b));r.position.y+=.0045*b;
   des.push(()=>{h.rotation.copy(R);h.position.copy(P);r.position.y=y;if(ts)f.torso.scale.copy(ts)})});
  return()=>{des.forEach(q=>q());ap?.()}}}}

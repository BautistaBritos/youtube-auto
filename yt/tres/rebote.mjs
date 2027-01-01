// Rebote de dibujito (automático en todas las historias de bloques; lo usa `arma` de roblox.mjs):
//  · salto y pisada: el muñeco se agacha antes de saltar, se estira en el aire y se aplasta al caer. Sale del movimiento real de la toma,
//    que se vuelve a calcular un poco antes y un poco después (sin dibujar nada), así las escenas no tienen que pedir nada;
//  · corte: en cada toma nueva los muñecos entran con un rebote corto y la cámara con un golpecito de acercamiento;
//  · arranque: el primer cuadro muestra de cerca la cara del protagonista (arranque.mjs).
// Sigue siendo función pura del tiempo. Se apaga por muñeco con `tieso:1` en sus opciones, o en toda la escena con `R.arma(TO,{rebote:0})`.
import {V,clamp,D2R} from './lib.mjs';
const PASO=.04,K={'-3':.15,'-2':.45,'-1':.95,0:1,1:.6,2:.25}; // cuánto aplasta un empujón del piso según hace cuánto pasó (o cuánto falta)
export const cuadrosVecinos=[-4,-3,-2,-1,1,2,3].map(k=>[k,k*PASO]);
// altura de cada muñeco en este momento (null si no está en la toma)
export const alturas=act=>act.map(b=>b.g.visible?b.g.position.y+b.up.position.y*b.g.scale.y:null);
// Y: alturas por vecino (-4..3). Devuelve cuánto se aplasta (+) o se estira (-) cada uno
export function aplaste(Y,n){const s=Array(n).fill(0);for(let i=0;i<n;i++){if(Y[0][i]==null)continue;const y=k=>{let v=Y[k]?.[i];if(v!=null)return v;const e=Math.sign(k);let j=k-e;while(j&&Y[j]?.[i]==null)j-=e;const a=Y[j][i],b=Y[j-e]?.[i]??a;return a+(a-b)*Math.abs(k-j)}; // fuera de la toma: sigue derecho
  let e=0,tele=false;for(let k=-4;k<3;k++)if(Math.abs(y(k+1)-y(k))/PASO>16)tele=true;if(tele)continue; // aparecer en otro lado no es un salto
  for(const k in K){const q=+k,dv=(y(q+1)-2*y(q)+y(q-1))/PASO;if(dv>.5)e+=(dv-.5)*K[k]}const v=Math.abs(y(1)-y(-1))/(2*PASO);s[i]=clamp(.03*e-.02*Math.max(0,v-.4),-.13,.16)}return s}
// resorte de entrada: u = segundos desde el corte
export const resorte=u=>u<0||u>.6?0:Math.exp(-7.5*u)*Math.cos(20*u);
export const golpeZoom=u=>u<0||u>.4?1:1+.055*Math.exp(-11*u);
export function rebota(act,s,u){act.forEach((b,i)=>{if(!b.g.visible||b.o.tieso)return;const r=b.g.rotation,pie=Math.max(0,Math.cos(r.x)*Math.cos(r.z)),q=(s[i]+.075*resorte(u-.03*(i%3)))*pie;if(Math.abs(q)<.002)return;b.g.scale.y*=1-q;b.g.scale.x*=1+q*.55;b.g.scale.z*=1+q*.55})}
// la cara más grande y más de frente de la toma, para el arranque: posición en pantalla (-1..1) y acercamiento Z. Si el recorte le cortara la cabeza a otro muñeco, muestra a los dos
export function caraPrincipal(act,cam){const c=V(0,0,0),p=V(0,0,0),d=V(0,0,0),T=Math.tan(cam.fov*D2R/2);let m=null;const L=[];for(const b of act){if(!b.g.visible)continue;b.g.updateWorldMatrix(true,true);const h=b.hc||b.cu,e=h.matrixWorld.elements,k=Math.hypot(e[4],e[5],e[6]),al=b.hc?.72:Math.min(b.o.w||1.5,b.o.h||1.8)*(b.o.cara||.82);
  p.set(0,b.hc?0:(b.o.h||1.8)*(b.o.cy||.64),0).applyMatrix4(h.matrixWorld);d.copy(cam.getWorldPosition(c)).sub(p);const D=d.length(),fr=(d.x*e[8]+d.y*e[9]+d.z*e[10])/D/Math.hypot(e[8],e[9],e[10]);p.project(cam);if(p.z>1||!(D>.2))continue;const alto=al*k/(2*D*T),q={x:p.x,y:p.y,alto,peso:alto*(.55+.45*clamp(fr))*(1-.3*Math.abs(p.x))};L.push(q);
  if(Math.abs(p.x)<.85&&Math.abs(p.y)<.85&&fr>.1&&(!m||q.peso>m.peso))m=q}
 if(!m)return{x:0,y:.12,Z:1.16};const Z=clamp(.3/m.alto,1.16,1.9),r=1-1/Z,cx=clamp(m.x,-r,r),cy=clamp(m.y-.1/Z,-r,r),q=L.find(q=>q!==m&&q.alto>.5*m.alto&&Math.abs(q.x-cx)*Z<1.6&&(q.y+q.alto-cy)*Z>1);return q?{x:(m.x+q.x)/2,y:(m.y+q.y)/2,Z:clamp(1.1/Math.abs(m.x-q.x),1.16,Math.min(Z,1.5))}:{x:m.x,y:m.y,Z}}

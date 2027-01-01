// Arranque fuerte (automático en todos los Shorts): el primer cuadro muestra de cerca la cara del protagonista y en menos de un segundo la cámara
// se abre hasta el encuadre de la escena. Es un recorte de la proyección (no mueve la cámara): se dibuja nítido, no se ve nada fuera del plano y
// los carteles y subtítulos quedan quietos. Se ajusta por escena desde `crear`: `arranque:0` (sin arranque), `arranque:1.3` (acercamiento fijo) `arranque:[1.4,x,y]` (y además a qué punto, de -1 a 1) o una función (escena,cámara)=>{x,y,Z} para medir la cara de otros muñecos (así lo usan los de bloques); no corre en videos largos ni en cuadros `limpio`.
import {V,clamp,lerp,inv} from './lib.mjs';import {rostros} from './vida.mjs';
export const DUR=.8;
// 1 al principio, 0 al final: sale rápido y se frena suave
export const cierre=t=>t>=DUR?0:Math.pow(1-clamp(t/DUR),2.6);
export function arranque(o){let F=null;const med=typeof o==='function'?o:null,[zoom,X,Y]=med?[]:Array.isArray(o)?o:[o];
 return{get listo(){return!!F},
  // mide en el cuadro 0: la cara más grande y más de frente; sin caras, el centro del cuadro
  mide(s,cam){if(F)return;if(!cam.isPerspectiveCamera){F={Z:1};return}if(med){F=med(s,cam)||{Z:1};return}if(X!==undefined){F={x:X,y:Y,Z:zoom};return}const L=rostros(s,cam).sort((a,b)=>b.peso-a.peso),r=L[0];F=r?{x:r.x,y:r.y,Z:zoom||clamp(.27/r.alto,1.22,1.85)}:{x:0,y:.12,Z:zoom||1.22}},
  aplica(cam,t){if(!cam.isPerspectiveCamera)return;if(cam.userData.arranque){cam.updateProjectionMatrix();cam.userData.arranque=0}const k=cierre(t);if(!F||k<.004)return;
   const z=Math.pow(F.Z,k),as=cam.aspect,g=.05*k*Math.min(1,(F.Z-1)*1.6)*(F.x>0?-1:1),c=Math.cos(g),n=Math.sin(g),e=Math.abs(n),mx=Math.max(0,1-(c+e/as)/z),my=Math.max(0,1-(c+e*as)/z),
    cx=clamp(F.x,-mx,mx),cy=clamp(F.y-.1/z,-my,my),P=cam.projectionMatrix.elements;
   // x' = z·R(g)·(x−c) sobre las coordenadas de pantalla (con el aspecto compensado en el giro)
   for(let i=0;i<16;i+=4){const x=P[i]-cx*P[i+3],y=P[i+1]-cy*P[i+3];P[i]=z*(c*x-n*y/as);P[i+1]=z*(n*x*as+c*y)}
   cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();cam.userData.arranque=1}}}

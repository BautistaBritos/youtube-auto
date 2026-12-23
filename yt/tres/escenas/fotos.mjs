// Escena genérica de fotos vivas: el guion (JSON) trae el "plan" y acá se arma la cámara. Ver guias/motor-3d.md.
import {crearFotos} from '../fotos.mjs';import {easeOut,inv,hash} from '../lib.mjs';
// movimientos: [encuadre desde, hasta], [desplazamiento desde, hasta]; k = cuánto se nota la profundidad
const MOV={entra:[[0,0,1.04],[0,-.02,1.24],[-1,.2],[1,-.2]],sale:[[0,-.02,1.28],[0,0,1.05],[1,0],[-1,0]],izq:[[.13,0,1.1],[-.13,0,1.14],[1,0],[-1,0]],der:[[-.13,0,1.1],[.13,0,1.14],[-1,0],[1,0]],sube:[[0,-.07,1.18],[0,.07,1.18],[0,-1],[0,1]],baja:[[0,.07,1.18],[0,-.07,1.18],[0,1],[0,-1]],quieta:[[0,0,1.08],[0,0,1.12],[-.6,0],[.6,0]]};
const ORD=['entra','der','sale','izq'];
export async function crear(voz,w,h){const P=voz.plan,L=voz.lineas.map(q=>[q[0][0],q[q.length-1][1]]),n=L.length,l=L.map((q,i)=>i?q[0]-.08:0),dur=L[n-1][1]+.08,fin=i=>i+1<n?l[i+1]:dur;
 const T=(i,a=0)=>l[i]+(fin(i)-l[i])*a,planos=[],son=[],S=(t,f,v=1,hasta)=>({t,f,v,...(hasta?{hasta}:{})});const por={};P.planos.forEach(p=>(por[p.l]=por[p.l]||[]).push(p));let c=0;
 for(const i of Object.keys(por).map(Number).sort((a,b)=>a-b))por[i].forEach((p,j)=>{const q=por[i],a=p.a??j/q.length,z=q[j+1]?(q[j+1].a??(j+1)/q.length):1,t=T(i,a),t2=T(i,z),m=MOV[p.mov||ORD[c++%4]],x=p.x??.5,y=p.y??.5,z0=p.z||1,k=p.k??.028;
  planos.push({t,f:p.f,c:[[x+m[0][0]*(p.ancho??1),y+m[0][1],m[0][2]*z0],[x+m[1][0]*(p.ancho??1),y+m[1][1],m[1][2]*z0]],of:[m[2].map(v=>v*k),m[3].map(v=>v*k)],foco:p.foco??.6,bl:p.bl??.005,bn:p.bn??(p.arch?1:0),rec:p.rec,credito:p.credito,agua:p.agua,niebla:p.niebla??0,nc:p.nc,viento:p.viento,luz:p.luz,ex:p.ex,polvo:p.polvo,brillo:p.brillo,mascara:p.mascara,fun:t===0?0:p.fun??(j?.18:.26),golpe:p.golpe?t+.02:undefined,golpes:p.golpe?[t]:undefined,
   carteles:[p.cartel&&{s:p.cartel,t:t+.18,hasta:t2-.08,sz:p.sz||(p.cartel.length>26?34:42)},p.grande&&{s:p.grande,grande:1,t:t+.05,hasta:t2-.04,sz:p.sz||190,c:p.color}].filter(Boolean)});
  if(p.golpe)son.push(S(t,'golpe_grave',.95));else if(t>0)son.push(S(t-.04,'zas',.22));(p.fx||[]).forEach(([f,v=.6,d=0])=>son.push(S(t+d,f,v)));(p.amb||[]).forEach(([f,v=.4])=>son.push(S(t,f,v,t2)))});
 son.push(S(0,'golpe_grave',.6));return crearFotos(voz,w,h,{dir:P.dir,dur,planos,sonidos:son,cortes:[0,...(P.cortes||[1,3,5]).map(i=>l[i]).filter(Boolean),dur]})}

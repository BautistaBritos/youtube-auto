// Apertura de un video largo: adelanto de cada capítulo usando las mismas escenas. voz.monta = [{l:línea, i:guion, k:línea del guion, d:segundos desde esa línea, v:velocidad}]
import {inv,smooth,clamp} from '../lib.mjs';import {Motor} from '../motor.mjs';
const falsa=d=>{let t=.06;const palabras=[],lineas=d.lineas.map(s=>{const l=s.split(' ').map(w=>{const k=.1+.052*w.length,p=[t,t+k,w];t+=k+.02;if(/[.,:?!]$/.test(w))t+=.18;return p});t+=.1;palabras.push(...l);return l});return{palabras,lineas,lang:d.lang}};
export async function crear(voz,w,h){const m=new Motor(w,h),{W,H,x}=m,pal=voz.palabras,L=voz.lineas,dur=pal.at(-1)[1]+.55,g=voz.lang==='en'?'en':'es';
  const M=voz.monta.map((q,i,a)=>({...q,a:i?L[q.l][0][0]-.06:0,b:a[i+1]?L[a[i+1].l][0][0]-.06:dur}));let act=null,E=null;
  const abrir=async i=>{if(act===i)return;if(E){E.motor.r.dispose();E.motor.r.forceContextLoss()}const d=await(await fetch(`/scripts/tres/${M[i].i}-${g}.json`)).json(),v=falsa(d);E=await(await import(`./${d.escena}.mjs`)).crear(v,w,h);E.motor.mudo=true;E.t0=v.lineas[M[i].k][0][0]+(M[i].d||0);act=i};
  const dibujar=async t=>{const i=Math.max(0,M.findLastIndex(q=>t>=q.a)),q=M[i];await abrir(i);const u=t-q.a;E.dibujar(Math.max(0,E.t0+u*(q.v||1)));
    const z=1+.05*smooth(inv(0,q.b-q.a,u))+.1*Math.exp(-u*9);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.drawImage(E.motor.c,W/2-W*z/2,H/2-H*z/2,W*z,H*z);
    if(i&&u<.16){x.fillStyle=`rgba(255,255,255,${.75*clamp(1-u/.16)})`;x.fillRect(0,0,W,H)}m.subs(t,pal,{})};
  const S=(t,f,v)=>({t:Math.max(0,t),f,v});
  return{motor:m,dur,sonidos:[S(0,'estadio',.18),...M.slice(1).flatMap(q=>[S(q.a-.06,'zas',.13)]),S(M.at(-1).a-1,'subida_corta',.16)],musica:{tipo:'aventura',cortes:[...M.map(q=>q.a),dur]},dibujar}}

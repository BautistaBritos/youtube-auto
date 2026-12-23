// Dibujo del cuadro: three.js -> lienzo 2D con brillo, viñeta, textos y subtítulos.
import {T,clamp,lerp,smooth,easeOut,back,inv,hash,canvas} from './lib.mjs';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
export class Motor{
  constructor(w=1080,h=1920){const ss=w/1080,W=1080,H=1920;this.W=W;this.H=H;const r=this.r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(Math.round(W*ss),Math.round(H*ss));r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1;
    this.env=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;this.c=canvas(W,H,()=>{});this.x=this.c.getContext('2d');this.b=canvas(W/6|0,H/6|0,()=>{});this.bx=this.b.getContext('2d');this.ac=canvas(W,H,()=>{});this.ax=this.ac.getContext('2d')}
  escena(s,cam,o={}){const x=this.x,{W,H}=this;this.r.toneMappingExposure=o.exp??1;this.r.render(s,cam);x.globalCompositeOperation='source-over';x.globalAlpha=o.alfa??1;x.filter=o.filtro||'none';const e=o.filtro?24:0;x.drawImage(this.r.domElement,-e,-e*H/W,W+2*e,H+2*e*H/W);x.filter='none';x.globalAlpha=1;
    if(o.brillo){this.bx.filter=`brightness(${o.umbral??.62}) contrast(2.6) blur(${o.radio||5}px)`;this.bx.drawImage(this.c,0,0,this.b.width,this.b.height);this.bx.filter='none';x.globalCompositeOperation='lighter';x.globalAlpha=o.brillo;x.drawImage(this.b,0,0,W,H);x.globalAlpha=1;x.globalCompositeOperation='source-over'}
    if(o.vin!==0){const g=x.createRadialGradient(W/2,H*.46,H*.28,W/2,H*.5,H*.66);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(0,0,8,${o.vin??.42})`);x.fillStyle=g;x.fillRect(0,0,W,H)}}
  texto(s,cx,cy,size,o={}){if(this.tr)s=this.tr(s);const x=this.x;x.save();x.translate(cx,cy);x.rotate(o.rot||0);x.scale(o.k??1,o.k??1);x.globalAlpha=clamp(o.a??1);let f=o.f||'Anton';x.font=`${o.w||900} ${size}px ${f}`;const mx=(o.max||this.W*.92);const m=x.measureText(s).width;if(m>mx){size*=mx/m;x.font=`${o.w||900} ${size}px ${f}`}
    x.textAlign=o.al||'center';x.textBaseline='middle';x.lineJoin='round';if(o.caja){const w=x.measureText(s).width+size*.6,h=size*1.35;x.fillStyle=o.caja;x.beginPath();x.roundRect(o.al==='left'?-size*.3:-w/2,-h/2,w,h,o.rad??size*.22);x.fill()}
    if(o.sombra!==0){x.shadowColor='rgba(0,0,0,.55)';x.shadowBlur=size*.16;x.shadowOffsetY=size*.07}
    if(o.borde!==0){x.lineWidth=size*(o.borde||.16);x.strokeStyle=o.bc||'#0b0b10';x.strokeText(s,0,0)}x.shadowColor='transparent';x.fillStyle=o.c||'#fff';x.fillText(s,0,0);x.restore()}
  // subtítulos: grupos cortos, la palabra que suena crece y toma color
  subs(t,pal,o={}){if(!this.gr){this.gr=[];let g=[];const max=o.max||15;pal.forEach((p,i)=>{const L=g.reduce((a,q)=>a+q[2].length+1,0);if(g.length&&(g.length>=3||L+p[2].length>max||/[.!?:…]$|\.\.\.$|,$/.test(g[g.length-1][2])||p[0]-g[g.length-1][1]>.35)){this.gr.push(g);g=[]}g.push(p)});if(g.length)this.gr.push(g)}
    const gi=this.gr.findIndex((g,i)=>t>=g[0][0]-.04&&t<Math.min(g[g.length-1][1]+.45,this.gr[i+1]?this.gr[i+1][0][0]-.04:1e9));if(gi<0)return;const g=this.gr[gi],x=this.x,size=o.size||92,cy=o.y||this.H*.7;x.save();x.font=`900 ${size}px Montserrat`;x.textBaseline='middle';x.lineJoin='round';
    const W=g.map(p=>p[2].toUpperCase().replace(/[.,:]+$/,'').replace(/^\.+/,'')),sp=size*.26;let w=W.map(s=>x.measureText(s).width),tot=w.reduce((a,b)=>a+b,0)+sp*(W.length-1),k=Math.min(1,this.W*.9/tot);const pop=lerp(.82,1,back((t-g[0][0]+.04)/.16));x.translate(this.W/2,cy);x.scale(k*pop,k*pop);let X=-tot/2;
    W.forEach((s,i)=>{const on=t>=g[i][0]-.03&&(i===g.length-1||t<g[i+1][0]-.03),q=on?1+.1*back((t-g[i][0]+.03)/.12):1;x.save();x.translate(X+w[i]/2,0);x.scale(q,q);x.textAlign='center';x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=18;x.shadowOffsetY=7;x.lineWidth=size*.2;x.strokeStyle='#0a0a0f';x.strokeText(s,0,0);x.shadowColor='transparent';x.fillStyle=on?(o.acento||'#ffd21f'):'#fff';x.fillText(s,0,0);x.restore();X+=w[i]+sp});x.restore()}
}
// posición en pantalla de un punto 3D (para carteles con nombre)
export function proy(v,cam,W,H){const p=v.clone().project(cam);return[(p.x+1)/2*W,(1-p.y)/2*H,p.z<1]}

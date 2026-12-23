// Utilidades del motor 3D: todo es función del tiempo (sin estado), así cada proceso puede dibujar cualquier cuadro.
import * as T from 'three';
export {T};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,u)=>a+(b-a)*u;
export const inv=(a,b,x)=>clamp((x-a)/(b-a||1e-6));
export const smooth=u=>{u=clamp(u);return u*u*(3-2*u)};
export const easeOut=u=>1-Math.pow(1-clamp(u),3);
export const easeIn=u=>Math.pow(clamp(u),3);
export const back=u=>{u=clamp(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
export const hash=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
export const noise=(x,s=0)=>{const i=Math.floor(x),f=x-i;return lerp(hash(i+s*57),hash(i+1+s*57),f*f*(3-2*f))*2-1};
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const D2R=Math.PI/180;
// interpolación por claves: keys=[[t,valor|array],...]; suave por defecto
export function key(t,ks,ez=smooth){
  if(t<=ks[0][0])return ks[0][1];
  for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const u=(ks[i][3]||ez)(inv(ks[i-1][0],ks[i][0],t)),a=ks[i-1][1],b=ks[i][1];
    return Array.isArray(a)?a.map((v,j)=>lerp(v,b[j],u)):lerp(a,b,u)}
  return ks[ks.length-1][1]}
// recorrido con tiempos: Hermite (Catmull-Rom no uniforme); devuelve posición, velocidad y distancia recorrida
export class Path{
  constructor(pts){this.p=pts;const n=pts.length;this.m=pts.map((q,i)=>{const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)],d=b[0]-a[0]||1;return[(b[1]-a[1])/d,(b[2]-a[2])/d]});
    this.t0=pts[0][0];this.t1=pts[n-1][0];const N=400;this.s=[0];let pr=this.at(this.t0);for(let i=1;i<=N;i++){const q=this.at(lerp(this.t0,this.t1,i/N));this.s.push(this.s[i-1]+Math.hypot(q[0]-pr[0],q[1]-pr[1]));pr=q}}
  at(t){const p=this.p,n=p.length;if(t<=p[0][0])return[p[0][1],p[0][2]];if(t>=p[n-1][0])return[p[n-1][1],p[n-1][2]];let i=1;while(p[i][0]<t)i++;
    const h=p[i][0]-p[i-1][0],u=(t-p[i-1][0])/h,u2=u*u,u3=u2*u,a=2*u3-3*u2+1,b=u3-2*u2+u,c=-2*u3+3*u2,d=u3-u2;
    return[1,2].map(k=>a*p[i-1][k]+b*h*this.m[i-1][k-1]+c*p[i][k]+d*h*this.m[i][k-1])}
  vel(t){const e=.03,a=this.at(t-e),b=this.at(t+e);return[(b[0]-a[0])/(2*e),(b[1]-a[1])/(2*e)]}
  dist(t){const x=clamp((t-this.t0)/(this.t1-this.t0))*400,i=Math.min(399,Math.floor(x));return lerp(this.s[i],this.s[i+1],x-i)}
}
export function canvas(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);return c}
export function tex(w,h,draw,o={}){const t=new T.CanvasTexture(canvas(w,h,draw));t.colorSpace=T.SRGBColorSpace;t.anisotropy=o.aniso||4;if(o.repeat){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...o.repeat)}return t}
export const mat=(c,r=.6,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:0,...o});
export function mesh(g,m,o={}){const x=new T.Mesh(g,m);x.castShadow=o.cast!==false;x.receiveShadow=o.recv!==false;if(o.p)x.position.set(...o.p);if(o.r)x.rotation.set(...o.r);if(o.s)Array.isArray(o.s)?x.scale.set(...o.s):x.scale.setScalar(o.s);return x}
export function group(...ch){const g=new T.Group();ch.forEach(c=>c&&g.add(c));return g}
export function glowTex(){return tex(128,128,(x)=>{const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128)})}
export function sprite(t,c,o={}){const s=new T.Sprite(new T.SpriteMaterial({map:t,color:c,transparent:true,depthWrite:false,blending:o.add===false?T.NormalBlending:T.AdditiveBlending,opacity:o.a??1,fog:o.fog??true}));s.scale.setScalar(o.s||1);return s}

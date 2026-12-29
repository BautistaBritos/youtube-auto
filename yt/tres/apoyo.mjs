// Sombra de contacto (automática): un óvalo suave bajo cada pie y otro más grande bajo el cuerpo, para que los muñecos pisen el suelo en vez de flotar.
// Sólo con el piso en y=0 y el pie cerca: al levantarlo se borra. Una sola malla por cuadro, sin luces ni pasadas de sombra extra.
import {T,V,clamp,smooth} from './lib.mjs';
const N=96,O=new T.Object3D(),C=new T.Color(),a=V(0,0,0),b=V(0,0,0),d=V(0,0,0);let M=null;
const crear=()=>{const g=new T.PlaneGeometry(2,2);g.rotateX(-Math.PI/2);M=new T.InstancedMesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,
 vertexShader:'varying vec2 q;varying float k;void main(){q=uv*2.-1.;k=instanceColor.r;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}',
 fragmentShader:'varying vec2 q;varying float k;void main(){float r=clamp(1.-dot(q,q),0.,1.);gl_FragColor=vec4(.02,.02,.05,k*r*r);}'}),N);M.setColorAt(0,C);M.frustumCulled=false;M.castShadow=M.receiveShadow=false;M.renderOrder=-1};
export function apoyo(s,figs){if(!M)crear();let n=0;const pon=(x,z,ang,rx,rz,k)=>{if(n>=N||k<.02)return;O.position.set(x,.008,z);O.rotation.set(0,ang,0);O.scale.set(rx,1,rz);O.updateMatrix();M.setMatrixAt(n,O.matrix);C.setRGB(k,0,0);M.setColorAt(n++,C)};
 for(const f of figs){const e=f.g.matrixWorld.elements,k=Math.hypot(e[4],e[5],e[6]);if(k<.3||k>4)continue;const p=[f.pL,f.pR].map((q,i)=>{const v=i?b:a;v.setFromMatrixPosition(q.matrixWorld);const h=(v.y-.056*k)/k;return h<-.06?0:1-smooth(h/.16)});if(!p[0]&&!p[1])continue;
  [f.pL,f.pR].forEach((q,i)=>{const v=i?b:a;d.set(0,0,1).transformDirection(q.matrixWorld);const y=Math.atan2(d.x,d.z);pon(v.x+Math.sin(y)*.045*k,v.z+Math.cos(y)*.045*k,y,.115*k,.185*k,.62*p[i])});
  pon((a.x+b.x)/2,(a.z+b.z)/2,Math.atan2(e[8],e[10]),(.27+Math.min(.3,a.distanceTo(b)/k*.4))*k,.27*k,.34*Math.min(1,p[0]+p[1]))}
 if(!n)return null;M.count=n;M.instanceMatrix.needsUpdate=M.instanceColor.needsUpdate=true;s.add(M);return()=>s.remove(M)}

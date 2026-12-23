// Pelo de dibujo animado: mechones curvos que nacen en la cabeza, con arista, degradé de raíz a punta y banda de brillo.
import {T,V,clamp,lerp,smooth,hash,D2R} from './lib.mjs';
const AX=.156,AY=.2,AZ=.168;
// punto sobre la cabeza: az 0 = frente, 90 = lado +x, 180 = nuca; el = altura en grados; k = separación
export const cab=(az,el,k=1.05)=>{const a=az*D2R,e=el*D2R;return V(AX*k*Math.cos(e)*Math.sin(a),AY*k*Math.sin(e),AZ*k*Math.cos(e)*Math.cos(a))};
export function mechon(pts,w,o={}){const cu=new T.CatmullRomCurve3(pts,false,'centripetal'),n=o.n||18,s=12,p=[],c=[],ix=[],base=new T.Color(o.c),osc=base.clone().multiplyScalar(.6),cl=base.clone().lerp(new T.Color('#fff'),o.bri??.42),q=new T.Color();const ce=o.centro||V(0,-.02,0),br=.3+(o.s||0)*.12;
  for(let i=0;i<=n;i++){const u=i/n,P=cu.getPoint(u),t=cu.getTangent(u),N=P.clone().sub(ce);N.addScaledVector(t,-N.dot(t));if(N.lengthSq()<1e-6)N.set(0,0,1);N.normalize();const X=t.clone().cross(N).normalize(),r=w*Math.min(1,.62+u*1.9)*Math.pow(1-u,.62)+.0008;
    for(let j=0;j<=s;j++){const a=j/s*6.2832,sa=Math.sin(a),ca=Math.cos(a),al=sa>0?(o.gr||.55)*Math.pow(sa,1.5):.22*sa,v=P.clone().addScaledVector(X,ca*r).addScaledVector(N,al*r);p.push(v.x,v.y,v.z);q.copy(osc).lerp(base,smooth(clamp(u*2.6)));if(sa>.25&&Math.abs(u-br)<.075+.05*Math.sin(j*2.4))q.copy(cl);else if(sa<-.1)q.multiplyScalar(.62);c.push(q.r,q.g,q.b)}}
  for(let i=0;i<n;i++)for(let j=0;j<s;j++){const a=i*(s+1)+j,e=a+s+1;ix.push(a,e,a+1,a+1,e,e+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.setIndex(ix);g.computeVertexNormals();return g}
// casco liso con la línea del pelo recortada por fórmula (sin escalones)
function casco(mt,c,linea){const g=new T.SphereGeometry(1,64,48);g.scale(AX*1.035,AY*1.035,AZ*1.035);const m=mt.clone();m.vertexColors=false;m.color.set(c).multiplyScalar(.72);m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vP;').replace('#include <begin_vertex>','#include <begin_vertex>\nvP=position;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vP;').replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>\nif(vP.y<${linea})discard;`)};m.customProgramCacheKey=()=>'casco'+linea;const x=new T.Mesh(g,m);x.userData.sl=1;x.castShadow=true;return x}
const LIN='mix(.108-vP.x*vP.x*1.2,-.1,smoothstep(.055,-.09,vP.z))';
export function peinar(tipo,c,mt){const g=new T.Group(),mov=[];const M=(padre,pts,w,o={})=>{const m=new T.Mesh(mechon(pts,w,{c,...o}),mt);m.castShadow=true;padre.add(m);return m};g.add(casco(mt,c,LIN));
  const suelto=(p0,f)=>{const q=new T.Group();q.position.copy(p0);g.add(q);mov.push({q,...f});return q};const rel=(p0,...l)=>l.map(v=>V(...v).sub(p0));
  if(tipo==='cola'){ // peinado para atrás y atado arriba, cola larga con ondas
    const nudo=V(0,.185,-.15);
    for(let i=0;i<15;i++){const az=-105+i*15,s=hash(i+3),e0=az>-70&&az<70?38-Math.abs(az)*.16:6;M(g,[cab(az,e0,1.03),cab(az*1.05,e0+24,1.13+.03*s),cab(az*1.25,Math.max(58,e0+40),1.16),nudo.clone().add(V(Math.sin(az*D2R)*.02,.0,.02))],.034+.008*s,{s,gr:.75})}
    for(let i=0;i<9;i++){const az=112+i*17,s=hash(i+30);M(g,[cab(az,-30,1.02),cab(az,5,1.12),cab(az,38,1.13),nudo.clone().add(V(0,-.01,-.01))],.034,{s,gr:.7})}
    const an=new T.Mesh(new T.TorusGeometry(.03,.013,10,20),mt.clone());an.material.vertexColors=false;an.material.color.set('#f2e2bd');an.position.copy(nudo).add(V(0,.008,-.016));an.rotation.set(.75,0,0);g.add(an);
    const co=suelto(nudo,{k:1,f:0});for(let i=0;i<13;i++){const a=(i/13)*6.283,s=hash(i+50),r=.012+.02*s,x=Math.cos(a)*r,y=Math.sin(a)*r,L=.42+.24*s,ab=Math.cos(a)*(.05+.07*s);M(co,[V(x*.5,y*.5,0),V(x*1.8,.055+y*1.6,-.085),V(x*2.6+ab*.4,.02+y*2-L*.12,-.2-.03*s),V(ab,-L*.45+y,-.27-.05*s),V(ab*1.35+.03*Math.sin(i*2),-L*.8,-.25-.08*s),V(ab*1.2-.03*Math.sin(i*2),-L*1.02,-.32-.09*s)],.036+.012*s,{s,n:26,centro:V(0,-.2,-.05),gr:.7})}
    // mechones sueltos que enmarcan la cara
    const F=(p,l,w,k,f)=>{const q=suelto(p,{k,f});M(q,rel(p,...l),w,{s:hash(w*999)})};
    F(cab(-24,40,1.08),[[-.045,.14,.135],[-.1,.15,.17],[-.142,.06,.165],[-.135,-.045,.15],[-.12,-.115,.158]],.024,.35,1);F(cab(-8,42,1.08),[[-.015,.15,.14],[-.045,.155,.18],[-.075,.085,.185],[-.07,.02,.182]],.017,.3,2);F(cab(14,42,1.08),[[.03,.148,.135],[.07,.165,.17],[.12,.095,.175],[.13,.0,.158],[.118,-.07,.16]],.022,.35,3);
    for(const k of[-1,1])F(V(k*.152,.05,.03),[[k*.15,.055,.03],[k*.17,-.02,.05],[k*.162,-.1,.062],[k*.14,-.165,.085]],.02,.3,4+k)}
  if(tipo==='volcada'){ // raya al costado: melena corta volcada hacia un lado, puntas a la mandíbula
    const raya=(u)=>cab(-38+u*22,lerp(40,86,u),1.05);
    const largo=suelto(V(0,.12,0),{k:.22,f:0}),o0=V(0,.12,0);
    for(let c0=0;c0<2;c0++)for(let i=0;i<9;i++){const u=i/8,s=hash(i*3+c0*17),az=lerp(28,150,u)+c0*7,al=1.2+c0*.07+.05*s,fin=lerp(-14,-46,Math.sin(u*2.2))-s*7;const r=u<.75?cab(lerp(-34,-60,u),lerp(44,80,u),1.05):cab(170,75,1.05);
      M(largo,[r,cab(lerp(-4,60,u),lerp(66,82,u),al),cab(az*.82,lerp(42,40,u),al+.06),cab(az,4,al+.05),cab(az-4,fin,al+.01),cab(az-16-s*10,fin-20,al-.02+.08*s)].map(v=>v.sub(o0)),.052-.006*c0+.008*s,{s,n:24,gr:.6})}
    // flequillo que cruza la frente
    const fl=suelto(V(-.05,.16,.1),{k:.3,f:2}),f0=V(-.05,.16,.1);for(const[l,w]of[[[[-.07,.15,.115],[-.02,.19,.175],[.06,.145,.205],[.12,.065,.195],[.145,-.02,.17]],.036],[[[-.075,.145,.115],[-.045,.175,.18],[.015,.13,.21],[.06,.072,.205],[.085,.03,.195]],.029],[[[-.08,.14,.11],[-.078,.155,.17],[-.05,.11,.197],[-.022,.07,.2]],.02]])M(fl,rel(f0,...l),w,{s:hash(w*777)});
    // lado corto
    for(let i=0;i<8;i++){const az=-52-i*15,s=hash(i+70);M(g,[cab(az+12,lerp(48,70,i/7),1.05),cab(az+4,30,1.13),cab(az,4,1.13),cab(az-4,-22-14*(i/7)-6*s,1.1)],.036,{s,gr:.55})}
    for(let i=0;i<6;i++){const az=150+i*13,s=hash(i+90);M(g,[cab(170,76,1.05),cab(az,48,1.17),cab(az,8,1.18),cab(az+(s-.5)*10,-42-8*s,1.12)],.046,{s,gr:.55})}
  }
  return{g,mover(t,v=0,lat=0){for(const m of mov){const a=t*(2.1+v*5)+m.f*1.7;m.q.rotation.set(m.k*(v*(m.k<1?.12:1.05)+.07*Math.sin(a)+v*.12*Math.sin(a*2.3)),m.k*.06*Math.sin(a*.8),m.k*(lat+.06*Math.sin(a*.9+1)))}}}}

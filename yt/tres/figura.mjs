// Muñeco 3D articulado tipo figura de vinilo: cabeza grande, extremidades continuas (tubo doblado), cara con expresiones,
// pelo por estilos y ropa con textura propia (camiseta con número, rayas, etc.). Mira hacia +Z; su izquierda es +X.
import {T,V,clamp,lerp,smooth,hash,D2R,mat,mesh,tex,group,inv} from './lib.mjs';import {registra} from './vida.mjs';
const S=26;
export class Tubo{ // extremidad: P0 -> P1 (codo/rodilla) -> P2, con radio y color por tramo
  constructor(prof){this.prof=prof;const n=prof.length;const g=new T.BufferGeometry();this.pos=new Float32Array(n*(S+1)*3);this.nor=new Float32Array(n*(S+1)*3);const col=new Float32Array(n*(S+1)*3),ix=[];
    prof.forEach((p,i)=>{const c=new T.Color(p[2]);for(let j=0;j<=S;j++)col.set([c.r,c.g,c.b],(i*(S+1)+j)*3)});
    for(let i=0;i<n-1;i++)for(let j=0;j<S;j++){const a=i*(S+1)+j,b=a+S+1;ix.push(a,a+1,b,b,a+1,b+1)}
    g.setAttribute('position',new T.BufferAttribute(this.pos,3));g.setAttribute('normal',new T.BufferAttribute(this.nor,3));g.setAttribute('color',new T.BufferAttribute(col,3));g.setIndex(ix);
    this.m=mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.62,side:T.DoubleSide}));this.m.frustumCulled=false}
  set(P0,P1,P2){const n=this.prof.length,q=V(0,0,0),d=V(0,0,0),X=V(1,0,0),A=V(0,0,0),B=V(0,0,0);const a=P0.clone().lerp(P1,.72),b=P1.clone().lerp(P2,.28);
    for(let i=0;i<n;i++){const s=this.prof[i][0],r=this.prof[i][1];
      if(s<.36){const u=s/.36;q.copy(P0).lerp(a,u);d.copy(a).sub(P0)}else if(s>.64){const u=(s-.64)/.36;q.copy(b).lerp(P2,u);d.copy(P2).sub(b)}
      else{const u=(s-.36)/.28,v=1-u;q.set(0,0,0).addScaledVector(a,v*v).addScaledVector(P1,2*u*v).addScaledVector(b,u*u);d.copy(P1).sub(a).multiplyScalar(v).addScaledVector(b.clone().sub(P1),u)}
      d.normalize();A.copy(X).addScaledVector(d,-X.dot(d));if(A.lengthSq()<1e-4)A.set(0,0,1);A.normalize();B.crossVectors(d,A);
      for(let j=0;j<=S;j++){const w=j/S*Math.PI*2,c=Math.cos(w),e=Math.sin(w),k=(i*(S+1)+j)*3;const nx=A.x*c+B.x*e,ny=A.y*c+B.y*e,nz=A.z*c+B.z*e;this.nor[k]=nx;this.nor[k+1]=ny;this.nor[k+2]=nz;this.pos[k]=q.x+nx*r;this.pos[k+1]=q.y+ny*r;this.pos[k+2]=q.z+nz*r}}
    this.m.geometry.attributes.position.needsUpdate=this.m.geometry.attributes.normal.needsUpdate=true}
}
export const POSES={
 parado:{lean:2,head:[0,0],aL:[4,9,14],aR:[4,9,14],lL:[2,5,2],lR:[-2,5,2]},
 listo:{lean:16,head:[-12,0],aL:[20,42,50],aR:[20,42,50],lL:[30,14,48],lR:[22,14,46]},
 festejo:{lean:-8,head:[-20,0],aL:[165,16,18],aR:[165,16,18],lL:[12,8,10],lR:[-6,8,8]},
 puno:{lean:-4,head:[-16,0],aL:[20,18,40],aR:[172,8,20],lL:[62,4,95],lR:[-14,4,16]},
 agarra:{lean:8,head:[14,0],aL:[42,-4,70],aR:[42,-4,70],lL:[2,5,2],lR:[-2,5,2]},
 lamento:{lean:14,head:[22,0],aL:[150,30,128],aR:[150,30,128],lL:[4,6,6],lR:[-2,6,4]},
 senala:{lean:4,head:[-4,0],aL:[6,10,16],aR:[92,4,4],lL:[8,6,4],lR:[-8,6,4]},
 mano:{lean:5,head:[-6,0],aL:[4,9,14],aR:[128,14,118],lL:[2,5,2],lR:[-2,5,2]}, // mano en visera
 barrida:{lean:-52,head:[34,0],aL:[-40,40,20],aR:[-30,55,25],lL:[78,6,6],lR:[60,22,96]},
 caido:{lean:-80,head:[30,0],aL:[-10,75,25],aR:[-10,70,25],lL:[70,16,50],lR:[82,14,22]},
 estira:{lean:62,head:[-40,0],aL:[160,18,8],aR:[150,26,12],lL:[-8,12,22],lR:[-18,14,38]},
};
export function mezcla(a,b,u){const f=(x,y)=>x===undefined?y:y===undefined?x:Array.isArray(x)?Array.from({length:Math.max(x.length,y.length)},(_,i)=>lerp(x[i]??0,y[i]??0,u)):lerp(x,y,u);const o={};for(const k of new Set([...Object.keys(a),...Object.keys(b)]))o[k]=f(a[k]??(typeof b[k]==='number'?0:undefined),b[k]??(typeof a[k]==='number'?0:undefined));return o}
export function correr(ph,k=1){ // ciclo de carrera; k = intensidad (0 trote, 1 pique)
  const s=Math.sin(ph),c=Math.cos(ph),A=lerp(26,54,k),leg=(s,c)=>[A*s+10*k+3,4,14+lerp(40,96,k)*Math.pow(Math.max(0,c),1.25)+10*Math.max(0,-s)];
  return{lean:lerp(6,17,k),tw:-9*s*k,roll:3*c,head:[-8*k,0],aL:[-lerp(24,58,k)*s+4,10,lerp(50,88,k)],aR:[lerp(24,58,k)*s+4,10,lerp(50,88,k)],lL:leg(s,c),lR:leg(-s,-c),fly:lerp(.01,.07,k)*Math.pow(Math.abs(Math.cos(ph)),2),pie:[18*Math.max(0,-s)*k,18*Math.max(0,s)*k]}}
export function patada(u,izq=true){ // u 0..1: arma, pega (.45), sigue
  const sw=u<.32?lerp(0,-58,smooth(u/.32)):u<.5?lerp(-58,64,smooth((u-.32)/.18)):u<.72?lerp(64,82,smooth((u-.5)/.22)):lerp(82,12,smooth((u-.72)/.28));
  const kn=u<.32?lerp(10,96,smooth(u/.32)):u<.5?lerp(96,6,smooth((u-.32)/.18)):lerp(6,18,smooth((u-.5)/.5));
  const p={lean:u<.45?lerp(6,-8,u/.45):lerp(-8,10,(u-.45)/.55),tw:(izq?1:-1)*lerp(-16,18,smooth(u)),head:[8,0],aL:[izq?-46:58,38,34],aR:[izq?58:-46,38,34]};
  p[izq?'lL':'lR']=[sw,6,kn];p[izq?'lR':'lL']=[-8+14*u,8,16];return p}
const skinTone={claro:'#f0c09a',medio:'#d99a6c',rosado:'#f3bfa0',oscuro:'#8a5a3a'};
function camisetaTex(o){return tex(1024,512,(x,w,h)=>{
  x.fillStyle=o.color;x.fillRect(0,0,w,h);
  if(o.rayas){x.fillStyle=o.rayas;const n=o.nr||14;for(let i=0;i<n;i++)x.fillRect((i+.25)*w/n,0,w/n/2,h)}
  // pliegues suaves
  for(let i=0;i<26;i++){const X=hash(i)*w,Y=h*(.35+hash(i+9)*.65);const g=x.createLinearGradient(X-30,0,X+30,0);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.5,`rgba(${i%2?'0,0,0':'255,255,255'},.07)`);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(X-30,Y-h*.3,60,h*.4)}
  if(o.traje){x.fillStyle='#f4f4f4';x.beginPath();x.moveTo(w/2-52,0);x.lineTo(w/2+52,0);x.lineTo(w/2,h*.6);x.fill();x.fillStyle=o.corbata||'#111';x.beginPath();x.moveTo(w/2-13,20);x.lineTo(w/2+13,20);x.lineTo(w/2+17,h*.42);x.lineTo(w/2,h*.54);x.lineTo(w/2-17,h*.42);x.fill();
    x.fillStyle='#d9b24a';for(let i=0;i<3;i++)for(const s of[-1,1]){x.beginPath();x.arc(w/2+s*62,h*(.5+i*.15),10,0,7);x.fill()}}
  else if(o.cuello){x.fillStyle=o.cuello;x.beginPath();x.moveTo(w/2-64,0);x.lineTo(w/2+64,0);x.lineTo(w/2,h*.2);x.fill();x.fillStyle=o.piel;x.beginPath();x.moveTo(w/2-44,0);x.lineTo(w/2+44,0);x.lineTo(w/2,h*.13);x.fill()}
  const num=(cx,cy,s)=>{if(!o.num)return;x.font=`900 ${s}px Anton`;x.textAlign='center';x.textBaseline='middle';x.lineWidth=s*.07;x.strokeStyle=o.numBorde||'rgba(0,0,0,.25)';x.strokeText(o.num,cx,cy);x.fillStyle=o.numCol||'#fff';x.fillText(o.num,cx,cy)};
  num(0,h*.46,250);num(w,h*.46,250);if(o.numPecho)num(w/2+70,h*.42,80);
  if(o.escudo){x.fillStyle=o.escudo;x.beginPath();x.ellipse(w/2+72,h*.26,22,28,0,0,7);x.fill();x.strokeStyle='#fff';x.lineWidth=4;x.stroke()}
 })}
export class Figura{
  constructor(o={}){this.o=o;const piel=skinTone[o.piel]||o.piel||skinTone.claro,sk=this.sk=mat(piel,.52);this.piel0=new T.Color(piel);const c=o.camiseta||{color:'#888'};c.piel=piel;const manga=c.manga||c.color,larga=c.larga,short=o.short||'#222',media=o.media||'#eee',bot=o.botin||'#111',pantalon=o.pantalon;
    this.g=new T.Group();this.root=new T.Group();this.g.add(this.root);this.up=new T.Group();this.root.add(this.up);const e=o.ancho||1;this.e=e;
    // torso
    const pr=[[.0,-.035],[.19,-.045],[.194,-.02],[.172,.09],[.176,.2],[.196,.31],[.2,.385],[.175,.445],[.115,.485],[.07,.5],[.0,.505]].map(p=>new T.Vector2(p[0]*e,p[1]));
    const tx=camisetaTex(c);tx.wrapS=T.RepeatWrapping;tx.offset.x=.5;const tg=new T.LatheGeometry(pr,64);{const uv=tg.attributes.uv,ps=tg.attributes.position;for(let i=0;i<uv.count;i++)uv.setY(i,clamp((ps.getY(i)+.045)/.52))}
    this.torso=mesh(tg,new T.MeshStandardMaterial({map:tx,roughness:c.brillo??.68}),{s:[1.12,1,.76]});this.up.add(this.torso);
    this.up.add(mesh(new T.CylinderGeometry(.062,.075,.12,18),sk,{p:[0,.525,0]}));
    this.cad=mesh(new T.SphereGeometry(.172*e,28,16),mat(pantalon||short,.75),{s:[1.02,.6,.76],p:[0,-.035,0]});this.root.add(this.cad);
    // brazos y piernas
    const br=.058*(1+.35*(e-1)),mg=[[0,.078],[.1,.08],[.3,.079]];const A=larga?[...mg.map(p=>[...p,manga]),[.5,.07,manga],[.8,.062,manga],[.93,.06,manga],[.94,.05,piel],[1,.046,piel]]:[...mg.map(p=>[...p,manga]),[.39,.084,manga],[.392,.076,c.vivo||manga],[.41,.076,c.vivo||manga],[.412,br,piel],[.55,br*.95,piel],[.8,br*.85,piel],[1,br*.76,piel]];
    const L=pantalon?[[0,.105,pantalon],[.3,.098,pantalon],[.6,.088,pantalon],[.94,.088,pantalon],[.97,.09,pantalon],[1,.08,pantalon]]:[[0,.112,short],[.15,.118,short],[.36,.122,short],[.362,.084,piel],[.47,.074,piel],[.56,.069,piel],[.6,.073,piel],[.602,.081,media],[.63,.082,o.vivoMedia||media],[.66,.082,o.vivoMedia||media],[.663,.084,media],[.76,.084,media],[.92,.058,media],[1,.056,media]];
    this.aL=new Tubo(A);this.aR=new Tubo(A);this.lL=new Tubo(L);this.lR=new Tubo(L);this.up.add(this.aL.m,this.aR.m);this.root.add(this.lL.m,this.lR.m);
    const guante=o.guantes?mat(o.guantes,.6):sk,hs=o.guantes?1.35:1;const mano=()=>{const g=group(mesh(new T.SphereGeometry(.056,18,14),guante,{s:[.72,1.05,1],p:[0,-.03,0]}),mesh(new T.CapsuleGeometry(.018,.035,4,8),guante,{p:[0,-.025,.05],r:[.7,0,0]}));for(let i=0;i<4;i++)g.add(mesh(new T.CapsuleGeometry(.0165,.036,4,8),guante,{p:[0,-.088,-.036+i*.024],r:[-.12+i*.06,0,0]}));g.scale.setScalar(hs*1.12);return g};
    for(const k of[-1,1])this.up.add(mesh(new T.SphereGeometry(.0785,20,16),mat(manga,.68),{p:[k*.208*e,.394,0],s:[1,1,.98]}));this.mL=mano();this.mR=mano();this.mR.scale.x*=-1;this.up.add(this.mL,this.mR);
    const bota=()=>{const m=mat(bot,.35);return group(mesh(new T.SphereGeometry(.07,20,14),m,{s:[.86,.72,1.72],p:[0,-.012,.05]}),mesh(new T.SphereGeometry(.062,16,12),m,{s:[.95,1,1],p:[0,.012,-.022]}),mesh(new T.CylinderGeometry(.05,.05,.02,24),mat(o.suela||'#f2f2f2',.5),{p:[0,-.047,.042],s:[1,1,2.1]}))};
    this.pL=bota();this.pR=bota();this.root.add(this.pL,this.pR);this.cabeza(o,sk,piel);registra(this)}
  tinte(c,u){this.sk.color.copy(this.piel0).lerp(new T.Color(c),u)}
  cabeza(o,sk,piel){const h=this.h=new T.Group();this.up.add(h);const hg=new T.SphereGeometry(1,40,30),p=hg.attributes.position;this.ax=.212;this.ay=.246;this.az=.218;
    for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const j=y<0?1-.2*Math.pow(-y,1.4)-(o.flaco||0)*.1*-y:1;x*=j;z*=y<0?1-.08*y*y:1;if(z>0)z*=1-.05*(1-x*x);p.setXYZ(i,x*this.ax,y*this.ay,z*this.az)}
    hg.computeVertexNormals();h.add(mesh(hg,sk));for(const s of[-1,1])h.add(mesh(new T.SphereGeometry(.05,16,12),sk,{p:[s*.207,-.01,-.012],s:[.5,1,.82]}));
    h.add(mesh(new T.SphereGeometry(.031,16,12),mat(new T.Color(piel).multiplyScalar(.96),.5),{p:[0,-.032,this.az+.004],s:[o.nariz||1,.92,.95]}));
    const W=mat('#ffffff',.22),K=mat('#15100d',.12),I=mat(o.ojos||'#4a2c17',.2);this.ojo=[];this.par=[];this.cej=[];
    for(const s of[-1,1]){const g=new T.Group();g.position.set(s*.077,.022,.173);g.rotation.y=s*.24;g.add(mesh(new T.SphereGeometry(.051,22,16),W,{s:[.9,1.12,.52],cast:false}));const pu=new T.Group();pu.add(mesh(new T.SphereGeometry(.0285,18,12),I,{s:[1,1.08,.42],cast:false}),mesh(new T.SphereGeometry(.0185,14,10),K,{p:[0,0,.007],s:[1,1.08,.45],cast:false}),mesh(new T.SphereGeometry(.0068,8,8),new T.MeshBasicMaterial({color:'#fff'}),{p:[.009,.012,.0165],cast:false}));pu.position.z=.0185;g.add(pu);
      const lid=mesh(new T.SphereGeometry(.054,22,12,0,Math.PI*2,0,Math.PI/2),new T.MeshStandardMaterial({color:new T.Color(piel).multiplyScalar(.93),roughness:.55,side:T.DoubleSide}),{s:[.94,1.14,.62],cast:false});g.add(lid);h.add(g);this.ojo.push(pu);this.par.push(lid);
      const ce=mesh(new T.CapsuleGeometry(.0125*(o.ceja||1),.062,4,10),mat(o.pelo?.color||'#2a1c12',.8),{cast:false});ce.position.set(s*.08,.104,.187);h.add(ce);this.cej.push(ce)}
    this.boca=this.bocaGeo('#4a1014',28);this.dien=this.bocaGeo('#ffffff',28);h.add(this.boca,this.dien);this.pelo(o.pelo||{},h);
    if(o.barba){const b=mat(o.barba.color,.9);if(o.barba.tipo==='bigote'){for(const s of[-1,1])h.add(mesh(new T.CapsuleGeometry(.018,.055,4,10),b,{p:[s*.034,-.068,.208],r:[0,s*.25,Math.PI/2+s*.28]}))}else for(let i=0;i<150;i++){const a=(i/149-.5)*2.9,v=-.4-hash(i)*.5;const r=Math.sqrt(1-v*v);if(Math.abs(a)<.62&&v>-.72)continue;h.add(mesh(new T.SphereGeometry(.022,8,6),b,{p:[Math.sin(a)*r*this.ax*.98,v*this.ay*1.02,Math.cos(a)*r*this.az*1.02],cast:false}))}}
    h.scale.setScalar(o.cab||1.06)}
  bocaGeo(c,n,q=5){const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*q*3),3));const ix=[];for(let i=0;i<n-1;i++)for(let j=0;j<q-1;j++){const a=i*q+j;ix.push(a,a+1,a+q,a+q,a+1,a+q+1)};g.setIndex(ix);const m=mesh(g,new T.MeshBasicMaterial({color:c,side:T.DoubleSide}),{cast:false});m.frustumCulled=false;m.n=n;m.q=q;return m}
  zc(x,y){const j=y<0?1-.2*Math.pow(-y/this.ay,1.4):1,q=x/(this.ax*j),r=y/this.ay;return this.az*(y<0?1-.08*r*r:1)*Math.sqrt(Math.max(0,1-q*q-r*r))*(1-.05*(1-q*q))}
  pelo(o,h){if(o.tipo==='pelado')return;const m=mat(o.color||'#2a1c12',o.brillo??.72),n=o.tipo;const casco=(k,ini,o2={})=>{const g=new T.SphereGeometry(1,36,26),p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const lim=z>.1?ini:lerp(ini,o2.nuca??-.42,clamp((.1-z)/.75));let r=k+(o2.rug||.012)*Math.sin(x*17+y*9)*Math.cos(z*15);if(y<lim)r=.9;p.setXYZ(i,x*this.ax*r*1.01,y*this.ay*r,z*this.az*r)}g.computeVertexNormals();h.add(mesh(g,m))};
    if(n==='rulos'){casco(1.06,.62);const N=o.n||230,ig=new T.InstancedMesh(new T.IcosahedronGeometry(1,2),m,N);ig.castShadow=ig.receiveShadow=true;const O=new T.Object3D();let c=0;for(let i=0;i<N*2&&c<N;i++){const y=1-1.62*(i+.5)/(N*1.62),a=i*2.39996,r=Math.sqrt(Math.max(0,1-y*y)),x=Math.cos(a)*r,z=Math.sin(a)*r;const lim=z>.15?.66:lerp(.66,o.nuca??-.55,clamp((.15-z)/.6));if(y<lim||y<-.62)continue;const k=1.1+hash(i)*.1+(o.vol||0);O.position.set(x*this.ax*k*1.02,y*this.ay*k,z*this.az*k);O.scale.setScalar(.036+hash(i+5)*.017);O.rotation.set(hash(i)*6,hash(i+1)*6,0);O.updateMatrix();ig.setMatrixAt(c++,O.matrix)}ig.count=c;h.add(ig)}
    else if(n==='puntas'){casco(1.05,.42);const N=o.n||34;for(let i=0;i<N;i++){const y=1-1.25*(i+.5)/N,a=i*2.39996,r=Math.sqrt(1-y*y),x=Math.cos(a)*r,z=Math.sin(a)*r;if(z>.35&&y<.5)continue;const d=V(x,y+.35,z-.25).normalize(),L=(o.largo||.2)*(.75+hash(i)*.5),c=mesh(new T.ConeGeometry(.062,L,7),m,{p:[x*this.ax*.98+d.x*L*.35,y*this.ay*.98+d.y*L*.35,z*this.az*.98+d.z*L*.35]});c.quaternion.setFromUnitVectors(V(0,1,0),d);h.add(c)}}
    else if(n==='largo'){casco(1.09,.44,{nuca:-.8});for(let i=0;i<15;i++){const a=(i/14-.5)*3.5+Math.PI;h.add(mesh(new T.CapsuleGeometry(.05,.26,4,10),m,{p:[Math.sin(a)*.18,-.16,Math.cos(a)*.17],r:[Math.cos(a)*-.12,0,Math.sin(a)*.12]}))}}
    else{casco(o.vol?1.08+o.vol:1.075,o.ini??.56,{rug:.016,nuca:o.nuca});if(n==='flequillo')for(let i=0;i<9;i++){const a=(i/8-.5)*1.7;h.add(mesh(new T.CapsuleGeometry(.036,.05,4,8),m,{p:[Math.sin(a)*.196,.15,Math.cos(a)*.195],r:[-.5,a,0]}))}if(n==='flequillo2')for(let i=0;i<13;i++){const a=(i/12-.5)*1.5;h.add(mesh(new T.CapsuleGeometry(.03,.085,4,8),m,{p:[Math.sin(a)*.165+.01,.196+.02*Math.cos(a*2)+hash(i)*.012,Math.cos(a)*.152],r:[-1.05,a*.5,-.35+hash(i+4)*.2]}))}if(n==='raya')h.add(mesh(new T.SphereGeometry(.12,20,14),m,{p:[-.05,.2,.09],s:[1.35,.52,1]}))}
    if(o.gorra){const g=mat(o.gorra,.6);h.add(mesh(new T.CylinderGeometry(.215,.222,.075,32),g,{p:[0,.165,0]}),mesh(new T.CylinderGeometry(.262,.225,.07,32),mat(o.gorraTop||o.gorra,.6),{p:[0,.225,-.005]}),mesh(new T.SphereGeometry(.2,24,10,0,7,0,1.25),mat('#0c0c0e',.25),{p:[0,.06,.09],s:[1,.4,1.05]}))}}
  // pose: ángulos en grados. p:{lean,tw,roll,head:[cabeceo,giro],aL/aR:[adelante,abre,codo],lL/lR:[adelante,abre,rodilla],fly}
  pose(p,f={}){const e=this.e,dir=(sw,ab,s,v)=>{const a=sw*D2R,b=ab*D2R;return v.set(s*Math.sin(b),-Math.cos(a)*Math.cos(b),Math.sin(a)*Math.cos(b))};const J=(P0,l1,l2,[sw,ab,be,ab2],s,brazo)=>{const d=dir(sw,ab,s,V(0,0,0)),P1=P0.clone().addScaledVector(d,l1),d2=dir(sw+(brazo?be:-be),ab2??(brazo?ab*(1-be/170):ab*.6),s,V(0,0,0));return[P0,P1,P1.clone().addScaledVector(d2,l2),d2]};
    this.root.rotation.set(0,0,0);this.root.position.set(0,0,0);const lean=(p.lean||0)*D2R,tumba=Math.abs(p.lean||0)>40;
    // caderas
    const lL=J(V(.088*e,-.03,0),.33,.33,p.lL||[0,4,0],1),lR=J(V(-.088*e,-.03,0),.33,.33,p.lR||[0,4,0],-1);this.lL.set(...lL);this.lR.set(...lR);let min=9;
    [[this.pL,lL,p.pie?.[0]||0],[this.pR,lR,p.pie?.[1]||0]].forEach(([m,l,ex])=>{m.position.copy(l[2]);const a=Math.atan2(l[3].z,-l[3].y);m.rotation.set(tumba?-a:-a*.55+ex*D2R,0,0);min=Math.min(min,l[2].y-.066-Math.max(0,Math.sin(Math.abs(m.rotation.x)))*.07)});
    if(tumba){this.root.rotation.x=lean*.82;this.up.rotation.set(lean*.18,(p.tw||0)*D2R,0);this.root.position.y=(p.alto??.17)+(p.fly||0)}
    else{this.root.position.y=-min+(p.fly||0);this.up.rotation.set(lean,(p.tw||0)*D2R,(p.roll||0)*D2R)}
    const aL=J(V(.226*e,.392,0),.225,.215,p.aL||[0,8,10],1,1),aR=J(V(-.226*e,.392,0),.225,.215,p.aR||[0,8,10],-1,1);this.aL.set(...aL);this.aR.set(...aR);
    const q=new T.Quaternion();[[this.mL,aL],[this.mR,aR]].forEach(([m,a])=>{m.position.copy(a[2]);q.setFromUnitVectors(V(0,-1,0),a[3].clone().normalize());m.quaternion.copy(q)});
    const H=p.head||[0,0];this.h.position.set(0,.545,.012);this.h.rotation.set((H[0])*D2R-(tumba?0:lean*.55),(H[1]||0)*D2R-(p.tw||0)*D2R*.6,(p.hr||0)*D2R);this.h.translateY(.2);this.cara(f)}
  // cara: {boca:abre 0..1, sonrie -1..1, ancho, mira:[x,y], ceja:sube, enojo, cierra}
  cara(f={}){const {boca:o=0,sonrie:s=.2,ancho:w=.07,mira:g=[0,0],ceja=0,enojo=0,cierra=.12,t=0,pest}=f;this.cf=f;const ph=(t*.37+(this.o.semilla||0)*.61)%1,bl=pest??(ph<.035?Math.sin(ph/.035*Math.PI):0),c=clamp(cierra+bl,0,1);
    this.ojo.forEach(p=>{p.position.x=clamp(g[0],-1,1)*.015;p.position.y=clamp(g[1],-1,1)*.015;p.position.z=.0185-Math.hypot(...g)*.002});this.par.forEach((l,i)=>{l.rotation.x=lerp(-1.25,1.05,c);l.rotation.z=(i?-1:1)*enojo*-.34});
    this.cej.forEach((b,i)=>{const k=i?1:-1;b.position.y=.103+ceja*.026-enojo*.016;b.rotation.set(.1,0,Math.PI/2-k*(.1-enojo*.5+ceja*.16));b.position.x=k*(.08-enojo*.008)});
    const B=(m,fa,fb,dz)=>{const a=m.geometry.attributes.position,n=m.n,q=m.q;for(let i=0;i<n;i++){const u=i/(n-1)*2-1,x=u*w,k=Math.sqrt(Math.max(0,1-u*u)),my=-.102+s*u*u*.034-s*.012,h=.006+o*.074,y0=my+h*.38*k,y1=my-h*.62*k,ya=lerp(y0,y1,fa),yb=lerp(y0,y1,fb);for(let j=0;j<q;j++){const y=lerp(ya,yb,j/(q-1));a.setXYZ(i*q+j,x,y,this.zc(x,y)+dz)}}a.needsUpdate=true};
    B(this.boca,0,1,.0035);B(this.dien,.05,lerp(.05,.36,smooth(inv(.07,.17,o))),.0048)}
}

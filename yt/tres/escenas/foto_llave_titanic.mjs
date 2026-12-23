// La llave del Titanic contada con fotos reales de 1912 e imágenes realistas (sin muñecos).
import {crearFotos} from '../fotos.mjs';import {easeOut,inv} from '../lib.mjs';
export async function crear(voz,w,h){
 const L=voz.lineas.map(l=>[l[0][0],l[l.length-1][1]]),l=L.map((q,i)=>i?q[0]-.08:0),dur=L[9][1]+.08;const pw=(i,re)=>{const a=voz.lineas[i].find(a=>re.test(a[2].toLowerCase()));return a?a[0]:L[i][0]};
 const LL='llave--flux-2-klein-9b',BA='rms-titanic-departing-southampton-2',MU='titanic-southampton-dock-1912-whit-1',JU='titanic-senate-inquiry-1912-waldor-3',DI='ned-parfett-titanic-newspaper-boy-2',PE='titanic-wreck-bow-1',VI='vigia--flux-2-klein-9b';
 const oficial=pw(1,/^sacan/)-.08,va=pw(1,/^y$/)-.05,bin=pw(2,/^binoculares/)-.1,mar=pw(3,/^el$/)-.08,fleet=pw(4,/^frederick/)-.08,simple=pw(4,/^a$/)-.1,ice=pw(5,/^¡?iceberg/)-.06,choque=pw(6,/^choque/)-.04,fd=pw(7,/^fleet/)-.05,conb=pw(7,/^con$/)-.08,cuanto=pw(7,/^¿?cuánto/)-.06,esq=pw(7,/^lo$/),sufi=pw(7,/^suficiente/)-.25,sub=pw(8,/^la$/)-.1,nov=pw(8,/^noventa/),precio=voz.lineas[8].filter(a=>/^noventa/.test(a[2].toLowerCase()))[1]?.[0]??sub+1;
 const S=(t,f,v=1,hasta)=>({t,f,v,...(hasta?{hasta}:{})});
 const planos=[
  {t:0,f:LL,c:[[.5,.47,1.32],[.5,.45,1.12]],of:[[-.05,.02],[.045,-.015]],foco:[.75,.75],bl:.007,luz:[.2,.75,.75,.6,.3],rec:1,fun:0},
  {t:l[1],f:BA,c:[[.30,.5,1.04],[.66,.5,1.16]],of:[[-.016,0],[.016,0]],foco:.6,bl:.002,bn:1,agua:[.27,.05],niebla:.25,nc:[.75,.75,.74],ez:'lineal',carteles:[{s:'SOUTHAMPTON · ABRIL DE 1912',t:l[1]+.25,hasta:oficial-.05}]},
  {t:oficial,f:'r-pasarela',c:[[.5,.5,1.04],[.5,.47,1.2]],of:[[-.04,.01],[.035,-.01]],foco:[.8,.6],niebla:.55,rec:1,carteles:[{s:'EL OFICIAL DAVID BLAIR',t:pw(1,/^david/)-.1,hasta:va-.05}]},
  {t:va,f:'r-bolsillo',c:[[.5,.5,1.25],[.5,.5,1.06]],of:[[.035,.02],[-.04,-.01]],foco:.8,bl:.008,rec:1},
  {t:l[2],f:'r-armario',c:[[.5,.5,1.04],[.5,.5,1.22]],of:[[-.03,.01],[.03,0]],foco:.7,luz:[.15,.6,.35,.55,.25],rec:1},
  {t:bin,f:'r-binoculares',c:[[.5,.5,1.22],[.5,.5,1.06]],of:[[.045,0],[-.045,0]],foco:.75,bl:.008,polvo:2.2,rec:1,fun:.12},
  {t:l[3],f:'r-barco-noche',c:[[.5,.5,1.03],[.5,.49,1.16]],of:[[-.03,0],[.03,.01]],foco:.5,bl:.002,agua:[.42,.09],niebla:.3,nc:[.12,.18,.3],brillo:.35,rec:1,carteles:[{s:'14 DE ABRIL · 23:39',t:l[3]+.3,hasta:mar-.05,sz:46}]},
  {t:mar,f:'r-mar',c:[[.5,.56,1.2],[.5,.46,1.05]],of:[[0,.02],[0,-.02]],foco:.4,bl:.001,agua:[.45,.12],niebla:.35,nc:[.14,.22,.36],rec:1},
  {t:l[4],f:VI,c:[[.5,.42,1.02],[.5,.56,1.12]],of:[[-.03,-.03],[.02,.03]],foco:.7,niebla:.35,nc:[.2,.27,.4],rec:1},
  {t:fleet,f:VI,c:[[.5,.6,1.45],[.5,.63,1.9]],of:[[.03,0],[-.03,0]],foco:.75,bl:.006,niebla:.3,nc:[.2,.27,.4],rec:1,fun:.3,carteles:[{s:'FREDERICK FLEET · VIGÍA',t:fleet+.05,hasta:simple-.1}]},
  {t:simple,f:'r-ojos',c:[[.5,.5,1.04],[.5,.5,1.2]],of:[[.025,0],[-.025,0]],foco:.7,rec:1,fun:.12},
  {t:l[5],f:'r-campana',c:[[.5,.5,1.1],[.5,.5,1.22]],of:[[-.04,0],[.04,0]],foco:.75,rec:1,fun:.08,golpe:l[5]+.1,carteles:[{s:'23:40',grande:1,t:l[5]+.05,hasta:ice-.02}]},
  {t:ice,f:'r-iceberg',c:[[.5,.5,1.02],[.5,.55,1.42]],of:[[0,-.03],[0,.04]],foco:.45,agua:[.35,.05],niebla:.4,nc:[.2,.28,.4],rec:1,fun:.06,golpe:ice,golpes:[ice],ex:1.12},
  {t:l[6],f:'r-choque',c:[[.5,.52,1.05],[.5,.5,1.16]],of:[[-.05,0],[0,0]],foco:.6,niebla:.4,nc:[.35,.45,.58],rec:1,fun:.15},
  {t:choque,f:'r-choque',c:[[.5,.48,1.3],[.5,.46,1.36]],of:[[.01,0],[.05,0]],foco:.6,niebla:.6,nc:[.4,.5,.62],rec:1,fun:0,golpe:choque,golpes:[choque]},
  {t:l[7],f:JU,c:[[.42,.5,1.08],[.6,.46,1.25]],of:[[-.035,0],[.035,0]],foco:.55,bl:.003,bn:1,niebla:.15,nc:[.6,.6,.58],carteles:[{s:'INVESTIGACIÓN DEL SENADO · 1912',t:l[7]+.15,hasta:conb-.05,sz:36}]},
  {t:conb,f:'r-lejos',c:[[.5,.5,1.4],[.5,.5,1.75]],of:[[-.01,0],[.01,0]],foco:.4,bl:.001,agua:[.45,.06],rec:1,mascara:'binoculares',fun:.1},
  {t:cuanto,f:DI,c:[[.53,.42,1.25],[.51,.4,1.75]],of:[[-.03,0],[.03,0]],foco:.6,bl:.004,bn:1,fun:.18},
  {t:sufi,f:PE,c:[[.42,.5,1.05],[.5,.5,1.3]],of:[[-.022,.006],[.022,-.006]],foco:.5,bl:.004,bn:1,niebla:.7,nc:[.16,.24,.28],viento:.08,polvo:2.4,ex:1.25,fun:.35,carteles:[{s:'SUS RESTOS · A 3.800 METROS',t:sufi+.35,hasta:l[8]-.05,sz:36}]},
  {t:l[8],f:'r-subasta',c:[[.5,.5,1.04],[.5,.47,1.22]],of:[[-.04,.01],[.04,0]],foco:[.4,.8],bl:.008,luz:[.5,.85,.5,.7,.3],rec:1,carteles:[{s:'SUBASTA · 2007',t:l[8]+.3,hasta:precio-.3},{grande:1,sz:170,c:'#ffd36a',t:precio-.2,hasta:l[9]-.04,s:t=>'£ '+Math.round(90000*easeOut(inv(precio-.2,precio+.6,t))).toString().replace(/\B(?=(\d{3})+$)/g,'.')}]},
  {t:l[9],f:LL,c:[[.5,.5,1.65],[.5,.47,1.32]],of:[[.03,-.01],[-.05,.02]],foco:.75,bl:.007,luz:[.7,.6,.2,.75,.3],rec:1,fun:.18}];
 const sonidos=[S(0,'golpe_grave',.7),S(.25,'llave',.8),S(0,'mar',.3,l[2]),S(l[1]+.3,'bocina',.45),S(oficial,'paso',.4),S(oficial+.45,'paso',.4),S(oficial+.9,'paso',.4),S(va+.3,'llave',.8),S(l[2]+.35,'martillo',.35),S(bin,'golpe_grave',.4),S(l[3],'mar',.5,l[7]),S(l[4],'viento',.55,l[7]),S(simple,'latido',.8),S(simple+.8,'latido',.8),S(l[5]+.02,'campana',.85),S(l[5]+.38,'campana',.85),S(l[5]+.74,'campana',.85),S(ice,'golpe_grave',1),S(l[6],'subida',.6),S(choque,'golpe_grave',1),S(choque,'crujido',1),S(choque+.15,'salpicon',.5),S(l[7]+.1,'camara',.5),S(conb,'zas',.35),S(cuanto,'golpe_grave',.5),S(sufi,'burbuja',.5),S(sufi,'mar',.25,l[8]),S(l[8]+.3,'camara',.35),S(l[8]+1.1,'camara',.35),S(precio+.6,'martillo',.8),S(precio+.62,'brillo',.4)];
 return crearFotos(voz,w,h,{dir:'/previews/material/titanic/',dur,planos,sonidos,cortes:[0,l[1],l[3],l[5],l[7],l[8],dur]})}

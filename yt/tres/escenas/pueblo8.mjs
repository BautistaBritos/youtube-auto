// Cierre del video largo: el octavo día la regla la pone Tino.
import {T,clamp,lerp,smooth,easeOut,easeIn,back,hash,group,mesh} from '../lib.mjs';
import {rbx,pueblo,cub,plast,extra,plano,papelitos,tinte,Bicho} from '../roblox.mjs';import {cartel} from './pueblo0.mjs';const PI=Math.PI;
export async function crear(voz,w0,h0){const R=rbx(voz,w0,h0,{R:14}),P=pueblo(R),{l,S,s,pon,golpeCam,tr,B}=R,{q,cal,den,gol,hud,chat}=P;
 const tino=R.actor('tino'),luna=R.actor('luna'),abu=R.actor('abuela'),alc=R.actor('director'),nena=R.actor('nena'),gris=R.actor(extra(4,{piel:'#c8ccd4',camisa:'#8a909c',pantalon:'#6a7080',corta:0,pelo:{tipo:'corto',color:'#5a606c'}})),N=[0,1,2,3].map(i=>R.actor(extra(i))),G0={color:'#7a6cff',cuernos:'#ffd23a',patas:'#5a4ad0',ceja:'#2a1c80',cejota:22},gig=R.actor(new Bicho({...G0,w:2.5,h:3.1,d:1.9,pata:.5,pelos:18,cara:.74,cy:.62,sx:112})),beb=R.actor(new Bicho({...G0,w:.72,h:.74,d:.6,pata:.12,cara:.92,cy:.5,cejota:.01,sx:104,pelos:5}));
 for(const[b,y,r,z]of[[gig,2.7,.2,.96],[beb,.6,.07,.305]])b.cu.add(mesh(new T.SphereGeometry(r,18,14),plast('#17131a',.25),{s:[.8,1.15,.35],p:[0,y,z]}),mesh(new T.SphereGeometry(r*.34,12,10),plast('#fff',.2),{p:[-r*.22,y+r*.4,z+r*.32]}));
 const vac=cartel(R,' '),fin=cartel(R,tr('NADIE SE\nQUEDA SOLO','NOBODY IS\nLEFT ALONE')),mar=R.cosa(group(mesh(new T.CylinderGeometry(.09,.09,.6,18),plast('#ff4a5a',.4)),mesh(new T.CylinderGeometry(.05,.07,.12,14),plast('#17131a',.5),{p:[0,.35,0]}))),pap=papelitos(s);R.cosa(pap);
 const ARC=(t,i=0)=>'#'+new T.Color().setHSL((t*.45+i*.12)%1,1,.5).getHexString();
 const T_PER=q(1,/^pero/,/^but/),T_EST=q(2,/^estaban/,/^everybody/),T_ALC=q(2,/^el$/,/^mayor/,B.EN?.2:.08),T_LUN=q(2,/^luna/,/^luna/),T_GIG=q(2,/^gigante/,/^giant/,.2),T_CHI=q(2,/^chico/,/^rainbow/,.2),T_DIJ=q(3,/^y$/,/^and$/),T_ESC=q(4,/^y$/,/^and$/),T_SUS=q(7,/^suscribite/,/^subscribe/);
 const todos=(t,p='festeja')=>{gig.g.visible=true;pon(gig,0,0,-1.5,0,p==='festeja'?{aL:[150,20],aR:[150,20],y:.2*Math.abs(Math.sin(t*5))}:{aL:[56,-10],aR:[56,-10]},'feliz',t);[[luna,-1.0,1.0],[abu,1.05,1.0],[alc,-1.95,.2],[gris,2.0,.3],[N[0],-2.8,-.5],[N[1],2.9,-.5]].forEach(([b,x,z],i)=>pon(b,x,0,z,-x*6,p,'feliz',t+i*.2));tinte(gris,ARC(t),.7);pon(nena,-.45,0,1.75,8,p,'feliz',t+.4);pon(beb,.5,0,1.9,-8,{aL:[40,30],aR:[40,30],sq:.05*Math.sin(t*8)},'contento',t)};
 const TO=[
 [0,(k,t)=>{den('casa');pon(tino,lerp(-1.2,.9,k),0,1.2,80,'corre','feliz',t);plano(R,'entero',0,1.2,k,t);return hud(t,.05,tr('DÍA 8','DAY 8'),{s:92})}],
 [l[1],(k,t)=>{cal();pon(tino,0,0,1.8,0,{head:[6,0,0],aL:[40,-10],aR:[40,-10]},'contento',t,{habla:1});plano(R,'medio',0,1.7,k,t)}],
 [T_PER,(k,t)=>{cal();vac.visible=true;vac.position.set(.5,0,.9);vac.rotation.y=-.12;pon(tino,-1.05,0,1.7,130,'triste','triste',t);plano(R,'entero',0,1.2,k,t,{d:1.02})}],
 [l[2],(k,t)=>{cal();pon(tino,0,0,1.7,20,'camina','duda',t);plano(R,'medio',0,1.6,k,t)}],
 [T_EST,(k,t,u)=>{cal();pap.visible=true;pap.anima(u,0,3,2);todos(t);plano(R,'lejos',0,.6,k,t,{d:.95,dy:.1,s:golpeCam(u,.05)})}],
 [T_ALC,(k,t)=>{cal();pon(alc,0,0,1.2,0,'saluda','feliz',t);plano(R,'medio',0,1.2,k,t,{dy:.12,rapido:1})}],
 [T_LUN,(k,t)=>{cal();pon(luna,0,0,1.4,0,'festeja','feliz',t);plano(R,'medio',0,1.4,k,t,{dy:.1,rapido:1})}],
 [T_GIG,(k,t)=>{cal();pon(gig,0,0,.2,0,{aL:[120,20],aR:[56,-10]},'feliz',t);pon(beb,.8,.95,1.9,-8,{aL:[60,40],aR:[60,40]},'contento',t);R.toma([0,2.6,7.2],[0,2.6,6.6],[0,2.1,.4],[0,2.1,.4],48,t,k)}],
 [T_CHI,(k,t)=>{cal();pon(gris,0,0,1.4,0,'festeja','feliz',t);tinte(gris,ARC(t),.75);plano(R,'medio',0,1.4,k,t,{dy:.1})}],
 [l[3],(k,t)=>{cal();pon(abu,.65,0,1.3,-40,{aR:[86,4],aL:[8,8]},'feliz',t);pon(tino,-.7,0,1.4,44,{aL:[80,-4],aR:[8,8]},'contento',t);mar.visible=true;mar.position.set(.02,1.45,1.95);mar.rotation.z=.4;plano(R,'medio',0,1.3,k,t,{d:1.18})}],
 [T_DIJ,(k,t)=>{cal();pon(abu,0,0,1.5,0,'habla','feliz',t,{habla:1});plano(R,'cara',0,1.5,k,t,{dy:-.08,d:1.1});return chat(abu,tr('Hoy la regla\nla ponés vos','Today, you\nmake the rule'),t,T_DIJ+.4,l[4],{s:56})}],
 [l[4],(k,t)=>{cal();mar.visible=true;mar.position.set(-.42,2.25,2.15);mar.rotation.z=-.5;pon(tino,0,0,1.7,0,{aR:[140,-22],aL:[8,8],head:[0,0,6]},'duda',t,{c:{mira:[.6,-.9]}});plano(R,'medio',0,1.6,k,t)}],
 [T_ESC,(k,t)=>{cal();vac.visible=true;vac.position.set(.4,0,.8);pon(tino,-.55,0,1.65,168,{aR:[100+8*Math.sin(t*16),14+10*Math.sin(t*9)],aL:[8,8]},'normal',t);plano(R,'entero',.1,1.1,k,t,{d:.95})}],
 [l[5],(k,t)=>{cal('tarde');fin.visible=true;fin.position.set(0,0,.9);R.toma([0,2.1,5.2],[0,1.95,4.2],[0,1.7,.9],[0,1.72,.9],46,t,k)}],
 [l[6],(k,t,u)=>{cal('tarde');pap.visible=true;pap.anima(u,0,3,2);fin.visible=true;fin.position.set(0,0,2.4);fin.scale.setScalar(.62);todos(t);plano(R,'lejos',0,.6,k,t,{d:.95})}],
 [l[7],(k,t)=>{cal();pon(tino,0,0,1.6,0,'habla','contento',t,{habla:1});plano(R,'medio',0,1.6,k,t)}],
 [T_SUS,(k,t)=>{cal();[[luna,-1.2,.6],[N[2],1.25,.5]].forEach(([b,x,z])=>pon(b,x,0,z,-x*8,'saluda','feliz',t));pon(tino,0,0,1.6,0,'saluda','feliz',t,{habla:1});plano(R,'entero',0,1.3,k,t);return()=>R.suscribite(t,T_SUS+.05,B.dur-.1)}]];
 return R.arma(TO,{limpia:()=>{tinte(gris,null)},claves:/^(octavo|regla|cartel|vacío|todos|luna|gigante|bebé|colores|marcador|vos|nadie|solo|eighth|rule|sign|empty|everybody|giant|baby|rainbow|marker|you|nobody|alone)$/i,sonidos:[S(T_EST,'aplauso',.09),S(T_ESC+.3,'tic',.05),S(T_ESC+.6,'tic',.05),S(l[5],'brillo',.08),S(l[6],'aplauso',.08),S(T_SUS+.9,'campana',.05)]})}

// Personajes: rasgos generales de caricatura (pelo, barba, ropa), dibujados desde cero.
const ING={color:'#f7f7f5',cuello:'#24407c',numCol:'#24407c',numBorde:'#fff',escudo:'#24407c'};
const MARINO={color:'#16213f',larga:true,traje:1,corbata:'#0c0f18'};
const RM={color:'#f8f9fb',cuello:'#2aa6a0',vivo:'#2aa6a0',numCol:'#1b2a4a',numBorde:'#ffffff',escudo:'#d9b24a'},JUV={color:'#f6f6f4',rayas:'#141416',nr:14,cuello:'#141416',manga:'#1a1a1d',numCol:'#ffd21f',numBorde:'#141416',escudo:'#f6f6f4'};
const BRA={color:'#1f55c4',cuello:'#f4f6fa',vivo:'#f4f6fa',numCol:'#ffffff',numBorde:'#12387f',escudo:'#ffd21f'},ENG2={color:'#f8f8f6',cuello:'#1d2c57',vivo:'#1d2c57',numCol:'#c8202c',numBorde:'#ffffff',escudo:'#1d2c57'},eng2={short:'#1d2c57',media:'#f7f7f5',vivoMedia:'#1d2c57'},bra={short:'#f4f6fa',media:'#1f55c4',vivoMedia:'#f4f6fa'};
export const ELENCO={
 ronaldinho:{piel:'#a9714a',ancho:1.04,flaco:.5,pelo:{tipo:'rulos',color:'#15100d',n:240,nuca:-.72},ojos:'#2a170c',nariz:1.2,camiseta:{...BRA,num:'11'},...bra,botin:'#f2f2f2',semilla:61},
 brasil1:{piel:'medio',pelo:{tipo:'corto',color:'#1a120d'},camiseta:{...BRA,num:'10'},...bra,semilla:62},
 brasil2:{piel:'oscuro',ancho:1.08,pelo:{tipo:'corto',color:'#0f0b09'},camiseta:{...BRA,num:'3'},...bra,semilla:63},
 seaman:{piel:'rosado',ancho:1.14,pelo:{tipo:'corto',color:'#4a3324'},barba:{tipo:'bigote',color:'#4a3324'},guantes:'#f2f2ee',camiseta:{color:'#a9b4c2',larga:true,cuello:'#1d2c57',num:'1',numCol:'#1d2c57'},short:'#1d2c57',media:'#a9b4c2',semilla:64},
 beckham:{piel:'claro',pelo:{tipo:'puntas',color:'#c79a52',largo:.08,n:40},ojos:'#4c7a4a',camiseta:{...ENG2,num:'7'},...eng2,semilla:65},
 ingles1:{piel:'oscuro',ancho:1.1,pelo:{tipo:'corto',color:'#0f0b09'},camiseta:{...ENG2,num:'6'},...eng2,semilla:66},
 ingles2:{piel:'rosado',pelo:{tipo:'corto',color:'#b98a4a'},camiseta:{...ENG2,num:'2'},...eng2,semilla:67},
 ingles3:{piel:'rosado',pelo:{tipo:'raya',color:'#5a3b22'},camiseta:{...ENG2,num:'8'},...eng2,semilla:68},
 arbitro:{piel:'medio',pelo:{tipo:'corto',color:'#17110d'},camiseta:{color:'#17181c',cuello:'#ffd21f',vivo:'#ffd21f'},short:'#17181c',media:'#17181c',vivoMedia:'#ffd21f',semilla:69},
 cristiano:{piel:'medio',ancho:1.08,flaco:.5,pelo:{tipo:'flequillo2',color:'#17110d',ini:.6},ceja:1.15,ojos:'#3a2416',camiseta:{...RM,num:'7'},short:'#f3f4f6',media:'#f8f9fb',vivoMedia:'#2aa6a0',botin:'#e8e2d2',semilla:31},
 cristianoJuve:{piel:'medio',ancho:1.08,flaco:.5,pelo:{tipo:'flequillo2',color:'#17110d',ini:.6},ceja:1.15,ojos:'#3a2416',camiseta:{...JUV,num:'7'},short:'#f3f4f6',media:'#f8f9fb',vivoMedia:'#141416',botin:'#e8e2d2',semilla:31},
 carvajal:{piel:'claro',pelo:{tipo:'corto',color:'#4a3322'},barba:{tipo:'corta',color:'#5a3f2a'},camiseta:{...RM,num:'2'},short:'#f3f4f6',media:'#f8f9fb',vivoMedia:'#2aa6a0',semilla:32},
 juve1:{piel:'claro',pelo:{tipo:'raya',color:'#3a291c'},camiseta:{...JUV,num:'2'},short:'#f3f4f6',media:'#f8f9fb',vivoMedia:'#141416',semilla:33},
 juve2:{piel:'claro',ancho:1.08,pelo:{tipo:'corto',color:'#2a1d15'},barba:{tipo:'corta',color:'#2a1d15'},camiseta:{...JUV,num:'15'},short:'#f3f4f6',media:'#f8f9fb',vivoMedia:'#141416',semilla:34},
 buffon:{piel:'claro',ancho:1.12,pelo:{tipo:'largo',color:'#1d1511'},barba:{tipo:'corta',color:'#2a1d15'},guantes:'#f2f2ee',camiseta:{color:'#2f9e63',larga:true,cuello:'#14452c',num:'1',numCol:'#fff'},short:'#1f7a4b',media:'#2f9e63',semilla:35},
 blair:{piel:'rosado',pelo:{tipo:'corto',color:'#4b3322',gorra:'#121a33',gorraTop:'#f4f4f2'},ceja:1.1,camiseta:MARINO,pantalon:'#121a30',botin:'#0b0b0d',ojos:'#33526e',semilla:11},
 fleet:{piel:'rosado',pelo:{tipo:'corto',color:'#5a3b22',gorra:'#1b2744',gorraTop:'#1b2744'},camiseta:{color:'#22305a',larga:true},pantalon:'#1a2238',botin:'#111',ojos:'#3b5f7d',semilla:12},
 vos:{piel:'claro',pelo:{tipo:'puntas',color:'#6a3f1f',largo:.13,n:40},ojos:'#3d6b2f',camiseta:{color:'#e2502f',larga:true,cuello:'#ffffff'},pantalon:'#2c3f63',botin:'#f1f1f1',semilla:21},
 soldado:{piel:'claro',pelo:{tipo:'corto',color:'#2c2a22',gorra:'#4d5a36',gorraTop:'#4d5a36'},camiseta:{color:'#56643c',larga:true},pantalon:'#4a5634',botin:'#15130f',guantes:'#22241d',semilla:22},
 fleet2:{piel:'rosado',pelo:{tipo:'raya',color:'#5a3b22'},camiseta:{color:'#4a3a2e',larga:true,traje:1,corbata:'#23314f'},pantalon:'#3a2e25',botin:'#1a120c',ojos:'#3b5f7d',semilla:13},
 maradona:{piel:'medio',ancho:1.1,pelo:{tipo:'rulos',color:'#17110e',n:250,vol:.03},ceja:1.35,ojos:'#2a170c',camiseta:{color:'#16307c',rayas:'#1d3f9c',nr:18,cuello:'#0e1f55',num:'10',numCol:'#d9dde6',numBorde:'#8f97a8',escudo:'#cfd6e4',brillo:.42},short:'#101014',media:'#f3f3f3',botin:'#0d0d0f',semilla:1},
 beardsley:{piel:'rosado',pelo:{tipo:'flequillo',color:'#4a3222'},camiseta:{...ING,num:'20'},short:'#f3f3f1',media:'#f7f7f5',flaco:1,semilla:2},
 reid:{piel:'rosado',pelo:{tipo:'corto',color:'#8d8478'},camiseta:{...ING,num:'16'},short:'#f3f3f1',media:'#f7f7f5',semilla:3},
 butcher:{piel:'rosado',ancho:1.14,pelo:{tipo:'corto',color:'#6b4a2c'},ceja:1.3,camiseta:{...ING,num:'6'},short:'#f3f3f1',media:'#f7f7f5',semilla:4},
 fenwick:{piel:'rosado',pelo:{tipo:'raya',color:'#3a281b'},camiseta:{...ING,num:'14'},short:'#f3f3f1',media:'#f7f7f5',semilla:5},
 shilton:{piel:'rosado',ancho:1.1,pelo:{tipo:'rulos',color:'#5b4632',n:190,nuca:-.35},guantes:'#e9e9e4',camiseta:{color:'#aeb6bd',larga:true,cuello:'#2b3340',num:'1',numCol:'#1b2028'},short:'#23272e',media:'#c9ced2',semilla:6},
};

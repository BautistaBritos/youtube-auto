// Personajes: rasgos generales de caricatura (pelo, barba, ropa), dibujados desde cero.
const ING={color:'#f7f7f5',cuello:'#24407c',numCol:'#24407c',numBorde:'#fff',escudo:'#24407c'};
const MARINO={color:'#16213f',larga:true,traje:1,corbata:'#0c0f18'};
export const ELENCO={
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

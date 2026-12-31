const fs=require('fs');const s=fs.readFileSync(__dirname+'/../../versao-claude/index.html','utf8');const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const {GEN,SR}=new Function('clamp',s.slice(s.indexOf('const SR='),s.indexOf('const SND='))+';return{GEN,SR}')(clamp);
const D=39,M=new Float32Array(D*SR),e=(t,a,b)=>{const x=clamp((t-a)/(b-a));return x*x*(3-2*x)};
const pista=(id,g,off=0)=>{const x=GEN[id]();let r=0;for(const v of x)r+=v*v;r=Math.sqrt(r/x.length);const k=.13/r;for(let i=0;i<M.length;i++){const a=g(i/SR);if(a)M[i]+=x[(i+Math.floor(off*SR))%x.length]*k*a}};
const w=(a,b,f,h=.6)=>t=>f*e(t,a,a+h)*(1-e(t,b-h,b));
pista('piano',t=>.75*e(t,0,.5)*(1-e(t,27,28.6)));
pista('caixinha',t=>.62*e(t,27.8,28.8)*(1-e(t,37.4,39)),0);
pista('grilos',w(0,5.6,.16));pista('chuva',w(5.2,12,.5));pista('fogueira',w(6.7,12,.5));pista('ronronar',w(8.1,12,.55));pista('ondas',w(9.4,17.4,.6),3.5);
pista('passaros',w(16.8,23.4,.42));pista('riacho',w(22.8,28.4,.18));
// toque suave a cada som ligado e na nota
const nota=(t0,f,a)=>{for(let i=0;i<SR*1.6;i++){const t=i/SR,k=Math.floor(t0*SR)+i;if(k<M.length)M[k]+=a*(Math.sin(6.2832*f*t)+.25*Math.sin(6.2832*3*f*t)*Math.exp(-t*8))*Math.exp(-t*3.5)*Math.min(1,t*300)}};
[[5.2,523],[6.7,587],[8.1,659],[9.4,784],[19.3,1047],[24.0,659],[25.1,784]].forEach(([t,f])=>nota(t,f,.09));
let p=0;for(let i=0;i<M.length;i++){M[i]*=1-e(i/SR,38,39);p=Math.max(p,Math.abs(M[i]))}
const b=Buffer.alloc(M.length*2);M.forEach((v,i)=>b.writeInt16LE(v*.9/p*32767|0,i*2));fs.writeFileSync('som.raw',b);console.log('pico',p)

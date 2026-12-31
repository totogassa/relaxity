import re
import os;s=open(os.path.dirname(os.path.abspath(__file__))+'/../../versao-claude/index.html').read()
css=s[s.index('<style>')+7:s.index('</style>')];link=re.search(r'<link rel="stylesheet"[^>]+>',s)[0]
a=s.index('<svg id="sc"');svg=s[a:s.index('</svg></section>',a)+6]
icon=dict(re.findall(r"\['([a-z]+)',(?:'|\")[^'\"]+(?:'|\"),'([^']+)'",s))
face=re.search(r'<svg viewBox="0 0 120 120".*?</svg>',s)[0]
def clone(k):
    v=re.sub(r'id="([^"]+)"',lambda m:f'id="{m[1]}-{k}"',svg);v=re.sub(r'url\(#([^)]+)\)',lambda m:f'url(#{m[1]}-{k})',v)
    return f'<div class="cn m-{k}" id="cn-{k}">{v}</div>'
tile=lambda i,n:f'<div class="tile on" id="tl-{i}"><button><svg viewBox="0 0 24 24"><path d="{icon[i]}"/></svg>{n}</button><i class="vol"><u></u></i></div>'
LUA='<svg viewBox="0 0 24 24"><path d="M20.5 14.5A9 9 0 1 1 9.5 3.5a7.5 7.5 0 0 0 11 11z"/></svg>'
TH=['x','outono','neve','cerejeira','praia','lua']
R=[('Tempo dormindo',31,35),('Sono contínuo',19,25),('Pegar no sono',9,10),('Ronco',11,15),('Silêncio do quarto',13,15)]
html=f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8">{link}<style>{css}
html,body{{width:540px;height:960px;overflow:hidden;background:#07222b}}*{{transition:none!important}}#rx svg{{width:140px;height:140px;display:block}}
.L{{position:absolute;inset:0;overflow:hidden}}.cn{{position:absolute;inset:0;background:var(--s1,#0a2f3a);overflow:hidden}}.cn>svg{{position:absolute;left:0;bottom:0;width:1200px;height:620px;transform-origin:0 100%}}
.cn .sky{{clip-path:none!important}}
.t{{position:absolute;left:44px;right:44px;font:600 50px/1.08 Fredoka;text-wrap:balance}}.sub{{font:600 25px/1.35 Nunito;margin-top:14px;color:#d5e8e4}}
.tiles{{position:absolute;left:44px;right:44px;top:270px;display:grid;grid-template-columns:1fr 1fr;gap:12px}}.tile button{{font-size:18px}}.vol{{display:block;height:8px;border-radius:4px;background:#0a2f3a33;margin:2px 12px 10px}}.vol u{{display:block;height:100%;border-radius:4px;background:#ff8a70}}
#C{{background:#0a2f3a}}#D{{background:linear-gradient(#ffb79c,#ffd3b8 45%,#ffe6cf);color:#3a1722}}#D .sub{{color:#3a1722}}#E{{background:#07222b}}
#bl{{position:absolute;left:135px;top:330px;width:270px;height:270px;border-radius:50%;background:#fbeccb;box-shadow:0 0 0 16px #fbeccb33,0 0 0 36px #fbeccb14}}#bf{{position:absolute;left:0;right:0;top:444px;text-align:center;color:#0a2f3a;font:600 34px/1.2 Fredoka}}
.hs{{position:absolute;left:44px;right:44px;top:690px;display:grid;gap:12px}}.hs div{{background:#134553;border-radius:22px;padding:14px 22px;font:700 21px/1.2 Nunito}}
#D .sun{{position:absolute;left:135px;top:262px;width:270px;margin:0}}#D .num{{font-size:124px}}#D .sun span{{font-size:19px}}
.rs{{position:absolute;left:44px;right:44px;top:612px;display:grid;gap:13px;font:700 20px/1.2 Nunito}}.rs div{{display:grid;grid-template-columns:200px 1fr 84px;gap:12px;align-items:center}}.rs span:last-child{{text-align:right}}
.bb{{position:absolute;max-width:400px;padding:18px 22px;border-radius:24px;font:600 23px/1.4 Nunito}}
#chip{{position:absolute;top:276px;left:44px;display:flex;gap:12px;align-items:center;background:#07222bd9;border-radius:34px;padding:12px 26px 12px 20px;font:600 34px/1.1 Fredoka;font-variant-numeric:tabular-nums}}#chip svg{{width:36px;height:36px;fill:#ffe0a0}}
#cnm{{position:absolute;top:356px;left:44px;font:700 24px/1.2 Nunito;color:#fbeccb}}
#fimt{{position:absolute;left:0;right:0;top:150px;text-align:center;font:600 100px/1 Fredoka}}#fims{{position:absolute;left:50px;right:50px;top:270px;text-align:center;font:600 28px/1.35 Nunito;color:#d5e8e4}}#fimn{{position:absolute;left:60px;right:60px;top:352px;text-align:center;font:600 16px/1.4 Nunito;color:#a9cdd1}}
</style><body><div class="L" id="S">{''.join(clone(k) for k in TH)}</div>
<div class="L" id="tA"><div class="t" id="a1" style="top:110px;font-size:60px">Como você dormiu ontem?</div><div class="t" id="a2" style="top:110px;font-size:60px">O Relaxity te conta.</div></div>
<div class="L" id="tB"><div class="t" style="top:96px">Monte o som<br>da sua noite</div><div class="sub" style="position:absolute;left:44px;top:214px;margin:0">A casinha muda junto.</div><div class="tiles">{tile('chuva','Chuva')}{tile('fogueira','Fogueira')}{tile('ronronar','Gato ronronando')}{tile('ondas','Ondas do mar')}</div></div>
<div class="L" id="C"><div class="t" style="top:96px">Relaxe antes<br>de dormir<div class="sub">Respire no ritmo da lua.</div></div><div id="bl"></div><div id="bf"></div><div class="hs"><div id="h0">O farol e a chuva</div><div id="h1">A baleia que cantava</div><div id="h2">A casinha na Lua</div></div></div>
<div class="L" id="D"><div class="t" style="top:80px">De manhã, uma nota de 0 a 100<div class="sub">E o motivo dela.</div></div><div class="sun"><div class="num" id="nt">0</div><span>de 100</span></div><div class="rs">{''.join(f'<div id="r{i}"><span>{n}</span><i class="bar"><u></u></i><span>{p} de {m}</span></div>' for i,(n,p,m) in enumerate(R))}</div></div>
<div class="L" id="E"><div class="t" style="top:96px">Converse com a Relax<div class="sub">A IA que ajuda a melhorar o seu sono.</div></div><div id="rx" style="position:absolute;left:44px;top:296px;width:140px;overflow:hidden">{face}</div>
<div class="bb" id="b1" style="right:44px;top:456px;background:#fbeccb;color:#0a2f3a;border-bottom-right-radius:6px">Por que minha nota foi essa?</div><div class="bb" id="b2" style="left:44px;top:552px;background:#134553;border-bottom-left-radius:6px">Você acordou duas vezes de madrugada. Hoje, que tal chuva baixinha até de manhã?</div></div>
<div class="L" id="tF"><div class="t" style="top:96px">Quanto mais usa, mais luas você ganha</div><div id="chip">{LUA}<span id="lu">0</span></div><div id="cnm"></div></div>
<div class="L" id="G"><div id="fimt">Relaxity</div><div id="fims">Sons, histórias e uma nota<br>para a sua noite.</div><div id="fimn">A nota é uma estimativa pelo som do quarto.<br>Não é exame médico.</div></div>
<script>
const $=i=>document.getElementById(i),e=(t,a,b)=>{{const x=Math.min(1,Math.max(0,(t-a)/(b-a)));return x*x*(3-2*x)}},op=(t,a,b,f=.45)=>e(t,a,a+f)*(1-e(t,b-f,b)),TH={TH},NM={{outono:'Outono dourado',neve:'Noite de neve',cerejeira:'Jardim de cerejeiras',praia:'Ilha tropical',lua:'Casa na Lua'}},R={[[p,m] for _,p,m in R]};
// chuva
for(const k of TH){{const d=$('drops-'+k);let h='';if(k==='x')for(let i=0;i<12;i++)for(let j=0;j<8;j++)for(let q=0;q<3;q++)h+=`<path d="M${{(i*137)%700+q*700-150-j*20}} ${{(i*71)%100+j*100-130}}l-5 24"/>`;d.innerHTML=h;let s='';for(let i=0;i<90;i++)s+=`<circle cx="${{(Math.sin(i*12.9)*43758.5%1+1)%1*1200}}" cy="${{(Math.sin(i*78.2)*12543.1%1+1)%1*330}}" r="${{1+i%3*.6}}" opacity="${{.4+i%4*.15}}"/>`;$('stars-'+k).innerHTML=s}}
const X=$('cn-x').firstChild,on=(s,v)=>X.querySelectorAll(`[data-s=${{s}}]`).forEach(g=>{{g.classList.toggle('on',v>0);g.style.opacity=v}});
for(const s of['chuva','fogueira','ronronar','ondas'])X.style.setProperty('--'+s,.7);
const CUE={{chuva:5.2,fogueira:6.7,ronronar:8.1,ondas:9.4}},FIM=11.3;
const show=(i,v)=>{{const x=$(i);x.style.opacity=v;x.style.visibility=v>0?'visible':'hidden'}},sobe=(i,v,d=26)=>{{show(i,v);$(i).style.transform=`translateY(${{(1-v)*d}}px)`}};
let anims=null;
window.quadro=t=>{{
 // cena
 for(const s in CUE)on(s,e(t,CUE[s],CUE[s]+.7)*(1-e(t,20,20.1)));
 const ch=e(t,CUE.chuva,CUE.chuva+.7)*(1-e(t,20,20.1)),on2=e(t,CUE.ondas,CUE.ondas+.7)*(1-e(t,20,20.1));
 X.querySelector('.clouds').style.opacity=ch;X.querySelector('.storm').style.opacity=ch*.45;$('stars-x').style.opacity=1-.88*ch;X.querySelector('.lamp').style.opacity=t<20?e(t,2.3,2.9):1;
 X.querySelectorAll('.land').forEach(l=>l.style.fill=`color-mix(in srgb,#a98a5e ${{on2*100}}%,#0a333d)`);
 const cam=t<20?400-e(t,9.2,10.6)*180:400,z=t<20?1+t*.003:1+(t-28)*.003;
 document.querySelectorAll('.cn>svg').forEach(s=>s.style.transform=`translateX(${{-cam*z}}px) scale(${{z}})`);
 $('S').style.visibility=t<11.7||t>27.5?'visible':'hidden';
 TH.forEach((k,i)=>{{const c=$('cn-'+k);if(!i)return;const a=29.1+(i-1)*1.12,v=t<20?0:e(t,a,a+.75);c.style.display=v>0&&!(i<5&&t>a+2.2)?'block':'none';c.style.clipPath=v<1?`circle(${{v*1000}}px at 470px 470px)`:'none'}});
 // textos
 sobe('a1',op(t,.25,2.3));sobe('a2',op(t,2.35,4.4));show('tB',op(t,4.4,FIM));for(const s in CUE){{const v=e(t,CUE[s],CUE[s]+.35),x=$('tl-'+s);x.style.background=`color-mix(in srgb,#fbeccb ${{v*100}}%,#0e3743)`;x.style.color=v>.5?'#0a2f3a':'#fbeccb';x.style.transform=`scale(${{1+.06*Math.sin(Math.PI*e(t,CUE[s],CUE[s]+.4))}})`;x.querySelector('u').style.width=v*70+'%'}}
 show('C',op(t,FIM-.4,17.2));const sz=.7+.3*e(t,12,14)-.3*e(t,14.2,16.7);$('bl').style.transform=`scale(${{sz}})`;$('bf').textContent=t<14.1?'Inspire':'Solte';[0,1,2].forEach(i=>sobe('h'+i,e(t,12.6+i*.45,13+i*.45)));
 show('D',op(t,16.8,23.2));$('nt').textContent=Math.round(83*e(t,17.5,19.3));R.forEach(([p,m],i)=>{{sobe('r'+i,e(t,18.9+i*.22,19.3+i*.22),16);$('r'+i).querySelector('u').style.width=p/m*100*e(t,19+i*.22,19.8+i*.22)+'%'}});
 show('E',op(t,22.8,28.2));sobe('rx',e(t,23.2,23.6));sobe('b1',e(t,23.9,24.3));sobe('b2',e(t,25,25.4));
 show('tF',op(t,28,34.9));$('lu').textContent=Math.round(200*e(t,28.3,34));const ix=Math.floor((t-29.1)/1.12);$('cnm').textContent=ix<0?'':NM[TH[Math.min(5,ix+1)]];
 show('G',e(t,35,35.6));$('fimt').style.transform=`scale(${{.94+.06*e(t,35,36)}})`;
 document.body.style.filter=`brightness(${{e(t,0,.35)*(1-e(t,38.5,39))}})`;
 for(const a of document.getAnimations()){{a.pause();a.currentTime=t*1000+20000}}
}};
</script></body></html>'''
open('stage.html','w').write(html)

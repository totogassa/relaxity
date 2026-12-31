# Gera o site do GitHub Pages (index.html da raiz) a partir de versao-claude/index.html
import re,sys,json,os
A=os.path.dirname(os.path.abspath(__file__))+'/';P=A+'../'
U=sys.argv[1] if len(sys.argv)>1 else 'https://totogassa.github.io/relaxity/'
s=open(P+'versao-claude/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
m=re.search(r'<meta name="claude:search"[^>]*>\n',s)[0]
D='Sons para dormir, histórias, respiração guiada e uma nota de 0 a 100 para a sua noite, com o motivo.'
r(m,f'''<meta name="description" content="{D}">
<meta name="theme-color" content="#0a2f3a">
<link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="icone-192.png"><link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="Relaxity"><meta property="og:description" content="{D}">
'''+(f'<meta property="og:url" content="{U}"><meta property="og:image" content="{U}capa.png"><meta name="twitter:card" content="summary_large_image">\n' if U else ''))
def corta(a,b,novo):
    global s
    i=s.index(a);j=s.index(b,i)+len(b);s=s[:i]+novo+s[j:]
corta('Uma IA para conversar sobre o seu sono.','responde em voz alta.</p>','Sua guia para dormir melhor. Ela conhece suas notas e seus sons, explica o que pode ter atrapalhado, monta misturas para você e responde em voz alta.</p>')
corta('Ao enviar uma mensagem, a conversa','não substitui um médico.</p>','Nesta versão, a Relax usa respostas prontas, sem IA. A conversa fica neste navegador. Quando você toca em Falar, o reconhecimento de voz do navegador transforma sua voz em texto e pode usar a internet. A Relax pode errar e não substitui um médico.</p>')
r(' Um resumo das noites só sai daqui quando você manda uma mensagem para a Relax.','')
r("Promise.resolve(window.claude?.use?.('tts')).then(t=>{if(t){tts=t;temVoz()}}).catch(()=>{});\n",'')
corta("Promise.resolve(window.claude?.use?.('dictation'))","})}).catch(()=>{});\n",'')
a=s.index(" try{const ask=await Promise.race([window.claude");b=s.index("  const x=lim(r.text||'')",a)
s=s[:a]+" try{await new Promise(q=>setTimeout(q,700));if(ac.signal.aborted)throw{code:'aborted'};const r={text:relaxLocal(t,o=>TOOL(dicas)[0].execute(o))};\n"+s[b:]
r("e?.code==='fora'?'A Relax não está disponível nesta janela. Abra o site pelo link do Claude, com a sua conta conectada.':ERRO[e?.code]||",'')
corta('const ERRO={','};\n','')
# as regras e o resumo só serviam para o modelo
i=s.index('const resumo=()=>');j=s.index('// Só entra no botão',i);s=s[:i]+open(A+'relax_local.js').read()+s[j:]
s=s.replace(', seja o que for que o modelo mande','').replace('Relax: conversa com o Claude pela conta de quem abre a página','Relax: a guia de sono').replace('Voz: a do Claude; sem ela, uma voz em português do próprio aparelho','Voz: uma voz em português do próprio aparelho').replace('ditado do Claude; onde não existe, o reconhecimento','o reconhecimento')
i=s.index("  if(tts)S.append(gr('Vozes do Claude'");j=s.index('}\n',i);s=s[:i]+s[j:]
s=s.replace("q?.c?'O tom só muda nas vozes do aparelho. Em português, as vozes do Claude podem soar parecidas.':",'').replace("Aqui o site não consegue ouvir sua voz.","Este navegador não consegue ouvir sua voz.")
r('No aplicativo do Claude ele não funciona: abra este link no Chrome ou no Safari.','Se não funcionar, abra este link no Chrome ou no Safari.')
G=P;open(G+'index.html','w').write(s)
print([l[:160] for l in s.split('\n') if re.search('claude',l,re.I)])
open(G+'icone.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="#0a2f3a" d="M0 0h512v512H0z"/><circle cx="256" cy="256" r="158" fill="#fbeccb"/><g fill="#e7cfa2"><circle cx="176" cy="182" r="23"/><circle cx="338" cy="350" r="20"/></g><path fill="none" stroke="#0a2f3a" stroke-width="15" stroke-linecap="round" d="M174 250q24 24 48 0M290 250q24 24 48 0M228 312q28 20 56 0"/><g fill="#ff8a70" opacity=".6"><circle cx="166" cy="292" r="20"/><circle cx="346" cy="292" r="20"/></g></svg>')
json.dump({'name':'Relaxity','short_name':'Relaxity','lang':'pt-BR','start_url':'./','scope':'./','display':'standalone','background_color':'#0a2f3a','theme_color':'#0a2f3a','description':D,'icons':[{'src':f'icone-{n}.png','sizes':f'{n}x{n}','type':'image/png','purpose':'any maskable'} for n in(192,512)]},open(G+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(G+'.nojekyll','w').close()

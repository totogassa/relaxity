# Relaxity 🌙

Sons para dormir, histórias, respiração guiada e uma nota de 0 a 100 para a sua noite, com o motivo.

![Relaxity](capa.png)

**Abrir o site:** https://totogassa.github.io/relaxity/ (depois de ligar o GitHub Pages)

**Trailer:** https://www.youtube.com/watch?v=95fAFoJDKTw

## O que tem

- 53 sons em pastas, para misturar
- Nota de 0 a 100 para a noite, com o motivo, usando o microfone
- Relax, uma guia de sono que conversa por texto ou voz
- 13 histórias e respiração guiada
- Uma casinha que muda com os sons
- Luas, ganhas com o uso, para trocar por cenários e sons
- Evento de Ano Novo, de 26 de dezembro a 6 de janeiro

## Como publicar

Em **Settings > Pages**, escolha **Deploy from a branch**, a branch `main` e a pasta `/ (root)`.

O microfone só funciona em endereço `https://`, como o do GitHub Pages.

## Privacidade

O áudio da noite é analisado no navegador e nunca é gravado nem enviado. Notas, ajustes, luas e conversas ficam salvos só no aparelho. As fontes vêm do Google Fonts. O botão Falar usa o reconhecimento de voz do navegador, que pode usar a internet.

A nota é uma estimativa feita pelo som do quarto. Não é exame médico.

## Arquivos

- `index.html`: o site publicado, inteiro em um arquivo só. É gerado, então não edite direto.
- `versao-claude/index.html`: a versão que roda no Claude, com a Relax por IA. É aqui que se edita o site.
- `ferramentas/montar.py`: gera o `index.html` da raiz a partir da versão do Claude.
- `ferramentas/relax_local.js`: as respostas prontas da Relax.
- `ferramentas/testar.js`: testa o site em cinco tamanhos de tela (precisa do Playwright).
- `ferramentas/video/`: scripts usados no trailer e nas capas.
- `divulgacao/`: vídeos e capas.

Depois de editar, rode:

```
python3 ferramentas/montar.py
node ferramentas/testar.js
```

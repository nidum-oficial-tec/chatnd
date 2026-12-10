---
name: relatorio-nidum
description: Monta relatórios da nidum em HTML (ou PDF) no Brand Book v2 — diagnóstico, acompanhamento de obra, análise de ativo, status de projeto, parecer técnico. Use quando pedirem um relatório, laudo em prosa, dossiê, análise escrita ou documento longo com seções e tabelas. Também para revisar um relatório existente contra a identidade.
---

# Relatório nidum · Brand Book v2

Um relatório da nidum é **um documento para ser lido inteiro**, não um deck para
ser projetado. Ele defende uma conclusão com evidência ordenada. Se o material
cabe em bullets numa tela, é apresentação: use a `apresentacao-nidum`.

Base: **Brand Book v2 (novembro de 2026)** e Manual de uso da marca v2
(`1 - Nidum\Institucional\Marca-DesignSystem\MKT_ManualBrandbook_12-11-2026_v2.md`).
Se algo aqui divergir do manual, vale o manual. Esta skill é autossuficiente:
tudo o que o relatório precisa da marca está abaixo.

## HTML ou PDF

**HTML** é o padrão. Entregue nele quando:

- o relatório tem **tabela larga**: em HTML ela rola dentro do próprio bloco; em
  PDF ela é cortada na margem e não há conserto;
- o leitor vai **navegar** (sumário com âncoras, seções longas);
- o conteúdo ainda vai mudar: reemitir HTML é barato;
- há link para fonte externa que o leitor deve poder clicar.

**PDF** quando o documento vai ser **assinado, protocolado ou arquivado como peça
fechada**: parecer que acompanha contrato, laudo que vai para terceiro, anexo de
processo. Página A4, margens de 18 a 20 mm.

Na dúvida: se alguém vai imprimir, PDF; se vai ler na tela e responder, HTML.

## O que um relatório da nidum tem

Nesta ordem. Cada seção responde a uma pergunta que o leitor faz.

**Cabeçalho**: rótulo à esquerda (tipo do documento, em maiúsculas espaçadas,
cinza) e **logo oficial pequeno à direita** (escuro, cerca de 4 mm ou 22 px de
altura). Abaixo, o título em iBrand terminando em ponto, e uma linha com o objeto
(qual ativo, projeto ou período), a data e quem assina. Em cinco segundos o
leitor sabe *sobre o quê* e *de quando*.

**Sumário executivo**: a conclusão, antes da evidência. Três a seis linhas que
respondem "e daí?". Escreva-o por último.

**Sumário navegável**: obrigatório acima de quatro seções. Números em iBrand na
cor do acento ("01", "02"), texto em escuro, fio claro entre os itens.

**Fatos rápidos** (quando houver: status, endereço, responsável): grade de 2 ou
3 colunas, rótulo em cima e valor embaixo, entre um fio escuro (topo) e um fio
claro (base).

**Seções**: uma pergunta por seção, respondida no primeiro parágrafo e sustentada
nos seguintes. Título curto, com ponto final. Prosa, não bullets: uma lista de
mais de sete itens quase sempre é uma tabela mal disfarçada.

**Tabelas**: para dado que se compara. Sem preenchimento de célula. Cabeçalho em
rótulo (maiúsculas, cinza) com fio escuro de 1 px embaixo; linhas separadas por
fio claro. Números à direita com `tabular-nums`, unidade no cabeçalho. Toda tabela
tem legenda dizendo **de quando é o dado e como foi apurado**.

**Rodapé**: origem dos dados, data de apuração e o que ficou fora do escopo. "O
que não foi verificado" é informação, não confissão. Em PDF, nome do documento e
versão à esquerda, página ("1 / 4") à direita, tudo em cinza pequeno.

## Cor

| nome | HEX | papel no relatório |
|---|---|---|
| branco | `#FFFFFF` | **fundo da página**, sempre |
| escuro | `#1F1E1B` | texto, fios fortes, logo |
| pedra | `#9D9890` | rótulos, texto secundário, fios de apoio |
| areia | `#E5E0D5` | fios claros; fundo só de um trecho destacado, nunca da página |
| terracota | `#9A4A2E` | acento institucional e de tecnologia |
| musgo | `#515E52` | acento de casas vivas |
| céu | `#4F7187` | acento de nidum mundo |
| azul prumo | `#174E78` | acento de nidum prumo |

- **Um acento por relatório**, o do produto. Ele aparece só em detalhes: número
  do índice, marcador (ponto de 5 a 6 px), fio do sumário executivo, série
  principal de gráfico. Nada de bloco de cor chapada, faixa colorida ou degradê.
- Links em escuro sublinhado, ou na cor do acento.
- Contraste: pedra sobre branco só em texto secundário ou rótulo; nunca em texto
  corrido.

## Tipografia

- **iBrand** nos títulos e números de destaque (título principal com espaçamento
  −2,2% e entrelinha 1,05 a 1,1; título de seção −1,6%).
- **Maxima Nouva** no texto, rótulos e tabelas (Regular e SemiBold). Rótulos em
  maiúsculas com espaçamento +0,16em a +0,2em.
- Fontes comerciais, não distribuídas. Se os arquivos licenciados estiverem na
  máquina, embutir em base64 (`@font-face` com data URI): é o que garante o
  arquivo igual offline. Se não estiverem, usar as substitutas
  (`"Ibrand","Poppins",sans-serif` e `"Maxima Nouva","Inter",sans-serif`, com
  `-apple-system, Segoe UI, Roboto, Arial` no fim da pilha) e **avisar que a
  tipografia ficou aproximada**.
- Texto corrido perto de 65 caracteres por linha. Em A4 denso, 10 a 11 pt no texto
  e 9 pt nas tabelas.

## Logo

O logo é **nıdum** (i sem pingo, espaçamento próprio). **Nunca digitar "nidum" na
fonte para fazer o logo.** Use o arquivo oficial `assets/nidum-logo-horizontal-escuro.svg`
desta skill, colado inline no HTML. Cor única, sem sombra, contorno ou distorção.
No texto corrido, "nidum" em minúsculas.

## Tom

Sereno, concreto e humano. Números sempre com o que significam. Palavras a evitar:
empreendimento, unidade, lançamento, "o melhor", luxo, disrupção, gatilhos de
urgência e superlativos vazios.

## O que não fazer

- **Não crie um design system próprio**: nada de escala nova, variável inventada ou
  paleta "complementar".
- **Não use `@import` nem fonte de CDN**: quebra a garantia de offline sem aviso.
- **Nada de fundo areia ou escuro na página**, nem tema alternativo. É coisa da v1.
- **Não use emoji** como marcador nem ícone decorativo.
- **Não invente número.** Se o dado não está na fonte, escreva que não está.

## Esqueleto mínimo

```html
<style>
  :root{--branco:#FFFFFF;--escuro:#1F1E1B;--pedra:#9D9890;--areia:#E5E0D5;
        --acento:#9A4A2E; /* troque pelo acento do produto */
        --titulo:"Ibrand","Poppins",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
        --texto:"Maxima Nouva","Inter",-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
  body{background:var(--branco);color:var(--escuro);font-family:var(--texto);
       line-height:1.6;margin:0 auto;max-width:860px;padding:56px 44px 72px}
  .topo{display:flex;justify-content:space-between;align-items:center;margin-bottom:2.2rem}
  .rotulo{font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--pedra)}
  .topo svg{height:22px;width:auto}
  h1,h2,.num{font-family:var(--titulo);font-weight:400}
  h1{font-size:2.6rem;line-height:1.08;letter-spacing:-.022em;margin:0 0 .4rem}
  .objeto{color:var(--pedra);margin:0 0 2.4rem}
  .resumo{border-left:2px solid var(--acento);padding:.1rem 0 .1rem 1.2rem;margin:0 0 2.4rem}
  h2{font-size:1.7rem;letter-spacing:-.016em;margin:2.8rem 0 .6rem}
  .indice{list-style:none;padding:0}
  .indice li{display:flex;gap:1rem;padding:.55rem 0;border-bottom:1px solid var(--areia)}
  .num{color:var(--acento)}
  .fatos{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;
         border-top:1px solid var(--escuro);border-bottom:1px solid var(--areia);padding:.9rem 0}
  a{color:var(--escuro)}
  .tabela{overflow-x:auto}
  table{border-collapse:collapse;width:100%}
  th{text-align:left;font-weight:400;font-size:.72rem;letter-spacing:.16em;
     text-transform:uppercase;color:var(--pedra);border-bottom:1px solid var(--escuro);padding:.5rem .4rem}
  td{border-bottom:1px solid var(--areia);padding:.55rem .4rem}
  td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
  caption{caption-side:bottom;text-align:left;color:var(--pedra);font-size:.85rem;padding-top:.6rem}
  footer{margin-top:3.5rem;border-top:1px solid var(--areia);padding-top:1.2rem;
         color:var(--pedra);font-size:.85rem}
</style>

<div class="topo">
  <span class="rotulo">Relatório · Diagnóstico</span>
  <!-- colar aqui o SVG de assets/nidum-logo-horizontal-escuro.svg -->
</div>
<h1>Título do relatório.</h1>
<p class="objeto">Objeto · período · data · quem assina</p>

<div class="resumo"><p>A conclusão, em três a seis linhas.</p></div>

<ol class="indice">
  <li><span class="num">01</span><a href="#s1">Uma pergunta por seção.</a></li>
</ol>

<h2 id="s1">Uma pergunta por seção.</h2>
<p>Resposta no primeiro parágrafo; evidência nos seguintes.</p>

<div class="tabela">
  <table>
    <caption>De quando é o dado e como foi apurado.</caption>
    <thead><tr><th>Item</th><th class="n">Valor (R$)</th></tr></thead>
    <tbody><tr><td>Exemplo</td><td class="n">1.234,00</td></tr></tbody>
  </table>
</div>

<footer>Origem dos dados · data de apuração · o que ficou fora do escopo.</footer>
```

## Antes de entregar

- [ ] Fundo branco; nenhum bloco de cor chapada; um acento só.
- [ ] Logo pelo arquivo oficial, não digitado.
- [ ] Títulos em iBrand com ponto; rótulos em maiúsculas espaçadas.
- [ ] O sumário executivo responde "e daí?" sozinho?
- [ ] Toda tabela tem legenda com data e método; tabelas só com fios.
- [ ] O rodapé diz o que **não** foi verificado?
- [ ] Nenhum `@import` nem fonte externa; abre igual com a rede desligada.
- [ ] Se a tipografia é substituta, isso foi dito.

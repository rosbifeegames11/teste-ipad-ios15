# Vídeo Legenda

Player de vídeo local para o **iPad Air 2 (iOS/iPadOS 15)**: escolha um vídeo do aparelho e um arquivo de legenda (`.srt`, `.vtt` ou `.ass`), toque numa palavra da legenda e o dicionário abre.

- Capacitor **8.7.2** (não usar Capacitor 9: exige iOS 16)
- Deployment target do projeto iOS: **15.0**
- Bundle ID: `br.michel.videolegenda`
- Dicionários em abas: **English–中文**, **English–English**, **Português BR** (tradução + definição do Wikcionário) e **English–日本語**
- **Análise estilo Migaku**: cada legenda é dividida em palavras e expressões (451 expressões embutidas: phrasal verbs, idioms e collocations, com significado em português BR; reconhece formas flexionadas como *looked up* → *look up* e separáveis como *pick it up*). Sublinhado vermelho = nova, laranja = aprendendo, sem sublinhado = sei, cinza = ignorada; fundo laranja = expressão. Marque o status no dicionário (**Não sei / Aprendendo / Sei / Ignorar**) — fica guardado no aparelho e vale em todas as legendas. A lista mostra o % de palavras conhecidas por legenda (selo **1 nova** nas legendas com só 1 palavra nova) e o total; a seção **Minhas palavras** lista o que você marcou. Botão **🎨 Cores** liga/desliga as cores
- Tela cheia personalizada (botão **⛶ Tela cheia**): o vídeo enche a tela, a legenda fica por cima embaixo e as palavras continuam tocáveis; o dicionário abre por cima da tela cheia
- Controles: tocar/pausar, legenda anterior/próxima, repetir a legenda, velocidade (0,5×–1,5×), ajuste de sincronia da legenda (−0,5s/+0,5s) e lista de legendas tocável
- O vídeo fica só no aparelho (precisa escolher de novo ao reabrir o app); a legenda e as palavras já consultadas ficam guardadas
- O dicionário precisa de internet na primeira consulta de cada palavra; depois fica em cache no aparelho
- MP4/MOV/M4V tocam melhor no iPad; MKV/AVI podem não tocar

## Como gerar o IPA

Este projeto já vem com o workflow `.github/workflows/build-ipa.yml` (runner `macos-15-intel`).

1. Qualquer push na branch `main` dispara o workflow, ou rode manualmente em **Actions → Build IPA (unsigned) → Run workflow**.
2. Quando terminar, baixe o artefato **Teste-iPad-unsigned-ipa** ou o `Teste-iPad.ipa` anexado na release criada pelo workflow.
3. Esse é o IPA sem assinatura. O ícone e a tela inicial são gerados durante o build por `scripts/generate-assets.py`.
4. Alternativa: o arquivo `codemagic.yaml` na raiz gera o mesmo IPA no Codemagic (workflow **Build IPA (unsigned)**), caso a fila de Macs do GitHub esteja cheia.

## Como instalar no iPad

Um IPA sem assinatura não instala direto. É preciso assinar com o seu Apple ID usando, por exemplo, **AltStore**, **SideStore** ou **Sideloadly**.

Com Apple ID gratuito, a assinatura dura **7 dias** e dá para ter até **3 apps** sideloaded ao mesmo tempo. Depois é só reinstalar/renovar.

## Trocar o conteúdo do app

Edite `www/index.html` e rode o workflow de novo. É só isso: o resto do projeto é a casca iOS do Capacitor.

<!-- build retry 2026-12-25: runs 7 and 8 cancelled in the macOS queue without a runner; retrying at Michel's request -->

<!-- build retry 2026-12-25 17:06 -03: run 9 also cancelled in the macOS queue; retrying now at Michel's request (tente agora) -->

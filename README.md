# Vídeo Legenda — Chinês

Player de vídeo local para estudar **chinês** no **iPad Air 2 (iOS/iPadOS 15)**: escolha um vídeo do aparelho e uma legenda em chinês (`.srt`, `.vtt` ou `.ass`), toque numa palavra ou expressão da legenda e abre um pop-up com **pinyin**, **tradução em português BR** e a **tradução da frase inteira escondida atrás de um botão 👁 Revelar**.

- Capacitor **8.7.2** (não usar Capacitor 9: exige iOS 16)
- Deployment target do projeto iOS: **15.0**
- Bundle ID: `br.michel.videolegenda`
- **Só chinês**: sem abas de outros idiomas. A legenda é separada em palavras/expressões no aparelho, sem internet, usando uma lista HSK embutida (`www/hsk-data.js`, derivada de [complete-hsk-vocabulary](https://github.com/drkameleon/complete-hsk-vocabulary), licença MIT — só hanzi simplificado, tradicional e pinyin, sem definições)
- **Análise estilo Migaku**: sublinhado vermelho = nova, laranja = aprendendo, sem sublinhado = sei, cinza = ignorada; fundo laranja = expressão. Marque o status no pop-up (**Não sei / Aprendendo / Sei / Ignorar**) — fica guardado no aparelho. A lista mostra o % de palavras conhecidas por legenda (selo **1 nova**) e o total; a seção **Minhas palavras** lista o que você marcou, com pinyin. Botão **🎨 Cores** liga/desliga as cores
- Pop-up: hanzi grande, pinyin com tons, 🔊 ouvir / 🐢 ouvir devagar (voz zh-CN do aparelho), tradução em português BR e, embaixo, a tradução da frase inteira **borrada**, que só aparece ao tocar em **👁 Revelar** (volta a esconder a cada palavra nova)
- Tela cheia personalizada (botão **⛶ Tela cheia**): o vídeo enche a tela, a legenda fica por cima embaixo e as palavras continuam tocáveis; o pop-up abre por cima da tela cheia
- Controles: tocar/pausar, legenda anterior/próxima, repetir a legenda, velocidade (0,5×–1,5×), ajuste de sincronia da legenda (−0,5s/+0,5s) e lista de legendas tocável
- O vídeo fica só no aparelho (precisa escolher de novo ao reabrir o app); a legenda e as traduções já consultadas ficam guardadas
- A tradução (palavra e frase) precisa de internet na primeira consulta; depois fica em cache no aparelho. A separação das palavras e o pinyin funcionam offline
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

Edite `www/index.html` (e `www/hsk-data.js` para a lista de palavras) e rode o workflow de novo. É só isso: o resto do projeto é a casca iOS do Capacitor.

## Recursos de estudo

- **Pinyin em cima de cada palavra** da legenda (botão **拼音 Pinyin** liga/desliga), com **cores por tom**: 1º tom vermelho, 2º verde, 3º azul, 4º roxo, tom neutro cinza — também no pop-up e na tela cheia
- **Pausa automática** no fim de cada legenda (botão liga/desliga), com botão **▶ Continuar** na tela
- **Repetir a frase** com um toque, normal ou **devagar (0,7×)** — nos controles e dentro do pop-up
- **💾 Salvar frase** no pop-up: guarda palavra, pinyin, significado, frase e tradução da frase na seção **Frases salvas**, com revisão (revelar, ouvir, já sei, remover)
- **🧩 Como o caractere é formado** no pop-up: radical e partes de cada hanzi (dados abertos em `www/char-data.js`)
- **📋 Exportar minhas palavras**: copia (ou baixa) um CSV com hanzi, pinyin, significado e frase

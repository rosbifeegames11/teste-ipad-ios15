# Teste iPad

App simples de teste para o **iPad Air 2 (iOS/iPadOS 15)**.

- Capacitor **8.7.2** (não usar Capacitor 9: exige iOS 16)
- Deployment target do projeto iOS: **15.0**
- Funciona sem internet; o contador fica salvo no aparelho
- Bundle ID: `br.michel.testeipad`

## Como gerar o IPA

Este projeto já vem com o workflow `.github/workflows/build-ipa.yml`.

1. Qualquer push na branch `main` dispara o workflow, ou rode manualmente em **Actions → Build IPA (unsigned) → Run workflow**.
2. Quando terminar, baixe o artefato **Teste-iPad-unsigned-ipa** ou o `Teste-iPad.ipa` anexado na release criada pelo workflow.
3. Esse é o IPA sem assinatura. O ícone e a tela inicial são gerados durante o build por `scripts/generate-assets.py`.
4. Alternativa: o arquivo `codemagic.yaml` na raiz gera o mesmo IPA no Codemagic (workflow **Build IPA (unsigned)**), caso a fila de Macs do GitHub esteja cheia.

## Como instalar no iPad

Um IPA sem assinatura não instala direto. É preciso assinar com o seu Apple ID usando, por exemplo, **AltStore**, **SideStore** ou **Sideloadly**.

Com Apple ID gratuito, a assinatura dura **7 dias** e dá para ter até **3 apps** sideloaded ao mesmo tempo. Depois é só reinstalar/renovar.

## Trocar o conteúdo do app

Edite `www/index.html` e rode o workflow de novo. É só isso: o resto do projeto é a casca iOS do Capacitor.

---
name: organizar-pasta
description: >-
  Use quando o usuário digitar /organizar-pasta ou pedir para arrumar uma pasta específica (Downloads, área de trabalho, a pasta de um projeto): aplica o processo seguro da skill organizar-computador só a essa pasta.
metadata:
  requer: "organizar-computador"
  opcional: "projeto-sdd revisar-entrega"
---

# Organizar pasta

> Versão 3.2 · 2026-12-14 · Fonte: github.com/CalebeMG/skills

Este fluxo só encadeia skills. As regras ficam nelas e não se repetem aqui. Se uma skill citada não estiver disponível, diga isso e peça o texto dela antes de seguir.

1. **Escopo** — **organizar-computador**, passo 1, no item “Uma pasta só”. Se o caminho veio depois do comando, use-o.
2. **Projeto** — se for a pasta de um projeto, **projeto-sdd**, seção 5.
3. **Planejar e executar** — **organizar-computador**, passos 2 a 6.
4. **Conferir** — **organizar-computador**, passo 7, com **revisar-entrega** se disponível.

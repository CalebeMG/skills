---
name: retomar
description: >-
  Use quando o usuário digitar /retomar ou disser "continua", "onde paramos?", "retoma o projeto": lê a memória e os arquivos do projeto, confere o estado atual e diz a fase, o andamento e o próximo passo.
metadata:
  requer: "memoria-do-projeto"
  opcional: "projeto-sdd"
---

# Retomar

> Versão 3.2 · 2026-12-14 · Fonte: github.com/CalebeMG/skills

Este fluxo só encadeia skills. As regras ficam nelas e não se repetem aqui. Se uma skill citada não estiver disponível, diga isso e peça o texto dela antes de seguir.

1. **Retomar** — **memoria-do-projeto**, seção “Retomar”: encontre e leia os arquivos, confira o estado atual e responda em até quatro linhas.
2. **Continuar** — se foi pedido continuar, siga a próxima tarefa autorizada com a skill que a cobre, em geral **projeto-sdd**. Se a consulta era só de estado, pare no resumo.

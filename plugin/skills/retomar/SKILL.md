---
name: retomar
description: >-
  Use quando o usuário digitar /retomar ou disser "continua", "onde paramos?", "retoma o projeto": lê a memória e os arquivos do projeto, confere o estado atual e diz a fase, o andamento e o próximo passo.
---

# Retomar

> Versão 2.2 · 2026-12-12

Volte ao trabalho de onde ele parou, sem o usuário precisar reexplicar nada.

## Passo a passo

1. **Encontre os arquivos**: procure `MEMORIA.md`, `CONTEXTO.md`, `SPEC.md`, `PLANO.md` e `TAREFAS.md` na pasta do projeto, nos arquivos do projeto ou na conversa. Se houver uma pasta `specs/`, veja qual frente está em andamento.
2. **Leia na ordem**: MEMORIA → CONTEXTO → SPEC → PLANO → TAREFAS.
3. **Confira o estado atual**: compare o que a memória diz com o que existe agora (arquivos, tarefas marcadas, últimas mudanças). Distinga requisitos aprovados de resultados observados. Se houver divergência, identifique a fonte adequada a cada informação. Avise o usuário e, se a solicitação incluir escrita, corrija a memória, seguindo a skill **memoria-do-projeto**.
4. **Responda em até 4 linhas**:
   - **Projeto:** o que é, em uma frase;
   - **Fase:** especificar, planejar, tarefas, executar ou revisar;
   - **Andamento:** tarefas concluídas sobre o total, se houver TAREFAS.md;
   - **Próximo passo:** a primeira ação, citando a tarefa.
5. Se foi pedido continuar, prossiga na próxima ação autorizada. Se a consulta era só de estado, encerre com o resumo.

## Se não houver memória

Diga isso numa linha e ofereça duas saídas: criar a memória a partir do que existe na pasta (skill **memoria-do-projeto**) ou iniciar um projeto com objetivo, critérios e tarefas.

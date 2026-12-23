---
name: memoria-do-projeto
description: >-
  Use para salvar ou retomar o estado de um projeto e preparar um handoff de continuidade ou de revisão independente para outra IA.
---

# Memória do projeto

> Versão 2.4 · 2026-12-23 · Fonte: github.com/CalebeMG/skills

**Use a memória que já existe.** Se o ambiente ou o projeto já tem memória própria, registro de decisões ou histórico, leia e atualize esses, no formato deles. Só crie um `MEMORIA.md` se não houver nenhum registro ou se a pessoa pedir o arquivo.

## 1. Retomar

Procure `MEMORIA.md`, `CONTEXTO.md`, `SPEC.md`, `PLANO.md` e `TAREFAS.md` na pasta, nos arquivos do projeto ou na conversa, e leia nessa ordem. Se houver uma pasta `specs/`, veja qual frente está em andamento. Confira as fontes atuais e responda no idioma do usuário em até quatro linhas: o projeto em uma frase, a fase, o andamento (tarefas concluídas sobre o total, se houver uma lista) e o próximo passo, citando a tarefa. Se o pedido for continuar, avance no escopo autorizado. Em uma consulta de estado ou transferência, preserve os arquivos.

- Use o pedido vigente para identificar a intenção e a especificação aprovada para os requisitos. Se uma alteração ainda não consta nela, sinalize a diferença.
- Confira resultados nos dados originais, implementação em código e testes, progresso nas tarefas e respectivas evidências. Consulte o histórico para mudanças anteriores.
- Se houver conflito, identifique as versões e separe o esperado do observado. Um teste que falha não redefine o requisito. Avise a divergência e corrija a memória só se o pedido incluir escrita. Pergunte apenas se a divergência impedir uma decisão importante.
- Sem memória, diga isso numa linha e ofereça criá-la a partir do que existe na pasta ou iniciar o projeto com objetivo, critérios e tarefas.

## 2. Como atualizar

Atualize na hora quando solicitado, sem esperar um marco, ou, com autorização, ao mudar uma decisão, concluir uma etapa ou encerrar uma sessão longa. Agrupe detalhes menores. Se o projeto ainda não tiver memória, ofereça criá-la quando houver perspectiva de retomada.

1. Confira fatos nas fontes, reabrindo os arquivos e revendo a conversa. Marque como *(não verificado)* o que não conseguir conferir. Atribua relatos a quem os forneceu. Marque premissas assumidas, hipóteses em teste e recomendações pendentes quando isso afetar o próximo passo.
2. Registre uma escolha como decisão apenas se tomada ou aprovada, com autor e motivo. Uma sugestão sem resposta permanece proposta. Aproveite o briefing já confirmado.
3. Reescreva estado, pendências e próximo passo juntos. Preserve tentativas úteis e resuma o histórico após cinco sessões. Mantenha até cerca de 150 linhas, data, sessão, revisão consultada quando conhecida e um texto curto para retomar. Aponte os arquivos em vez de duplicar conteúdo. Exclua segredos e dados pessoais sensíveis.
4. Antes de salvar, releia a versão atual e preserve alterações concorrentes. Pare em caso de conflito. Sem escrita, entregue Markdown completo para copiar. Se o original existir mas não estiver acessível, forneça só o acréscimo até obtê-lo. Informe em uma linha o que foi salvo ou o que precisa ser levado à próxima conversa.

## 3. Handoff para outra IA

Entregue um bloco copiável no pedido de transferência. Use somente informações necessárias e autorizadas, com referências acessíveis ao destinatário. Se faltar acesso, indique o anexo necessário. Não presuma que a outra IA vê a conversa ou os arquivos. Só crie um arquivo separado se solicitado.

- **Continuidade.** Inclua objetivo, critérios de conclusão, estado verificado, arquivos e versões, decisões e motivos, restrições, o que preservar, pendências, premissas e primeira ação. Diferencie tarefas executadas de testes ainda necessários.
- **Revisão independente.** Envie a entrega identificada pela versão, os critérios originais, as restrições e os dados ou passos necessários para verificar. Peça evidências por critério e indicação de limitações. Omita pareceres anteriores, resultado desejado, hipóteses do autor e histórico irrelevante. Não anexe a memória inteira.

## Modelo do MEMORIA.md

Copie este modelo ao criar a memória. Remova as seções que não fizerem sentido para o projeto.

```markdown
# Memória do projeto: <nome do projeto>

> Atualizado em AAAA-MM-DD · sessão N · gerado com a skill memoria-do-projeto

## 🎯 Objetivo
<O resultado que o projeto busca, em 1–3 frases.>

## ✅ Critério de sucesso
<Como saber que ficou bom.>

## 📦 Escopo
- **Dentro:** ...
- **Fora:** ...
- **Para depois:** ...

## 📍 Estado atual
- **Pronto:** ...
- **Em andamento:** ...
- **Próximo passo:** <a primeira coisa a fazer na próxima sessão>

## 🧭 Decisões
- AAAA-MM-DD · <decisão> · porque <motivo> · <usuário | sugestão da IA, aprovada>

## 📌 Premissas, restrições e preferências
- ...

## ❓ Em aberto
- <dúvidas, riscos e problemas sem solução ainda>

## 🚧 Tentativas que não deram certo
- <o que foi tentado> · não funcionou porque <motivo>

## 🗂️ Arquivos e referências
- `<arquivo ou link>`: <para que serve>

## 🕓 Histórico
- Sessão N (AAAA-MM-DD): <o que foi feito, em uma linha>
- Sessões 1–M: <resumo das mais antigas em uma linha>

## ▶️ Para retomar
> Leia este MEMORIA.md inteiro. Estamos trabalhando em <objetivo em uma frase>.
> O próximo passo é <próximo passo>. Confira o estado atual antes de começar e me diga se algo mudou.
```

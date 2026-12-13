---
name: novo-projeto
description: Use quando o usuário digitar /novo-projeto ou pedir para começar um projeto do zero: conduz o fluxo completo do método (entender, pesquisar, especificar, montar a estrutura e criar a memória).
---

# Novo projeto

> Comando do plugin metodo-ia · Versão 1.0 · 2026-12-12

Comece um projeto do jeito certo, do pedido até a estrutura pronta, numa sequência só. Se o usuário escreveu algo depois do comando, use isso como a ideia inicial. Se não escreveu, pergunte qual é a ideia em uma frase.

## Passo a passo

1. **Entender**: siga a skill **entender-antes-de-fazer** até ter o briefing confirmado (objetivo, critério de sucesso, escopo, abordagem, premissas).
2. **Pesquisar**: se o projeto for criar algo novo, siga a skill **pesquisar-referencias** no passo de desafiar a ideia. Leve as descobertas para o briefing antes de confirmá-lo.
3. **Especificar**: siga a skill **projeto-sdd**. Transforme o briefing na `SPEC.md`, com critérios de aceite verificáveis, e peça o ok.
4. **Escolher o lugar**: pergunte onde criar a pasta. Se o usuário organiza o computador pelo método PARA (skill **organizar-computador**), sugira `01-Projetos/<nome-do-projeto>`. Use um nome em kebab-case, sem acento.
5. **Montar a estrutura** no tamanho certo (pequeno, médio ou grande, conforme a projeto-sdd): `CONTEXTO.md`, `SPEC.md` e, quando fizer sentido, `PLANO.md` e `TAREFAS.md`. Crie as pastas só quando forem usadas.
6. **Criar a memória**: siga a skill **memoria-do-projeto** e crie o `MEMORIA.md` a partir do briefing. Registre as referências escolhidas em "Arquivos e referências".
7. **Ligar a IA ao projeto**: crie o `CLAUDE.md` com `@CONTEXTO.md` e `@MEMORIA.md` e, se o usuário usar outros agentes, o `AGENTS.md` com a instrução equivalente.
8. **Fechar**: mostre a árvore criada, diga em uma frase qual é o próximo passo (normalmente, escrever o PLANO) e pergunte se segue para ele.

## Sem acesso aos arquivos

Em apps de chat, entregue o conteúdo de cada arquivo (CONTEXTO, SPEC, MEMORIA) como arquivos para baixar ou em blocos de código, e diga ao usuário como montar a pasta e quais arquivos colocar nos arquivos do projeto.

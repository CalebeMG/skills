---
name: projeto-sdd
description: >-
  Use para planejar ou executar um projeto autorizado, adotar SDD numa pasta ou consultar o andamento.
---

# Projeto SDD

> Versão 2.4 · 2026-12-13 · Fonte: github.com/CalebeMG/skills · Inspirada no GitHub Spec Kit e no Kiro

Defina o que entregar e como verificar antes de planejar a execução. Se a pessoa apenas consulta o andamento ou avalia uma ideia, responda sem criar nem alterar arquivos.

## 1. Escolha a estrutura mínima

- **Pedido pontual** — responda na conversa. Dispense a estrutura de projeto.
- **Projeto pequeno** — use uma lista na `SPEC.md` com objetivo, critérios e tarefas. Para retomar em outra sessão, guarde decisões e próximo passo em `MEMORIA.md`.
- **Várias frentes ou responsáveis** — separe contexto permanente, plano e tarefas quando tiverem usos distintos. Em projetos grandes, use `specs/001-cadastro/` por frente se isso facilitar o acompanhamento.

Respeite a estrutura existente, inclusive as convenções do código. Crie `docs/`, `referencias/` e `entregas/` só quando tiver conteúdo para elas. Com escrita autorizada, use a pasta indicada ou pergunte onde criar. Ao final, mostre a estrutura realmente criada ou apenas proposta.

## 2. As fases

Reaproveite o que já foi aprovado. Esclareça mudanças de escopo ou risco antes de seguir.

1. **Especifique** objetivo, público, escopo e critérios verificáveis. Pesquise se permitido e útil. Aproveite o briefing existente.
2. **Planeje** a abordagem de menor complexidade que atenda aos critérios. Divida o trabalho em tarefas verificáveis. Em projetos complexos, apresente as etapas, os riscos relevantes e como conferir o resultado. Aguarde aprovação do plano antes de implementar, salvo delegação explícita. A aprovação de uma análise cobre apenas a análise.
3. **Execute e confira** cada entrega. Registre pendências e reaproveite evidências. Ao mudar requisito, parâmetro ou premissa, siga as dependências até as entregas finais. Por exemplo, ao corrigir uma massa, confira os cálculos derivados, gráficos, tabelas e conclusões que a usam. Atualize somente o que estiver autorizado, reabra verificações invalidadas e indique o que ficou pendente. Preserve resultados independentes.

### Rastreabilidade proporcional

Em projetos simples, registre a prova junto da tarefa. Exemplo:

- [x] Importar o arquivo de exemplo — 120 registros lidos, 120 esperados.

Quando houver dependências difíceis de acompanhar ou uma exigência de auditoria, use uma matriz no documento de tarefas. Evite duplicar o mesmo registro em outra lista.

| Requisito | Critério | Tarefa | Evidência | Estado |
|---|---|---|---|---|
| R1 | CA1 | T1 | teste de importação | pendente |

Confira se cada critério tem cobertura e se toda conclusão tem evidência. Para informar progresso, diga a fase, o que foi concluído e o próximo passo. Só apresente percentuais se houver um total conhecido.

## 3. Modelos dos arquivos

Use apenas os modelos necessários. Em projetos pequenos, basta a especificação com a lista de tarefas.

**CONTEXTO.md**
```markdown
# <Nome do projeto>
<O que é, em 2–3 frases.>

- **Para quem:** ...
- **Responsáveis:** ...
- **Ferramentas / tecnologias:** ...
- **Convenções:** <nomes de arquivos, idioma, padrões do projeto>

## Mapa das pastas
- `docs/`: ...
- `referencias/`: ...
- `entregas/`: rascunhos/ e final/
```

**SPEC.md**
```markdown
# Spec: <nome>
> Status: rascunho | aprovada em AAAA-MM-DD

## Objetivo
<O resultado que se quer e por quê.>

## Para quem
<Quem usa ou recebe, e em que situação.>

## Critérios de aceite
- [ ] CA1: <condição verificável. Ex.: "QUANDO o usuário enviar o formulário, o sistema DEVE mostrar a confirmação em até 2 segundos">
- [ ] CA2: ...

## Escopo
- **Dentro:** ...
- **Fora:** ...
- **Para depois:** ...

## Restrições e premissas
- ...
```

**PLANO.md**
```markdown
# Plano: <nome>
> Atende à SPEC aprovada em AAAA-MM-DD

## Abordagem
<Como vamos fazer e por que esta abordagem em vez das alternativas.>

## Etapas
1. <etapa> · atende CA1, CA2
2. ...

## Ferramentas / tecnologias
- ...

## Riscos
- <risco> · <como reduzir>
```

**TAREFAS.md**
```markdown
# Tarefas: <nome>

## 1. <Etapa 1>
- [ ] 1.1 <tarefa pequena e verificável> · CA1
- [ ] 1.2 ...

## 2. <Etapa 2>
- [ ] 2.1 ...
```
Use no máximo dois níveis (1, 1.1). Uma tarefa deve caber numa sessão de trabalho.

## 4. Retomada em qualquer ambiente

Use os documentos acessíveis ou o texto fornecido. Se houver instruções persistentes autorizadas, inclua uma única orientação para consultar contexto e memória, depois os documentos da tarefa. Sem escrita, devolva os documentos em blocos Markdown completos, para o usuário levar à próxima sessão. Sem arquivos, organize o mesmo conteúdo em seções na conversa.

## 5. Adotar o SDD numa pasta existente

1. **Leia antes de propor**: o que tem na pasta, os tipos de arquivo, o que parece rascunho e o que parece final.
2. **Consolide a especificação e o contexto necessário**, a partir do que existe, e pergunte só o que faltar.
3. **Proponha onde cada arquivo vai**, num plano "de → para". Não mova nada antes do ok. Se a skill **organizar-computador** estiver disponível, siga as regras de segurança dela. Sem ela: nunca apague, nunca sobrescreva e registre cada movimentação para poder desfazer.
4. **Em repositórios de código, não mova arquivos de código**: isso quebra imports e o histórico. Preserve a estrutura e ajuste apenas a documentação autorizada.

## 6. Nomes de arquivos

- **Data AAAA-MM-DD no início** onde a ordem no tempo importa (atas, relatórios, versões entregues). Ex.: `2026-12-12-relatorio-testes.pdf`.
- **Sem espaço e sem acento**, com hífen: `relatorio-final.pdf`.
- **Versão no nome** (`-v1`, `-v2`) só fora do Git.
- **Código** segue o padrão da linguagem.

## Regras de bom senso

- **Arquivos servem ao projeto, e não o contrário**: se um arquivo não ajuda ninguém, não crie.
- **Curto é melhor**: cada arquivo deve ser lido em menos de 2 minutos.
- **SPEC é contrato**: nada entra no projeto sem estar nela. Ideia nova vai para "Para depois" ou vira mudança aprovada da SPEC.
- Escreva no **idioma do usuário**.

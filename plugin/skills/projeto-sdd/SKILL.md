---
name: projeto-sdd
description: >-
  Use ao começar um projeto novo, ao adotar SDD numa pasta existente ou quando perguntarem em que fase o projeto está: cria a estrutura spec → plano → tarefas, conduz as fases e mantém os arquivos que fazem a IA entender o projeto na hora.
---

# Projeto SDD

> Versão 2.0 · 2026-12-12 · Fonte: github.com/CalebeMG/skills · Inspirada no GitHub Spec Kit e no Kiro

**SDD (Spec-Driven Development)** significa decidir **o que** e **por quê** antes de **como**, e o **como** antes de **fazer**. Cada fase deixa um arquivo curto. Esses arquivos fazem qualquer pessoa ou IA entender o projeto em segundos: o que é, em que fase está e onde fica cada coisa.

Funciona para qualquer projeto: código, faculdade, competição, vídeo, estudo, evento, planejamento.

## Quando usar

- **Projeto novo**: "cria um projeto", "/novo-projeto", ou quando uma ideia vira trabalho de mais de uma sessão.
- **Pasta existente**: "organiza este projeto no padrão SDD".
- **Andamento**: "em que fase estamos?", "o que falta?".

## 1. A estrutura

```
nome-do-projeto/
├── CONTEXTO.md      ← o que é o projeto (muda pouco)
├── SPEC.md          ← o quê e por quê, com critérios de aceite
├── PLANO.md         ← como vamos fazer
├── TAREFAS.md       ← checklist do que fazer
├── MEMORIA.md       ← estado atual e decisões (skill memoria-do-projeto)
├── docs/            ← documentos de apoio produzidos no projeto
├── referencias/     ← material de terceiros: artigos, normas, exemplos, pesquisas
└── entregas/
    ├── rascunhos/   ← versões em andamento
    └── final/       ← só o que foi aprovado e entregue
```

**Em projetos de código**, acrescente as pastas do padrão da linguagem (`src/`, `tests/` etc.) e mantenha o `README.md` público, se houver. O `CONTEXTO.md` é para quem trabalha no projeto, pessoas e IAs.

**Escale pelo tamanho:**
- **Projeto pequeno** (poucos dias, uma pessoa): só `SPEC.md` (com uma seção de tarefas no fim) e `MEMORIA.md`. Crie as pastas só quando precisar delas.
- **Projeto médio**: a estrutura completa acima.
- **Projeto grande** (várias funcionalidades ou frentes): a `SPEC.md` da raiz vira a **visão geral**, e cada frente ganha a própria pasta:
  ```
  specs/
  ├── 001-cadastro/
  │   ├── SPEC.md
  │   ├── PLANO.md
  │   └── TAREFAS.md
  └── 002-pagamentos/
  ```
  Numere na ordem em que as frentes começam.

**Não crie pastas vazias "por garantia".** Crie cada uma quando o primeiro arquivo dela existir.

## 2. As fases

Siga as fases em ordem. Reutilize aprovações e resultados válidos. Peça novo ok apenas diante de mudança relevante de escopo, risco ou exigência explícita.

1. **Especificar → `SPEC.md`**: objetivo, público, critérios de aceite e escopo. Caso faltem decisões essenciais, esclareça e pesquise uma vez se permitido e útil. Converta o briefing existente sem repetir a entrevista.
2. **Planejar → `PLANO.md`**: a abordagem e por que ela foi escolhida, as etapas, as ferramentas ou tecnologias, os riscos. O plano precisa atender a todos os critérios de aceite da SPEC.
3. **Quebrar em tarefas → `TAREFAS.md`**: tarefas pequenas e verificáveis, cada uma ligada à etapa do plano e ao critério que ela atende.
4. **Executar**: uma tarefa por vez. Marque o que terminou e atualize a memória nos marcos.
5. **Revisar**: compare o resultado com **cada critério de aceite** da SPEC. O que não passou vira tarefa nova. Mova para `entregas/final/` só o que foi aprovado. Se a skill **revisar-entrega** estiver disponível, siga-a. Depois, se a **licoes-aprendidas** estiver disponível, faça a retrospectiva.

**Documentos vivos**: se algo mudar no meio do caminho, atualize primeiro a `SPEC.md`, depois o `PLANO.md` e por fim as `TAREFAS.md`. Nunca deixe uma tarefa sem relação com a SPEC.

**Rastreabilidade** — mantenha no próprio documento de tarefas (na SPEC em projetos pequenos) uma linha por vínculo.

| Requisito | Critério | Tarefa | Evidência | Estado |
|---|---|---|---|---|
| R1 | CA1 | T1 | teste de importação | pendente |

Antes de fechar, procure requisitos sem critérios, critérios sem tarefas, tarefas sem justificativa e conclusões sem evidência. Ao mudar um requisito, liste dependências, entregas, testes e documentos afetados. Reabra só as verificações invalidadas e teste regressões.
**Para dizer em que fase o projeto está**, leia SPEC, PLANO, TAREFAS e MEMORIA e responda em 3 linhas: fase atual, percentual de tarefas concluídas e próximo passo.

## 3. Modelos dos arquivos

Use estes modelos. Remova o que não fizer sentido para o projeto e mantenha cada arquivo curto.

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
2. **Monte CONTEXTO e SPEC com o usuário**, a partir do que existe, e pergunte só o que faltar.
3. **Proponha onde cada arquivo vai**, num plano "de → para". Não mova nada antes do ok. Se a skill **organizar-computador** estiver disponível, siga as regras de segurança dela. Sem ela: nunca apague, nunca sobrescreva e registre cada movimentação para poder desfazer.
4. **Em repositórios de código, não mova arquivos de código**: isso quebra imports e o histórico. Só crie os arquivos SDD e organize docs e referências.

## 6. Nomes de arquivos

- **Data AAAA-MM-DD no início** onde a ordem no tempo importa (atas, relatórios, versões entregues). Ex.: `2026-12-12-relatorio-testes.pdf`.
- **Sem espaço e sem acento**, com hífen: `relatorio-final.pdf`.
- **Versão no nome** (`-v1`, `-v2`) só fora do Git.
- **Código** segue o padrão da linguagem.
- Pasta com mais de ~50 arquivos ganha subpastas.

## Regras de bom senso

- **Arquivos servem ao projeto, e não o contrário**: se um arquivo não ajuda ninguém, não crie.
- **Curto é melhor**: cada arquivo deve ser lido em menos de 2 minutos.
- **SPEC é contrato**: nada entra no projeto sem estar nela. Ideia nova vai para "Para depois" ou vira mudança aprovada da SPEC.
- Escreva no **idioma do usuário**.

Reutilize etapas já concluídas e válidas. Sem uma ferramenta necessária, entregue a parte possível e identifique o que ficou sem verificação. Respeite o escopo autorizado.

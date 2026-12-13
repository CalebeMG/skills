# 🧠 metodo-ia · v1.0.4

Um método completo para trabalhar com IA em qualquer projeto: código, faculdade, competição, vídeo, estudo, planejamento.

```
perguntar → pesquisar → especificar → organizar → lembrar → revisar → aprender
```

## 🧩 O que vem no plugin

### Skills (a IA usa sozinha quando fazem sentido, ou você chama pelo nome)

| Skill | O que faz |
|---|---|
| `entender-antes-de-fazer` | Faz perguntas até ter ~95% de confiança, foca no resultado e confirma um briefing antes de executar. |
| `pesquisar-referencias` | Antes de criar algo novo, pesquisa o que já existe e sugere o que aproveitar. |
| `projeto-sdd` | Estrutura o projeto com CONTEXTO, SPEC (critérios de aceite), PLANO, TAREFAS e MEMORIA. |
| `organizar-computador` | Organiza pastas pelo método PARA, com plano aprovado, sem apagar nem sobrescrever e com registro para desfazer. |
| `memoria-do-projeto` | Mantém o MEMORIA.md para retomar o trabalho em qualquer sessão. |
| `revisar-entrega` | Confere cada critério com evidência antes de dizer "pronto". |
| `licoes-aprendidas` | Retrospectiva e propostas de melhoria nas próprias skills. |
| `criar-skill` | Cria skills novas no padrão da coleção. |

### Comandos

| Comando | O que faz |
|---|---|
| `/novo-projeto` | Fluxo completo: perguntar → pesquisar → SPEC → estrutura → memória. |
| `/retomar` | Lê a memória e diz a fase, o andamento e o próximo passo. |
| `/salvar-memoria` | Atualiza o MEMORIA.md na hora. |
| `/organizar-pasta` | Organiza uma pasta específica com o processo seguro. |

Todas as skills também funcionam como comando. Ex.: `/revisar-entrega`, `/licoes-aprendidas`, `/criar-skill`.

### Agente

- **revisor**: revisor independente que confere a entrega contra a SPEC sem ver o histórico da conversa. É usado pela `revisar-entrega` em entregas importantes.

## ⚙️ Como instalar

- **Claude Code**: `/plugin marketplace add CalebeMG/skills` e depois `/plugin install metodo-ia@calebemg-skills`.
- **App desktop do Claude**: em **Plugins → Add marketplace**, informe `CalebeMG/skills` e instale o **metodo-ia**.
- **Arquivo `.plugin`**: abra numa conversa do Claude e aceite a instalação pelo botão do cartão.

Para usar as skills sem o plugin (Cursor, Codex, ChatGPT, Gemini), veja os guias em `extras/` no repositório.

## 🔄 Versão

1.0.4 · 2026-12-12 · Licença CC BY-NC-SA 4.0 (sem uso comercial) · Fonte: github.com/CalebeMG/skills. As skills são copiadas de `skills/` pelo script `scripts/montar-plugin.sh`. Edite sempre na fonte, nunca na cópia dentro de `plugin/`.

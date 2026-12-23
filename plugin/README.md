# Método IA

Um método completo para trabalhar com IA em qualquer projeto: código, faculdade, competição, vídeo, estudo, planejamento.

```
perguntar → pesquisar → especificar → organizar → lembrar → revisar → aprender
```

O guia geral ([INSTRUCOES.md](INSTRUCOES.md)) é carregado automaticamente no início de cada sessão do Claude Code por um hook (`hooks/hooks.json`). Não é preciso colá-lo. Esse guia substitui a antiga skill `coordenar-trabalho`.

## 🧩 O que vem no plugin

### Skills (a IA usa sozinha quando fazem sentido, ou você chama pelo nome)

| Skill | O que faz |
|---|---|
| `diagnosticar-problema` | Investiga falhas e regressões. |
| `entender-antes-de-fazer` | Esclarece apenas decisões relevantes. |
| `pesquisar-referencias` | Pesquisa quando solicitado ou quando isso puder mudar a decisão. |
| `projeto-sdd` | Organiza as tarefas e os critérios com o detalhamento necessário. |
| `organizar-computador` | Organiza pastas pelo método PARA, com plano aprovado, sem apagar nem sobrescrever e com registro para desfazer. |
| `memoria-do-projeto` | Mantém o MEMORIA.md e prepara transferências de continuidade ou revisão independente. |
| `revisar-entrega` | Confere cada critério com evidência antes de dizer "pronto". |
| `testar-hipotese` | Verifica com dados se uma ideia funciona, com critério fixado antes do resultado. |
| `licoes-aprendidas` | Retrospectiva e propostas de melhoria nas próprias skills. |
| `criar-skill` | Cria skills novas no padrão da coleção. |

### Comandos

| Comando | O que faz |
|---|---|
| `/metodo-ia:novo-projeto` | Fluxo completo: perguntar → pesquisar → SPEC → estrutura → memória. |
| `/metodo-ia:retomar` | Lê a memória e diz a fase, o andamento e o próximo passo. |
| `/metodo-ia:salvar-memoria` | Atualiza o MEMORIA.md na hora. |
| `/metodo-ia:organizar-pasta` | Organiza uma pasta específica com o processo seguro. |

Todas as skills também funcionam como comando, sempre com o prefixo do plugin. Ex.: `/metodo-ia:revisar-entrega`, `/metodo-ia:licoes-aprendidas`, `/metodo-ia:criar-skill`. Não é preciso digitar nada disso: a IA usa as skills quando fazem sentido.

### Agente

- **revisor**: revisor independente que confere a entrega contra a SPEC sem ver o histórico da conversa. Pode ser usado em entregas importantes quando disponível e autorizado.

## ⚙️ Como instalar

- **Claude Code**: `/plugin marketplace add CalebeMG/skills`. Depois, `/plugin install metodo-ia@calebemg-skills` instala para todos os seus projetos; `/plugin install metodo-ia` abre a tela em que dá para escolher só este repositório (local) ou todos os colaboradores (projeto). Para receber versões novas, ligue a atualização automática do marketplace em `/plugin` → **Marketplaces**, ou rode `claude plugin update metodo-ia@calebemg-skills`.
- **App desktop do Claude**: em **Plugins → Add marketplace**, informe `CalebeMG/skills` e instale o **metodo-ia**.
- **Arquivo `.plugin`**: abra numa conversa do Claude e aceite a instalação pelo botão do cartão.

Para usar as skills sem o plugin (Cursor, Codex, ChatGPT, Gemini), consulte o README da raiz ou use INSTRUCOES.md como texto.

## 🔄 Versão

Consulte a versão em `.claude-plugin/plugin.json`. Licenças sem uso comercial: CC BY-NC-SA 4.0 para o conteúdo e PolyForm Noncommercial 1.0.0 para o código (veja `LICENSE`) · Fonte: github.com/CalebeMG/skills. As skills são copiadas de `skills/` e `fluxos/` pelo script `scripts/montar-plugin.sh`. Edite sempre na fonte, nunca na cópia dentro de `plugin/`.

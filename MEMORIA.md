# Memória do projeto: coleção de skills + plugin metodo-ia

> Atualizado em 2026-12-12 · sessão 1 · gerado com a skill memoria-do-projeto

## 🎯 Objetivo
Montar uma coleção de skills que melhora qualquer trabalho com IA (perguntar → pesquisar → especificar → organizar → lembrar → revisar → aprender, mais a fábrica de skills) e juntá-las no plugin `metodo-ia`, para uso próprio e para distribuir a amigos.

## ✅ Critério de sucesso
Numa pasta qualquer, uma IA entende em segundos o que é o projeto, em que fase está e onde está cada coisa; o usuário acha arquivos no computador sem buscar; amigos instalam a partir do zip em Claude, ChatGPT, Gemini, Cursor ou Codex.

## 📦 Escopo
- **Dentro:** 8 skills (só em português), plugin para Claude/Claude Code, versões para colar (ChatGPT/Gemini), LEIAME, zip por versão.
- **Fora:** sincronização automática repositório ↔ conta do Claude.
- **Para depois:** zip para os amigos (só quando o usuário pedir).

## 📍 Estado atual
- **Pronto:** as 8 skills em PT (v1.0): entender-antes-de-fazer, pesquisar-referencias, memoria-do-projeto (com guia e versão para colar), projeto-sdd, organizar-computador, revisar-entrega, licoes-aprendidas e criar-skill.
- **Também pronto:** plugin metodo-ia v1.0.0 (8 skills + 4 comandos + agente revisor), validado com `claude plugin validate`; montado por scripts/montar-plugin.sh.
- **Em andamento:** nada.
- **Teste na Downloads (2026-12-12):** 1.250 de 1.330 arquivos soltos organizados dentro da própria Downloads (PARA), 0 apagados, 0 sobrescritos; ficaram 29 sensíveis, 50 recentes e 1 falso duplicado; registro e desfazer.ps1 em Downloads/_registro-organizacao.
- **Lições do teste aplicadas:** organizar-computador v1.1 (inventário pelo nível de cima, lixo `~$`/.tmp, classificação pelo conteúdo já na primeira rodada, com o nome só como pista, jeito padrão de executar com plano.tsv + log.tsv, conferência final); plugin v1.0.4 (exemplos neutros; só português; CC BY-NC-SA 4.0).
- **Próximo passo:** nenhum pendente. Quando o usuário pedir: gerar o zip para os amigos; criar novas skills com a criar-skill.

## 🧭 Decisões
- 2026-12-12 · Coleção só em português, sem traduções; README com um parágrafo em inglês · as skills mandam responder no idioma do usuário, e manter duas versões dobraria a manutenção · usuário
- 2026-12-12 · Distribuição por zip direto aos amigos, com versão no topo dos arquivos · escolha do usuário · usuário
- 2026-12-12 · Duas camadas: PARA no computador + SDD dentro de cada projeto · SDD não serve para Downloads/documentos pessoais · sugestão da IA, aprovada
- 2026-12-12 · Projeto SDD com SPEC.md, PLANO.md, TAREFAS.md, MEMORIA.md na raiz + docs/, referencias/, entregas/ (rascunhos/, final/); CONTEXTO.md para conhecimento permanente; specs/NNN-nome/ quando o projeto crescer · inspirado em Spec Kit e Kiro · sugestão da IA, aprovada
- 2026-12-12 · Nomes: AAAA-MM-DD onde a ordem no tempo importa; sem espaço/acento, com hífen; prefixo numérico nas pastas principais; v1/v2 só fora do Git; código segue o padrão da linguagem · usuário (exceções sugeridas pela IA)
- 2026-12-12 · Reorganizar com segurança: plano "de → para" aprovado, nunca apagar (_revisar/), nunca sobrescrever (-2, -3), registro .md + script para desfazer, sensíveis só com pergunta · usuário + referências pesquisadas
- 2026-12-12 · Plugin leva cópias das skills; a fonte oficial é skills/ e um script monta o plugin · sugestão da IA, aprovada
- 2026-12-12 · Adicionar revisar-entrega, licoes-aprendidas e criar-skill · fecham o ciclo (conferir e aprender) e padronizam skills novas · sugestão da IA, aprovada
- 2026-12-12 · criar-skill é uma camada fina sobre a skill-creator da Anthropic, só com o padrão da coleção · a skill-creator já resolve escrita e testes · sugestão da IA, aprovada
- 2026-12-12 · Nome do plugin: metodo-ia · escolha do usuário · usuário
- 2026-12-12 · Comandos sem duplicar skills: /novo-projeto, /retomar, /salvar-memoria, /organizar-pasta + agente revisor; as demais skills já viram comandos · sugestão da IA, aprovada
- 2026-12-12 · Aplicar as 4 lições do teste na organizar-computador (v1.1); não fazer a segunda rodada na Downloads agora · usuário
- 2026-12-12 · Classificar pelo conteúdo na rodada principal, não numa segunda rodada opcional · o nome engana · usuário
- 2026-12-12 · Juntar o histórico num único commit e publicar o repositório · usuário
- 2026-12-12 · Licença sem uso comercial: CC BY-NC-SA 4.0 para conteúdo, PolyForm Noncommercial 1.0.0 para código; aplicada aos repositórios pessoais e ao EDF (com o acordo do Rodrigo) · usuário
- 2026-12-12 · Repositório vira marketplace de plugins; a pasta `plugin/` fica completa no repositório, montada pelo script a partir de `skills/` · instalar pelo link do repo · usuário
- 2026-12-12 · Aplicar no computador do usuário começando por uma pasta de teste · usuário

## 📌 Premissas, restrições e preferências
- O usuário prefere ser muito questionado antes de executar (usar entender-antes-de-fazer).
- Amigos usam Claude, ChatGPT, Gemini, Cursor, Codex e Copilot.
- Repositório público: CalebeMG/skills (CC BY-NC-SA 4.0, sem uso comercial). Histórico juntado num commit inicial antes de publicar.

## ❓ Em aberto
- Triagem da 00-Entrada da Downloads (696 arquivos) e das 74 pastas: o usuário decidiu não fazer agora.

## 🚧 Tentativas que não deram certo
- Inventário recursivo da Downloads (find/du) no Windows · passou de 170 s e travou; listar só o nível de cima com device_list_dir resolveu.
- Criar o repositório pela sessão · o token do GitHub era inválido e não há ferramenta para criar repo; o usuário criou e a integração do GitHub foi conectada.

## 🗂️ Arquivos e referências
- `skills/`: fonte oficial de cada skill
- `extras/`: guias de instalação e versões para colar
- `scripts/empacotar-memoria.sh`: gera o zip da memoria-do-projeto
- `plugin/` + `scripts/montar-plugin.sh`: o plugin completo (as skills são copiadas de `skills/` pelo script) e o `.plugin` em `dist/`
- `.claude-plugin/marketplace.json`: torna o repositório um marketplace (`/plugin marketplace add CalebeMG/skills`)
- Referências: GitHub Spec Kit (github.github.com/spec-kit), Kiro specs (kiro.dev/docs/specs), cc-sdd (github.com/gotalab/cc-sdd), skills file-organizer (ComposioHQ/awesome-claude-skills), Cline Memory Bank, skills de handoff, obra/superpowers brainstorming e verification-before-completion, mattpocock grill-me, skills de self-improvement (pskoett, jdrhyne), anthropics/skills skill-creator

## 🕓 Histórico
- Sessão 1 (2026-12-12): criadas as 8 skills (PT); repositório organizado; plugin metodo-ia v1.0.0 montado e validado; teste de organização na Downloads concluído.

## ▶️ Para retomar
> Leia este MEMORIA.md inteiro. A coleção de 8 skills e o plugin metodo-ia estão prontos e publicados. Pergunte ao usuário o que ele quer fazer agora (nova skill, zip para os amigos, ajustes).

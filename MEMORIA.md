# Memória do projeto: coleção de skills + plugin metodo-ia

> Atualizado em 2026-12-13 · sessão 5 · base verificada em f23c9db

## 🎯 Objetivo
Montar uma coleção de skills que melhora qualquer trabalho com IA (perguntar → pesquisar → especificar → organizar → lembrar → revisar → aprender, mais a fábrica de skills) e juntá-las no plugin `metodo-ia`, para uso próprio e para distribuir a amigos.

## ✅ Critério de sucesso
Numa pasta qualquer, uma IA entende em segundos o que é o projeto, em que fase está e onde está cada coisa; o usuário acha arquivos no computador sem buscar; amigos instalam a partir do zip em Claude, ChatGPT, Gemini, Cursor ou Codex.

## Estado atual

- A coleção é independente da plataforma por solicitação do usuário. O plugin é opcional. O README descreve os modos de uso.
- A coordenação está em `INSTRUCOES.md`. As fontes específicas ficam em `skills/` e `fluxos/`. A versão da distribuição vem de `VERSION`. Histórico em CHANGELOG.md.
- Na preparação da 1.4.0, orientação e exemplos juntos ajudaram a descobrir a rotina de uso no caso da planilha. Resultado exploratório em texto. Conferir a aplicação em tarefas reais antes de ampliar as regras.
- Teste histórico em Downloads (2026-12-12): 1.250 de 1.330 arquivos soltos organizados. Esse teste precede o utilitário atual.

## 🧭 Decisões
- 2026-12-13 · Distinguir uma sugestão de um pedido de execução e limitar novas rodadas ao que pode mudar a decisão. Manter as nove skills e os quatro fluxos. · usuário
- 2026-12-12 · A transferência entre IAs usa a memória existente com duas modalidades, continuidade e revisão independente. Sem novas skills ou dependências. · proposta aprovada
- 2026-12-12 · Simplificar o método e só adicionar etapas com benefício concreto. A matriz é opcional e o guia substitui a skill coordenadora. · usuário
- 2026-12-12 · Coleção só em português, sem traduções; README com um parágrafo em inglês · as skills mandam responder no idioma do usuário, e manter duas versões dobraria a manutenção · usuário
- 2026-12-12 · Distribuição por zip direto aos amigos, com versão no topo dos arquivos · escolha do usuário · usuário
- 2026-12-12 · Duas camadas: PARA no computador + SDD dentro de cada projeto · SDD não serve para Downloads/documentos pessoais · sugestão da IA, aprovada
- 2026-12-12 · Projeto SDD com SPEC.md, PLANO.md, TAREFAS.md, MEMORIA.md na raiz + docs/, referencias/, entregas/ (rascunhos/, final/); CONTEXTO.md para conhecimento permanente; specs/NNN-nome/ quando o projeto crescer · inspirado em Spec Kit e Kiro · sugestão da IA, aprovada
- 2026-12-12 · Nomes: AAAA-MM-DD onde a ordem no tempo importa; sem espaço/acento, com hífen; prefixo numérico nas pastas principais; v1/v2 só fora do Git; código segue o padrão da linguagem · usuário (exceções sugeridas pela IA)
- 2026-12-12 · Reorganizar com segurança: plano "de → para" aprovado, nunca apagar (_revisar/), nunca sobrescrever (-2, -3), registro .md + script para desfazer, sensíveis só com pergunta · usuário + referências pesquisadas
- 2026-12-12 · Plugin leva cópias das skills; a fonte oficial é skills/ e um script monta o plugin · sugestão da IA, aprovada
- 2026-12-12 · Adicionar revisar-entrega, licoes-aprendidas e criar-skill · fecham o ciclo (conferir e aprender) e padronizam skills novas · sugestão da IA, aprovada
- 2026-12-12 · Decisão anterior, substituída pelo uso agnóstico: criar-skill era uma camada fina sobre a skill-creator da Anthropic, só com o padrão da coleção · a skill-creator já resolve escrita e testes · sugestão da IA, aprovada
- 2026-12-12 · Nome do plugin: metodo-ia · escolha do usuário · usuário
- 2026-12-12 · Comandos sem duplicar skills: /novo-projeto, /retomar, /salvar-memoria, /organizar-pasta + agente revisor; as demais skills já viram comandos · sugestão da IA, aprovada
- 2026-12-12 · Aplicar as 4 lições do teste na organizar-computador (v1.1); não fazer a segunda rodada na Downloads agora · usuário
- 2026-12-12 · Classificar pelo conteúdo na rodada principal, não numa segunda rodada opcional · o nome engana · usuário
- 2026-12-12 · Juntar o histórico num único commit e publicar o repositório · usuário
- 2026-12-12 · Licença sem uso comercial: CC BY-NC-SA 4.0 para conteúdo, PolyForm Noncommercial 1.0.0 para código; aplicada aos repositórios pessoais e ao EDF (com o acordo do Rodrigo) · usuário
- 2026-12-12 · Repositório vira marketplace de plugins; a pasta `plugin/` fica completa no repositório, montada pelo script a partir de `skills/` · instalar pelo link do repo · usuário
- 2026-12-12 · Aplicar no computador do usuário começando por uma pasta de teste · usuário

## 📌 Premissas, restrições e preferências
- O usuário valoriza perguntas em projetos complexos. Ajuste a profundidade ao pedido.
- Amigos usam Claude, ChatGPT, Gemini, Cursor, Codex e Copilot.
- Repositório público: CalebeMG/skills (CC BY-NC-SA 4.0, sem uso comercial). Histórico juntado num commit inicial antes de publicar.

## ❓ Em aberto
- Triagem da 00-Entrada da Downloads (696 arquivos) e das 74 pastas: o usuário decidiu não fazer agora.

## 🚧 Tentativas que não deram certo
- Inventário recursivo da Downloads (find/du) no Windows · passou de 170 s e travou; listar só o nível de cima com device_list_dir resolveu.
- Criar o repositório pela sessão · o token do GitHub era inválido e não há ferramenta para criar repo; o usuário criou e a integração do GitHub foi conectada.

## Para retomar

Leia o README e o histórico de alterações. Confira a revisão atual antes de trabalhar. Preserve a possibilidade de uso só com texto e valide a coleção após mudanças.

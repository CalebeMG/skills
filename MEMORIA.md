# Memória do projeto: coleção de skills + plugin metodo-ia

> Atualizado em 2026-12-14 · versão pública, só sobre o produto. A memória de desenvolvimento, com contexto pessoal, fica fora deste repositório.

## 🎯 Objetivo
Montar uma coleção de skills que melhora qualquer trabalho com IA (perguntar → pesquisar → especificar → organizar → lembrar → revisar → aprender, mais a fábrica de skills) e juntá-las no plugin `metodo-ia`, para quem quiser usar.

## ✅ Critério de sucesso
Numa pasta qualquer, uma IA entende em segundos o que é o projeto, em que fase está e onde está cada coisa; a pessoa acha os arquivos sem buscar; quem recebe o pacote instala sozinho em Claude, ChatGPT, Gemini, Cursor, Codex ou Copilot.

## Estado atual

- A coleção é independente da plataforma. O plugin é opcional. O README descreve os modos de uso.
- A coordenação está em `INSTRUCOES.md`. As fontes específicas ficam em `skills/` e `fluxos/`. A versão da distribuição vem de `VERSION`. Histórico em CHANGELOG.md.
- Na preparação da 1.4.0, orientação e exemplos juntos ajudaram a descobrir a rotina de uso no caso da planilha. Resultado exploratório em texto. Conferir a aplicação em tarefas reais antes de ampliar as regras.

## 🧭 Decisões
- 2026-12-13 · Distinguir uma sugestão de um pedido de execução e limitar novas rodadas ao que pode mudar a decisão. Manter as nove skills e os quatro fluxos.
- 2026-12-12 · A transferência entre IAs usa a memória existente com duas modalidades, continuidade e revisão independente. Sem novas skills ou dependências.
- 2026-12-12 · Simplificar o método e só adicionar etapas com benefício concreto. A matriz é opcional e o guia substitui a skill coordenadora.
- 2026-12-12 · Coleção só em português, sem traduções; README com um parágrafo em inglês · as skills mandam responder no idioma do usuário, e manter duas versões dobraria a manutenção.
- 2026-12-12 · Distribuição também por zip, com a versão no topo dos arquivos.
- 2026-12-12 · Duas camadas: PARA no computador + SDD dentro de cada projeto · SDD não serve para pastas de entrada e documentos pessoais.
- 2026-12-12 · Projeto SDD com SPEC.md, PLANO.md, TAREFAS.md, MEMORIA.md na raiz + docs/, referencias/, entregas/ (rascunhos/, final/); CONTEXTO.md para conhecimento permanente; specs/NNN-nome/ quando o projeto crescer · inspirado em Spec Kit e Kiro.
- 2026-12-12 · Nomes: AAAA-MM-DD onde a ordem no tempo importa; sem espaço/acento, com hífen; prefixo numérico nas pastas principais; v1/v2 só fora do Git; código segue o padrão da linguagem.
- 2026-12-12 · Reorganizar com segurança: plano "de → para" aprovado, nunca apagar (_revisar/), nunca sobrescrever (-2, -3), registro para desfazer, arquivos sensíveis só com pergunta.
- 2026-12-12 · O plugin leva cópias das skills; a fonte oficial é skills/ e um script monta o plugin.
- 2026-12-12 · Adicionar revisar-entrega, licoes-aprendidas e criar-skill · fecham o ciclo (conferir e aprender) e padronizam skills novas.
- 2026-12-12 · criar-skill é independente de plataforma (substituiu a versão que dependia de uma ferramenta específica).
- 2026-12-12 · Nome do plugin: metodo-ia.
- 2026-12-12 · Comandos sem duplicar skills: novo-projeto, retomar, salvar-memoria, organizar-pasta + agente revisor; as demais skills já viram comandos.
- 2026-12-12 · organizar-computador classifica pelo conteúdo na rodada principal, não numa segunda rodada opcional · o nome engana.
- 2026-12-12 · Licença sem uso comercial; ver LICENSE.
- 2026-12-12 · O repositório é um marketplace de plugins; a pasta `plugin/` fica completa no repositório, montada pelo script a partir de `skills/` e `fluxos/`.

## 📌 Premissas e restrições
- Ajuste a profundidade das perguntas ao pedido; em projetos complexos, perguntas ajudam.
- O público usa Claude, ChatGPT, Gemini, Cursor, Codex e Copilot.
- Repositório público: não guarde aqui dados pessoais, memória de desenvolvimento nem registros privados.

## Para retomar

Leia o README e o histórico de alterações. Confira a revisão atual antes de trabalhar. Preserve a possibilidade de uso só com texto e valide a coleção após mudanças.

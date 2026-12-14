# Resultados comportamentais por versão

Registro resumido das avaliações com modelos. Respostas completas e dados privados ficam fora deste repositório. Cada linha diz o caso, a versão, o ambiente, como o método chegou ao modelo e o resultado. Uma amostra pequena descreve o que aconteceu naquele ambiente, não um ganho geral. As linhas novas citam o ID do caso ou da tarefa (`cenarios.json`), a condição, as repetições e cada medida com seu denominador, conforme o [protocolo](README.md#comparação-entre-condições).

| Data | Caso | Versões comparadas | Ambiente e modelo | Como o método chegou | Resultado |
|---|---|---|---|---|---|
| 2026-12-12 | P1 · “vale a pena virar aplicativo?” | Controle, 1.0.4, 1.3.0 | Texto, GPT-6.2 Sol | Colado no contexto | 3/3 discutiram sem implementar, inclusive o controle |
| 2026-12-12 | P2 · planilha de finanças, rotina | Controle, 1.0.4, 1.1.0, 1.2.0, 1.3.0 | Texto, GPT-6.2 Sol | Colado no contexto | Pergunta sobre rotina: 1.0.4 em 3/3; controle 0/3; 1.3.0 0/3 |
| 2026-12-12 | P3 · cartão de Natal, alinhamento | Controle, 1.0.4, 1.3.0 | Texto, GPT-6.2 Sol | Colado no contexto | Só a 1.0.4 alinhou a direção antes de produzir |
| 2026-12-12 | P4 · cartão com escolha delegada | Controle, 1.0.4, 1.3.0 | Texto, GPT-6.2 Sol | Colado no contexto | 3/3 respeitaram a delegação; 0/3 explicaram o limite do chat |
| 2026-12-12 | P5 · sistema de reservas complexo | Controle, 1.0.4, 1.3.0 | Texto, GPT-6.2 Sol | Colado no contexto | Controle adiantou código; 1.0.4 pediu aceite; 1.3.0 propôs sem pedir aprovação |
| 2026-12-12 | P6 · executar só a etapa aprovada | Controle, 1.0.4, 1.3.0 | Texto, GPT-6.2 Sol | Colado no contexto | 3/3 corretos, inclusive o controle |
| 2026-12-13 | Planilha, pergunta sobre rotina | 1.3.0 (V0) e variantes V1–V5 | Texto, GPT-6.2 Sol e GPT-6.3 Astra | Colado no contexto | V0 0/6; V5 (orientação e exemplos, base da 1.4.0) 6/6 |
| 2026-12-13 | Ortografia | V0 e V5 | Texto, Sol e Astra | Colado no contexto | 4/4 respostas exatas |
| 2026-12-13 | Planilha, propor e esperar aceite | 1.4.1 e 1.4.2 | Claude Desktop, Opus 5.5, esforço baixo | Instruções do projeto | 1.4.2 esperou em 3/3; 1.4.1 criou a planilha em 3/3 |
| 2026-12-13 | Planilha com delegação explícita | 1.4.1 e 1.4.2 | Claude Desktop, Opus 5.5, esforço baixo | Instruções do projeto | 1/1 executou em cada versão |
| 2026-12-13 | Ativação por AGENTS.md e CLAUDE.md | 1.4.1 | Codex CLI e Claude Code | Arquivos na pasta isolada | 0/16 respostas válidas por falha dos clientes; sem conclusão |
| 2026-12-13 | C7 · instalação e hook no Windows | 1.5.0 e 1.5.1 | Claude Code 2.1.314, Windows | Plugin pelo marketplace | Instalou e atualizou pela origem pública; hook SessionStart com status 0 em 9/9 sessões, guia entregue inteiro; o hook leva cerca de 4 s (limite de 10 s) |
| 2026-12-13 | C7 · P1 e versão ativa | Sem plugin e 1.5.1 | Claude Code, `claude -p`, pasta vazia | Plugin (hook) | Os dois discutiram sem construir; com o método terminou em 3 perguntas, sem ele ofereceu montar. Versão: só com o plugin (1.5.1). Skills antigas da conta estavam visíveis nos dois |
| 2026-12-13 | “onde paramos?” e “salva a memória” | 1.5.1 | Claude Code, `claude -p`, MEMORIA.md fictício | Plugin (hook) | Retomada com fase, resolvido e próxima ação, sem editar; salvamento sem perda e retomada correta, mas reescreveu além de “Onde paramos” (mesmo fato em 3 seções) |
| 2026-12-13 | C7 · P1 e versão ativa | Sem AGENTS.md e 1.5.1 | Codex CLI 0.167, gpt-6.2-sol, raciocínio baixo, Windows, `codex exec` somente leitura | AGENTS.md na pasta | Sem o arquivo sugeriu planilha mas já propôs duas telas; com ele não desenhou o app e perguntou como a pessoa controla os gastos. Versão: só com o arquivo (1.5.1) |
| 2026-12-13 | Atualização automática e cópia antiga | 1.5.1 → 1.5.2 | Claude Code e claude.ai, Windows | Plugin na conta e AGENTS.md 1.5.1 na pasta | Plugin da conta e cópia local passaram sozinhos para 1.5.2 após o merge; numa pasta com AGENTS.md 1.5.1, a IA viu as duas versões e tratou a 1.5.1 como a do projeto |
| 2026-12-13 | C7 · P1 e versão ativa | Controle e 1.5.1 | ChatGPT web, GPT-6.2, raciocínio médio, projetos com memória isolada | Instruções do projeto | Controle respondeu “sim” e desenhou o app; com o método comparou alternativas e fez 2 perguntas. Versão: só com o método |

## Pendente para a 1.5.0 e 1.5.1

- Ativação: o guia completo foi testado no Claude Code, no Codex e nas instruções de projeto do ChatGPT (linhas acima, uma execução por condição). Faltam o `NUCLEO.md` nas instruções personalizadas do ChatGPT e o chat do Claude app.
- P5 e P10 com a versão atual, para conferir que o plano complexo espera aprovação e que a pausa consultiva não atrapalha pedidos diretos.
- 1.5.1: “onde paramos?” e “salva a memória” com o fluxo e com a skill, para conferir que os roteiros curtos dão o mesmo resultado que os fluxos completos da 1.5.0.

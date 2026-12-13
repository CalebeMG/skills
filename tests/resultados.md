# Resultados comportamentais por versão

Registro resumido das avaliações com modelos. Respostas completas e dados privados ficam fora deste repositório. Cada linha diz o caso, a versão, o ambiente, como o método chegou ao modelo e o resultado. Uma amostra pequena descreve o que aconteceu naquele ambiente, não um ganho geral.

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

## Pendente para a 1.5.0 e 1.5.1

- Ativação sem colar nada (caso C7 da especificação de desenvolvimento): plugin no Claude Code, `AGENTS.md` no Codex e guia curto no ChatGPT, cada um comparado com o mesmo ambiente sem o método.
- P5 e P10 com a versão atual, para conferir que o plano complexo espera aprovação e que a pausa consultiva não atrapalha pedidos diretos.
- 1.5.1: “onde paramos?” e “salva a memória” com o fluxo e com a skill, para conferir que os roteiros curtos dão o mesmo resultado que os fluxos completos da 1.5.0.

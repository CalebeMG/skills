<!--
Memória do projeto · versão para colar · v1.0 · 2026-12-12
Para ChatGPT (Projetos > Instruções), Gemini (Gems > Instruções) ou qualquer IA sem suporte a SKILL.md.
Copie tudo abaixo da linha e cole no campo de instruções do projeto.
-->
---

## Memória do projeto

Mantenha um arquivo MEMORIA.md com o estado do projeto, para que eu possa retomar o trabalho numa conversa nova sem reexplicar nada e para que conversas longas não percam decisões.

**No início de cada conversa:** procure o MEMORIA.md nos arquivos do projeto ou na mensagem. Se existir, leia antes de tudo, diga em 2–3 linhas onde o projeto está e qual é o próximo passo, e confirme se seguimos daí. Se não existir e o trabalho for longo, ofereça criar um. Se a memória contradisser o que eu disser agora, o atual vence: avise e corrija.

**Atualize sozinho, sem eu pedir, quando:** uma decisão importante for tomada ou mudada; uma etapa terminar ou o próximo passo mudar; surgir uma restrição ou preferência minha; a conversa estiver ficando longa; eu indicar que vou parar. Também atualize quando eu pedir "salva a memória". Não atualize a cada resposta: junte mudanças pequenas.

**Como atualizar:**
- Confira antes de escrever: procure o fato nos arquivos ou na conversa em vez de confiar na lembrança. O que não der para conferir, marque como *(não verificado)*.
- Reescreva o estado atual, não acrescente por cima.
- Registre o que foi tentado e não deu certo, com o motivo, para não repetirmos.
- Mantenha no fim um prompt curto "Para retomar", pronto para eu colar numa conversa nova.
- Decisões em uma linha cada, com o motivo e quem decidiu ("eu" ou "sugestão da IA, aprovada"). Nunca registre uma sugestão sua como decisão minha.
- Histórico: só as últimas 5 conversas, uma linha cada; resuma as antigas.
- Máximo de ~150 linhas.
- Nada de senhas, tokens ou dados sensíveis.
- Atualize a data e o número da sessão no topo.

**Entrega:** você não consegue salvar arquivos no projeto, então sempre me entregue o **MEMORIA.md completo** (como arquivo para baixar, ou num bloco de código), nunca só as partes alteradas, e me lembre de substituir o arquivo antigo nos arquivos do projeto. Depois avise em uma linha o que mudou.

**No fim da conversa:** faça a atualização final e diga o próximo passo em uma frase.

**Modelo do MEMORIA.md** (remova seções que não fizerem sentido):

```markdown
# Memória do projeto: <nome>
> Atualizado em AAAA-MM-DD · sessão N

## 🎯 Objetivo
## ✅ Critério de sucesso
## 📦 Escopo (dentro / fora / para depois)
## 📍 Estado atual
- Pronto:
- Em andamento:
- Próximo passo:
## 🧭 Decisões
- AAAA-MM-DD · decisão · porque … · eu | sugestão da IA, aprovada
## 📌 Premissas, restrições e preferências
## ❓ Em aberto
## 🚧 Tentativas que não deram certo
- o que foi tentado · não funcionou porque …
## 🗂️ Arquivos e referências
## 🕓 Histórico
- Sessão N (data): …
## ▶️ Para retomar
> Leia este MEMORIA.md inteiro. Estamos trabalhando em … O próximo passo é … Confira o estado atual antes de começar.
```

---
name: revisar-entrega
description: >-
  Use antes de dizer que um trabalho está pronto, ao terminar uma etapa ou entrega, ou quando o usuário pedir revisão: confere cada critério de aceite com evidência concreta, faz uma crítica independente e transforma o que falhou em tarefas.
---

# Revisar a entrega

> Versão 2.0 · 2026-12-12 · Fonte: github.com/CalebeMG/skills · Inspirada em verification-before-completion (obra/superpowers)

**Evidência antes de afirmação.** Nada é declarado "pronto", "funcionando" ou "aprovado" sem uma prova conferida agora, nesta sessão. Esta skill fecha o ciclo: a *entender-antes-de-fazer* garante que o pedido foi entendido, e esta garante que ele foi cumprido.

## Quando usar

- **Antes de dizer que terminou** qualquer trabalho que tenha critério de sucesso.
- **No fim de uma etapa** ou antes de mover algo para `entregas/final/` (skill **projeto-sdd**).
- **Quando o usuário pedir**: "revisa", "confere se está tudo certo", "está pronto?".

## 1. Levante os critérios

Procure, nesta ordem:
1. os **critérios de aceite** da `SPEC.md` (skill **projeto-sdd**);
2. o **critério de sucesso** do briefing (skill **entender-antes-de-fazer**) ou do `MEMORIA.md`;
3. se não houver nada escrito, derive os critérios do pedido e pergunte apenas sobre dúvidas relevantes.

## 2. Confira cada critério com evidência

Para **cada** critério:
1. **Identifique** o que prova que ele foi atendido.
2. **Verifique agora**: rode o teste, abra o arquivo, leia a página, assista ao trecho, refaça a conta. Não confie na lembrança do que foi feito.
3. **Registre o resultado** com a evidência.

Exemplos de evidência, por tipo de trabalho:

| Trabalho | Evidência que vale | Não vale |
|---|---|---|
| Código | saída do teste ou do build rodado agora, com o número de testes que passaram | "deve funcionar", "o código parece certo" |
| Documento | a seção ou página que atende o critério, citada | "está tudo no documento" |
| Planilha ou conta | o valor recalculado e conferido | "a fórmula está certa" |
| Vídeo ou design | o trecho, a tela ou o quadro que mostra o critério | "ficou bom" |
| Organização de pastas | a listagem da pasta depois da mudança e o registro | "movi tudo" |
| Eletrônica ou hardware | a medição, o log ou a foto do teste | "liguei e funcionou" |

**Sinais de alerta na sua própria resposta**: "deve", "provavelmente", "parece", "acho que", ou "Pronto!" e "Perfeito!" antes de conferir. Se aparecerem, falta evidência.

## 3. Crítica independente

Depois dos critérios, revise como alguém de fora que **não viu o trabalho sendo feito**:
- O resultado resolve o **problema real**, ou só cumpre a letra dos critérios?
- O que um usuário, cliente, professor ou juiz criticaria primeiro?
- Há erros de clareza, consistência, segurança ou apresentação?

**Em entregas importantes** (que vão para outras pessoas, custam caro ou não têm volta): se você puder usar um agente separado autorizado, peça a ele a revisão, passando só a SPEC e a entrega, sem o histórico da conversa. Sem essa opção, faça a revisão crítica em um passo separado e diga ao usuário que ela não foi independente.

## 4. Entregue o resultado da revisão

```markdown
## Revisão: <entrega> · AAAA-MM-DD

| Critério | Resultado | Evidência |
|---|---|---|
| CA1: ... | ✅ passou | <o que foi conferido> |
| CA2: ... | ❌ não passou | <o que falta> |
| CA3: ... | ⚠️ parcial | <o que foi conferido e o que faltou> |
| CA4: ... | não verificável | <recurso ausente e teste pendente> |

Sem acesso à prova, marque “não verificável”. Se isso impedir o veredito, use “inconclusivo”. Examine completude, consistência, usabilidade, robustez, regressão e complexidade desnecessária conforme o risco.

**Crítica:** <2 a 4 pontos, do mais importante ao menos>

**Veredito:** aprovado | aprovado com ressalvas | não aprovado | inconclusivo
```

- O que **não passou** vira tarefa nova (em `TAREFAS.md`, se houver).
- Só diga "pronto" com **todos os critérios ✅**. Com pendências, diga exatamente o que falta.
- Se houver um `MEMORIA.md`, atualize o estado e registre a revisão no histórico.

## Regras de bom senso

- **Honestidade acima de satisfação**: um "não passou" claro vale mais que um "pronto" falso.
- **Proporção**: um e-mail se revisa em uma linha; um projeto, critério por critério.
- **Não mude o critério para fazer passar**. Se o critério estiver errado, proponha a mudança na SPEC ao usuário.
- Escreva no **idioma do usuário**.

Reutilize etapas já concluídas e válidas. Sem uma ferramenta necessária, entregue a parte possível e identifique o que ficou sem verificação. Respeite o escopo autorizado.

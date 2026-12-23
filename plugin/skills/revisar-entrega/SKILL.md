---
name: revisar-entrega
description: >-
  Use antes de dizer que um trabalho está pronto, ao terminar uma etapa ou entrega, ou quando o usuário pedir revisão: confere cada critério de aceite com evidência concreta, revisa o resultado e transforma o que falhou em tarefas.
---

# Revisar a entrega

> Versão 2.3 · 2026-12-23 · Fonte: github.com/CalebeMG/skills · Inspirada em verification-before-completion (obra/superpowers)

## 1. Delimite a revisão

Recupere o pedido vigente e os critérios aprovados na especificação ou no briefing. Use a memória como pista e resolva divergências pelas fontes. Se faltar um critério, derive-o do objetivo explícito ou esclareça uma dúvida que afete a avaliação.

Compare a entrega com a versão anterior, quando disponível. Identifique alterações alheias ao pedido, confira o que deveria permanecer intacto e verifique um caso relacionado que antes funcionava. Quando a verificação de regressões exigir uma versão ausente, diga que não foi possível excluir regressões. Uma revisão sem autorização de edição termina com os achados.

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
| Modelo, previsão ou simulação | o resultado em dados não usados para ajustar, contra o critério escrito antes e uma alternativa simples | "acertou no histórico" |
| Vídeo ou design | o trecho, a tela ou o quadro que mostra o critério | "ficou bom" |
| Organização de pastas | a listagem da pasta depois da mudança e o registro | "movi tudo" |
| Eletrônica ou hardware | a medição, o log ou a foto do teste | "liguei e funcionou" |

**Sinais de alerta na sua própria resposta**: "deve", "provavelmente", "parece", "acho que", ou "Pronto!" e "Perfeito!" antes de conferir. Se aparecerem, falta evidência.

## 3. Crítica independente

Depois dos critérios, revise como alguém de fora que **não viu o trabalho sendo feito**:
- O resultado resolve o **problema real**, ou só cumpre a letra dos critérios?
- O que um usuário, cliente, professor ou juiz criticaria primeiro?
- Há erros de clareza, consistência, segurança ou apresentação?
- Que etapa, dependência ou documento pode ser removido sem perder qualidade ou proteção?

**Em entregas importantes** (que vão para outras pessoas, custam caro ou não têm volta): se você puder usar um agente separado autorizado, peça a ele a revisão, passando a SPEC e a entrega com os dados e passos essenciais para conferir os critérios, sem pareceres anteriores. Sem essa opção, faça a revisão crítica em um passo separado e diga ao usuário que ela não foi independente.

## 4. Entregue o resultado da revisão

Para um ajuste simples, informe o resultado em uma frase. Use a tabela quando houver vários critérios ou exigência de registro. Marque como não verificável o que não pôde ser testado. Se isso impedir o veredito, use inconclusivo.

```markdown
## Revisão: <entrega> · AAAA-MM-DD

| Critério | Resultado | Evidência |
|---|---|---|
| CA1: ... | ✅ passou | <o que foi conferido> |
| CA2: ... | ❌ não passou | <o que falta> |
| CA3: ... | ⚠️ parcial | <o que foi conferido e o que faltou> |
| CA4: ... | não verificável | <recurso ausente e teste pendente> |

**Crítica:** <achados relevantes, se houver>

**Veredito:** aprovado | aprovado com ressalvas | não aprovado | inconclusivo
```

- Proponha uma tarefa para cada falha confirmada.
- Só diga "pronto" com **todos os critérios ✅**. Com pendências, diga exatamente o que falta.
- Em revisão somente de leitura, apresente as pendências na resposta. Atualize arquivos apenas se autorizado.

## Regras de bom senso

- **Honestidade acima de satisfação**: um "não passou" claro vale mais que um "pronto" falso.
- **Não mude o critério para fazer passar**. Se o critério estiver errado, proponha a mudança na SPEC ao usuário.
- Escreva no **idioma do usuário**.

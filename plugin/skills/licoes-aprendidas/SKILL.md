---
name: licoes-aprendidas
description: >-
  Use no fim de uma etapa, de um projeto ou de uma sessão longa, ou quando o usuário corrigir a IA ou pedir uma retrospectiva: registra o que funcionou e o que não funcionou e propõe melhorias nas skills e instruções, que só entram com aprovação.
---

# Lições aprendidas

> Versão 2.0 · 2026-12-12 · Fonte: github.com/CalebeMG/skills · Inspirada nas skills de self-improvement

Cada projeto ensina algo. Esta skill transforma esse aprendizado em **melhorias concretas**: no próximo projeto, nas instruções da IA e nas próprias skills. Assim o fluxo de trabalho melhora com o uso.

## Quando usar

- **Fim de uma etapa ou de um projeto** (logo depois da skill **revisar-entrega**, se ela estiver em uso).
- **Fim de uma sessão longa**, quando o usuário disser que vai parar.
- **Quando o usuário pedir**: "retrospectiva", "o que aprendemos?".
- **Durante o trabalho**, anote mentalmente, sem interromper, os momentos que valem uma lição:
  - o usuário **corrigiu** a IA ("não é isso", "na verdade…");
  - algo **falhou** de um jeito que pode se repetir;
  - um caminho **funcionou muito bem** e vale repetir;
  - uma skill foi seguida e **não ajudou**, ou faltou uma regra nela.

## 1. Retrospectiva curta

Responda em poucas linhas, com fatos e não impressões vagas:
1. **O que funcionou** e vale repetir.
2. **O que não funcionou**, e por quê.
3. **O que muda** da próxima vez.

**Filtre o ruído**: registre só lições **duráveis**, que vão se repetir. Ficam de fora erros de digitação, falhas passageiras (internet, servidor fora do ar) e o que já está escrito nas instruções do projeto.

Antes de propor uma regra, compare frequência, impacto, causa, aplicabilidade em outros projetos, custo e conflitos. Prefira remover ou simplificar instruções. Para falha pontual, registre só a correção local. Associe um teste de regressão à mudança proposta.
## 2. Para onde vai cada lição

| Lição | Destino |
|---|---|
| Vale só para este projeto | `MEMORIA.md` (Decisões ou Tentativas que não deram certo) |
| Convenção do projeto | `CONTEXTO.md` ou instruções persistentes autorizadas |
| Melhora uma skill | **proposta de mudança** naquela skill |
| Um padrão que se repetiu **3 ou mais vezes** em projetos diferentes | **candidato a skill nova** (skill **criar-skill**) |

Se não existir nenhum desses arquivos, guarde as lições em `docs/licoes-aprendidas.md` (ou entregue o texto ao usuário, nos apps de chat).

## 3. Propor melhorias nas skills

Para cada melhoria, mostre:
- **a skill** e o **trecho atual**;
- **o novo texto proposto**;
- **por quê**, citando o que aconteceu ("na revisão do projeto X, a regra Y não cobriu o caso Z").

**Nada é aplicado sozinho.** Espere o ok do usuário para cada proposta. Depois de aprovada:
- **se você pode editar os arquivos**, altere a skill no repositório, suba a versão (1.0 → 1.1) e registre a mudança;
- **se não pode**, entregue o texto completo atualizado da skill para o usuário substituir.

## 4. Formato do registro

```markdown
## Lições: <etapa ou projeto> · AAAA-MM-DD

- ✅ **Funcionou:** ...
- ❌ **Não funcionou:** ... · porque ...
- 🔁 **Da próxima vez:** ...

### Propostas
- [ ] <skill ou arquivo>: <mudança> · porque <o que aconteceu> · pendente | aprovada | recusada
```

## Regras de bom senso

- **Poucas lições boas valem mais que muitas fracas**: de 1 a 5 por retrospectiva.
- **Sem culpa**: a lição é sobre o processo, não sobre a pessoa.
- **Lição sem ação é só desabafo**: toda lição precisa de um destino (seção 2).
- Escreva no **idioma do usuário**.

Reutilize etapas já concluídas e válidas. Sem uma ferramenta necessária, entregue a parte possível e identifique o que ficou sem verificação. Respeite o escopo autorizado.

---
name: testar-hipotese
description: >-
  Use para verificar com dados se uma ideia, um modelo, uma regra ou uma mudança funciona de verdade: fixa o critério de sucesso antes de ver o resultado, compara com uma alternativa simples e aceita "não" ou "inconclusivo" como resposta.
---

# Testar hipótese

> Versão 1.0 · 2026-12-23 · Fonte: github.com/CalebeMG/skills · Inspirada no pré-registro de estudos e na validação fora da amostra

Quem procura um resultado bom em muitos dados acaba achando um por sorte. Decida como julgar antes de olhar.

## Quando usar

- Saber se um modelo, uma previsão ou uma regra acerta em casos novos.
- Comparar duas versões (texto, processo, configuração) com medições.
- Conferir um resultado que parece bom demais.

Para achar a causa de uma falha, use **diagnosticar-problema**. Para conferir uma entrega contra critérios prontos, use **revisar-entrega**.

## 1. Escreva as regras antes do resultado

Registre com data, na especificação do projeto ou na conversa, e mostre à pessoa:

- **Pergunta**: uma frase que possa ser respondida com "não".
- **Medida e critério**: qual número decide e a partir de que valor passa. Inclua custos e efeitos colaterais que mudam a decisão.
- **Comparação**: o que já existe e a alternativa mais simples possível. Se empatar, vence a simples.
- **Dados**: a origem, o que ficou de fora e quais casos ficam separados para o teste final.
- **Tentativas**: quantas variações serão testadas. Quanto mais tentativas, mais exigente o critério.
- **Decisão**: o que será feito se passar, se falhar e se for inconclusivo.

Se a pessoa já viu os resultados, diga isso. Eles servem para formular a hipótese, não para confirmá-la.

## 2. Proteja o teste

- Use só informação que existiria no momento da decisão real. Dado do futuro ou resposta embutida na entrada invalida o teste.
- Confira se casos que falharam ou sumiram foram excluídos dos dados.
- Ajuste e escolha nos dados de trabalho. Abra os casos separados uma vez, no fim.
- Teste primeiro o procedimento: com dados aleatórios ele não deve achar efeito e, com um efeito plantado, deve achá-lo.

## 3. Execute e registre tudo

Rode o que foi combinado e guarde todas as tentativas, inclusive as ruins. Se for preciso mudar uma regra, registre a data, o motivo e se o resultado já era conhecido. Uma regra mudada depois do resultado pede dados novos.

Sem execução ou sem os dados, entregue o plano do teste e diga que nada foi medido.

## 4. Tente derrubar o resultado

Antes de aceitar um "passou", procure a explicação mais simples para ele: erro, vazamento de dados, sorte, período ou grupo favorável, custo esquecido. Repita em partes diferentes dos dados. Em decisões importantes, peça a um revisor separado, se autorizado, que tente refutar a conclusão a partir das regras, dos dados e do código, sem ver o parecer anterior. Sem outro revisor, diga que a revisão foi própria.

## 5. Dê o veredito

| Critério fixado antes | Resultado | Comparação simples | Passou? |
|---|---|---|---|
| ... | valor e margem de incerteza | ... | sim, não ou inconclusivo |

- **Passou**: todos os critérios atendidos. Comece com um uso pequeno e reversível e acompanhe casos novos.
- **Não passou**: diga isso na primeira linha. Não procure um subgrupo em que deu certo para salvar a ideia.
- **Inconclusivo**: diga quantos casos ou quanto tempo faltam para decidir. Não trate como aprovação.

Separe o que foi medido do que é interpretação e diga em que condições o resultado vale.

## Regras de bom senso

- **Proporção**: para uma escolha barata e reversível, pergunta, critério e comparação em três linhas bastam.
- **O critério não muda para o resultado passar.** Um critério errado vira um teste novo.
- **Dados pessoais** ficam fora do registro.
- Escreva no **idioma do usuário**.

## Exemplo

**Pedido:** "Criei uma regra que prevê quais clientes vão cancelar. Funciona?"

**Como agir:** fixe antes a medida (cancelamentos encontrados entre os 50 clientes apontados), a comparação (apontar quem está há mais tempo sem comprar) e os meses separados para o teste. Se a regra só empatar com a comparação, recomende a comparação.

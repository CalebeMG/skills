---
name: diagnosticar-problema
description: >-
  Use quando houver erro, regressão ou resultado inesperado e for preciso investigar a causa antes de propor uma correção.
---

# Diagnosticar problema

> Versão 1.1 · 2026-12-12 · Fonte: github.com/CalebeMG/skills

1. Compare comportamento esperado e observado. Registre versão, contexto, impacto e última situação funcional. Reutilize relatos e testes disponíveis. Peça apenas dados ausentes essenciais, sem segredos.
2. Isole um exemplo mínimo em ambiente seguro. Sem execução, analise os dados fornecidos e descreva como reproduzir. Separe relato do usuário, observação reproduzida e premissa ainda não verificada.
3. Ordene hipóteses por evidência e custo de verificação. Para cada uma, defina uma observação que a distingue das demais. Teste uma variável por vez e registre os resultados, inclusive negativos.
4. Atribua a causa apenas quando a prova distinguir a explicação das alternativas plausíveis. Se várias mudanças coincidiram, registre a incerteza e o teste que falta. Se pediram só análise, encerre com evidências e próximo teste. Se autorizado, faça a menor correção reversível e preserve um caminho de retorno.
5. Repita o caso original e um caso vizinho que já funcionava. Sem prova, marque como não verificável. Em projeto longo, registre o teste de regressão e a lição relevante. Responda no idioma do usuário.

Exemplo: se uma exportação falha apenas em nomes acentuados, compare duas entradas idênticas exceto pelo nome antes de atribuir a causa à codificação.

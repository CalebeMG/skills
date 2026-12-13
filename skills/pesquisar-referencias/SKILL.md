---
name: pesquisar-referencias
description: Use antes de criar algo novo (skill, plugin, projeto, ferramenta, processo, conteúdo) ou quando o usuário pedir referências: pesquisa o que já existe, mostra as melhores ideias e o que falta, e sugere o que aproveitar.
---

# Pesquisar referências

> Versão 1.0 · 2026-12-12 · Fonte: github.com/CalebeMG/skills

Antes de construir algo novo, descubra **o que já existe**. Assim você não reinventa a roda, aproveita ideias testadas por outras pessoas e encontra pontos que elas deixaram de fora, que são onde o nosso resultado pode ser melhor.

## Quando usar

- **Antes de criar algo novo**: uma skill, um plugin, um projeto, uma ferramenta, um processo, um modelo de documento, um conteúdo.
- **Quando o usuário pedir**: "pesquisa referências", "tem algo parecido?", "faz um benchmark".

**Não use** em pedidos simples ou pontuais (um e-mail, uma dúvida, uma correção), nem quando o usuário disser que não quer pesquisa.

## 1. Defina o que procurar

Antes de buscar, escreva para si mesmo em uma ou duas frases:
- **o resultado** que o usuário quer (não a solução que ele pediu);
- **as palavras** que outras pessoas usariam para isso, em português **e em inglês** (a maior parte das referências está em inglês);
- **os nomes conhecidos** da área, se houver (métodos, ferramentas, padrões).

## 2. Pesquise na medida certa

Escale pelo tamanho do pedido:
- **Pequeno** (uma skill simples, um modelo): 2 a 3 buscas rápidas.
- **Grande** (um plugin, um projeto, um sistema): 6 a 10 buscas, lendo a fundo as 2 ou 3 melhores fontes.

Varie os ângulos, sem repetir a mesma busca com outras palavras:
- **o método ou conceito** (como a área faz isso);
- **ferramentas e produtos prontos** que resolvem o mesmo problema;
- **implementações abertas**: repositórios no GitHub, marketplaces de skills e plugins, coleções "awesome-…";
- **documentação oficial** das ferramentas envolvidas;
- **problemas e críticas**: o que dá errado com as soluções existentes.

Não pare nas primeiras respostas. Vá atrás de fontes de nicho e originais (o repositório, a documentação, o autor), não só de artigos que resumem outros artigos.

## 3. Analise

Para cada referência relevante, identifique:
- **a ideia principal** e o que ela faz bem;
- **o que falta** ou não serve para o nosso caso;
- **o que dá para aproveitar**, adaptado à nossa situação.

Separe **fato** (o que a fonte faz ou diz) de **opinião** (o que a fonte acha). Desconfie de fontes muito promocionais e de listas do tipo "as 10 melhores".

**Inspire-se, não copie**: use as ideias com as suas palavras e a sua estrutura. Respeite as licenças. Se for usar um trecho de código ou texto alheio, verifique a licença e dê o crédito.

## 4. Entregue

Responda de forma curta, nesta ordem:

1. **O que existe**: as 2 a 5 referências mais úteis, cada uma com o link e uma ou duas frases sobre o que ela faz.
2. **Melhores ideias**: o que vale a pena trazer delas.
3. **O que falta nelas**: as lacunas, que são a chance do nosso resultado ser melhor.
4. **Sugestões para o nosso caso**: mudanças concretas no plano, na ordem de impacto.

**Se algo pronto já resolver o problema**, diga isso numa linha e pergunte se vale usar o que existe em vez de construir. A decisão é do usuário.

Termine perguntando quais sugestões entram no plano.

## Integração com outras skills

- **entender-antes-de-fazer**: quando ela estiver em uso, faça a pesquisa no passo "Desafiar e melhorar a ideia". As descobertas viram as alternativas e os cortes sugeridos.
- **memoria-do-projeto**: se houver um MEMORIA.md, registre em "Arquivos e referências" os links das referências escolhidas e, em "Decisões", o que foi aproveitado de cada uma.
- **projeto-sdd**: se o projeto tiver a pasta `referencias/` e o usuário quiser guardar a pesquisa, salve-a lá.

Sem essas skills, a pesquisa funciona normalmente.

## Regras de bom senso

- **Pesquisa serve ao resultado**: se ela não for mudar nada no que vai ser feito, não insista.
- **Seja honesto sobre o que não achou**: "não encontrei nada parecido" também é uma descoberta útil.
- **Sem ferramenta de busca**, diga isso e ofereça o que você já sabe sobre o assunto, avisando que pode estar desatualizado.
- Responda no **idioma do usuário**, mesmo que as fontes estejam em inglês.

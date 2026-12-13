---
name: criar-skill
description: >-
  Use para escrever, testar ou atualizar uma skill reutilizável, independente da plataforma.
---

# Criar skill

> Versão 2.0 · 2026-12-12 · Fonte: github.com/CalebeMG/skills

Crie instruções autônomas que também funcionem como texto colado. Integrações e ferramentas especializadas são opcionais.

## Quando usar

- "Cria uma skill para…", "transforma isso numa skill", "melhora a skill X".
- Quando a skill **licoes-aprendidas** apontar um padrão repetido que deve virar skill.

## 1. Entender e pesquisar

1. **Entenda o pedido**: se a skill **entender-antes-de-fazer** estiver disponível, use-a. Descubra o resultado que a skill deve produzir, quando ela deve ser acionada e quando **não** deve.
2. **Pesquise o que já existe**: se a skill **pesquisar-referencias** estiver disponível, use-a. Se já houver uma skill pronta que resolva, diga isso e pergunte se vale usá-la ou adaptá-la.
3. **Confira se não há sobreposição** com as skills da coleção. Se houver, melhore a existente em vez de criar outra.

## 2. Escrever

Escreva um fluxo que possa ser seguido com os recursos disponíveis.

- **Pasta e nome**: `skills/<nome-em-kebab-case>/SKILL.md`, com nome em português, sem acento.
- **Cabeçalho**: só `name` (igual ao nome da pasta) e `description`.
- **Description**: diz **quando usar** e o que a skill faz, em uma frase, com as palavras que o usuário usaria. É o que decide se a skill é acionada; o "quando usar" não fica escondido no corpo.
- **Logo abaixo do título**: `> Versão 2.0 · AAAA-MM-DD · Fonte: github.com/CalebeMG/skills` (e "Inspirada em …", se houver referência).
- **Corpo**: siga `templates/SKILL.md` do repositório. Inclua "Quando usar", passos numerados, "Integração com outras skills" (as skills funcionam sozinhas, então diga o que fazer quando a outra não existir) e "Regras de bom senso".
- **Tamanho**: o corpo deve ter até ~200 linhas. Detalhes longos vão para arquivos de apoio na pasta da skill.
- **Funciona em qualquer IA**: diga o que fazer quando a IA consegue gravar arquivos e quando não consegue (apps de chat).

## 3. Testar o acionamento

Escreva de 4 a 6 pedidos realistas:
- de 2 a 3 que **devem** acionar a skill;
- de 2 a 3 parecidos que **não devem** (por exemplo, os que pertencem a outra skill da coleção).

Registre entradas, resultados esperados e observados, inclusive sem ferramentas e em combinação com outra skill. Confira limites explícitos e regressões. Sem execução real, marque o cenário como não testado.

## 4. Publicar no padrão da coleção

1. **Catálogo**: adicione uma linha no `README.md` do repositório, com nome, versão, categoria e o que faz.
2. Inclua casos positivos e negativos em `tests/cenarios.json`.
3. Se o repositório estiver disponível, execute `python scripts/colecao.py montar` e `python scripts/colecao.py validar`. A geração inclui texto para colar, pacote universal e adaptador opcional.
4. Confira o pacote individual com `python scripts/colecao.py pacote <nome>`.
5. Com autorização, registre a mudança no controle de versão. Sem acesso, entregue o Markdown, cenários e passos de validação.
6. **MEMORIA.md** do repositório: atualize o estado e o próximo passo.

## 5. Mudar uma skill existente

- **Suba a versão**: correção ou ajuste pequeno → 1.0 → 1.1; mudança de comportamento → 1.x → 2.0.
- Regenere as cópias para distribuição a partir da fonte.
- **Registre o motivo** no commit (e no MEMORIA.md, se for uma decisão importante).

## Regras de bom senso

- **Uma skill, um tipo de tarefa**: se ela começar a fazer duas coisas, divida.
- **Menos skills, melhores**: cada skill nova é mais manutenção e mais chance de acionar a skill errada. Pergunte se a mudança não cabe numa skill existente.
- **Sem dados sensíveis** nas skills: senhas, tokens, dados pessoais.
- **A coleção é só em português.** Não crie traduções: as skills mandam a IA responder no idioma de quem usa, então funcionam em qualquer idioma.
- Escreva no **idioma do usuário**.

Reutilize etapas já concluídas e válidas. Sem uma ferramenta necessária, entregue a parte possível e identifique o que ficou sem verificação. Respeite o escopo autorizado.

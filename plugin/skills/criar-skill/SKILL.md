---
name: criar-skill
description: Use quando o usuário quiser criar uma skill nova ou mudar uma existente na coleção dele: aplica o padrão da coleção (versão, catálogo, versão para colar, pacote) e usa a skill-creator da Anthropic para a escrita e os testes, quando ela existir.
---

# Criar skill

> Versão 1.1 · 2026-12-12 · Fonte: github.com/CalebeMG/skills

Toda skill nova da coleção deve sair **no mesmo padrão** das outras, para funcionar bem sozinha e dentro do plugin. Esta skill cuida do **padrão da coleção**. A parte técnica de escrever, testar e afinar o acionamento fica com a **skill-creator** da Anthropic, quando ela estiver disponível.

## Quando usar

- "Cria uma skill para…", "transforma isso numa skill", "melhora a skill X".
- Quando a skill **licoes-aprendidas** apontar um padrão repetido que deve virar skill.

## 1. Entender e pesquisar

1. **Entenda o pedido**: se a skill **entender-antes-de-fazer** estiver disponível, use-a. Descubra o resultado que a skill deve produzir, quando ela deve ser acionada e quando **não** deve.
2. **Pesquise o que já existe**: se a skill **pesquisar-referencias** estiver disponível, use-a. Se já houver uma skill pronta que resolva, diga isso e pergunte se vale usá-la ou adaptá-la.
3. **Confira se não há sobreposição** com as skills da coleção. Se houver, melhore a existente em vez de criar outra.

## 2. Escrever

Se a **skill-creator** estiver disponível, siga-a para escrever e testar. Em qualquer caso, garanta o padrão:

- **Pasta e nome**: `skills/<nome-em-kebab-case>/SKILL.md`, com nome em português, sem acento.
- **Cabeçalho**: só `name` (igual ao nome da pasta) e `description`.
- **Description**: diz **quando usar** e o que a skill faz, em uma frase, com as palavras que o usuário usaria. É o que decide se a skill é acionada; o "quando usar" não fica escondido no corpo.
- **Logo abaixo do título**: `> Versão 1.0 · AAAA-MM-DD · Fonte: github.com/CalebeMG/skills` (e "Inspirada em …", se houver referência).
- **Corpo**: siga `templates/SKILL.md` do repositório. Inclua "Quando usar", passos numerados, "Integração com outras skills" (as skills funcionam sozinhas, então diga o que fazer quando a outra não existir) e "Regras de bom senso".
- **Tamanho**: o corpo deve ter até ~200 linhas. Detalhes longos vão para arquivos de apoio na pasta da skill.
- **Funciona em qualquer IA**: diga o que fazer quando a IA consegue gravar arquivos e quando não consegue (apps de chat).

## 3. Testar o acionamento

Escreva de 4 a 6 pedidos realistas:
- de 2 a 3 que **devem** acionar a skill;
- de 2 a 3 parecidos que **não devem** (por exemplo, os que pertencem a outra skill da coleção).

Confira se o description separa bem os dois grupos. Ajuste até separar. Se a skill-creator estiver disponível, use os testes dela.

## 4. Publicar no padrão da coleção

1. **Catálogo**: adicione uma linha no `README.md` do repositório, com nome, versão, categoria e o que faz.
2. **Versão para colar** (ChatGPT, Gemini): em `extras/<nome>/`, um texto condensado que funcione colado nas instruções de um projeto, se a skill fizer sentido fora do Claude.
3. **Plugin**: se a skill fizer parte do plugin, inclua-a no script de montagem e, se precisar, crie um comando para ela.
4. **Commit** com uma mensagem clara: `Adiciona skill <nome> v1.0`.
5. **Pacote** para distribuir: gere o zip com o script de `scripts/`.
6. **MEMORIA.md** do repositório: atualize o estado e o próximo passo.

## 5. Mudar uma skill existente

- **Suba a versão**: correção ou ajuste pequeno → 1.0 → 1.1; mudança de comportamento → 1.x → 2.0.
- **Atualize a versão para colar** junto, se houver, para elas não ficarem diferentes.
- **Registre o motivo** no commit (e no MEMORIA.md, se for uma decisão importante).

## Regras de bom senso

- **Uma skill, um tipo de tarefa**: se ela começar a fazer duas coisas, divida.
- **Menos skills, melhores**: cada skill nova é mais manutenção e mais chance de acionar a skill errada. Pergunte se a mudança não cabe numa skill existente.
- **Sem dados sensíveis** nas skills: senhas, tokens, dados pessoais.
- **A coleção é só em português.** Não crie traduções: as skills mandam a IA responder no idioma de quem usa, então funcionam em qualquer idioma.
- Escreva no **idioma do usuário**.

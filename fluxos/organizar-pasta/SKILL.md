---
name: organizar-pasta
description: >-
  Use quando o usuário digitar /organizar-pasta ou pedir para arrumar uma pasta específica (Downloads, área de trabalho, a pasta de um projeto): aplica o processo seguro da skill organizar-computador só a essa pasta.
---

# Organizar pasta

> Versão 2.0 · 2026-12-12

Organize **uma pasta só**, com as mesmas regras de segurança da organização completa. Se o usuário escreveu o caminho da pasta depois do comando, use-o. Se não, pergunte qual pasta.

## Passo a passo

1. **Identifique o tipo de pasta**:
   - **Pasta de um projeto** (tem código, documentos de um trabalho, entregas): ofereça adotar a estrutura da skill **projeto-sdd**. Em repositórios de código, nunca mova arquivos de código.
   - **Pasta de entrada** (Downloads, área de trabalho): distribua os arquivos pelas pastas PARA, se elas existirem (`00-Entrada`, `01-Projetos`, `02-Areas`, `03-Recursos`, `04-Arquivo`). Se não existirem, pergunte se o usuário quer criá-las ou só arrumar a pasta por dentro.
   - **Outra pasta** (fotos, materiais de uma disciplina, uma área): arrume por dentro, com subpastas por tema ou por data.
2. **Siga os passos 1 a 7 da skill organizar-computador**, limitados a essa pasta: escopo → inventário (só leitura) → classificar pelo conteúdo → plano "de → para" com o ok do usuário → executar em lotes → registro com script para desfazer → conferência e relatório.
3. **Regras que nunca mudam**: nunca apague (duplicados e lixo vão para `_revisar/`), nunca sobrescreva (`-2`, `-3`), pergunte antes de mexer em arquivos sensíveis.

Sem acesso à pasta ou ao procedimento seguro, limite-se ao plano com a lista fornecida. Sem o utilitário, nunca afirme que moveu ou verificou arquivos. Responda no idioma do usuário.

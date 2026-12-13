# 🧠 Memória do projeto · v1.0

Uma skill que faz a sua IA manter um arquivo **MEMORIA.md** com o estado do projeto. Com ela, você:

- **retoma o projeto numa conversa nova** sem reexplicar nada;
- **não perde decisões** em conversas longas.

A IA lê o arquivo no começo, atualiza sozinha nos momentos importantes e mantém tudo curto (~150 linhas).

---

## 📦 O que tem aqui

| Arquivo | Para quem |
|---|---|
| `skill/memoria-do-projeto/SKILL.md` | Claude (app e Claude Code), Cursor, Codex, Copilot |
| `memoria-do-projeto-claude.zip` | A mesma skill, já compactada para enviar ao Claude |
| `colar-nas-instrucoes.md` | ChatGPT, Gemini e qualquer outra IA |

---

## ⚙️ Como instalar

### Claude (app no navegador ou no celular)
1. Use o arquivo `memoria-do-projeto-claude.zip` que já vem pronto. Se for compactar você mesmo, compacte a **pasta** `memoria-do-projeto`, não os arquivos dentro dela.
2. Confira se **Configurações → Capacidades → Execução de código e criação de arquivos** está ativado.
3. Vá em **Personalizar → Skills**, clique em **+ → Criar skill → Enviar uma skill** e escolha o zip.
4. Para usar: crie um **Projeto**, comece a conversar e peça "cria a memória do projeto". Quando a IA entregar o MEMORIA.md, adicione-o aos **arquivos do projeto**. Toda vez que ela entregar uma versão nova, **substitua** o arquivo antigo.

### Claude Code
1. Copie a pasta `skill/memoria-do-projeto` para `~/.claude/skills/` (vale para todos os projetos) ou para `.claude/skills/` dentro do projeto.
2. Peça "cria a memória do projeto". A IA cria o `MEMORIA.md` na raiz e adiciona `@MEMORIA.md` ao `CLAUDE.md`, para ele carregar sozinho nas próximas sessões.

### Cursor, Codex, Copilot e outros agentes de código
1. Copie a pasta `skill/memoria-do-projeto` para a pasta de skills da sua ferramenta, se ela tiver uma. Se não tiver, copie o `SKILL.md` para dentro do projeto (por exemplo, `docs/memoria-do-projeto.md`) e adicione ao `AGENTS.md` (ou ao arquivo de regras da ferramenta) a linha: "No início de cada sessão, leia docs/memoria-do-projeto.md e siga essas instruções."
2. Peça "cria a memória do projeto". A IA cria e atualiza o `MEMORIA.md` direto na pasta do projeto.

### ChatGPT
1. Crie um **Projeto**.
2. Abra as **Instruções** do projeto e cole o conteúdo de `colar-nas-instrucoes.md` (a parte abaixo da linha `---`).
3. Peça "cria a memória do projeto" e adicione o MEMORIA.md que ela entregar aos **arquivos do projeto**. Substitua o arquivo a cada versão nova.

### Gemini
1. Crie um **Gem**.
2. Cole o conteúdo de `colar-nas-instrucoes.md` nas **Instruções** do Gem.
3. Envie o MEMORIA.md no começo de cada conversa (ou adicione-o como arquivo do Gem) e substitua-o quando a IA entregar uma versão nova.

---

## 💬 Comandos úteis

- **"cria a memória do projeto"**: começa o arquivo.
- **"salva a memória"**: força uma atualização na hora.
- **"continua"**: numa conversa nova, retoma de onde parou. Para ser ainda mais preciso, cole o prompt da seção **"Para retomar"**, no fim do MEMORIA.md.
- **"por hoje é isso"**: faz a atualização final e diz o próximo passo.

---

## 🔄 Atualizações

Esta é a **versão 1.0**. O número da versão está no topo de cada arquivo. Se você receber uma versão mais nova, substitua os arquivos antigos.

Combina bem com a skill **entender-antes-de-fazer**, mas funciona sozinha.

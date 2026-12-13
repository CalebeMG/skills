# 🧠 Skills

Minha coleção pessoal de **skills** para o Claude e outros agentes de IA compatíveis com o formato `SKILL.md` (Claude Code, Cursor, Codex e outros).

> 🇬🇧 **English:** a personal collection of AI agent skills (SKILL.md format) for Claude, Claude Code and other compatible agents: ask before doing, research references, spec-driven projects, PARA folder organization, project memory, evidence-based review and lessons learned. The files are written in Portuguese, but every skill tells the AI to **reply in the user's language**, so they work in English too. Licensed under CC BY-NC-SA 4.0 (non-commercial).

Cada skill é um conjunto de instruções que ensina a IA a fazer um tipo de tarefa do meu jeito. Este repositório é a **fonte oficial**: as mudanças são feitas aqui primeiro e depois copiadas para onde a skill for usada.

---

## 📚 Catálogo

| Skill | Categoria | O que faz |
|---|---|---|
| [**entender-antes-de-fazer**](skills/entender-antes-de-fazer/SKILL.md) · v1.1 | Produtividade | Antes de executar qualquer pedido, faz rodadas de perguntas até ter ~95% de confiança, foca no **resultado** (e não na solução pedida), sugere melhorias e cortes de escopo e confirma um briefing antes de começar. |
| [**memoria-do-projeto**](skills/memoria-do-projeto/SKILL.md) · v1.0 | Produtividade | Mantém um `MEMORIA.md` com o estado do projeto: lê no início, atualiza sozinho nos marcos e permite retomar numa sessão nova sem reexplicar nada. Funciona no Claude, ChatGPT, Gemini, Cursor, Codex e Copilot. [Guia de instalação](extras/memoria-do-projeto/LEIAME.md) |
| [**pesquisar-referencias**](skills/pesquisar-referencias/SKILL.md) · v1.0 | Produtividade | Antes de criar algo novo, pesquisa o que já existe (métodos, ferramentas, repositórios, documentação), mostra as melhores ideias e o que falta nelas, e sugere o que aproveitar. É chamada pela `entender-antes-de-fazer`. |
| [**projeto-sdd**](skills/projeto-sdd/SKILL.md) · v1.0 | Organização | Estrutura cada projeto no padrão SDD (Spec-Driven Development): `CONTEXTO`, `SPEC` com critérios de aceite, `PLANO`, `TAREFAS` e `MEMORIA`, com as fases conduzidas em ordem. Serve para código e para qualquer outro tipo de projeto. |
| [**organizar-computador**](skills/organizar-computador/SKILL.md) · v1.1 | Organização | Organiza o computador ou uma pasta pelo método PARA (Entrada, Projetos, Áreas, Recursos, Arquivo). Faz um plano "de → para" antes de mover, nunca apaga nem sobrescreve e gera um registro com um script para desfazer. |
| [**revisar-entrega**](skills/revisar-entrega/SKILL.md) · v1.0 | Qualidade | Antes de dizer "pronto", confere cada critério de aceite com uma evidência concreta, faz uma crítica independente e transforma o que falhou em tarefas. |
| [**licoes-aprendidas**](skills/licoes-aprendidas/SKILL.md) · v1.0 | Qualidade | Retrospectiva no fim de etapas e projetos: registra o que funcionou e o que não funcionou e propõe melhorias nas skills, que só entram com aprovação. |
| [**criar-skill**](skills/criar-skill/SKILL.md) · v1.1 | Meta | Cria ou muda skills no padrão desta coleção (versão, catálogo, versão para colar, pacote), usando a skill-creator da Anthropic para escrever e testar. |

## 🔌 Plugin metodo-ia · v1.0.4

As 8 skills acima juntas num plugin para Claude e Claude Code, com 4 comandos (`/novo-projeto`, `/retomar`, `/salvar-memoria`, `/organizar-pasta`) e o agente **revisor**. Detalhes em [plugin/README.md](plugin/README.md).

**Instalar pelo GitHub** (este repositório é um marketplace de plugins):

- **Claude Code:**
  ```
  /plugin marketplace add CalebeMG/skills
  /plugin install metodo-ia@calebemg-skills
  ```
- **App desktop do Claude:** na página de **Plugins**, escolha **Add marketplace**, informe `CalebeMG/skills` e instale o **metodo-ia**.
- **Arquivo:** baixe `dist/metodo-ia-v1.0.4.plugin` e abra no Claude.

> A pasta `plugin/` é montada pelo script `./scripts/montar-plugin.sh` a partir de `skills/`. Edite sempre em `skills/` e rode o script antes do commit.

O andamento do projeto está no [MEMORIA.md](MEMORIA.md).

---

## 🗂️ Estrutura

```
skills/
├── README.md                  ← este arquivo (catálogo)
├── LICENSE
├── templates/
│   └── SKILL.md               ← modelo para criar skills novas
├── skills/
│   └── <nome-da-skill>/
│       └── SKILL.md           ← instruções da skill (é só isso que vai para a IA)
├── extras/
│   └── <nome-da-skill>/       ← guia de instalação e versões para colar (ChatGPT, Gemini)
├── .claude-plugin/            ← marketplace.json (instalação pelo GitHub)
├── plugin/                    ← o plugin completo (montado pelo script; não edite as skills aqui)
├── scripts/                   ← scripts que geram os pacotes para distribuir
└── dist/                      ← pacotes .zip prontos para mandar a amigos
```

---

## 📤 Como distribuir

Para mandar uma skill a amigos, gere o pacote e envie o `.zip` da pasta `dist/`:

```bash
./scripts/empacotar-memoria.sh 1.0
```

Cada pacote traz a skill, o guia de instalação para cada IA e a versão para colar. Ao lançar uma versão nova, suba o número no topo dos arquivos e gere o pacote de novo.

---

## ➕ Como criar uma skill nova

1. Copie `templates/SKILL.md` para `skills/<nome-da-skill>/SKILL.md`.
   - Use **kebab-case** no nome: letras minúsculas e hífens (ex.: `revisar-textos`).
2. Preencha o cabeçalho:
   - `name`: igual ao nome da pasta.
   - `description`: **quando** a skill deve ser usada, em uma frase. É isso que a IA lê para decidir se a skill se aplica.
3. Escreva as instruções no corpo.
4. Adicione uma linha no **Catálogo** acima.
5. Faça o commit com uma mensagem clara, por exemplo: `Adiciona skill revisar-textos`.

## ✏️ Como atualizar uma skill

1. Edite o `SKILL.md` aqui no repositório.
2. Faça o commit descrevendo o que mudou, por exemplo: `entender-antes-de-fazer: adiciona regra dos 95%`.
3. Atualize a cópia salva no Claude (ou em outra ferramenta) com o conteúdo novo.

> ⚠️ O repositório **não sincroniza sozinho** com o Claude. Sempre que mudar uma skill aqui, atualize a cópia de lá.

---

## 🔒 Boas práticas

- Não coloque senhas, tokens nem dados pessoais nas skills: este repositório é público.
- Mantenha cada skill focada em **um tipo de tarefa**.
- Prefira instruções claras e concretas a textos longos e genéricos.

---

## 📄 Licença

[CC BY-NC-SA 4.0](LICENSE): use, compartilhe e adapte à vontade, **sem fins comerciais**, dando o crédito e mantendo a mesma licença nas adaptações. Uso comercial só com autorização.

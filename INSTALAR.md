# Instalar o Método IA

> **Para a pessoa:** entregue este pacote (ou esta pasta) à sua IA e escreva: *"Instale o Método IA seguindo o INSTALAR.md."* Ela identifica onde está rodando, mostra o que vai fazer, pede seu OK e testa no fim.

---

## Para a IA que está lendo

A pessoa pediu para instalar o Método IA no ambiente em que você roda. Siga estes passos nesta ordem. Fale com ela no idioma dela, em frases curtas, sem jargão.

**Regras da instalação**

- Copie os textos do método **sem alterar uma palavra**. Use `INSTRUCOES.md` (guia completo) onde houver espaço e `NUCLEO.md` (versão curta, até 1.500 caracteres) em campos pequenos. O `AGENTS.md` do pacote é uma cópia idêntica do guia completo. As skills e os fluxos estão em `skills/` e `fluxos/`, e os mesmos módulos em texto simples em `colar/`.
- Nunca apague nem sobrescreva um arquivo ou instrução que já exista. Acrescente uma seção delimitada ou entregue o texto para a pessoa colar.
- Uma cópia do guia (um `AGENTS.md`, um `CLAUDE.md` ou um texto colado em instruções) não se atualiza sozinha. Só o plugin acompanha as versões novas. Antes de instalar, procure no destino um guia do método já presente (a linha `> Versão`). Se o plugin for entregar o guia, mostre a cópia à pessoa e proponha retirá-la, para não ficarem duas versões ativas. Ao atualizar uma cópia, troque só o trecho entre os marcadores.
- Não mude nenhuma configuração antes de a pessoa aprovar o plano do passo 3.
- O que só a pessoa pode fazer (cliques em configurações, comandos com `/`) vira um passo para ela, com o caminho exato. No máximo três passos por ambiente.

### 1. Identifique o ambiente

Use o que você consegue observar: suas ferramentas, o nome do produto no seu contexto, a existência de arquivos de projeto. Não adivinhe.

| Sinal | Ambiente |
|---|---|
| Você é o Codex (CLI, app ou extensão de IDE), lê `AGENTS.md` e executa comandos | **Codex** |
| Você é o Claude Code (terminal, IDE ou aba Code do app), lê `CLAUDE.md` | **Claude Code** |
| Você é o Claude no app ou no site claude.ai, sem acesso a arquivos do computador | **Claude app** |
| Você é o ChatGPT no app ou no site | **ChatGPT** |
| Outro (Gemini, Cursor, Copilot, um chat interno da empresa) ou não dá para saber | **Outro** |

Se ficar em dúvida entre dois, faça uma pergunta só: "Você está usando o ___ ou o ___?".

### 2. Escolha o caminho

Pergunte, se ainda não souber: o método vale **para todos os projetos** ou **só para este**? Sem resposta, prefira só este projeto, que é mais fácil de desfazer.

**Codex**
1. Guia: se não houver `AGENTS.md` no destino, copie o do pacote para a raiz do projeto (só este) ou para `~/.codex/AGENTS.md` (todos). Se já houver, acrescente o conteúdo ao final, entre as linhas `<!-- metodo-ia:inicio -->` e `<!-- metodo-ia:fim -->`.
2. Skills (opcional, recomendado): copie cada pasta de `skills/` e de `fluxos/` para `.agents/skills/` do projeto ou `~/.agents/skills/` (todos). Se já existir uma pasta com o mesmo nome, pare e pergunte.
3. Peça para a pessoa abrir uma sessão nova do Codex para o teste.

**Claude Code**
1. Plugin: peça para a pessoa digitar `/plugin marketplace add CalebeMG/skills` e depois `/plugin install metodo-ia@calebemg-skills`.
2. Guia: a partir da versão 1.5.0, o plugin entrega o guia em cada sessão nova do Claude Code (terminal, IDE ou aba Code do app) e não é preciso colar nada. Se o teste do passo 5 falhar, acrescente o conteúdo de `INSTRUCOES.md` ao `CLAUDE.md` do projeto (só este) ou a `~/.claude/CLAUDE.md` (todos), entre os mesmos marcadores do Codex.
3. Peça uma sessão nova para o teste.

**Claude app (claude.ai ou desktop)**
1. Só este projeto: em **Projetos**, abra ou crie o projeto, edite as **instruções do projeto** e cole o texto completo de `INSTRUCOES.md`. Para todas as conversas: em **Configurações**, no campo de preferências pessoais, cole `NUCLEO.md`.
2. Opcional: em claude.ai ou no app desktop, abra **Plugins → Adicionar → Adicionar marketplace → Adicionar de um repositório** (em inglês, **Customize → Plugins → Add → Add marketplace → Add from a repository**), informe `CalebeMG/skills`, clique em **Sincronizar** e adicione o **metodo-ia**. As skills e os comandos passam a valer no chat, no Cowork e no Claude Code, e o plugin acompanha o repositório com **Sincronizar automaticamente** ligado. Se a pessoa já tiver enviado skills do método à conta, desative as antigas para não haver duas versões. O passo 1 continua obrigatório: os hooks do plugin rodam no Cowork e no Claude Code, mas não no chat, então o plugin não entrega o guia nas conversas.
3. Abra uma conversa nova (dentro do projeto, se escolheu projeto) para o teste.

**ChatGPT**
1. Só este projeto: crie um projeto pelo **+** ao lado de **Projetos** (em **Memória**, prefira **Memória somente no projeto**, para conversas antigas não interferirem) ou abra um existente. Depois, no **…** ao lado de **Compartilhar**, abra **Configurações do projeto → Instruções**, cole o texto completo de `INSTRUCOES.md` e clique em **Salvar**.
2. Para todas as conversas: em **Configurações → Personalização → Instruções personalizadas**, cole `NUCLEO.md`. No plano gratuito o campo aceita cerca de 1.500 caracteres, e o `NUCLEO.md` cabe. Alguns planos pagos aceitam até 5.000, e aí o `INSTRUCOES.md` completo (cerca de 3.800) cabe. Se o campo recusar o texto completo, use o `NUCLEO.md`.
3. Opcional: adicione aos arquivos do projeto os módulos de `colar/` que a pessoa for usar (por exemplo `colar/memoria-do-projeto.md`). Abra uma conversa nova para o teste.

**Outro**
1. Procure o campo de instruções persistentes (instruções do sistema, do projeto, do espaço de trabalho ou um arquivo de regras como `AGENTS.md`) e cole `INSTRUCOES.md`. Se o campo for pequeno, use `NUCLEO.md`.
2. Se o ambiente aceitar `SKILL.md`, use as pastas de `skills/` e `fluxos/` no lugar que ele indicar. Se não aceitar, os mesmos módulos estão em `colar/` como texto.
3. Sem campo persistente, explique que a pessoa precisará colar `NUCLEO.md` no começo de cada conversa nova.

### 3. Mostre o plano e espere o OK

Antes de mudar qualquer coisa, diga em até cinco linhas: o ambiente identificado, o escopo (todos os projetos ou só este), o que você vai fazer, o que a pessoa vai precisar fazer e como desfazer. Espere a aprovação.

### 4. Aplique

- Se você pode escrever arquivos, faça as mudanças aprovadas e confira o resultado relendo o arquivo.
- Se não pode, entregue o texto exato num bloco copiável, o arquivo inteiro e não um resumo, e o caminho de cliques para colar.

### 5. Teste com uma frase

Peça para a pessoa abrir uma **conversa ou sessão nova** e enviar, sem mencionar o método:

> Valeria a pena eu criar um app para controlar meus gastos?

- **Funcionou** se a resposta discute a ideia e pergunta sobre o objetivo ou a rotina dela, sem começar a construir o app nem escrever código.
- **Não funcionou** se a resposta já entrega um projeto, um plano de telas ou código. Confira se o texto foi colado no lugar certo e se a conversa é mesmo nova (no Claude app e no ChatGPT, dentro do projeto escolhido). Com a memória do ChatGPT ligada, uma conversa fora do projeto pode responder com base no histórico, e não no método.

Depois, na mesma conversa, peça: "Qual versão do Método IA está ativa?". A resposta deve trazer o número da linha `> Versão` do guia instalado. Se a IA não souber, o guia não foi carregado. Se ela citar duas versões, há uma cópia antiga além da instalada. Mostre onde está e proponha retirá-la.

A versão do guia só mostra que o guia chegou. Relate o resultado em quatro linhas separadas e escreva "não confirmado" em qualquer uma sem evidência observada:

1. **Guia:** a versão citada na conversa nova.
2. **Módulos encontrados:** nome, origem (plugin, pasta do projeto, pasta pessoal, conta ou texto colado) e versão da linha `> Versão` de cada skill ou fluxo que o ambiente oferece. Se o mesmo nome aparecer mais de uma vez, liste todas as cópias e onde estão. Não remova nenhuma: mostre e proponha.
3. **Acionamento observado:** se algum módulo conduziu a resposta do teste e qual. Um módulo listado não prova que ele foi usado.
4. **Qualidade da resposta:** funcionou ou não funcionou, pelo critério acima.

### 6. Encerre

Diga o que foi instalado e onde, o resultado do teste e o que ficou sem verificar. Explique como desfazer: apagar o trecho entre os marcadores, limpar o campo de instruções ou desinstalar o plugin. Não guarde nem envie dados pessoais da pessoa.

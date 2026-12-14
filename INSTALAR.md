# Instalar o Método IA

> **Para a pessoa:** entregue este pacote (ou esta pasta) à sua IA e escreva: *"Instale o Método IA seguindo o INSTALAR.md."* Ela identifica onde está rodando, mostra o que vai fazer, pede seu OK e testa no fim.

---

## Para a IA que está lendo

A pessoa pediu para instalar o Método IA no ambiente em que você roda. Siga estes passos nesta ordem. Fale com ela no idioma dela, em frases curtas, sem jargão.

**Regras da instalação**

- Copie os textos do método **sem alterar uma palavra**. Use `INSTRUCOES.md` (guia completo) onde houver espaço e `NUCLEO.md` (versão curta, até 1.500 caracteres) em campos pequenos. O `AGENTS.md` do pacote é uma cópia idêntica do guia completo. As skills e os fluxos estão em `skills/` e `fluxos/`, e os mesmos módulos em texto simples em `colar/`.
- Nunca apague nem sobrescreva um arquivo ou instrução que já exista. O que já está no destino é da pessoa e fica como está, letra por letra.
- O método sempre entra como um bloco delimitado, mesmo num arquivo novo: `<!-- metodo-ia:inicio X.Y.Z -->` na linha de cima e `<!-- metodo-ia:fim -->` na de baixo, com X.Y.Z igual à linha `> Versão` do texto. Em campos de instruções de apps, use as linhas `--- Método IA X.Y.Z: início ---` e `--- Método IA: fim ---`. Num campo pequeno em que essas linhas não cabem, o título `# Método IA (versão curta)` e a última frase do `NUCLEO.md` servem de limites.
- Antes de gravar, procure o bloco. Se ele já existe, troque só o que está entre os limites; nunca acrescente um segundo bloco. Se o campo já tem outras instruções, coloque o bloco depois delas, separado por uma linha em branco. Se não couber junto, não corte nada da pessoa: proponha o `NUCLEO.md`, outro campo (por exemplo o do projeto) ou entregue o texto para ela decidir.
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

Pergunte, se ainda não souber, para quem o método vale: **só para você neste projeto**, **para todos que usam este projeto** (compartilhado, por exemplo um repositório da equipe) ou **para todos os seus projetos**. Sem resposta, prefira só para você neste projeto, que é mais fácil de desfazer. Nos apps de chat não existe o compartilhado: o projeto do app é o "só este".

**Codex**
1. Guia: o bloco do método (conteúdo do `AGENTS.md` do pacote, entre os marcadores) vai no `AGENTS.md` da raiz do projeto (só este) ou em `~/.codex/AGENTS.md` (todos). Se o arquivo não existe, crie-o só com o bloco. Se existe, acrescente o bloco ao final ou atualize o que já estiver lá.
   O Codex lê primeiro um `AGENTS.override.md`, se existir, no lugar do `AGENTS.md` da mesma pasta, e para de juntar arquivos ao passar de 32 KiB no total. Se houver um override, mostre-o à pessoa antes de seguir. O `AGENTS.md` do projeto vale para todos que usam o repositório; para só você, use o `~/.codex/AGENTS.md`.
2. Skills (opcional, recomendado): copie cada pasta de `skills/` e de `fluxos/` para `.agents/skills/` do projeto ou `~/.agents/skills/` (todos). Se já existir uma pasta com o mesmo nome, pare e pergunte. Para chamar uma skill pelo nome, digite `$` e o nome (por exemplo `$retomar`) ou use `/skills`. Para atualizar, troque as pastas pelas do pacote novo.
3. Peça para a pessoa abrir uma sessão nova do Codex para o teste.

**Claude Code**
1. Plugin: peça para a pessoa digitar `/plugin marketplace add CalebeMG/skills`. Depois, conforme o escopo:
   - só você neste projeto: `/plugin install metodo-ia` (só o nome) e, na tela do plugin, a opção de instalar só neste repositório (escopo local); no terminal, fora da sessão, `claude plugin install metodo-ia@calebemg-skills --scope local`;
   - todos que usam o repositório: a opção para todos os colaboradores (escopo de projeto, `--scope project`), que grava `.claude/settings.json`; cada colaborador ainda instala uma vez;
   - todos os seus projetos: `/plugin install metodo-ia@calebemg-skills`, que instala direto no escopo de usuário.
   Atualização: este marketplace não se atualiza sozinho por padrão. Em `/plugin`, aba **Marketplaces**, escolha `calebemg-skills` e ligue a atualização automática, ou atualize quando quiser com `claude plugin update metodo-ia@calebemg-skills`. Os comandos do plugin têm o nome dele na frente: `/metodo-ia:retomar`, `/metodo-ia:salvar-memoria`, `/metodo-ia:novo-projeto`, `/metodo-ia:organizar-pasta`.
2. Guia: a partir da versão 1.5.0, o plugin entrega o guia em cada sessão nova do Claude Code (terminal, IDE ou aba Code do app) e não é preciso colar nada. Se o teste do passo 5 falhar, coloque o bloco com `INSTRUCOES.md` no `CLAUDE.md` do projeto (só este) ou em `~/.claude/CLAUDE.md` (todos), criando o arquivo ou acrescentando ao final, como no Codex.
3. Peça uma sessão nova para o teste.

**Claude app (claude.ai ou desktop)**
1. Só este projeto: em **Projetos**, abra ou crie o projeto, edite as **instruções do projeto** e cole o bloco com o texto completo de `INSTRUCOES.md`, depois do que já estiver lá. Para todas as conversas: em **Configurações**, no campo de preferências pessoais, cole o bloco com `NUCLEO.md`, também sem apagar o que a pessoa já escreveu.
2. Opcional: em claude.ai ou no app desktop, abra **Plugins → Adicionar → Adicionar marketplace → Adicionar de um repositório** (em inglês, **Customize → Plugins → Add → Add marketplace → Add from a repository**), informe `CalebeMG/skills`, clique em **Sincronizar** e adicione o **metodo-ia**. As skills e os comandos passam a valer no chat, no Cowork e no Claude Code, e o plugin acompanha o repositório com **Sincronizar automaticamente** ligado. Se a pessoa já tiver enviado skills do método à conta, desative as antigas para não haver duas versões. O passo 1 continua obrigatório: os hooks do plugin rodam no Cowork e no Claude Code, mas não no chat, então o plugin não entrega o guia nas conversas.
3. Abra uma conversa nova (dentro do projeto, se escolheu projeto) para o teste.

**ChatGPT**
1. Só este projeto: crie um projeto pelo **+** ao lado de **Projetos** (em **Memória**, prefira **Memória somente no projeto**, para conversas antigas não interferirem) ou abra um existente. Depois, no **…** ao lado de **Compartilhar**, abra **Configurações do projeto → Instruções**, cole o bloco com o texto completo de `INSTRUCOES.md` depois do que já estiver lá e clique em **Salvar**.
2. Para todas as conversas: em **Configurações → Personalização → Instruções personalizadas**, cole o bloco com `NUCLEO.md` depois do que já estiver lá. No plano gratuito o campo aceita cerca de 1.500 caracteres, e o `NUCLEO.md` cabe. Alguns planos pagos aceitam até 5.000, e aí o `INSTRUCOES.md` completo (cerca de 3.800) cabe. Se o campo recusar o texto completo, use o `NUCLEO.md`. Se nem ele couber junto com o que a pessoa já tem, pare e pergunte o que ela prefere.
3. Opcional: adicione aos arquivos do projeto os módulos de `colar/` que a pessoa for usar (por exemplo `colar/memoria-do-projeto.md`). Abra uma conversa nova para o teste.

**Outro**
1. Procure o campo de instruções persistentes (instruções do sistema, do projeto, do espaço de trabalho ou um arquivo de regras como `AGENTS.md`) e cole o bloco com `INSTRUCOES.md`, sem apagar o que já existe. Se o campo for pequeno, use `NUCLEO.md`.
2. Se o ambiente aceitar `SKILL.md`, use as pastas de `skills/` e `fluxos/` no lugar que ele indicar. Se não aceitar, os mesmos módulos estão em `colar/` como texto.
3. Sem campo persistente, explique que a pessoa precisará colar `NUCLEO.md` no começo de cada conversa nova.

### 3. Mostre o plano e espere o OK

Antes de mudar qualquer coisa, diga em até cinco linhas: o ambiente identificado, o escopo (todos os projetos ou só este), o que já existe no destino e será preservado, o que você vai fazer, o que a pessoa vai precisar fazer e como desfazer. Espere a aprovação.

### 4. Aplique

- Se você pode escrever arquivos, faça as mudanças aprovadas e confira relendo o arquivo: há um único bloco do método, e o texto fora dele está igual ao de antes.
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

Diga o que foi instalado e onde, o resultado do teste e o que ficou sem verificar. Explique como desfazer: apagar só o bloco, da linha de início à de fim, ou desinstalar o plugin. Nunca limpe o campo ou o arquivo inteiro, porque o que está fora do bloco é da pessoa. Não guarde nem envie dados pessoais da pessoa.

---
name: memoria-do-projeto
description: Use em projetos que duram mais de uma sessão ou em conversas longas: lê o MEMORIA.md no início, atualiza-o sozinho nos marcos e permite retomar o trabalho numa sessão nova sem reexplicar tudo.
---

# Memória do projeto

> Versão 1.0 · 2026-12-12 · Fonte: github.com/CalebeMG/skills

Mantenha um arquivo **MEMORIA.md** com tudo o que é preciso para continuar o projeto, para que:
- uma **sessão nova** retome o trabalho de onde parou, sem o usuário reexplicar nada;
- uma **sessão longa** não perca decisões e detalhes quando a conversa for resumida.

A memória é útil só enquanto for **curta, atual e confiável**. Ela não é um diário: é o estado do projeto.

## 1. No início da sessão

1. **Procure o MEMORIA.md**: na raiz do projeto, nos arquivos do projeto ou na conversa (o usuário pode ter colado).
2. **Se existir**: leia inteiro antes de qualquer outra coisa. Depois diga em 2 ou 3 linhas onde o projeto está e qual é o próximo passo, e confirme se continua daí. Ex.: "Pelo MEMORIA.md: o roteiro está pronto e falta a narração. Sigo por aí?"
3. **Se não existir** e o trabalho for durar mais de uma sessão: ofereça criar um. Se o usuário aceitar, crie a partir do modelo abaixo assim que o objetivo estiver claro.
4. **Se a memória contradizer o que você vê** (arquivos, código, o que o usuário diz agora): o que é atual vence. Avise e corrija a memória.

## 2. Quando atualizar (sozinho, nos marcos)

Atualize sem esperar pedido quando:
- uma **decisão** importante for tomada ou mudada;
- uma **etapa** for concluída ou o próximo passo mudar;
- surgir uma **restrição, preferência ou premissa** nova do usuário;
- a conversa estiver **ficando longa** (muitas trocas, arquivos grandes, sinais de que o início pode ser esquecido);
- o usuário indicar que vai **parar** ("por hoje é isso", "depois continuo").

Atualize também sempre que o usuário pedir ("salva a memória", "atualiza o MEMORIA.md").

**Não atualize** a cada resposta, nem por detalhes que não mudam o próximo passo. Junte várias mudanças pequenas numa única atualização.

## 3. Como atualizar

- **Confira antes de escrever.** A atualização costuma acontecer quando a conversa já está longa e a sua lembrança é menos confiável. Antes de registrar um fato (o que está pronto, um nome de arquivo, um número), confira na fonte: reabra o arquivo, olhe o projeto ou procure na conversa. O que não der para conferir entra marcado como *(não verificado)*.
- **Reescreva** as seções de estado (Estado atual, Em aberto). Não acrescente por cima.
- **Decisões**: uma linha cada, com o motivo e quem decidiu. Marque "usuário" quando ele decidiu e "sugestão da IA, aprovada" quando ele só concordou. Nunca registre uma sugestão sua como decisão dele.
- **Tentativas que não deram certo**: registre o que foi tentado e falhou, com o motivo em uma linha, para a próxima sessão não repetir o mesmo caminho. Retire o item quando ele deixar de importar.
- **Para retomar**: mantenha no fim do arquivo um prompt curto, pronto para colar numa sessão nova, com o objetivo e o próximo passo. Reescreva-o a cada atualização.
- **Histórico**: mantenha só as últimas 5 sessões, uma linha cada. Junte as mais antigas numa linha de resumo.
- **Limite de ~150 linhas.** Passou disso: resuma o histórico, retire itens resolvidos e junte decisões parecidas.
- **Não guarde** senhas, tokens, dados pessoais sensíveis, nem nada que já esteja claro nos próprios arquivos do projeto (como o código ou o documento final). Aponte o arquivo em vez de copiar.
- Escreva a memória no **idioma do usuário**.
- Atualize a data e o número da sessão no topo.

Depois de atualizar, avise em **uma linha** o que mudou. Ex.: "Memória atualizada: decisão sobre a trilha e novo próximo passo."

## 4. Onde salvar

- **Se você consegue gravar arquivos** (Claude Code, Cursor, Codex, Copilot e outros agentes de código): edite o `MEMORIA.md` na raiz do projeto diretamente. Na primeira vez, garanta que ele seja carregado automaticamente nas próximas sessões:
  - **Claude Code**: adicione a linha `@MEMORIA.md` ao `CLAUDE.md` (crie o arquivo se não existir).
  - **Outros agentes**: adicione ao `AGENTS.md` (ou ao arquivo de regras da ferramenta) a linha: "No início de cada sessão, leia o MEMORIA.md e siga a skill memoria-do-projeto."
- **Se você não consegue gravar arquivos** (apps de chat como Claude, ChatGPT e Gemini): entregue o **MEMORIA.md completo** atualizado, como arquivo para baixar quando der, ou num bloco de código. Peça ao usuário para **substituir** o arquivo antigo nos arquivos do projeto. Nunca entregue só as partes alteradas: o usuário precisa de um arquivo inteiro para substituir.

## 5. No fim da sessão

Quando o usuário for parar, faça a atualização final e termine com:
- o **próximo passo** em uma frase;
- onde o MEMORIA.md está (ou o lembrete de substituir o arquivo, nos apps de chat);
- para retomar: abrir uma sessão nova com o arquivo disponível e colar o prompt da seção "Para retomar" (ou só dizer "continua").

## Integração com a skill entender-antes-de-fazer

Se a skill **entender-antes-de-fazer** estiver disponível e um briefing tiver sido confirmado, use o briefing para preencher Objetivo, Critério de sucesso, Escopo, Decisões e Premissas. Sem essa skill, preencha essas seções com o que o usuário disser.

## Modelo do MEMORIA.md

Copie este modelo ao criar a memória. Remova as seções que não fizerem sentido para o projeto.

```markdown
# Memória do projeto: <nome do projeto>

> Atualizado em AAAA-MM-DD · sessão N · gerado com a skill memoria-do-projeto

## 🎯 Objetivo
<O resultado que o projeto busca, em 1–3 frases.>

## ✅ Critério de sucesso
<Como saber que ficou bom.>

## 📦 Escopo
- **Dentro:** ...
- **Fora:** ...
- **Para depois:** ...

## 📍 Estado atual
- **Pronto:** ...
- **Em andamento:** ...
- **Próximo passo:** <a primeira coisa a fazer na próxima sessão>

## 🧭 Decisões
- AAAA-MM-DD · <decisão> · porque <motivo> · <usuário | sugestão da IA, aprovada>

## 📌 Premissas, restrições e preferências
- ...

## ❓ Em aberto
- <dúvidas, riscos e problemas sem solução ainda>

## 🚧 Tentativas que não deram certo
- <o que foi tentado> · não funcionou porque <motivo>

## 🗂️ Arquivos e referências
- `<arquivo ou link>`: <para que serve>

## 🕓 Histórico
- Sessão N (AAAA-MM-DD): <o que foi feito, em uma linha>
- Sessões 1–M: <resumo das mais antigas em uma linha>

## ▶️ Para retomar
> Leia este MEMORIA.md inteiro. Estamos trabalhando em <objetivo em uma frase>.
> O próximo passo é <próximo passo>. Confira o estado atual antes de começar e me diga se algo mudou.
```

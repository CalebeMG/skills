# Histórico

## Próxima versão (em integração)

- A montagem (`scripts/colecao.py`) calcula e confere tudo em memória antes de gravar. Gera os pacotes numa área temporária, confere o conteúdo e só então os move para `dist/`. Motivo: com `VERSION` nova e o README sem o link, `montar` falhava depois de já ter alterado os manifestos, o guia, o núcleo, a cópia do plugin e criado os pacotes (6 arquivos alterados e 2 criados num ensaio sobre a 1.5.3). Controle: com a mesma entrada, a montagem agora falha sem alterar nenhum arquivo.
- Um pacote publicado não é regravado. Se as fontes mudam e a versão não, `montar` e `pacote` param e pedem nova versão. `dist/SHA256SUMS` registra o hash de cada pacote, e `validar` (inclusive na CI) acusa um pacote alterado depois de publicado. As versões anteriores continuam em `dist/`. Motivo: o `metodo-ia-universal-v1.5.3.zip` mudou depois de publicado (a5b5666, só o `LEIAME.md` interno, de 59.083 para 59.212 bytes), e o Claude Code só atualiza um plugin quando a versão muda. O registro parte dos arquivos atuais, então o hash da 1.5.3 é o do zip corrigido.
- Reprodutibilidade definida por conteúdo: as mesmas fontes geram as mesmas entradas, com os mesmos nomes e bytes. Remontar a 1.5.3 no Linux gerou também os mesmos bytes, mas os bytes podem variar com o zlib de cada sistema.
- `pacote` com um nome desconhecido mostra as opções em vez de um erro interno.
- `validar` confere os limites da especificação Agent Skills em cada `SKILL.md` (nome até 64 caracteres, descrição até 1.024), exige que todo módulo citado em negrito (`**nome-do-modulo**`) exista e compara o hook com o comando revisado no script, sem executar o texto do `hooks.json`. Um teste executa esse comando numa cópia isolada do plugin e exige a saída idêntica a `INSTRUCOES.md`. Motivo: na 1.5.3 a validação só procurava o caminho do guia no comando, então um hook que imprimisse só o caminho passava. Casos em `tests/test_colecao.py`, classe `Integrity`; controles: o hook atual e a recusa de `a--b`, que já existia.
- Pacotes só com arquivos declarados: cada skill e fluxo leva `SKILL.md` e os arquivos listados em `scripts/colecao.py` (hoje só `USO.md` e `organizar.py` do organizador), e `plugin/` tem uma lista fixa. Um arquivo a mais faz `validar`, `montar` e `pacote` pararem sem gravar nada, e `montar` não apaga mais um arquivo estranho em `plugin/skills/`. Motivo: na 1.5.3 qualquer arquivo esquecido numa pasta de skill entrava no plugin, no zip universal e no pacote individual. Casos com nota fictícia em `tests/test_colecao.py`, classe `DeclaredContent`; controle: os arquivos declarados continuam no pacote.
- `MEMORIA.md` público reescrito só com o produto: sai o contexto pessoal do desenvolvimento, que fica na memória privada. O texto anterior continua no histórico do Git.
- Dependências dos fluxos declaradas no cabeçalho (`metadata`: `requer` e `opcional`), fluxos 3.1. A validação exige que cada fluxo declare exatamente as skills que cita. O pacote individual de um fluxo traz as skills obrigatórias e o `colar.md` com os textos delas; em `colar/`, o texto do fluxo começa com "Requer:". A `criar-skill` 2.3 leva o modelo (`modelo.md`, cópia conferida de `templates/SKILL.md`), que antes ficava só no repositório. Motivo: na 1.5.3 o pacote de `retomar` vinha só com o roteiro e não funcionava sozinho. Casos em `tests/test_colecao.py`, classe `Dependencies`; controle: os demais testes, numa montagem simulada da 1.6.0.
- Testes novos (`tests/test_colecao.py`, classe `Publication`), numa cópia isolada do repositório:
  - versão sem link e núcleo acima do limite: falham sem alterar nada;
  - skill alterada sem nova versão: é recusada;
  - pacote publicado e alterado: é detectado;
  - montar sem mudanças: não altera nada;
  - nova versão: preserva as anteriores;
  - duas montagens: mesmo conteúdo.

## 1.5.3

- `INSTALAR.md` avisa que uma cópia do guia (`AGENTS.md`, `CLAUDE.md` ou texto colado) não se atualiza sozinha: antes de instalar, a IA procura um guia já presente e propõe retirá-lo quando o plugin for entregar o guia, e no teste de versão trata duas versões citadas como sinal de cópia antiga. Motivo: depois do merge da 1.5.2, o plugin se atualizou sozinho, mas numa pasta com `AGENTS.md` 1.5.1 a IA tratou a versão antiga como a do projeto (tests/resultados.md). Sem mudança no guia, nas skills ou nos fluxos.

## 1.5.2

- `INSTALAR.md` corrigido com o que a instalação real mostrou: o caminho de menus de claude.ai e do app desktop para adicionar o marketplace (conferido na tela em português), o plugin na conta como forma de manter as skills atualizadas, o aviso de que os hooks do plugin não rodam no chat do Claude app (o guia continua precisando ir nas instruções), o caminho das instruções do projeto no ChatGPT com memória isolada, e os limites do campo de instruções personalizadas (cerca de 1.500 no plano gratuito, até 5.000 em alguns pagos). Motivo: os menus tinham sido escritos de memória e a validação de 13/12 encontrou diferenças (tests/resultados.md). Sem mudança no guia, nas skills ou nos fluxos.

## 1.5.1

- Os quatro fluxos (`novo-projeto`, `retomar`, `salvar-memoria`, `organizar-pasta`) viram roteiros curtos que só indicam a skill de cada etapa. O que eles tinham de próprio passou para as skills: a ordem de leitura, a resposta em quatro linhas e o caso sem memória para `memoria-do-projeto`, junto com a marca *(não verificado)* e a atualização na hora; o recorte de uma pasta só e o destino por tipo de pasta para `organizar-computador`; a pasta de destino e a estrutura mostrada ao final para `projeto-sdd`. Motivo: a mesma regra estava em até cinco arquivos e cada ajuste num deles deixava os outros com a versão antiga (R12.4; avaliação independente, seções 3.2 e 3.3). O fluxo pedido pelo nome continua existindo e chega às mesmas regras da skill que concorre com ele. Controles que precisam continuar funcionando: a retomada sem perguntas repetidas (consulta de estado sem alterar arquivos) e a organização sem aprovação limitada ao plano. Sem avaliação comportamental nesta versão.

## 1.5.0

- O guia passa a chegar à IA sem ser colado: no Claude Code, o plugin o carrega no início de cada sessão; o pacote traz `AGENTS.md` para agentes que leem esse arquivo; `NUCLEO.md` cabe em campos curtos de instruções; `INSTALAR.md` orienta a própria IA a configurar o método no ambiente em que está. Motivo: em todas as avaliações até a 1.4.2 o guia só funcionou quando colado à mão, e o plugin instalava as skills sem ele.
- O guia traz a versão no topo, para a IA dizer qual está ativa. Motivo: uma conta usada na avaliação tinha skills antigas sem nenhum aviso.
- O guia passa a encaminhar para os procedimentos instalados sem esperar o nome e a oferecer o registro do estado nos marcos de um trabalho. Motivo: conferir antes de dizer “pronto” e salvar a memória dependiam de skills que só são lidas depois de acionadas.
- Resultados das avaliações anteriores registrados em `tests/resultados.md`.

## 1.4.2

- Quando a pessoa ainda está descobrindo o que precisa, o assistente apresenta uma proposta breve e aguarda aprovação mesmo em tarefas simples. Preserva aprovações e delegações anteriores.

## 1.4.1

- No Windows, o organizador move e desfaz sem exigir permissão para criar links físicos. Se o destino aparecer durante a operação, preserva os dois arquivos e interrompe o lote.
- A montagem grava os manifestos com a mesma quebra de linha nos dois sistemas.

## 1.4.0

- Distingue discussão, análise autorizada e execução desde o primeiro pedido.
- Usa exemplos para descobrir restrições de uso e adaptar as opções ao público.
- Pede aprovação do plano em projetos complexos e evita repetir decisões ou investigações já resolvidas.

## 1.3.0

- Comparação de alternativas com critérios comuns e distinção entre preferência e evidência.
- Análise de dependências, preservação do escopo e verificação de regressões.
- Handoff de continuidade e de revisão independente na própria memória.
- Revisão de regras existentes antes de criar novas instruções.

## 1.2.0

- A coordenação passa para `INSTRUCOES.md`. Quem usava `coordenar-trabalho` pode colar o guia nas instruções do projeto.
- Projetos pequenos usam uma lista de tarefas com evidências. A matriz fica reservada a dependências complexas ou auditorias.
- O planejamento de pastas funciona sem executar programas. As proteções de movimentação e reversão foram mantidas.
- A montagem sincroniza versões dos manifestos e distribui o guia nos dois pacotes.

## 1.1.0

- Uso por texto, anexos, diretórios de skills e plugin opcional. Coordenação e diagnóstico independentes.
- Correção dos cabeçalhos YAML e da ordem de pesquisa, briefing e especificação.
- Revisão proporcional, rastreabilidade, retomada sem escrita e análise de impacto.
- Organização com simulação, registro persistente, retomada e reversão.
- Validação automatizada, cenários de avaliação e pacotes reproduzíveis.

## 1.0.4

- Base anterior com oito skills, quatro comandos e um revisor.

# Método IA

**Diminuir a distância entre o que uma IA é capaz de fazer e o que qualquer pessoa consegue obter dela.**

O Método IA nasceu com o objetivo de permitir que qualquer pessoa utilize a inteligência artificial como um usuário experiente, sem precisar dominar técnicas de prompt, conhecer ferramentas específicas ou orientar cada etapa do trabalho.

Cada instrução pode ser usada como texto comum. A execução depende dos recursos e permissões de cada ambiente.

> English: portable instructions written in Portuguese. Paste a guide into a chat or use the Markdown files in a compatible agent. Reply in the user's language.

## Comece em qualquer IA

**O jeito mais simples:** baixe o [pacote universal](dist/metodo-ia-universal-v1.5.3.zip), entregue-o à sua IA e peça “Instale o Método IA seguindo o INSTALAR.md.” A IA identifica o ambiente e diz o que fazer, em geral um único passo. Depois disso, converse normalmente: não é preciso citar o método nem as skills.

| Onde você usa | O que fica ativo sozinho |
|---|---|
| Claude Code com o [plugin](plugin/README.md) ([arquivo .plugin](dist/metodo-ia-v1.5.3.plugin)) | O guia é carregado no início de cada sessão por um hook, e as skills ficam disponíveis. |
| Codex, Copilot, Cursor e outros agentes que leem `AGENTS.md` | O `AGENTS.md` do pacote, copiado para a raiz do projeto. |
| Apps de chat (Claude, ChatGPT, Gemini) | O texto colado uma vez nas instruções do projeto ou nas instruções personalizadas. Se o campo for curto, use `NUCLEO.md`. |

Para saber se está ativo, pergunte “Qual versão do Método IA você está usando?”. A resposta deve ser a versão do pacote.

Exemplo de uso: “Retome com o MEMORIA.md anexado. Confira o que mudou e continue pela primeira tarefa pendente. Se não puder salvar, entregue a atualização em Markdown.”

## Como transferir o trabalho para outra IA

Use [memoria-do-projeto](skills/memoria-do-projeto/SKILL.md) e peça uma das duas modalidades. O resultado pode ser copiado para outra conversa.

- **“Faça um handoff de continuidade.”** Inclui as decisões, o que preservar, as pendências e a próxima ação.
- **“Prepare um handoff de revisão independente.”** Fornece a entrega, os dados e critérios necessários para conferir o trabalho, sem revelar o parecer anterior.

## Quando detalhar o plano

Para uma correção pontual, basta o pedido. Para um projeto pequeno, anote as tarefas e a evidência junto de cada uma. Use uma matriz quando as dependências dificultarem a conferência ou houver exigência de auditoria.

O guia substitui a antiga skill `coordenar-trabalho`. Se usava essa skill isoladamente, troque seu conteúdo pelo de `INSTRUCOES.md`. O planejamento de pastas funciona em texto. O utilitário local é opcional e só entra em cena para movimentações aprovadas.

## 📚 Catálogo

| Skill | Categoria | O que faz |
|---|---|---|
| [**entender-antes-de-fazer**](skills/entender-antes-de-fazer/SKILL.md) | Produtividade | Ajusta as perguntas ao risco e às decisões pendentes. |
| [**memoria-do-projeto**](skills/memoria-do-projeto/SKILL.md) | Produtividade | Registra decisões e prepara a retomada com ou sem escrita. |
| [**pesquisar-referencias**](skills/pesquisar-referencias/SKILL.md) | Produtividade | Compara fontes e alternativas quando a pesquisa puder influenciar o resultado. |
| [**projeto-sdd**](skills/projeto-sdd/SKILL.md) | Organização | Organiza objetivos e tarefas conforme o tamanho do projeto. |
| [**organizar-computador**](skills/organizar-computador/SKILL.md) | Organização | Planeja pelo método PARA e permite simular, mover e desfazer com registro local e aprovação. |
| [**revisar-entrega**](skills/revisar-entrega/SKILL.md) | Qualidade | Confere critérios com evidências e sinaliza o que ficou sem verificação. |
| [**licoes-aprendidas**](skills/licoes-aprendidas/SKILL.md) | Qualidade | Retrospectiva no fim de etapas e projetos: registra o que funcionou e o que não funcionou e propõe melhorias nas skills, que só entram com aprovação. |
| [**criar-skill**](skills/criar-skill/SKILL.md) | Meta | Cria e testa instruções portáteis. |
| [**diagnosticar-problema**](skills/diagnosticar-problema/SKILL.md) | Qualidade | Investiga causas e verifica regressões. |

## Fluxos em linguagem natural

Cada fluxo é um roteiro curto que encadeia as skills na ordem certa. As regras ficam só nas skills: cada fluxo declara as que exige (`requer`) e as opcionais. O pacote individual de um fluxo já traz as obrigatórias, e o texto em `colar/` começa dizendo quais colar junto.

- [Iniciar projeto](fluxos/novo-projeto/SKILL.md)
- [Retomar](fluxos/retomar/SKILL.md)
- [Salvar memória](fluxos/salvar-memoria/SKILL.md)
- [Organizar pasta](fluxos/organizar-pasta/SKILL.md)

## Manutenção

Edite `INSTRUCOES.md` para mudar a coordenação, ou `skills/` e `fluxos/` para mudar os procedimentos. A montagem copia as fontes para o plugin e gera os pacotes. Para criar uma skill, copie o [modelo](templates/SKILL.md), preencha nome, versão e descrição e atualize o catálogo e os [cenários](tests/cenarios.json). A versão da distribuição vem de VERSION. As skills têm versões próprias.

Com Python 3.10 ou posterior e PyYAML:

```sh
python -m pip install -r requirements-dev.txt
python scripts/colecao.py montar
python scripts/colecao.py validar
python -m unittest discover -s tests
```

Para publicar uma versão, ajuste `VERSION` e os links dos pacotes neste README antes de montar. A montagem confere tudo antes de gravar e, se algo falhar, não altera nenhum arquivo. Ela atualiza os manifestos e registra o hash de cada pacote em `dist/SHA256SUMS`. Um pacote publicado não muda: se as fontes mudarem sem nova versão, a montagem para e pede outra versão. As versões anteriores continuam em `dist/`. Gere pacotes individuais somente sob demanda com `python scripts/colecao.py pacote memoria-do-projeto` ou use `--all` no lugar do nome. Os arquivos ficam em `dist/individuais/`. Consulte o [histórico](CHANGELOG.md), o [roteiro de avaliação](tests/README.md) e o [uso do organizador](skills/organizar-computador/USO.md).

## 🔒 Boas práticas

- Não coloque senhas, tokens nem dados pessoais nas skills: este repositório é público.
- Memória de desenvolvimento, respostas de testes e registros privados ficam fora deste repositório. A montagem só empacota os arquivos declarados em `scripts/colecao.py` e para se encontrar outro.
- Mantenha cada skill focada em **um tipo de tarefa**.
- Prefira instruções claras e concretas a textos longos e genéricos.

---

## 📄 Licença

[CC BY-NC-SA 4.0](LICENSE): use, compartilhe e adapte à vontade, **sem fins comerciais**, dando o crédito e mantendo a mesma licença nas adaptações. Uso comercial só com autorização.

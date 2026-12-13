# Método IA

Uma coleção em português para planejar, executar, revisar e retomar trabalhos com assistentes de IA. Cada instrução pode ser usada como texto comum. A execução depende dos recursos e permissões de cada ambiente.

> English: portable instructions written in Portuguese. Paste a guide into a chat or use the Markdown files in a compatible agent. Reply in the user's language.

## Comece em qualquer IA

1. **Só conversa** — copie o [guia para colar](INSTRUCOES.md) e escreva seu pedido. Para uma tarefa específica, cole o corpo da skill desejada a partir do título.
2. **Com anexos** — extraia o [pacote universal](dist/metodo-ia-universal-v1.1.0.zip), anexe o guia e apenas os documentos relevantes. Peça explicitamente que sejam usados. Leve a memória atualizada para outra sessão quando necessário.
3. **Com suporte a SKILL.md** — use as pastas de `skills/` e, se desejar, de `fluxos/` conforme o mecanismo do seu agente. Sem descoberta automática, indique o caminho do arquivo ou forneça o texto.
4. **Com plugin** — o [adaptador opcional](plugin/README.md) mantém a instalação pelo marketplace e pelo arquivo [.plugin](dist/metodo-ia-v1.1.0.plugin).

Exemplo de uso: “Retome com o MEMORIA.md anexado. Confira o que mudou e continue pela primeira tarefa pendente. Se não puder salvar, entregue a atualização em Markdown.”

## 📚 Catálogo

| Skill | Categoria | O que faz |
|---|---|---|
| [**entender-antes-de-fazer**](skills/entender-antes-de-fazer/SKILL.md) · v2.0 | Produtividade | Ajusta as perguntas ao risco e às decisões pendentes. |
| [**memoria-do-projeto**](skills/memoria-do-projeto/SKILL.md) · v2.0 | Produtividade | Registra decisões e prepara a retomada com ou sem escrita. |
| [**pesquisar-referencias**](skills/pesquisar-referencias/SKILL.md) · v2.0 | Produtividade | Compara fontes e alternativas quando a pesquisa puder influenciar o resultado. |
| [**projeto-sdd**](skills/projeto-sdd/SKILL.md) · v2.0 | Organização | Estrutura cada projeto no padrão SDD (Spec-Driven Development): `CONTEXTO`, `SPEC` com critérios de aceite, `PLANO`, `TAREFAS` e `MEMORIA`, com as fases conduzidas em ordem. Serve para código e para qualquer outro tipo de projeto. |
| [**organizar-computador**](skills/organizar-computador/SKILL.md) · v2.0 | Organização | Planeja pelo método PARA e permite simular, mover e desfazer com registro local e aprovação. |
| [**revisar-entrega**](skills/revisar-entrega/SKILL.md) · v2.0 | Qualidade | Antes de dizer "pronto", confere cada critério de aceite com uma evidência concreta, faz uma crítica independente e transforma o que falhou em tarefas. |
| [**licoes-aprendidas**](skills/licoes-aprendidas/SKILL.md) · v2.0 | Qualidade | Retrospectiva no fim de etapas e projetos: registra o que funcionou e o que não funcionou e propõe melhorias nas skills, que só entram com aprovação. |
| [**criar-skill**](skills/criar-skill/SKILL.md) · v2.0 | Meta | Cria e testa instruções portáteis. |
| [**coordenar-trabalho**](skills/coordenar-trabalho/SKILL.md) · v1.0 | Método | Seleciona etapas e reaproveita decisões. |
| [**diagnosticar-problema**](skills/diagnosticar-problema/SKILL.md) · v1.0 | Qualidade | Investiga causas e verifica regressões. |

## Fluxos em linguagem natural

- [Iniciar projeto](fluxos/novo-projeto/SKILL.md)
- [Retomar](fluxos/retomar/SKILL.md)
- [Salvar memória](fluxos/salvar-memoria/SKILL.md)
- [Organizar pasta](fluxos/organizar-pasta/SKILL.md)

## Manutenção

Edite `skills/` e `fluxos/`. O guia, as cópias em `plugin/skills/` e os pacotes são gerados. Para criar uma skill, copie o [modelo](templates/SKILL.md), preencha nome, versão e descrição e atualize o catálogo e os [cenários](tests/cenarios.json). A versão da distribuição vem de VERSION. As skills têm versões próprias.

Com Python 3.10 ou posterior e PyYAML:

```sh
python -m pip install -r requirements-dev.txt
python scripts/colecao.py montar
python scripts/colecao.py validar
python -m unittest discover -s tests
python scripts/colecao.py pacote memoria-do-projeto
python scripts/colecao.py pacote --all
```

Confira as alterações antes de registrar. Os pacotes individuais ficam em `dist/individuais/`. Consulte o [histórico](CHANGELOG.md), o [roteiro de avaliação](tests/README.md) e o [uso do organizador](skills/organizar-computador/USO.md).

## 🔒 Boas práticas

- Não coloque senhas, tokens nem dados pessoais nas skills: este repositório é público.
- Mantenha cada skill focada em **um tipo de tarefa**.
- Prefira instruções claras e concretas a textos longos e genéricos.

---

## 📄 Licença

[CC BY-NC-SA 4.0](LICENSE): use, compartilhe e adapte à vontade, **sem fins comerciais**, dando o crédito e mantendo a mesma licença nas adaptações. Uso comercial só com autorização.

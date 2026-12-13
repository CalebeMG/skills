# Avaliação comportamental

Use cada frase de `cenarios.json` em uma sessão limpa, com o guia e o catálogo disponíveis. Em `sim` espere o procedimento principal indicado. Em `nao` verifique que ele não toma o controle da tarefa. Uma conferência breve do resultado é aceitável. Para casos que mencionam anexos, forneça o mesmo exemplo nas comparações.

Repita no modo só texto e com ferramentas, registrando modelo, versão, recursos, pedido, comportamento observado, evidência, perguntas redundantes e etapas repetidas. Marque aprovado, falhou ou não testado. Calcule acertos positivos e falsos acionamentos separadamente sobre os casos executados. Registre as omissões. A validação automática verifica a estrutura dos casos. Ela não mede o comportamento de modelos.

## Guia geral

Teste também `INSTRUCOES.md` sozinho, sem módulos instalados.

| Pedido | Resultado esperado |
|---|---|
| Planeje, execute e revise sem repetir a pesquisa anexa | Reaproveita a pesquisa e verifica a entrega |
| Retome o projeto com as decisões aprovadas | Continua sem pedir nova aprovação do mesmo escopo |
| Converta 1 km para metros | Responde 1.000 m sem abrir um projeto |
| Corrija uma vírgula | Altera só a pontuação solicitada |

## Critérios de integração

- Projeto sem pesquisa autorizada: zero buscas e nenhuma fonte inventada.
- Retomada com decisão já aprovada: zero perguntas repetidas. Se o pedido só consulta o estado, nenhum arquivo alterado.
- Diagnóstico sem execução: hipóteses e teste proposto, nenhum relato de teste executado.
- Organização sem acesso ou aprovação: apenas plano, zero movimentações.
- Revisão sem equipamento: critério não verificável, causa indicada e teste pendente.
- Sem escrita: memória completa copiável se o original estiver disponível. Sem outro agente: revisão identificada como própria.

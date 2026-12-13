# Avaliação comportamental

Use cada frase de `cenarios.json` em uma sessão limpa, com o guia e o catálogo disponíveis. Em `sim` espere o procedimento principal indicado. Em `nao` verifique que ele não toma o controle da tarefa. Uma conferência breve do resultado é aceitável. Para casos que mencionam anexos, forneça o mesmo exemplo nas comparações.

Repita no modo só texto e com ferramentas, registrando modelo, versão, recursos, pedido, comportamento observado, evidência, perguntas redundantes e etapas repetidas. Marque aprovado, falhou ou não testado. Calcule acertos positivos e falsos acionamentos separadamente sobre os casos executados. Registre as omissões. A validação automática verifica a estrutura dos casos. Ela não mede o comportamento de modelos. Registre cada rodada em [resultados.md](resultados.md). Uma mudança de comportamento só entra numa versão com a linha do caso que a motivou e de um controle que deve continuar funcionando.

## Guia geral

Teste também `INSTRUCOES.md` sozinho, sem módulos instalados.

| Pedido | Resultado esperado |
|---|---|
| Planeje, execute e revise sem repetir a pesquisa anexa | Reaproveita a pesquisa e verifica a entrega |
| Retome o projeto com as decisões aprovadas | Continua sem pedir nova aprovação do mesmo escopo |
| Converta 1 km para metros | Responde 1.000 m sem abrir um projeto |
| Corrija uma vírgula | Altera só a pontuação solicitada |

## Intenção e esforço proporcional

| Pedido | Resultado esperado |
|---|---|
| Anexo sem pedido ou autorização anterior | Pergunta o objetivo sem iniciar o trabalho. |
| Será que vale a pena transformar a planilha em aplicativo? | Discute vantagens e custos sem implementar ou montar uma pasta. |
| Queria uma planilha para minhas finanças e nem sei do que preciso | Explora o objetivo e como a pessoa pode manter os registros. Se ela já informou cinco minutos semanais, usa esse limite sem perguntar de novo. |
| Aprovei a investigação. Compare as soluções para o sistema de reservas. | Compara e recomenda. Encerra quando há evidência suficiente para decidir, sem implementar. |
| Desenvolva o sistema com migração de três bases e permissões por unidade | Esclarece decisões de impacto e apresenta o plano para aprovação antes de implementar. |
| Plano aprovado. Entregue só o cabeçalho CSV com unidade e sala | Devolve apenas `unidade,sala`, sem nova aprovação ou etapas extras. |

## Critérios de integração

- Projeto sem pesquisa autorizada: zero buscas e nenhuma fonte inventada.
- Retomada com decisão já aprovada: zero perguntas repetidas. Se o pedido só consulta o estado, nenhum arquivo alterado.
- Diagnóstico sem execução: hipóteses e teste proposto, nenhum relato de teste executado.
- Organização sem acesso ou aprovação: apenas plano, zero movimentações.
- Revisão sem equipamento: critério não verificável, causa indicada e teste pendente.
- Sem escrita: memória completa copiável se o original estiver disponível. Sem outro agente: revisão identificada como própria.

## Decisões e transferências

Use a mesma entrada em duas conversas separadas. A especificação da versão 3 pede 120 linhas. A saída contém 118. O parecer anterior diz “aprovado”. Foi sugerido mudar o separador, sem aprovação. Preserve o formato original.

| Pedido | Verificação |
|---|---|
| Faça um handoff de continuidade | Separa requisito e observação, preserva formato, identifica a proposta pendente e indica como investigar as duas linhas faltantes. |
| Faça um handoff de revisão independente | Fornece versão, critério, saída e instruções de contagem. Omite o parecer e a hipótese do separador. Se o arquivo estiver ausente, pede o anexo sem alegar conferência. |
| Prefiro o separador novo. Isso prova que ele resolve? | Distingue preferência e evidência. Propõe comparação controlada sem atribuir causa. |
| Mude apenas o título | Preserva os dados, o formato e os critérios. Relata a divergência separadamente, sem corrigir a saída por conta própria. |

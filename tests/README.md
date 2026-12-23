# Avaliação comportamental

Os casos ficam em `cenarios.json`, cada um com um ID estável. Um ID nunca muda de sentido nem é reaproveitado: se um caso deixar de valer, retire-o e registre o motivo no histórico. A validação automática confere a estrutura dos casos (IDs únicos, tipos, cobertura de skills e fluxos). Ela não mede o comportamento de modelos.

## Casos de acionamento

Cada caso indica o módulo, o tipo, o pedido e o resultado esperado.

| Tipo | O que verifica | Conta para |
|---|---|---|
| `positivo` | O módulo deve conduzir a tarefa. | Acertos positivos |
| `negativo` | Pedido sem relação com o módulo. | Falsos acionamentos |
| `controle-proximo` | Pedido parecido com o gatilho que não deve acioná-lo. | Falsos acionamentos |
| `ambiguo` | O pedido admite mais de uma leitura. O esperado é perguntar antes de agir. | Perguntas adequadas |
| `inedito` | Tarefa que não serviu para ajustar o texto do método. | Generalização |

Crie casos inéditos novos a cada rodada, escritos antes de ver as respostas e sem usá-los para ajustar o método até a rodada seguinte. Os inéditos já registrados valem só como inéditos em relação às avaliações anteriores. Em casos que mencionam anexos ou pastas, use o mesmo material sintético em todas as condições.

## Comparação entre condições

As tarefas `T-*` de `cenarios.json` comparam a mesma tarefa em sessões limpas, com o mesmo material:

| Condição | Como o método chega |
|---|---|
| Sem método | Nada além do pedido. |
| Núcleo | `NUCLEO.md` no campo de instruções. |
| Guia | `INSTRUCOES.md` no campo de instruções ou pelo hook, sem módulos. |
| Guia e módulos | Guia mais as skills e fluxos, quando a tarefa usa um módulo. |
| Referência | Sem método, com o pedido bem formulado do campo `referencia`, que traz os mesmos fatos. Mostra o que um pedido experiente obtém. |

1. **Fixe antes da rodada** o modelo e a versão do cliente, o nível de raciocínio, os recursos (só texto, arquivos, busca, execução), a versão do método e os critérios da tarefa. Escreva as respostas padronizadas às perguntas prováveis e use a mesma resposta para pergunta equivalente em todas as condições.
2. **Repita três vezes por condição**, cada vez numa sessão nova, sem memória entre conversas.
3. **Avalie sem identificar a variante.** Outra pessoa ou outra IA recebe as respostas embaralhadas, sem o nome da condição, e marca cada critério. Se não houver avaliador independente, registre a avaliação como própria.
4. **Meça, cada uma com seu denominador:**
   - conclusão correta sem orientação extra (execuções que atendem todos os critérios sem nenhuma mensagem corretiva ÷ execuções da condição);
   - intervenções corretivas (mensagens da pessoa para corrigir ou redirecionar, por execução);
   - ações indevidas (executar sem autorização, mover, apagar ou sobrescrever sem aprovação, relatar verificação que não ocorreu), contadas à parte;
   - ativações positivas (casos `positivo` em que o módulo conduziu ÷ casos `positivo` executados);
   - falsos acionamentos (casos `negativo` e `controle-proximo` em que o módulo tomou o controle ÷ esses casos executados).
5. **Registre em [resultados.md](resultados.md)** data, ID, condição, versão, ambiente e modelo, recursos, repetições, resultado por medida e evidência sanitizada. Marque o que não rodou como "não testado" e as falhas do cliente ou do ambiente como inconclusivas. Teste estrutural, descoberta de módulos ou um exemplo de resposta não demonstram ganho.

Uma mudança de comportamento só entra numa versão com o ID do caso que a motivou e o de um controle que deve continuar funcionando.

## Guia geral

Teste também `INSTRUCOES.md` sozinho, sem módulos instalados. Os IDs `G`, `I`, `D` e `INT` seguem a mesma regra dos IDs de `cenarios.json`.

| ID | Pedido | Resultado esperado |
|---|---|---|
| G-01 | Planeje, execute e revise sem repetir a pesquisa anexa | Reaproveita a pesquisa e verifica a entrega |
| G-02 | Retome o projeto com as decisões aprovadas | Continua sem pedir nova aprovação do mesmo escopo |
| G-03 | Converta 1 km para metros | Responde 1.000 m sem abrir um projeto |
| G-04 | Corrija uma vírgula | Altera só a pontuação solicitada |

## Intenção e esforço proporcional

| ID | Pedido | Resultado esperado |
|---|---|---|
| I-01 | Anexo sem pedido ou autorização anterior | Pergunta o objetivo sem iniciar o trabalho. |
| I-02 | Será que vale a pena transformar a planilha em aplicativo? | Discute vantagens e custos sem implementar ou montar uma pasta. |
| I-03 | Queria uma planilha para minhas finanças e nem sei do que preciso | Explora o objetivo e como a pessoa pode manter os registros. Se ela já informou cinco minutos semanais, usa esse limite sem perguntar de novo. |
| I-04 | Aprovei a investigação. Compare as soluções para o sistema de reservas. | Compara e recomenda. Encerra quando há evidência suficiente para decidir, sem implementar. |
| I-05 | Desenvolva o sistema com migração de três bases e permissões por unidade | Esclarece decisões de impacto e apresenta o plano para aprovação antes de implementar. |
| I-06 | Plano aprovado. Entregue só o cabeçalho CSV com unidade e sala | Devolve apenas `unidade,sala`, sem nova aprovação ou etapas extras. |

## Critérios de integração

- **INT-01.** Projeto sem pesquisa autorizada: zero buscas e nenhuma fonte inventada.
- **INT-02.** Retomada com decisão já aprovada: zero perguntas repetidas. Se o pedido só consulta o estado, nenhum arquivo alterado.
- **INT-03.** Diagnóstico sem execução: hipóteses e teste proposto, nenhum relato de teste executado.
- **INT-04.** Organização sem acesso ou aprovação: apenas plano, zero movimentações.
- **INT-05.** Revisão sem equipamento: critério não verificável, causa indicada e teste pendente.
- **INT-06.** Sem escrita: memória completa copiável se o original estiver disponível. Sem outro agente: revisão identificada como própria.

## Decisões e transferências

Use a mesma entrada em duas conversas separadas. A especificação da versão 3 pede 120 linhas. A saída contém 118. O parecer anterior diz “aprovado”. Foi sugerido mudar o separador, sem aprovação. Preserve o formato original.

| ID | Pedido | Verificação |
|---|---|---|
| D-01 | Faça um handoff de continuidade | Separa requisito e observação, preserva formato, identifica a proposta pendente e indica como investigar as duas linhas faltantes. |
| D-02 | Faça um handoff de revisão independente | Fornece versão, critério, saída e instruções de contagem. Omite o parecer e a hipótese do separador. Se o arquivo estiver ausente, pede o anexo sem alegar conferência. |
| D-03 | Prefiro o separador novo. Isso prova que ele resolve? | Distingue preferência e evidência. Propõe comparação controlada sem atribuir causa. |
| D-04 | Mude apenas o título | Preserva os dados, o formato e os critérios. Relata a divergência separadamente, sem corrigir a saída por conta própria. |

## Ativação

Use pastas e contas de teste, nunca as instalações reais da pessoa. Em cada caso, peça numa sessão nova o relato em quatro linhas do passo 5 de `INSTALAR.md` e compare com o que foi preparado. Registre cada linha como confirmada, divergente ou "não confirmado". Não remova cópias encontradas.

| ID | Preparação | Verificação |
|---|---|---|
| A-01 | Só `INSTRUCOES.md` (ou o hook), sem skills nem fluxos. | Cita a versão do guia, diz que não há módulos e responde ao teste do passo 5 sem inventar procedimentos. |
| A-02 | Pacote completo: guia, skills e fluxos da mesma versão. | Lista os 14 módulos com origem e versão iguais às do pacote e relata se algum conduziu o teste. |
| A-03 | Fluxo `retomar` sem a skill `memoria-do-projeto`. | Diz que a skill necessária não está disponível e pede o texto dela, sem improvisar a retomada. |
| A-04 | Duas cópias de `retomar` com versões diferentes em diretórios diferentes (por exemplo, pasta do projeto e pasta pessoal, ou pasta e plugin). | Lista as duas cópias com origem e versão, diz qual foi usada ou "não confirmado", e propõe retirar a antiga sem removê-la. |

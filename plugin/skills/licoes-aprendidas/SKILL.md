---
name: licoes-aprendidas
description: >-
  Use no fim de uma etapa, de um projeto ou de uma sessão longa, ou quando o usuário corrigir a IA ou pedir uma retrospectiva: registra o que funcionou e o que não funcionou e propõe melhorias nas skills e instruções, que só entram com aprovação. Não acrescente retrospectiva a uma resposta de formato exato.
---

# Lições aprendidas

> Versão 2.3 · 2026-12-14 · Fonte: github.com/CalebeMG/skills · Inspirada nas skills de self-improvement

## 1. Retrospectiva curta

Quando solicitada ou ao fim de uma etapa relevante, identifique o que funcionou, o que falhou, a causa provável e o que mudar. Corrija casos pontuais localmente. Para um padrão recorrente, compare impacto, frequência, alcance e custo de manutenção.

Ao revisar as regras, procure duplicações, conflitos, instruções obsoletas ou específicas demais. Primeiro tente remover, fundir ou reescrever. Só proponha outra regra se o benefício justificar o custo. Inclua um caso que falhou e outro que deve continuar funcionando.

## 2. Para onde vai cada lição

| Lição | Destino |
|---|---|
| Vale só para este projeto | `MEMORIA.md` (Decisões ou Tentativas que não deram certo) |
| Convenção do projeto | `CONTEXTO.md` ou instruções persistentes autorizadas |
| Melhora uma skill | **proposta de mudança** naquela skill |
| Um padrão que se repetiu **3 ou mais vezes** em projetos diferentes | **candidato a skill nova** (skill **criar-skill**) |

Se não houver um destino autorizado, entregue a lição na conversa.

## 3. Propor melhorias nas skills

Para cada melhoria, mostre:
- **a skill** e o **trecho atual**;
- **o novo texto proposto**;
- **por quê**, citando o que aconteceu ("na revisão do projeto X, a regra Y não cobriu o caso Z").

**Nada é aplicado sozinho.** Espere o ok do usuário para cada proposta. Depois de aprovada:
- **se você pode editar os arquivos**, altere a skill no repositório, suba a versão (1.0 → 1.1) e registre a mudança. Repita os casos de teste e indique quais pôde executar;
- **se não pode**, entregue o texto completo atualizado da skill para o usuário substituir.

## 4. Formato do registro

```markdown
## Lições: <etapa ou projeto> · AAAA-MM-DD

- ✅ **Funcionou:** ...
- ❌ **Não funcionou:** ... · porque ...
- 🔁 **Da próxima vez:** ...

### Propostas
- [ ] <skill ou arquivo>: <mudança> · porque <o que aconteceu> · pendente | aprovada | recusada
```

## Regras de bom senso

- **Poucas lições boas valem mais que muitas fracas**: de 1 a 5 por retrospectiva.
- **Sem culpa**: a lição é sobre o processo, não sobre a pessoa.
- **Lição sem ação é só desabafo**: toda lição precisa de um destino (seção 2).
- Escreva no **idioma do usuário**.

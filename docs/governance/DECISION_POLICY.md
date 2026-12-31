# Política de Decisões — Jonny Quest DS²R

> **Estado:** `Draft — Governance Policy (v0.1.0)`

## 1. Princípio Central

Nenhuma proposta arquitetural, escolha de linguagem, alteração de contrato, método astrofísico ou expansão de hardware torna-se obrigatória apenas por estar descrita em um documento de trabalho. Toda decisão estrutural exige registro formal via **Architecture Decision Record (ADR)** e aprovação explícita do responsável humano pelo projeto.

## 2. Estados de um ADR

| Estado | Significado | Localização |
| :--- | :--- | :--- |
| `PROPOSED` | Proposta técnica em discussão; não autoriza implementação definitiva. | `docs/adr/proposed/` |
| `UNDER REVIEW` | Submetida ao Conselho de IAs e à revisão humana. | `docs/adr/proposed/` |
| `ACCEPTED` | Aprovada formalmente pelo responsável humano após fechamento dos critérios. | `docs/adr/accepted/` (futuro) |
| `REJECTED` | Descartada com justificativa preservada para memória técnica. | `docs/adr/rejected/` (futuro) |
| `SUPERSEDED` | Substituída por ADR posterior com referência bidirecional. | Mantido com histórico |

## 3. Critérios para Aprovação de Decisões

Uma decisão só pode transitar de `PROPOSED` para `ACCEPTED` quando:

1. O problema, o contexto e as alternativas comparadas estiverem documentados com prós, contras e riscos.
2. Os impactos sobre `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory` estiverem mapeados sem quebra silenciosa de contratos existentes.
3. Houver pareceres registrados do Conselho de IAs (quando aplicável ao escopo científico/arquitetural) com todas as pendências críticas resolvidas.
4. O responsável humano registrar formalmente a aprovação, data e versão aplicável.

## 4. Separação entre Documentação de Fase e Autorização de Implementação

Documentar uma fase no [Roadmap](../planning/ROADMAP.md) (F0–F7) ou um requisito em [REQUIREMENTS.md](../planning/REQUIREMENTS.md) **não autoriza implementação automática**. A transição de qualquer fase exige a aprovação explícita do gate correspondente definido em [VALIDATION_GATES.md](../planning/VALIDATION_GATES.md).

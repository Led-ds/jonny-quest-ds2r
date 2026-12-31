# ADR-DS2R-004 — Gates de Validação Científica

- **Status:** `ACCEPTED` *(promovido por autorização humana de Alex Soares em `2026-12-31`; proposta F0 congelada preservada em [../proposed/ADR-DS2R-004.md](../proposed/ADR-DS2R-004.md) e snapshot em [../archive/v0.1.0/ADR-DS2R-004.md](../archive/v0.1.0/ADR-DS2R-004.md))*
- **Deliberações Base:** `DEC-DS2R-003` (`Alt. B`, 5 condições), `DEC-DS2R-010` (`Alt. C`), `DEC-DS2R-011` (`Alt. C`)
- **Data:** `2026-12-31`
- **Fase Alvo:** F0 / F1–F6
- **Documentos relacionados:** [SCIENTIFIC_VALIDATION.md](../../science/SCIENTIFIC_VALIDATION.md), [VALIDATION_GATES.md](../../planning/VALIDATION_GATES.md)

## Contexto

Em radioastronomia amadora, picos espectrais produzidos por RFI, osciladores locais, clipping digital (como comprovado em `hydra21-e2e-002` com `SEVERE_DIGITAL_CLIPPING`) ou dados sintéticos não podem ser confundidos com detecções astronômicas reais nem misturados com o ciclo de vida operacional de execução.

## Decisão Aprovada

1. Formalizar separadamente **quatro eixos ortogonais**:
   - **Eixo 1 — Ciclo de vida da execução operacional:** `STAGING`, `COMPLETED`, `FAILED`, `CANCELLED`.
   - **Eixo 2 — Saúde técnica / qualidade do sinal (`operational_status` em `analysis/1`):** `OK`, `DEGRADED`, `FAILED` *(nunca confundir com ciclo de vida operacional)*.
   - **Eixo 3 — Resultado científico (`scientific_outcome`):** `CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE`.
   - **Eixo 4 — Nível de evidência:** `Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`.
2. Definir `is_scientifically_valid` como condição necessária para `G-SCI-1..3`, mas insuficiente isoladamente para `Validated Result`, bloqueando automaticamente promoções diante de `is_scientifically_valid = false`, metadados obrigatórios ausentes, `INCONCLUSIVE`, `NO_CANDIDATE` ou origem `synthetic`.
3. Alinhar `G-SCI-1` e `G-SCI-2` às regras de proveniência (`DEC-DS2R-002` Alt. B) sob política estrita *append-only*, preservando resultados `NO_CANDIDATE` e `INCONCLUSIVE` como evidências permanentes.
4. Manter `G-SCI-4`, `G-SCI-5` e `G-F6` no estado **`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`**, condicionando seus limiares quantitativos aos protocolos reproduzíveis das Fases F4–F6 (`DEC-DS2R-010` Alt. C e `DEC-DS2R-011` Alt. C).

# Architecture Decision Records (ADRs) — Jonny Quest DS²R

> **Política de Decisões:** [DECISION_POLICY.md](../governance/DECISION_POLICY.md)  
> **Nota de Governança (`2026-12-31`):** Após a conclusão `12/12` das deliberações de `F0` ([COUNCIL_DELIBERATION_001.md](../governance/council-deliberation-001/COUNCIL_DELIBERATION_001.md) `v0.1.6`) e autorização expressa de Alex Soares, **5 ADRs** (`002`, `003`, `004`, `005`, `007`) foram promovidos para `docs/adr/accepted/` (`ACCEPTED`), preservando intactas em `docs/adr/proposed/` as versões originais congeladas em `COUNCIL-PREP-003 v0.1.2`. **3 ADRs** (`001`, `006`, `008`) permanecem explicitamente em **`PROPOSED`** por dependerem de evidência experimental/validação em F4–F6.

## Índice Consolidado de ADRs

| ID | Título | Status | Documento Vigente | Histórico F0 Congelado |
| :--- | :--- | :---: | :--- | :--- |
| `ADR-DS2R-001` | Composição de redshift e convenções de velocidade | **`PROPOSED`** *(aguarda F4)* | [proposed/ADR-DS2R-001.md](proposed/ADR-DS2R-001.md) | [proposed/ADR-DS2R-001.md](proposed/ADR-DS2R-001.md) |
| `ADR-DS2R-002` | Interoperabilidade de metadados | **`ACCEPTED`** | [accepted/ADR-DS2R-002.md](accepted/ADR-DS2R-002.md) | [proposed/ADR-DS2R-002.md](proposed/ADR-DS2R-002.md) |
| `ADR-DS2R-003` | Fronteiras de responsabilidade multi-canal | **`ACCEPTED`** | [accepted/ADR-DS2R-003.md](accepted/ADR-DS2R-003.md) | [proposed/ADR-DS2R-003.md](proposed/ADR-DS2R-003.md) |
| `ADR-DS2R-004` | Gates de validação científica | **`ACCEPTED`** | [accepted/ADR-DS2R-004.md](accepted/ADR-DS2R-004.md) | [proposed/ADR-DS2R-004.md](proposed/ADR-DS2R-004.md) |
| `ADR-DS2R-005` | Linguagens e arquitetura poliglota | **`ACCEPTED`** | [accepted/ADR-DS2R-005.md](accepted/ADR-DS2R-005.md) | [proposed/ADR-DS2R-005.md](proposed/ADR-DS2R-005.md) |
| `ADR-DS2R-006` | Modelo de referencial e correção Doppler | **`PROPOSED`** *(aguarda offline IERS F4)* | [proposed/ADR-DS2R-006.md](proposed/ADR-DS2R-006.md) | [proposed/ADR-DS2R-006.md](proposed/ADR-DS2R-006.md) |
| `ADR-DS2R-007` | Política de proveniência e imutabilidade | **`ACCEPTED`** | [accepted/ADR-DS2R-007.md](accepted/ADR-DS2R-007.md) | [proposed/ADR-DS2R-007.md](proposed/ADR-DS2R-007.md) |
| `ADR-DS2R-008` | Integração de hardware SDR | **`PROPOSED`** *(aguarda Gemini + F6)* | [proposed/ADR-DS2R-008.md](proposed/ADR-DS2R-008.md) | [proposed/ADR-DS2R-008.md](proposed/ADR-DS2R-008.md) |

## ADRs Existentes nos Projetos Irmãos Hydra21 (Referência Histórica)

- `herculoids-capture/docs/adr/`: `ADR-0001` a `ADR-0009` (preservados sem alteração).
- `spaceGhost-spectrum/docs/adr/`: `0001` a `0010` (preservados sem alteração).
- `impossibles-observatory/docs/adr/`: `ADR-0001` a `ADR-0008` (preservados sem alteração).

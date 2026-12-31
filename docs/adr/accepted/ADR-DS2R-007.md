# ADR-DS2R-007 — Política de Proveniência e Imutabilidade

- **Status:** `ACCEPTED` *(promovido por autorização humana de Alex Soares em `2026-12-31`; proposta F0 congelada preservada em [../proposed/ADR-DS2R-007.md](../proposed/ADR-DS2R-007.md))*
- **Deliberações Base:** `DEC-DS2R-002` (`Alt. B`), `DEC-DS2R-003` (Condição 3 — *append-only*), `DEC-DS2R-009` (`Alt. B`)
- **Data:** `2026-12-31`
- **Fase Alvo:** F1–F5
- **Documentos relacionados:** [DATA_PROVENANCE.md](../../architecture/DATA_PROVENANCE.md), [MASTER_DOCUMENT.md](../../master/MASTER_DOCUMENT.md) (§28)

## Contexto

A rastreabilidade científica integral exige impedir que dados sintéticos reproduzidos via `file_iq` sejam promovidos a evidência astronômica real e garantir imutabilidade criptográfica em toda a cadeia derivada.

## Decisão Aprovada

1. Estabelecer imutabilidade absoluta sobre sessões `capture/1` publicadas, pacotes `analysis/1` / `spectrum/v1` importados e frequências topocêntricas originais medidas.
2. Preservar `source_kind` legado em `spectrum/v1` e aplicar separação ortogonal estrita na camada DS²R/`analysis` (`DEC-DS2R-002` Alt. B): `ingestion_modality`, `physical_origin` e `ancestry_sha256[]`.
3. Exigir verificação de **SHA-256** e `byte_count` sobre bytes originais em todas as fronteiras e política estrita *append-only* para todas as revisões e sidecars derivados (`DEC-DS2R-003` Condição 3).
4. Adotar orçamento incremental de incertezas com covariâncias explícitas (`DEC-DS2R-009` Alt. B: incertezas espectrais/PPM em F4; incertezas radiométricas $T_{\text{sys}}$/calibração em F5).

# ADR-DS2R-002 — Interoperabilidade de Metadados

- **Status:** `ACCEPTED` *(promovido por autorização humana de Alex Soares em `2026-12-31`; proposta F0 congelada preservada em [../proposed/ADR-DS2R-002.md](../proposed/ADR-DS2R-002.md))*
- **Deliberações Base:** `DEC-DS2R-002` (`Alt. B`), `DEC-DS2R-005` (`Alt. C`), `DEC-DS2R-007.A` (`Alt. A1`), `DEC-DS2R-007.B` (`Alt. B1`)
- **Data:** `2026-12-31`
- **Fase Alvo:** F1 / F3
- **Documentos relacionados:** [INTEROPERABILITY.md](../../architecture/INTEROPERABILITY.md), [ds2r-sidecar-envelope.v1.schema.json](../../../schemas/proposed/ds2r-sidecar-envelope.v1.schema.json)

## Contexto

O ecossistema Hydra21 opera com `capture/1` (SigMF 1.2.0 + `manifest.json`), `spectrum/v1` (provisório legado) e `analysis/1` (`additionalProperties: false`, homologado em `IO-006`). O DS²R necessita transportar metadados adicionais sem quebrar compatibilidade retroativa nem introduzir hashes autorreferenciais.

## Decisão Aprovada

1. Preservar `capture/1` (SigMF 1.2.0 + `manifest.json`) e `spectrum/v1` legado intactos, mantendo `analysis/1` congelado sem mutação retroativa.
2. Adotar a **estratégia híbrida (`DEC-DS2R-005` Alt. C)**: sidecars imutáveis *append-only* em grafo acíclico direcionado (DAG) sem auto-hash (`analysis_id`, `analysis_manifest_sha256`, `parent_sidecar_sha256[]`) para derivados independentes (`spectral_profile`, `astrophysical_correction`, `uncertainty_budget`, `evidence_review`), reservando `analysis/2` exclusivamente para mudanças estruturais reais do núcleo espectral.
3. Separar semanticamente frequências e `null` nas extensões DS²R (`DEC-DS2R-007.A` Alt. A1): `rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz` e `null_reasons` (`unknown`, `not_applicable`, `not_provided`, `unavailable`), preservando `center_frequency_hz` nos contratos legados.
4. Desacoplar a evolução aditiva de `cf32_le` da coordenação multi-repositório de `rtlsdr` (`DEC-DS2R-007.B` Alt. B1), mantendo os repositórios irmãos intactos até fases de integração autorizadas (F3/F6).

## Condições e Restrições

- Nenhuma alteração unilateral em `herculoids-capture`, `spaceGhost-spectrum` ou `impossibles-observatory` sem autorização dedicada.
- Conversão para `cf32_le` nunca aumenta ENOB físico do ADC nem recupera informação perdida na aquisição.

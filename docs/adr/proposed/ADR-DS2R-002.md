# ADR-DS2R-002 — Interoperabilidade de Metadados

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F0 / F3
- **Documentos relacionados:** [INTEROPERABILITY.md](../../architecture/INTEROPERABILITY.md), [EXTERNAL_PROJECTS.md](../../research/EXTERNAL_PROJECTS.md)

## Contexto

O ecossistema Hydra21 opera hoje com `capture/1` (SigMF 1.2.0 + `manifest.json`), `spectrum/v1` (provisório) e `analysis/1` (proposto e homologado em `IO-006`). O DS²R precisará transportar metadados adicionais (perfis espectrais, estado multi-canal, sítio observacional e transformações astrofísicas) sem quebrar a compatibilidade com os três projetos existentes nem com ferramentas externas SigMF.

## Proposta

1. Preservar `capture/1` com compatibilidade plena a **SigMF 1.2.0** (`.sigmf-data`, `.sigmf-meta`, `.sigmf-collection`) e manter `manifest.json` para metadados operacionais de sessão.
2. Ratificar formalmente `analysis/1` em conjunto entre `spaceGhost-spectrum` e `impossibles-observatory` como contrato científico principal, mantendo `spectrum/v1` apenas como contrato legado de compatibilidade.
3. Modelar extensões DS²R (ex.: `AstrophysicalCorrection`, `SpectralProfile`, `ObservingSite`) como artefatos/schemas versionados aditivos ou namespaces explícitos, evitando mutação retroativa de schemas já publicados.
4. Planejar a harmonização coordenada das três divergências de fronteira constatadas em `E2E-001` (`cf32_le`, `source_kind="rtlsdr"`, `center_frequency_hz > 0` ou `null`).

## Alternativas Consideradas

- **Alternativa A:** Criar um formato binário proprietário único substituindo SigMF e JSON. *Desvantagem:* rompe interoperabilidade com GNU Radio/SigMF e descarta o trabalho já homologado no Hydra21.
- **Alternativa B (Proposta):** Evolução aditiva e versionada sobre SigMF 1.2.0 + `capture/1` + `analysis/1`.

## Consequências e Pendências

- **Pendências para aprovação:** ratificação conjunta de `analysis/1` e definição do namespace de extensões DS²R (ex.: `ds2r:*` ou artefatos irmãos versionados).

# Fase F1 — Catálogo Espectral, Perfis e Contratos DS²R (Escopo Documental/Contratual)

| Controle | Informação |
| :--- | :--- |
| **Gate de Entrada** | `F0` = **`ENCERRADO_COM_RESSALVAS_PARA_F1_DOC`** *(assinado por Alex Soares em `2026-12-31`)* |
| **Escopo Autorizado** | Exclusivamente catálogo de transições (`SpectralTransition`), perfis espectrais (`SpectralProfile`) e rascunhos de schemas/contratos DS²R (DAG de sidecars) dentro de `jonny-quest-ds2r/`. |
| **Fora de Escopo** | Alterações em `herculoids-capture`, `spaceGhost-spectrum` ou `impossibles-observatory`; promoção dos 3 ADRs experimentais (`001`, `006`, `008`, mantidos em `PROPOSED`). |
| **Deliberações Base** | **`12/12` entradas de F0 deliberadas com condições (`0` pendentes)** em [COUNCIL_DELIBERATION_001.md](../governance/council-deliberation-001/COUNCIL_DELIBERATION_001.md) (`v0.1.6`): `DEC-DS2R-001` (Alt. A), `002` (Alt. B), `003` (Alt. B), `004` (Alt. A), `005` (Alt. C), `006` (condicionada a F4), `007.A` (Alt. A1), `007.B` (Alt. B1), `008` (Alt. A), `009` (Alt. B), `010` (Alt. C), `011` (Alt. C). |

---

## 1. Inventário Inicial da Fase F1

| Artefato | Tipo | Finalidade |
| :--- | :--- | :--- |
| [SPECTRAL_TRANSITION_CATALOG_v0.1.0.md](SPECTRAL_TRANSITION_CATALOG_v0.1.0.md) | Documental (`Draft`) | Tabela proposta de transições espectrais (H I 21 cm + quarteto OH em banda L), fontes primárias, incertezas nominais e perfis espectrais conceituais. |
| [spectral-transition.v1.schema.json](../../schemas/proposed/spectral-transition.v1.schema.json) | Schema JSON (`PROPOSED`) | Contrato proposto para registros de `SpectralTransition` (incluindo $\nu_0$, incerteza $\sigma(\nu_0)$, fonte primária e metadados quânticos). |
| [spectral-profile.v1.schema.json](../../schemas/proposed/spectral-profile.v1.schema.json) | Schema JSON (`PROPOSED`) | Contrato proposto para `SpectralProfile` (vinculação a transições, parâmetros de banda/DSP e separação de escopo sintético vs. observacional). |
| [ds2r-sidecar-envelope.v1.schema.json](../../schemas/proposed/ds2r-sidecar-envelope.v1.schema.json) | Schema JSON (`PROPOSED`) | Envelope imutável de sidecar em DAG (`DEC-DS2R-005` Alt. C), sem auto-hash, incorporando proveniência ortogonal (`DEC-DS2R-002` Alt. B) e semântica de frequências/nulos (`DEC-DS2R-007.A` Alt. A1). |

## 2. Condicionantes Pendentes para Ratificação dos Schemas e Fases F4–F6

> **Status dos Schemas (`schemas/proposed/*`):** ratificação inicial F1 registrada em [SPECTRAL_TRANSITION_CATALOG_v0.1.0.md](SPECTRAL_TRANSITION_CATALOG_v0.1.0.md) (`v0.1.1`, $\nu_0(\text{H I}) = 1420405751.768 \pm 0.002\text{ Hz}$, Hellwig et al. 1970 / NIST / Splatalogue; OH em NIST Lovas / Splatalogue); os arquivos em `schemas/proposed/*` permanecem explicitamente condicionados às validações de F4, F5 e F6.

- **ADRs (`5 ACCEPTED` / `3 PROPOSED`):** `ADR-DS2R-002`, `003`, `004`, `005` e `007` promovidos para `docs/adr/accepted/`; `ADR-DS2R-001`, `006` e `008` permanecem `PROPOSED` (aguardando validação relativística/offline IERS em F4 e revisão Gemini + homologação física em F6).
- **`DEC-DS2R-006` (F4):** validação numérica e teste offline de `Astropy.SpectralCoord` + tabelas IERS versionadas.
- **`DEC-DS2R-010` (F5) e `DEC-DS2R-011` (F6):** protocolo DSP galáctico, orçamento quantitativo pela equação do radiômetro, caracterização de RFI e `G-SCI-4`/`G-SCI-5`/`G-F6` mantidos em `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`.

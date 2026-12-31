# Pacote de Prontidão Documental — Grupo B (Proveniência e Contratos)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `GROUP-B-READINESS-BRIEFING` |
| **Status** | `DRAFT — Preparação para Deliberação Humana` |
| **Data** | `2026-12-31` |
| **Decisões Cobertas** | `DEC-DS2R-002`, `DEC-DS2R-005`, `DEC-DS2R-007.A`, `DEC-DS2R-007.B` *(todas em `PENDENTE_DE_DELIBERACAO`)* |
| **Autoridade Decisória** | Exclusivamente humana — este documento é um rascunho de apoio e **não** aprova ADRs nem autoriza alterações em código ou contratos. |

---

## 1. Resumo Executivo das Quatro Decisões do Grupo B

| ID | Tema Central | Alternativas | Recomendação Consultiva | Impacto Imediato em F0 / F1 |
| :--- | :--- | :--- | :--- | :--- |
| **`DEC-DS2R-002`** | Decomposição de `source_kind` em `ingestion_modality`, `physical_origin` e `ancestry_sha256` | **Alt. A:** decompor em todos os contratos.<br>**Alt. B:** preservar `spectrum/v1` legado e impor separação ortogonal estrita em `analysis/1` (extensões) ou `analysis/2`. | **Alt. B** *(compatibilidade retroativa com `spectrum/v1` + rigor total na trilha DS²R)* | Desbloqueia a Condição 3 da `DEC-DS2R-003` (`G-SCI-1`, `G-SCI-2`) e previne confusão entre replay sintético (`file_iq`) e observação real. |
| **`DEC-DS2R-005`** | Extensão de `analysis/1` (`AUD-001`): Sidecars Versionados vs. `analysis/2` | **Alt. A:** sidecars imutáveis em DAG.<br>**Alt. B:** novo contrato major `analysis/2`.<br>**Alt. C:** híbrido (sidecars para derivados independentes + `analysis/2` só para quebra do núcleo espectral). | **Alt. C** *(ou Alt. A em F1–F2 evoluindo para Alt. C quando necessário)* | Define o contrato de persistência de `AstrophysicalCorrection`, `SpectralProfile`, incertezas e revisões *append-only*. |
| **`DEC-DS2R-007.A`** | Semântica de `center_frequency_hz` (`AUD-002`) e separação RF / baseband / LO / `null` | **Alt. A1:** manter `center_frequency_hz` nos legados (documentando `null`) e separar `rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz` nas extensões DS²R.<br>**Alt. A2:** harmonizar imediatamente `center_frequency_hz` nos 3 projetos. | **Alt. A1** *(evita quebra retroativa imediata em `spectrum/v1`)* | Elimina ambiguidade entre `spectrum/v1` (`> 0`) e `capture/1` / `analysis/1` (`>= 0`). |
| **`DEC-DS2R-007.B`** | Interoperabilidade de formatos (`cu8`, `cf32_le`) e modalidades (`file_iq`, `rtlsdr`) | **Alt. B1:** suporte streaming aditivo a `cf32_le` no `spaceGhost-spectrum` + coordenação de `rtlsdr` vinculada à `DEC-DS2R-002` antes de F6.<br>**Alt. B2:** pacote único na Fase F3. | **Alt. B1** *(desacopla formato binário de enum de proveniência)* | Viabiliza futuros receptores de maior ENOB (sem confundir formato float com aumento de ENOB) e prepara F6 (`rtlsdr`). |

---

## 2. Modelo Acíclico de Sidecars (DAG) vs. `analysis/2` (`DEC-DS2R-005` / `AUD-001`)

### Por que `analysis/1` não aceita campos novos diretamente (`[FATO]`)
- `spaceGhost-spectrum/schemas/analysis.v1.schema.json` define `"additionalProperties": false`.
- `impossibles-observatory` (`AnalysisPackageReader.java`) usa `FAIL_ON_UNKNOWN_PROPERTIES = true` e valida constantes fixas (`hann_periodic`, `doppler_correction="NONE"`, `normalized_iq_power_per_hz`).

### Arquitetura Acíclica de Sidecars (DAG — `Alt. A` / base da `Alt. C`)

```mermaid
flowchart LR
    CAP["capture/1\nmanifest.json\n(SHA-256 imutável)"] --> ANA["analysis/1\nanalysis-manifest.json\n(SHA-256 imutável)"]
    ANA --> SC1["sidecar: profile.v1.json\nref: analysis_id + manifest_sha256"]
    ANA --> SC2["sidecar: astrophysics.v1.json\nref: analysis_id + manifest_sha256\n+ IERS/lib versions"]
    SC1 --> SC3["sidecar: evidence-review.v1.json\n(append-only)\nref: parent_hashes[]"]
    SC2 --> SC3
```

**Regras de integridade sem ciclos:**
1. **`analysis/1` permanece congelado:** seu `manifest_sha256` nunca referencia nenhum sidecar.
2. **Referência unidirecional (DAG):** cada sidecar referencia explicitamente `analysis_id`, `analysis_manifest_sha256` e (quando derivado de outro sidecar) os hashes dos pais, garantindo ausência de hashes autorreferenciais.
3. **Imutabilidade *append-only*:** novas correções Doppler ou revisões de evidência criam novos sidecars versionados (ex.: `rev_002`), preservando integralmente o histórico anterior (alinhado à Condição 3 de `DEC-DS2R-003`).
4. **Critério de gatilho para `analysis/2` (`Alt. C`):** abrir `analysis/2` somente quando houver mudança estrutural do núcleo espectral primário (ex.: novas janelas além de `hann_periodic`, unidades calibradas em Kelvin/Jy no espectro base ou decomposição nativa de `source_kind` no manifesto principal).

---

## 3. Impactos por Projeto Irmão (Apenas após Deliberação Humana)

| Projeto | `DEC-DS2R-002` (Proveniência) | `DEC-DS2R-005` (Sidecars / `analysis/2`) | `DEC-DS2R-007.A` (Frequências) | `DEC-DS2R-007.B` (`cf32_le` / `rtlsdr`) |
| :--- | :--- | :--- | :--- | :--- |
| **`herculoids-capture`** *(C++20)* | Manter `capture/1` intacto; eventual metadado opcional de origem física ou preservação via manifesto de sessão. | Nenhum impacto direto (produtor de `capture/1`). | Documentar semântica de `center_frequency_hz = 0` e `null` em `capture/1` (sem quebra). | Já emite `cf32_le` e `rtlsdr`; sem alteração obrigatória inicial. |
| **`spaceGhost-spectrum`** *(Python)* | Propagar `ingestion_modality`, `physical_origin` e `ancestry_sha256` nos sidecars ou em `analysis/2`; preservar `spectrum/v1` legado se `Alt. B`. | Emitir sidecars versionados ou `analysis/2` sem quebrar `analysis.v1.schema.json`. | Preservar `center_frequency_hz` legado; emitir campos separados (`rf_`, `baseband_`, `lo_`) em extensões DS²R. | Adicionar decodificador streaming `cf32_le` em `iq_input.py` (`Alt. B1`) e liberar `rtlsdr` somente após `DEC-DS2R-002`. |
| **`impossibles-observatory`** *(Java 21 / JavaFX)* | Exibir explicitamente `physical_origin` separado de `ingestion_modality`; atualizar `CHECK` SQLite (`V004+`) apenas após decisão. | Leitor de sidecars (ou leitor dual `analysis/1` + `analysis/2`) sem quebrar `AnalysisPackageReader` atual. | Manter `SpectrumValidator` (`spectrum/v1`) ou harmonizar conforme `Alt. A1`/`A2`; exibir campos RF/LO/baseband quando presentes. | Aceitar `rtlsdr` como `ingestion_modality` em `SourceKind` / SQLite somente após `DEC-DS2R-002` e antes de F6. |

---

## 4. Mapa Exato de Arquivos e ADRs a Tocar *Após* Deliberação Humana

> **Proibição vigente:** nenhum dos arquivos listados abaixo foi alterado nesta rodada; a lista serve exclusivamente de guia de execução pós-deliberação.

| Decisão | ADRs em `jonny-quest-ds2r/docs/adr/proposed/` | Documentos `jonny-quest-ds2r` | Arquivos nos Projetos Irmãos (somente em fases de implementação autorizadas) |
| :--- | :--- | :--- | :--- |
| **`DEC-DS2R-002`** | `ADR-DS2R-007.md`, `ADR-DS2R-002.md` | `docs/architecture/DATA_PROVENANCE.md`, `docs/architecture/INTEROPERABILITY.md` | `spaceGhost-spectrum/src/spaceghost_spectrum/iq_input.py`, `export.py`; `impossibles-observatory/.../SourceKind.java`, nova migration SQLite (`V004+`) |
| **`DEC-DS2R-005`** | `ADR-DS2R-002.md` | `docs/architecture/INTEROPERABILITY.md`, `docs/architecture/DOMAIN_MODEL.md` | Novos schemas de sidecar (ou `analysis.v2.schema.json`); `spaceGhost-spectrum/src/spaceghost_spectrum/export.py`; `impossibles-observatory/.../AnalysisPackageReader.java`, `AnalysisPackageValidator.java` |
| **`DEC-DS2R-007.A`** | `ADR-DS2R-002.md`, `ADR-DS2R-006.md` | `docs/architecture/INTEROPERABILITY.md`, `docs/science/RADIOASTRONOMY_FUNDAMENTALS.md` | `impossibles-observatory/.../SpectrumValidator.java`, `AnalysisPackageValidator.java`, `schemas/spectrum-v1.schema.json` (se `Alt. A2`) |
| **`DEC-DS2R-007.B`** | `ADR-DS2R-002.md`, `ADR-DS2R-008.md` | `docs/architecture/INTEROPERABILITY.md`, `docs/architecture/HARDWARE_INTEGRATION.md` | `spaceGhost-spectrum/src/spaceghost_spectrum/iq_input.py` (`cf32_le` + `rtlsdr`), testes correspondentes; `impossibles-observatory/.../SourceKind.java` e migration SQLite |

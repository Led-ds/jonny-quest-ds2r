# Plano Técnico de Integração com os Repositórios Irmãos — F1 (`v0.1.0`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F1-SIBLING-INTEGRATION-PLAN` |
| **Status** | `DRAFT — Documento de Fronteira (Nenhuma alteração aplicada nos 3 repositórios irmãos)` |
| **Data** | `2026-12-31` |
| **ADRs Aceitos Base** | `ADR-DS2R-002`, `ADR-DS2R-003`, `ADR-DS2R-004`, `ADR-DS2R-005`, `ADR-DS2R-007` (`ACCEPTED`) |
| **ADRs em `PROPOSED`** | `ADR-DS2R-001`, `ADR-DS2R-006`, `ADR-DS2R-008` *(mantidos em `PROPOSED`)* |

> **Regra de Fronteira:** Este plano organiza a sequência futura de integração entre `jonny-quest-ds2r` (`ds2r-core`) e os três repositórios Hydra21 (`herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`). **Nenhuma alteração** será executada nos repositórios irmãos sem autorização dedicada em fase própria (F3/F6).

---

## 1. Matriz de Divergências Mapeadas e Sequência de Resolução

| Frente | Origem Confirmada | Decisão DS²R | Fase Alvo | Repositórios Afetados | Risco de Quebra Retroativa |
| :--- | :--- | :--- | :---: | :--- | :---: |
| **1. Suporte streaming `cf32_le`** | `herculoids-capture` já emite `cf32_le` em `capture/1`; `spaceGhost-spectrum` (`iq_input.py:36,248,345`) aceita apenas `cu8`. | `DEC-DS2R-007.B` (`Alt. B1`) | **F3** | `spaceGhost-spectrum` *(aditivo)* | **Nenhum** (mantém `cu8` intacto; documenta que `cf32_le` não aumenta ENOB). |
| **2. Assimetria `center_frequency_hz = 0.0`** | `spectrum/v1` (`SpectrumValidator.java:130`) exige `> 0` ou `null`; `capture/1` e `analysis/1` (`AnalysisPackageValidator.java:164`) aceitam `>= 0` ou `null`. | `DEC-DS2R-007.A` (`Alt. A1`) | **F1 / F3** | `jonny-quest-ds2r` (sidecars) + documentação em `impossibles-observatory` | **Nenhum** (`center_frequency_hz` legado preservado; campos `rf_`, `baseband_`, `lo_frequency_hz` + `null_reasons` vivem nos sidecars DS²R). |
| **3. Consumo de sidecars imutáveis em DAG** | `analysis/1` usa `additionalProperties: false` e `FAIL_ON_UNKNOWN_PROPERTIES = true` (`AnalysisPackageReader.java`). | `DEC-DS2R-005` (`Alt. C`) + `DEC-DS2R-002` (`Alt. B`) | **F3** | `ds2r-core` (leitor/validador DAG) → consumido por `impossibles-observatory`; produtor opcional em `spaceGhost-spectrum` | **Nenhum** (`analysis/1` permanece congelado; sidecars apontam para `analysis_manifest_sha256` sem auto-hash). |
| **4. Modalidade `source_kind="rtlsdr"`** | `herculoids-capture` emite `rtlsdr`; `spaceGhost-spectrum` (`iq_input.py:41`) e `impossibles-observatory` (`SourceKind.java`, `V001` SQLite `CHECK`) aceitam apenas `file_iq` / `synthetic`. | `DEC-DS2R-002` (`Alt. B`) + `DEC-DS2R-007.B` (`Alt. B1`) | **F6** *(pré-requisito de bancada)* | `spaceGhost-spectrum` + `impossibles-observatory` (migration `V004+` separando `ingestion_modality` de `physical_origin`) | **Controlado** (exige migration SQLite aditiva e preservação de `spectrum/v1` legado). |

---

## 2. Sequência Recomendada por Fase (Sem Acoplamento Indevido)

1. **Fase F1 (atual — somente `jonny-quest-ds2r`):**
   - Consolidar modelos de domínio em `ds2r-core` (Java 21+ puro, sem JavaFX) e manter testes de contrato sobre `schemas/proposed/*.json`.
   - Zero modificações nos 3 projetos irmãos.
2. **Fase F2 (`jonny-quest-ds2r` — coordenação multi-canal em `ds2r-core`):**
   - Implementar máquina de estados de canais (`ChannelState`), validação de `AcquisitionCapability` e validação de invariantes dos 4 eixos (`ScientificEvidence`) sem dependência de `JobCoordinator`.
3. **Fase F3 (integração coordenada — mediante autorização por repositório):**
   - **`spaceGhost-spectrum`:** adicionar decodificador streaming `cf32_le` (preservando política de não-finitos sem confundir integridade binária com validade científica) e emissor opcional de sidecar DS²R.
   - **`impossibles-observatory`:** consumir `ds2r-core` como biblioteca Java 21+ (direção `observatory → ds2r-core`) para leitura/exibição de sidecars DAG e dos 4 eixos, sem alterar o contrato `analysis/1` nem `spectrum/v1`.
4. **Fase F4–F5 (validação científica e DSP):**
   - Executar suíte numérica e teste offline de `Astropy.SpectralCoord` + tabelas IERS (`DEC-DS2R-006`, desbloqueando `ADR-DS2R-001` e `ADR-DS2R-006`).
   - Congelar `SG-003.2` como regressão de software e validar protocolo DSP galáctico de H I (`DEC-DS2R-010`).
5. **Fase F6 (pré-requisito de hardware e campanha H I):**
   - Executar rodada complementar do Gemini sobre `ADR-DS2R-008.md` (`DEC-DS2R-001` Cond. 4).
   - Habilitar `ingestion_modality="rtlsdr"` de forma coordenada (`spaceGhost-spectrum` + migration SQLite no `impossibles-observatory`) preservando `physical_origin` ortogonal (`DEC-DS2R-002` Alt. B).
   - Validar orçamento pela equação do radiômetro, caracterização de RFI e critérios experimentais de `G-F6`, `G-SCI-4` e `G-SCI-5` (`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`).

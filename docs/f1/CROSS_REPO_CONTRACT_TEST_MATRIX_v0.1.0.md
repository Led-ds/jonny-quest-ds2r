# Matriz de Testes Cruzados de Contrato — Fronteiras Hydra21 / DS²R (`v0.1.0`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F1-CROSS-REPO-CONTRACT-TEST-MATRIX` |
| **Versão** | `0.1.0` (`Draft — Especificação Read-Only sobre Fixtures Sintéticas`) |
| **Data** | `2026-12-31` |
| **Plano Relacionado** | [SIBLING_INTEGRATION_PLAN_v0.1.0.md](SIBLING_INTEGRATION_PLAN_v0.1.0.md) |
| **Suíte Base Existente** | `ds2r-core/src/test/java/com/hydra21/ds2r/core/contract/ProposedSchemasContractTest.java` (`12/12 PASS` offline) |
| **Escopo de Escrita** | **Zero alterações** nos repositórios irmãos (`herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`). |

> **Fidelidade Científica:** Todos os cenários desta matriz operam exclusivamente sobre **fixtures sintéticas ou artefatos de replay offline** (sem SDR físico e sem alegação astronômica). Os gates experimentais `G-SCI-4`, `G-SCI-5` e `G-F6` permanecem em **`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`**.

---

## 1. Matriz de Cenários Positivos e de Fronteira (Read-Only / Fixtures Sintéticas)

| ID | Fronteira (Produtor → Consumidor) | Cenário / Fixture Sintética | Comportamento Atual Confirmado (`[FATO]`) | Comportamento Alvo Pós-Integração (Fase Alvo) | Critério de Aceite Verificável |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`XCT-01`** | `herculoids-capture` → `spaceGhost-spectrum` | Sessão `capture/1` com `datatype = "cf32_le"` (IEEE-754 LE, 8 B/amostra), `source_kind = "file_iq"` | `spaceGhost-spectrum` (`iq_input.py:248,345`) **rejeita** `cf32_le` (aceita apenas `cu8`). | **F3 (`DEC-DS2R-007.B` Alt. B1):** decodificador streaming `cf32_le` aditivo, preservando contagem diagnóstica de não-finitos sem confundir `cf32_le` com aumento de ENOB. | Reconstrução exata das amostras complexas e pico espectral dentro de $\pm 1$ bin sem quebrar testes `cu8`. |
| **`XCT-02`** | `herculoids-capture` → `spaceGhost-spectrum` → `impossibles-observatory` | Sessão `capture/1` com `source_kind = "rtlsdr"` (fixture offline / adaptador simulado) | `spaceGhost-spectrum` (`iq_input.py:41`) e `impossibles-observatory` (`SourceKind.java`, SQLite `V001`) **rejeitam** `rtlsdr`. | **F6 (`DEC-DS2R-002` Alt. B + `007.B` Alt. B1):** `ingestion_modality = "rtlsdr"` separado de `physical_origin`, preservando `spectrum/v1` legado e usando migration SQLite `V004+`. | Ingestão aceita com proveniência ortogonal preservada; `physical_origin = "synthetic"` continua bloqueado de `Validated Result`. |
| **`XCT-03`** | `capture/1` / `analysis/1` ↔ `spectrum/v1` (`impossibles-observatory`) | Experimento em banda base relativa com `center_frequency_hz = 0.0` vs. `null` | `spectrum/v1` (`SpectrumValidator.java:130`) rejeita `0.0` (`exclusiveMinimum: 0`); `capture/1` e `analysis/1` aceitam `>= 0`. | **F1/F3 (`DEC-DS2R-007.A` Alt. A1):** legados preservados intactos; sidecar DS²R registra `rf_center_frequency_hz = null` (`null_reasons: "not_applicable"`) e `baseband_center_frequency_hz = 0.0`. | Zero quebra em `SpectrumValidator` e `AnalysisPackageValidator`; sidecar validado sem ambiguidade de unidade/referência. |
| **`XCT-04`** | `ds2r-core` → `impossibles-observatory` (consumo de sidecars DAG) | Leitura de envelope `ds2r-sidecar-envelope.v1` vinculado a `hydra21-e2e-002` (`analysis/1` congelado) | `impossibles-observatory` ainda não consome `ds2r-core` nem sidecars. | **F3 (`DEC-DS2R-005` Alt. C + `DEC-DS2R-008` Alt. A):** UI desktop consome `ds2r-core` em modo somente leitura para exibir os 4 eixos e metadados do sidecar **sem recalcular FFT, Doppler ou limiares na UI**. | `analysis/1` intacto (SHA-256 preservado); UI exibe exatamente os valores do sidecar sem inversão de dependência contra `JobCoordinator`. |
| **`XCT-05`** | `ds2r-core` (domínio + catálogo F1) | Referência `HI-1420` (`1420405751.768 ± 0.002 Hz`) e replay sintético `hydra21-e2e-002` com `SEVERE_DIGITAL_CLIPPING` | Validado em `ds2r-core` (`12/12 PASS` offline). | **F1–F3:** preservar bloqueio automático de promoção para `INCONCLUSIVE`, `NO_CANDIDATE`, `is_scientifically_valid = false` e `physical_origin = "synthetic"`. | `canPromoteTo(...) == false` em todos os cenários bloqueados; revisão *append-only* preservada. |

---

## 2. Casos Negativos Obrigatórios (Bloqueio Estrito de Contrato)

Todos os casos negativos abaixo devem ser **rejeitados explicitamente** (nunca corrigidos silenciosamente nem promovidos):

| ID | Cenário Negativo | Contrato / Camada | Resultado Obrigatório | Status Atual |
| :--- | :--- | :--- | :--- | :---: |
| **`XCT-NEG-01`** | **Auto-hash no DAG:** SHA-256 do próprio envelope aparece em `dag_links.parent_sidecar_sha256` | `ds2r-sidecar-envelope.v1` / `ds2r-core` | **REJEITAR** (violação de aciclicidade / auto-hash). | Coberto em `ProposedSchemasContractTest` |
| **`XCT-NEG-02`** | **Ciclo ou colisão em DAG:** `parent_sidecar_sha256` contém `analysis_manifest_sha256`, hashes duplicados ou ciclo `A → B → A` | `ds2r-sidecar-envelope.v1` / `ds2r-core` | **REJEITAR** (grafo deve ser estritamente acíclico direcionado). | Parcial em F1 (1 nível); expandir para grafo multi-nó em F2/F3 |
| **`XCT-NEG-03`** | **`null` omitido vs. `null` explícito sem justificativa:** campo obrigatório omitido em `frequency_semantics` ou `rf_center_frequency_hz = null` sem entrada correspondente em `null_reasons` | `ds2r-sidecar-envelope.v1` (`DEC-DS2R-007.A`) | **REJEITAR** campo omitido; exigir `null` explícito + motivo válido (`unknown`, `not_applicable`, `not_provided`, `unavailable`). | Campo obrigatório coberto em F1; regra cruzada `null → null_reasons` para F2 |
| **`XCT-NEG-04`** | **Propriedade desconhecida (`additionalProperties: false`):** campo extra injetado na raiz ou em `provenance` / `dag_links` / `frequency_semantics` | Todos os 3 schemas F1 + `analysis/1` | **REJEITAR** com erro explícito de schema. | Coberto em `ProposedSchemasContractTest` |
| **`XCT-NEG-05`** | **Frequência RF inválida:** `rf_center_frequency_hz = 0.0` ou negativo; `rest_frequency_hz <= 0` | `ds2r-sidecar-envelope.v1` / `spectral-transition.v1` | **REJEITAR** (`exclusiveMinimum: 0`). | Coberto em `ProposedSchemasContractTest` |
| **`XCT-NEG-06`** | **Tentativa de promoção indevida:** `physical_origin = "synthetic"` ou `INCONCLUSIVE` tentando atingir `SPECTRAL_LINE_IDENTIFIED` / `VALIDATED_RESULT`, ou tentativa de saltar `G-SCI-4`/`G-SCI-5` | `ScientificEvidence` (`ds2r-core` / `ADR-DS2R-004`) | **BLOQUEAR** promoção (`canPromoteTo == false`), preservando registro original *append-only*. | Coberto em `Ds2rCoreDomainInvariantsTest` |

# Rascunho de Consolidação de ADRs e Especificação Formal dos 4 Eixos (Etapa 2)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `ADR-CONSOLIDATION-AND-4-AXES-DRAFT` |
| **Data** | `2026-12-31` |
| **Status** | `DRAFT — Aguardando Revisão e Autorização de Alex Soares` |
| **Estado dos 8 ADRs em disco** | `8/8` permanecem **`PROPOSED`** *(nenhum arquivo em `docs/adr/proposed/`, `VALIDATION_GATES.md` ou `SCIENTIFIC_VALIDATION.md` foi alterado nesta rodada)* |

---

## 1. Mapa de Aderência dos 8 ADRs (`PROPOSED`) frente às Deliberações

| ADR | Título | Status Atual | Deliberações Já Tomadas | Deliberações Pendentes que Condicionam o ADR | Ação Necessária *Após* Deliberação Humana |
| :--- | :--- | :---: | :--- | :--- | :--- |
| [ADR-DS2R-001](../../adr/proposed/ADR-DS2R-001.md) | Composição de redshift e convenções de velocidade | `PROPOSED` | — | `DEC-DS2R-006` (`AUD-004`), `DEC-DS2R-009` (`AUD-003`) | Explicitar condições geométricas de validade da composição multiplicativa, convenções de sinal e fonte primária de $\nu_0(\text{H I})$. |
| [ADR-DS2R-002](../../adr/proposed/ADR-DS2R-002.md) | Interoperabilidade de metadados | `PROPOSED` | — | `DEC-DS2R-002`, `DEC-DS2R-005` (`AUD-001`), `DEC-DS2R-007.A` (`AUD-002`), `DEC-DS2R-007.B` | Incorporar modelo DAG de sidecars vs. `analysis/2`, separação RF/baseband/LO/`null`, `cf32_le` e cronograma de `rtlsdr`. |
| [ADR-DS2R-003](../../adr/proposed/ADR-DS2R-003.md) | Fronteiras de responsabilidade multi-canal | `PROPOSED` | — | `DEC-DS2R-008` (`AUD-005`) | Alinhar fronteira do coordenador multi-canal sem inversão de dependência contra `JobCoordinator` do Impossibles. |
| [ADR-DS2R-004](../../adr/proposed/ADR-DS2R-004.md) | Gates de validação científica | `PROPOSED` | **`DEC-DS2R-003`** (`DELIBERADA_COM_CONDICOES`, Alt. B) | `DEC-DS2R-002`, `DEC-DS2R-005`, `DEC-DS2R-006`, `DEC-DS2R-009`, `DEC-DS2R-010`, `DEC-DS2R-011` | Incorporar a minuta formal dos 4 eixos, escopo de `is_scientifically_valid`, bloqueios de promoção e `G-SCI-4`/`G-SCI-5`/`G-F6` em `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL` *(diff proposto na Seção 3.3 abaixo)*. |
| [ADR-DS2R-005](../../adr/proposed/ADR-DS2R-005.md) | Linguagens e arquitetura poliglota | `PROPOSED` | — | `DEC-DS2R-008` (`AUD-005`) | Formalizar `ds2r-core` independente de JavaFX e fronteira de processos sem shell com Python/C++. |
| [ADR-DS2R-006](../../adr/proposed/ADR-DS2R-006.md) | Modelo de referencial e correção Doppler | `PROPOSED` | — | `DEC-DS2R-006` (`AUD-004`), `DEC-DS2R-007.A` (`AUD-002`) | Definir modelo de transformações (`TOPO → BARY/LSRK`), política offline IERS e rastreabilidade de versões/efemérides. |
| [ADR-DS2R-007](../../adr/proposed/ADR-DS2R-007.md) | Política de proveniência e imutabilidade | `PROPOSED` | **`DEC-DS2R-003`** (Condição 3 — *append-only*) | `DEC-DS2R-002`, `DEC-DS2R-009` | Decompor `source_kind` em `ingestion_modality`, `physical_origin` e `ancestry_sha256`; formalizar revisões *append-only*. |
| [ADR-DS2R-008](../../adr/proposed/ADR-DS2R-008.md) | Integração de hardware SDR | `PROPOSED` | **`DEC-DS2R-001`** (Condições 4 e 5 — aguarda revisão complementar Gemini) | `DEC-DS2R-007.B`, `DEC-DS2R-011` | Incorporar parecer consultivo da rodada complementar do Gemini + requisitos de bancada/radiômetro; manter `PROPOSED` até deliberação própria. |

---

## 2. Minuta da Especificação Formal dos 4 Eixos (`DEC-DS2R-003` — Alt. B)

Em cumprimento às **Condições 1 a 5 da `DEC-DS2R-003`**, os quatro eixos abaixo são estritamente ortogonais e **jamais** podem ser fundidos em um único enum ou campo:

### 2.1. Matriz dos Quatro Eixos Ortogonais

| Eixo | Nome Formal | Valores Permitidos (Baseline Auditada) | Transições Permitidas | Pré-condições / Bloqueios Obrigatórios |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Ciclo de Vida da Execução Operacional** | `STAGING` → `COMPLETED` / `FAILED` / `CANCELLED` | `STAGING → COMPLETED`<br>`STAGING → FAILED`<br>`STAGING → CANCELLED` *(estados terminais imutáveis)* | Publicação atômica + lock exclusivo (`herculoids-capture` / `JobCoordinator`). `COMPLETED` indica término técnico do processo, **nunca** validade científica. |
| **2** | **Saúde Técnica / Qualidade do Sinal** *(campo implementado `operational_status` em `analysis/1`)* | `OK`, `DEGRADED`, `FAILED` | Imutável por revisão de análise; reprocessamentos geram nova revisão *append-only*. | **Regra estrita:** `operational_status` representa qualidade técnica, **não** ciclo de vida operacional. `FAILED` ou clipping severo (`SEVERE_DIGITAL_CLIPPING`) força `is_scientifically_valid = false`. |
| **3** | **Resultado Científico** *(campo `scientific_outcome` em `analysis/1`)* | `CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE` | Imutável por análise; reavaliações geram nova revisão *append-only*. | `NO_CANDIDATE` não é falha operacional nem evidência positiva. `INCONCLUSIVE` bloqueia promoção científica. |
| **4** | **Nível de Evidência Científica** | `Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result` *(gates `G-SCI-1..5`)* | Estritamente monotônica por revisões *append-only*; sem saltos de estágio. | Qualquer promoção exige cumprimento cumulativo de todos os gates anteriores + bloqueio absoluto para `physical_origin = synthetic`, `is_scientifically_valid = false` ou `INCONCLUSIVE`. |

### 2.2. Regras Formais de `is_scientifically_valid` e Bloqueios (Condições 2, 3 e 5)

1. **`is_scientifically_valid` é condição necessária para `G-SCI-1..3`, mas insuficiente isoladamente** para autorizar promoção a `Validated Result`.
2. **`is_scientifically_valid = false`** bloqueia automaticamente qualquer promoção no Eixo 4.
3. **Ausência de metadado obrigatório (`null` ou campo omitido)** nunca é interpretada como aprovação.
4. **Proveniência sintética (`physical_origin = synthetic` / `source_kind = synthetic`):** permanece marcada como sintética em toda a cadeia e é **bloqueada permanentemente** de atingir `Validated Result` astronômico.
5. **Revisões *append-only*:** nenhuma promoção ou reclassificação sobrescreve registros anteriores; toda mudança cria nova entrada versionada vinculada por hash ao registro pai.

### 2.3. Estado dos Gates (`G-SCI-1..3` vs. `G-SCI-4..5` e `G-F6`)

- **`G-SCI-1`, `G-SCI-2`, `G-SCI-3`:** critérios estruturais verificáveis em F0 (integridade SHA-256, `is_scientifically_valid = true`, alinhamento de proveniência com `DEC-DS2R-002`, metadados obrigatórios não nulos e transformação rastreável conforme `DEC-DS2R-006`/`009`).
- **`G-SCI-4`, `G-SCI-5` e `G-F6`:** mantidos explicitamente em **`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`** (Condição 4 da `DEC-DS2R-003`). Limiares quantitativos (exclusão de RFI, controle ON/OFF ou *frequency switching*, deriva Doppler multi-época e bancada SDR) só serão estabelecidos mediante protocolos experimentais reproduzíveis nas Fases F4–F6.

---

## 3. Diffs Propostos (Não Aplicados — Aguardando Autorização de Alex)

### 3.1. Diff Proposto para `docs/planning/VALIDATION_GATES.md`

```diff
-> **Estado:** `Draft — Governance & Validation (v0.1.0)`
+> **Estado:** `Draft — Governance & Validation (v0.1.1 — alinhado à DEC-DS2R-003 Alt. B)`
@@
-| **G-F6** | F6 → F7 | Relatório de homologação física de hardware SDR aprovado (estabilidade de taxa sem *drops*, acurácia de frequência, dinâmica sem clipping severo e verificação Doppler real). |
+| **G-F6** | F6 → F7 | **[`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Critérios quantitativos de homologação física SDR (estabilidade de taxa, acurácia de frequência, dinâmica sem clipping severo, equação do radiômetro e verificação Doppler real) condicionados aos protocolos experimentais das Fases F4–F6 (`DEC-DS2R-003` Condição 4). |
@@
 ## 2. Gates de Promoção de Evidência Científica
 
-**[Proposta arquitetural]** A promoção entre os 5 estados científicos ([SCIENTIFIC_VALIDATION.md](../science/SCIENTIFIC_VALIDATION.md)) exige cumprimento integral de cada gate:
+**[Proposta arquitetural / alinhada à `DEC-DS2R-003` Alt. B]** A promoção no Eixo 4 (Nível de Evidência) respeita a separação dos 4 eixos ortogonais (execução operacional, qualidade técnica, resultado científico e nível de evidência), revisões *append-only* e bloqueio absoluto para `is_scientifically_valid = false`, `INCONCLUSIVE`, `NO_CANDIDATE`, metadados ausentes ou dados sintéticos:
 
-1. **`G-SCI-1` (→ `Signal Detected`):** `SHA-256` íntegro + `is_scientifically_valid = true` + ausência de erro bloqueante de qualidade + excesso acima do limiar congelado.
-2. **`G-SCI-2` (→ `Spectral Candidate`):** `G-SCI-1` + classificação por detector determinístico versionado + fora de regiões mascaradas (DC/bordas/RFI conhecida).
-3. **`G-SCI-3` (→ `Spectral Line Identified`):** `G-SCI-2` + metadados completos (`utc_start`, `ObservingSite`, `SkyCoord`, `center_frequency_hz > 0`) + `AstrophysicalCorrection` rastreável + compatibilidade física com `SpectralTransition`.
-4. **`G-SCI-4` (→ `Scientific Interpretation`):** `G-SCI-3` + observação de controle (ON/OFF ou *frequency switching*) + exclusão documentada de RFI + análise de incertezas.
-5. **`G-SCI-5` (→ `Validated Result`):** `G-SCI-4` + repetição independente em época compatível (verificando deriva Doppler esperada) + aprovação humana documentada.
+1. **`G-SCI-1` (→ `Signal Detected`):** `SHA-256` íntegro + `is_scientifically_valid = true` (necessária, porém insuficiente isoladamente) + qualidade técnica não bloqueante + proveniência conforme `DEC-DS2R-002` + excesso acima do limiar congelado.
+2. **`G-SCI-2` (→ `Spectral Candidate`):** `G-SCI-1` + `scientific_outcome = CANDIDATE` por detector determinístico versionado + fora de regiões mascaradas + registro *append-only* de proveniência (`DEC-DS2R-002`).
+3. **`G-SCI-3` (→ `Spectral Line Identified`):** `G-SCI-2` + origem física não sintética + metadados obrigatórios completos (`utc_start`, `ObservingSite`, `SkyCoord`, frequência RF válida conforme `DEC-DS2R-007.A`) + `AstrophysicalCorrection` rastreável (`DEC-DS2R-006`) + incertezas (`DEC-DS2R-009`).
+4. **`G-SCI-4` (→ `Scientific Interpretation`):** **[`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Pré-requisitos estruturais (`G-SCI-3` + controle observacional + exclusão documentada de RFI + incertezas); critérios quantitativos condicionados aos protocolos das Fases F4–F6.
+5. **`G-SCI-5` (→ `Validated Result`):** **[`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Pré-requisitos estruturais (`G-SCI-4` + repetição independente compatível + aprovação humana documentada); critérios quantitativos condicionados aos protocolos das Fases F4–F6.
```

### 3.2. Diff Proposto para `docs/science/SCIENTIFIC_VALIDATION.md`

```diff
-> **Estado:** `Draft — Scientific Governance (v0.1.0)`
+> **Estado:** `Draft — Scientific Governance (v0.1.1 — alinhado à DEC-DS2R-003 Alt. B)`
@@
+## 0. Separação Obrigatória dos Quatro Eixos Ortogonais (`DEC-DS2R-003` Condição 1)
+
+1. **Ciclo de vida da execução operacional:** `STAGING`, `COMPLETED`, `FAILED`, `CANCELLED`.
+2. **Saúde técnica / qualidade do sinal (`operational_status` em `analysis/1`):** `OK`, `DEGRADED`, `FAILED` *(nunca confundir com ciclo de vida operacional)*.
+3. **Resultado científico (`scientific_outcome`):** `CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE`.
+4. **Nível de evidência:** `Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`.
+
+> **Escopo de `is_scientifically_valid` (Condições 2 e 5):** `false` bloqueia promoção; `true` é condição necessária para `G-SCI-1..3`, mas **não** autoriza isoladamente `Validated Result`; ausência de informação nunca equivale a aprovação; dados sintéticos nunca podem ser promovidos a observação astronômica real.
+
 ## 1. Os Cinco Estados Científicos Progressivos
@@
-| **4** | **`Scientific Interpretation`** | ... | Tudo do estágio 3 + controle observacional ON/OFF ou *frequency switching* + exclusão documentada de RFI terrestre/instrumental + avaliação de incertezas. |
-| **5** | **`Validated Result`** | ... | Tudo do estágio 4 + repetição independente em época/apontamento compatível (comportamento Doppler consistente com movimento terrestre) + revisão humana documentada. |
+| **4** | **`Scientific Interpretation`** | ... | **[`G-SCI-4`: `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Tudo do estágio 3 + controle observacional + exclusão documentada de RFI + incertezas (limiares quantitativos definidos nas Fases F4–F6). |
+| **5** | **`Validated Result`** | ... | **[`G-SCI-5`: `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Tudo do estágio 4 + repetição independente compatível + revisão humana documentada (limiares quantitativos definidos nas Fases F4–F6). |
@@
-**[Decisão consolidada]** Os três níveis abaixo são complementares e **jamais intercambiáveis**:
+**[Proposta arquitetural]** Os três níveis abaixo são complementares e **jamais intercambiáveis**:
@@
-**[Decisão consolidada]** Resultados `NO_CANDIDATE` e `INCONCLUSIVE` são evidências científicas de primeira classe...
+**[Linha de base Hydra21]** Resultados `NO_CANDIDATE` e `INCONCLUSIVE` são evidências científicas de primeira classe...
```

### 3.3. Diff Proposto para `docs/adr/proposed/ADR-DS2R-004.md` *(mantendo `Status: PROPOSED`)*

```diff
 - **Status:** `PROPOSED`
-- **Data:** `2026-12-30`
+- **Data:** `2026-12-31` *(rascunho atualizado conforme diretrizes da `DEC-DS2R-003` Alt. B; permanece `PROPOSED` até aprovação humana formal do ADR)*
@@
 ## Proposta
 
-1. Adotar cinco estados científicos progressivos e auditáveis: `Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`.
-2. Exigir cumprimento explícito dos gates `G-SCI-1` a `G-SCI-5` para cada promoção de estado, bloqueando automaticamente promoções quando `is_scientifically_valid = false`, quando metadados obrigatórios forem `null` ou quando a origem for `synthetic`.
-3. Preservar resultados `NO_CANDIDATE` e `INCONCLUSIVE` no catálogo como evidências científicas permanentes, proibindo o ajuste retroativo de limiares para forçar aprovação.
+1. Formalizar separadamente quatro eixos ortogonais: (a) ciclo de vida da execução operacional (`STAGING`, `COMPLETED`, `FAILED`, `CANCELLED`); (b) saúde técnica/qualidade do sinal (`OK`, `DEGRADED`, `FAILED`, sem confundir `operational_status` com ciclo de vida); (c) resultado científico (`CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE`); (d) nível de evidência (`Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`).
+2. Definir `is_scientifically_valid` como condição necessária para `G-SCI-1..3`, mas insuficiente isoladamente para `Validated Result`, bloqueando automaticamente promoções diante de `is_scientifically_valid = false`, metadados obrigatórios ausentes, `INCONCLUSIVE`, `NO_CANDIDATE` ou origem sintética.
+3. Alinhar `G-SCI-1` e `G-SCI-2` às regras de proveniência (`DEC-DS2R-002`) sob política estrita *append-only*, preservando resultados `NO_CANDIDATE` e `INCONCLUSIVE` como evidências permanentes.
+4. Manter `G-SCI-4`, `G-SCI-5` e `G-F6` no estado `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`, condicionando seus limiares quantitativos aos protocolos reproduzíveis das Fases F4–F6.
@@
 ## Consequências e Pendências
 
-- **Pendências para aprovação:** revisão científica pelo Conselho de IAs sobre os critérios mínimos de exclusão de RFI e repetição Doppler exigidos em `G-SCI-4` e `G-SCI-5`.
+- **Pendências para aprovação do ADR:** fechamento das deliberações dependentes (`DEC-DS2R-002`, `005`, `006`, `009`, `010`, `011`) e aprovação humana formal para promoção de `PROPOSED` para `ACCEPTED`.
```

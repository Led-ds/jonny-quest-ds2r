# CONSOLIDAÇÃO INDEPENDENTE DOS PARECERES DO CONSELHO DE IAs — `COUNCIL-SYNTHESIS-001` (`v0.1.1`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-SYNTHESIS-001` |
| **Versão** | `0.1.1` *(revisão corretiva controlada por `COUNCIL-CORRECTION-001`; versão `v0.1.0` preservada em [archive/v0.1.0/](archive/v0.1.0/))* |
| **Natureza** | Consolidação documental preliminar corrigida |
| **Data** | `2026-12-31` |
| **Pacote Avaliado** | `COUNCIL-PREP-003 v0.1.2` ([COUNCIL_REVIEW_PACKAGE.md](../COUNCIL_REVIEW_PACKAGE.md)) — *inalterado* |
| **Status dos Pareceres Originais** | `SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES` |
| **Estado desta Atividade** | **`COUNCIL-SYNTHESIS-001 = PRELIMINARY_DOCUMENTAL_CONSOLIDATION_COMPLETED`** |
| **Estado do Projeto** | **F0 permanece em avaliação · Todos os 8 ADRs permanecem `PROPOSED` · Implementação NÃO AUTORIZADA** |

> **Aviso de Governança e Rastreabilidade:** Os pareceres independentes de **Claude** e **Gemini** (ambos com veredito relatado **`REVISÃO NECESSÁRIA`**) são avaliações estritamente consultivas; mesmo quando convergentes, **não** aprovam ADRs, contratos, gates ou implementação. A declaração `SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES` permanece vigente até que os pareceres originais sejam efetivamente arquivados e verificados. A paridade entre as submissões individuais de Claude e Gemini **não** está declarada confirmada (`EVIDÊNCIA INSUFICIENTE`).

---

## 1. Mapa dos Artefatos desta Consolidação (`v0.1.1`) e Histórico

- **Documentos da Consolidação (`v0.1.1`):**
  1. [COUNCIL_SYNTHESIS_001.md](COUNCIL_SYNTHESIS_001.md) — documento principal (este arquivo).
  2. [COUNCIL_FINDINGS_MATRIX.md](COUNCIL_FINDINGS_MATRIX.md) — matriz consolidada (`DS2R-FINDING-001..014`, verificação tripartida `AUD-SYN-003`).
  3. [COUNCIL_DECISION_REGISTER.md](COUNCIL_DECISION_REGISTER.md) — registro de deliberações humanas (`DEC-DS2R-001..011`, incluindo desdobramento `007.A`/`007.B`).
  4. [COUNCIL_RESOLUTION_PLAN.md](COUNCIL_RESOLUTION_PLAN.md) — plano de resolução em 8 etapas (`D`/`S`/`F` e análise não linear `F0–F7`).
  5. [SUBMISSION_PARITY_AUDIT.md](SUBMISSION_PARITY_AUDIT.md) — auditoria de paridade das submissões (`EVIDÊNCIA INSUFICIENTE` para bundles individuais; `CONFIRMADO` para os 13 arquivos locais).
- **Registros de Auditoria Corretiva (`COUNCIL-CORRECTION-001`):**
  - [COUNCIL_CORRECTION_001_INSPECTION.md](COUNCIL_CORRECTION_001_INSPECTION.md)
  - [COUNCIL_CORRECTION_001_CHANGELOG.md](COUNCIL_CORRECTION_001_CHANGELOG.md)
  - [COUNCIL_CORRECTION_001_FINAL_AUDIT.md](COUNCIL_CORRECTION_001_FINAL_AUDIT.md)
- **Preservação Histórica:** snapshot bit a bit da `v0.1.0` em `archive/v0.1.0/`.

---

## 2. Fronteira Epistêmica: Baseline vs. Propostas vs. Recomendações vs. Decisões Aprovadas

Para eliminar qualquer ambiguidade de governança (atendendo `CLAUDE-AIC-2026-003` / `DS2R-FINDING-004`):

| Categoria | O que pertence a esta categoria | Autoridade / Estado Atual |
| :--- | :--- | :--- |
| **1. Baseline existente do Hydra21** | Código, testes (`228/228`) e contratos implementados em `herculoids-capture` (`v0.7.0`), `spaceGhost-spectrum` (`v0.1.0`) e `impossibles-observatory` (`v0.6.0`), incluindo `capture/1`, `spectrum/v1` e implementação `analysis/1` (`IO-006`, ratificação formal pendente). | Fato verificado em disco; preservado sem modificação. |
| **2. Propostas dos ADRs DS²R** | `ADR-DS2R-001` a `ADR-DS2R-008` em `docs/adr/proposed/` e propostas de `MASTER_DOCUMENT.md` v0.1.0. | **`PROPOSED`** — não aprovadas; não autorizam implementação. |
| **3. Recomendações dos Conselheiros (Claude & Gemini)** | Achados `CLAUDE-AIC-2026-001..006` (+ referências relatadas `007..020`) e `GEMINI-AIC-2026-001..006`. | **Consultivas** — não aprovam ADRs, contratos ou gates. |
| **4. Decisões humanas efetivamente aprovadas no DS²R** | **NENHUMA até o momento.** Todas as 11 deliberações (`DEC-DS2R-001` a `DEC-DS2R-011`) encontram-se em `PENDENTE_DE_DELIBERACAO`. | Autoridade exclusiva do responsável humano (`Alex Soares / asoares`). |

---

## 3. Convergências, Divergências e Achados Exclusivos

> **Regra de separação:** convergência de preocupação sobre um problema **não** implica concordância sobre a solução técnica.

### A. Convergências Principais
1. **Proveniência e ancestralidade científica (`DS2R-FINDING-002`):** separar modalidade de ingestão de origem física e impedir promoção de replay sintético.
2. **Extensibilidade dos contratos `analysis/1` (`DS2R-FINDING-005`):** estratégia versionada compatível (sidecars vs. `analysis/2`) com cadeia de hashes sem ciclos.
3. **Incerteza e metrologia (`DS2R-FINDING-009`):** orçamento formal de incertezas, covariâncias e precisão nominal única de $\nu_0(\text{H I})$.
4. **Interoperabilidade (`DS2R-FINDING-007`):** frequências RF/LO/baseband (`007.A`), formatos `cu8`/`cf32_le` e modalidades `file_iq`/`rtlsdr` (`007.B`), explicitando que conversão não aumenta ENOB.
5. **Fronteiras arquiteturais (`DS2R-FINDING-008`):** eliminar inversão de dependência entre `ds2r-core` e `JobCoordinator`.
6. **Validação DSP (`DS2R-FINDING-010`):** revalidação em perfis galácticos realistas além da baseline `16 kHz / N=256 / M=32`.
7. **Viabilidade instrumental H I / OH (`DS2R-FINDING-011`):** equação do radiômetro, requisitos RF/RFI/polarização/linearidade, limites de ON/OFF em H I galáctico e limites de OH, sem alegar demonstração física atual.
8. **Referenciais espectrais e política offline (`DS2R-FINDING-006`, `DS2R-FINDING-012`):** referenciais `BARY`/`LSRK`/`LSRD` e operação offline de Astropy/IERS.

### B. Divergência Técnica em Destaque — `AUD-004` (`DS2R-FINDING-006`)
- **Status técnico:** **`PENDENTE_DE_VALIDACAO_CIENTIFICA`** *(nenhuma fórmula escolhida por votação; `ADR-DS2R-004` e `ADR-DS2R-006` inalterados)*.
- **Claude (`CLAUDE-AIC-2026-005`):** questionou fórmula Doppler relativística 1D simplificada sobre correção do observatório; exigiu composição explícita, convenções de sinal e tratamento rigoroso de LSR.
- **Gemini (`AUD-004`):** recomendou composição relativística por fatores ou `Astropy.SpectralCoord` com frames explícitos (`BARY`/`LSRK` como alternativas).
- **Plano de investigação:** definição de frames (`TOPO`/`GEO`/`HELIO`/`BARY`/`LSRK`/`LSRD`), convenções de sinal, composição exata, fontes primárias (Astropy, CASA/NRAO, Hogg 1999), testes numéricos em regime galáctico e relativístico, e validação offline de tabelas IERS.

### C. Achados Exclusivos (Preservados sem Descarte)
- **Claude:** `DS2R-FINDING-003` (formalização de `G-SCI-1..5`/`G-F6`/`is_scientifically_valid`), `DS2R-FINDING-004` (marcador "Decisão consolidada"), `DS2R-FINDING-010` (revalidação DSP H I galáctico), `DS2R-FINDING-013` (3 eixos de estado), limites de ON/OFF e plano da 1ª observação física de H I, além das referências relatadas `DS2R-FINDING-014` (`CLAUDE-AIC-2026-007..020`).
- **Gemini:** `DS2R-FINDING-001` (paridade 12 vs. 13 arquivos / `ADR-DS2R-008.md`) e `DS2R-FINDING-008` (inversão de dependência `ds2r-core` vs. `JobCoordinator`).

---

## 4. Classificação dos Achados por Fase e Gate

| Categoria | Findings Consolidados |
| :--- | :--- |
| **1. Bloqueios potenciais da F0** | `DS2R-FINDING-001`, `DS2R-FINDING-002`, `DS2R-FINDING-003`, `DS2R-FINDING-004`, `DS2R-FINDING-014` |
| **2. Questões arquiteturais pré-implementação** | `DS2R-FINDING-005`, `DS2R-FINDING-007`, `DS2R-FINDING-008`, `DS2R-FINDING-013` |
| **3. Requisitos de engenharia e validação instrumental (F4–F6)** | `DS2R-FINDING-006`, `DS2R-FINDING-009`, `DS2R-FINDING-012` |
| **4. Experimentos científicos e observacionais futuros (F5–F7)** | `DS2R-FINDING-010`, `DS2R-FINDING-011` |
| **5. Melhorias recomendadas não bloqueantes** | `AUD-006`, `AUD-007`, `AUD-008` (`DOC-AUDIT-001.md`) |

---

## 5. Critérios Científicos e Instrumentais que Permanecem em Aberto

Os 10 temas abaixo **não podem ser decididos nesta atividade** e permanecem registrados como pendências científicas ou instrumentais formais:

1. Composição relativística e transformações Doppler (`DEC-DS2R-006`).
2. Definição definitiva de referenciais espectrais (`BARY`, `LSRK`, `LSRD`) (`DEC-DS2R-006`).
3. Frequência de repouso canônica do H I (`DEC-DS2R-009`).
4. Orçamento de incertezas e covariâncias (`DEC-DS2R-009`).
5. Política offline de Astropy e tabelas IERS (`DEC-DS2R-006`, `DS2R-FINDING-012`).
6. Adequação dos perfis DSP para H I galáctico (`DEC-DS2R-010`).
7. Equação do radiômetro e requisitos instrumentais de RF (`DEC-DS2R-011`).
8. Estratégia de calibração ON/OFF versus *frequency switching* (`DEC-DS2R-011`).
9. Critérios de aceitação para a primeira observação física de H I (`DEC-DS2R-011`, `DEC-DS2R-003`).
10. Viabilidade experimental futura das linhas OH (`1612–1720 MHz`) (`DEC-DS2R-011`).

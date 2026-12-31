# Checklist de Prontidão para Implementação — Gate de Saída de F0

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F0-IMPLEMENTATION-READINESS-CHECKLIST` |
| **Data** | `2026-12-31` |
| **Fase Atual** | `F0 — Arquitetura e Governança Documental` *(em avaliação)* |
| **Autorização de Implementação** | **`NÃO AUTORIZADA`** *(aguarda deliberações humanas e autorização explícita de Alex Soares)* |

---

## 1. `[PRONTO / DOCUMENTADO]`

Itens concluídos, auditados e com integridade criptográfica verificada em disco:

- [x] **Baseline Hydra21 verificada e preservada:** `herculoids-capture` (`v0.7.0`, `main`), `spaceGhost-spectrum` (`v0.1.0`, `main`) e `impossibles-observatory` (`v0.6.0`, `main`) intactos e homologados em escopo sintético/offline (`E2E-001`, `E2E-002`, `IO-006`, `SG-003.2.B`).
- [x] **Estrutura documental e auditoria independente:** 38 documentos iniciais de `DOC-INIT-001`, auditoria `DOC-AUDIT-001` (`AUD-001..009`), pacote congelado `COUNCIL-PREP-003 v0.1.2` (`13/13` arquivos verificados), consolidação `COUNCIL-SYNTHESIS-001 v0.1.1` congelada em `reference/v0.1.1/` (`8/8 SUCESSO` em `manifests/SHA256SUMS`).
- [x] **Trilha `DEC-DS2R-001` (Condição 2 executada):** deliberação `Alt. A` registrada (`DELIBERADA_COM_CONDICOES`) e impossibilidade de recuperação dos pareceres *verbatim* formalmente documentada em [DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md](DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md), preservando `SOURCE_REPORTS_STATUS` e `SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE`.
- [x] **Trilha `DEC-DS2R-003` (deliberada com condições):** deliberação humana `Alt. B` registrada (`DELIBERADA_COM_CONDICOES`) com as 5 condições aprovadas e auditoria técnica [DEC_DS2R_003_TECHNICAL_REVIEW.md](DEC_DS2R_003_TECHNICAL_REVIEW.md) (`SHA-256: 30e4823a...`).
- [x] **Rascunho sincronizado de `DEC-DS2R-004` (`Alt. A`):** snapshot `v0.1.0` de `MASTER_DOCUMENT.md` preservado em [archive/v0.1.0/MASTER_DOCUMENT.md](../../master/archive/v0.1.0/MASTER_DOCUMENT.md) (`a78395ef...`); marcadores epistêmicos refinados em `DOCUMENT_GOVERNANCE.md` (`v0.1.1`), `AGENTS.md` e `MASTER_DOCUMENT.md` (`v0.1.1`), mantendo `DEC-DS2R-004` com bloco de assinatura pronto para formalização humana.
- [x] **Briefing de prontidão do Grupo B:** [GROUP_B_READINESS_BRIEFING.md](GROUP_B_READINESS_BRIEFING.md) consolidando `DEC-DS2R-002`, `005`, `007.A` e `007.B` com mapa de impactos e modelo DAG de sidecars vs. `analysis/2`.

---

## 2. `[AGUARDANDO DELIBERAÇÃO HUMANA]`

Itens que exigem decisão formal exclusiva de Alex Soares (`asoares`) antes do encerramento de F0 e antes de qualquer código:

### A. Decisões em `PENDENTE_DE_DELIBERACAO` (`10` entradas em `COUNCIL_DELIBERATION_001.md`)

- [ ] **`DEC-DS2R-004`** *(Grupo A)* — Assinatura formal da deliberação humana confirmando `Alt. A` (rascunho de marcadores já sincronizado em disco).
- [ ] **`DEC-DS2R-002`** *(Grupo B — pré-requisito técnico para `G-SCI-1`/`G-SCI-2` e `rtlsdr`)* — Separação ortogonal de proveniência (`ingestion_modality`, `physical_origin`, `ancestry_sha256`).
- [ ] **`DEC-DS2R-005`** *(Grupo B — `AUD-001`)* — Estratégia de extensão de `analysis/1` (sidecars DAG vs. `analysis/2` vs. híbrido).
- [ ] **`DEC-DS2R-007.A`** *(Grupo B — `AUD-002`)* — Semântica de `center_frequency_hz`, `null` e campos separados RF/baseband/LO.
- [ ] **`DEC-DS2R-007.B`** *(Grupo B)* — Cronograma de suporte a `cf32_le` e `rtlsdr` nos projetos irmãos.
- [ ] **`DEC-DS2R-006`** *(Grupo C — `AUD-004`)* — Modelo científico de correção Doppler, referenciais (`BARY`/`LSRK`) e política offline IERS.
- [ ] **`DEC-DS2R-009`** *(Grupo C — `AUD-003`)* — Orçamento formal de incertezas, covariâncias e frequência nominal de repouso de H I.
- [ ] **`DEC-DS2R-008`** *(Grupo D — `AUD-005`)* — Fronteira arquitetural entre `ds2r-core` e `JobCoordinator` do `impossibles-observatory`.
- [ ] **`DEC-DS2R-010`** *(Grupo D)* — Novo protocolo de validação DSP para perfis galácticos de H I (superando o cenário sintético limitado de 16 kHz / N=256 / M=32).
- [ ] **`DEC-DS2R-011`** *(Grupo D — bloqueado por governança até fechamento das pendências de `DEC-DS2R-001`)* — Requisitos instrumentais RF, calibração e critérios de autorização da 1ª observação física de H I.

### B. ADRs em `PROPOSED` (`8/8` — nenhum aprovado)

- [ ] `ADR-DS2R-001.md` (`PROPOSED`) — Composição de redshift e convenções de velocidade *(depende de `DEC-DS2R-006`)*.
- [ ] `ADR-DS2R-002.md` (`PROPOSED`) — Interoperabilidade de metadados *(depende de `DEC-DS2R-002`, `005`, `007.A`, `007.B`)*.
- [ ] `ADR-DS2R-003.md` (`PROPOSED`) — Fronteiras de responsabilidade multi-canal *(depende de `DEC-DS2R-008`)*.
- [ ] `ADR-DS2R-004.md` (`PROPOSED`) — Gates de validação científica *(aguarda revisão documental pós-`DEC-DS2R-003` + `002`/`005`/`006`/`009`)*.
- [ ] `ADR-DS2R-005.md` (`PROPOSED`) — Linguagens e arquitetura poliglota *(depende de `DEC-DS2R-008`)*.
- [ ] `ADR-DS2R-006.md` (`PROPOSED`) — Modelo de referencial e correção Doppler *(depende de `DEC-DS2R-006`, `007.A`)*.
- [ ] `ADR-DS2R-007.md` (`PROPOSED`) — Política de proveniência e imutabilidade *(depende de `DEC-DS2R-002`)*.
- [ ] `ADR-DS2R-008.md` (`PROPOSED`) — Integração de hardware SDR *(depende de rodada complementar do Gemini na `DEC-DS2R-001` + `DEC-DS2R-007.B` + `011`)*.

### C. Atos de Governança para Transição F0 → F1

- [ ] Autorização explícita de Alex Soares para inicializar `.git` em `jonny-quest-ds2r` e criar commit/tag inicial da linha de base documental.
- [ ] Revisão documental dedicada de `VALIDATION_GATES.md`, `SCIENTIFIC_VALIDATION.md` e `ADR-DS2R-004.md` formalizando transições/pré-condições dos 4 eixos (Condição 1 da `DEC-DS2R-003`).
- [ ] Declaração humana explícita de encerramento do Gate `F0` e autorização de início da Fase `F1`.

---

## 3. `[BLOQUEADO POR EVIDÊNCIA / EXPERIMENTO]`

Itens que **não** podem ser fechados apenas por revisão documental e dependem de evidência externa ou ensaio experimental:

- [ ] **Pareceres *verbatim* originais de Claude e Gemini (`DEC-DS2R-001`):** ausentes no workspace (`SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE`; `CLAUDE-AIC-2026-007..020` sem texto integral). Requer recuperação externa ou aceitação formal da limitação no fechamento de F0 + execução da rodada complementar do Gemini focada em `ADR-DS2R-008.md` (Condição 4).
- [ ] **Validação científica e testes offline de Astropy / tabelas IERS (`DEC-DS2R-006` / `AUD-004`):** definição verificada da composição Doppler/referenciais e comprovação reproduzível de operação offline sem acesso à rede, com versionamento das tabelas IERS.
- [ ] **Revalidação DSP para perfis galácticos de H I (`DEC-DS2R-010`):** ensaio sintético realista com larguras de linha e SNR representativos de H I galáctico.
- [ ] **Gates experimentais `G-SCI-4`, `G-SCI-5` e `G-F6` (`DEC-DS2R-003` Condição 4):** mantidos em `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL` até protocolos e evidências das fases F4–F6.
- [ ] **Viabilidade instrumental RF / bancada H I e linhas OH (`DEC-DS2R-011`):** medições reais de $T_{\text{sys}}$, linearidade, RFI, estabilidade de frequência/LO, polarização e orçamento pela equação do radiômetro (nenhuma detecção física demonstrada).

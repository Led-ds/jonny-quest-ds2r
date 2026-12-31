# CHANGELOG DOCUMENTAL — `COUNCIL-CORRECTION-001` (`v0.1.0` → `v0.1.1`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-CORRECTION-001-CHANGELOG` |
| **Versão Anterior** | `COUNCIL-SYNTHESIS-001 v0.1.0` *(preservada integralmente em `archive/v0.1.0/`)* |
| **Nova Versão** | `COUNCIL-SYNTHESIS-001 v0.1.1` |
| **Data** | `2026-12-31` |
| **Escopo** | Exclusivamente documental; nenhum ADR aprovado (`8/8 PROPOSED`), F0 em avaliação, implementação **NÃO AUTORIZADA** |

---

## 1. Registro de Correções Aplicadas

| ID | Documento | Problema | Correção | Evidência | Impacto |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `COR-001` | `archive/v0.1.0/*` | Risco de sobrescrita silenciosa da `v0.1.0` ao gerar `v0.1.1`. | Criado snapshot bit a bit da `v0.1.0` em `docs/governance/council-synthesis-001/archive/v0.1.0/` antes de qualquer edição. | Hashes SHA-256 dos 5 arquivos em `archive/v0.1.0/` 100% idênticos aos da `v0.1.0`. | Garante rastreabilidade histórica integral sem perda de registros. |
| `COR-002` | `COUNCIL_FINDINGS_MATRIX.md` | Necessidade de investigar `AUD-SYN-001` (suposto truncamento) e `AUD-SYN-003` (coluna única ambígua `Verif. Indep.`). | Confirmada integridade dos 14 findings em disco; adicionada legenda de esquema separando 5 tags de origem epistêmica e 3 eixos ortogonais (`source_artifact_verified`, `submission_verified`, `technical_claim_verified`). | Inspeção direta da `v0.1.0` (`14/14` registros presentes) + legenda §1 da `v0.1.1`. | Elimina ambiguidade entre verificação de código/doc local, verificação de bundle e verificação científica. |
| `COR-003` | `COUNCIL_DECISION_REGISTER.md` | `DEC-DS2R-007` acoplava dois domínios distintos (semântica de frequências vs. interoperabilidade de aquisição). | Mantido ID `DEC-DS2R-007` sem renumeração silenciosa, desdobrado explicitamente em `DEC-DS2R-007.A` e `DEC-DS2R-007.B` com proposta formal de eventual divisão em `DEC-DS2R-012` mediante aprovação humana. | `COUNCIL_DECISION_REGISTER.md` `v0.1.1` (`11/11` + `2` subitens todos em `PENDENTE_DE_DELIBERACAO`). | Permite deliberação independente sobre semântica de frequência e formatos `cu8`/`cf32_le`/`rtlsdr`. |
| `COR-004` | `COUNCIL_RESOLUTION_PLAN.md` | Atividades `D`/`S`/`F` agrupadas em uma coluna e ausência de análise explícita da não-linearidade `F0–F7`. | Expandida a matriz para 9 colunas explícitas (`Pré-requisitos`, `D`, `S`, `F`, `Gate`, `Deliberação`, `Entregável`, `Critério`) preservando a ordem das 8 etapas e adicionando análise de paralelismo e bloqueios `F0–F7`. | `COUNCIL_RESOLUTION_PLAN.md` `v0.1.1` (§1 e §2). | Clara separação entre trabalho documental preparável, software sob autorização e experimentos físicos. |
| `COR-005` | `COUNCIL_SYNTHESIS_001.md` | Necessidade de explicitar fronteira epistêmica (baseline Hydra21 vs. ADRs vs. Conselho vs. decisões humanas) e listar os 10 critérios científicos que não podem ser decididos nesta atividade. | Adicionada tabela de fronteira epistêmica (§2), seção explícita com os 10 critérios científicos/instrumentais em aberto (§5) e links para `archive/v0.1.0/` e relatórios `COUNCIL-CORRECTION-001`. | `COUNCIL_SYNTHESIS_001.md` `v0.1.1` (§1, §2, §5); mantido `SOURCE_REPORTS_STATUS`. | Elimina qualquer ambiguidade de governança ou decisão prematura. |
| `COR-006` | `SUBMISSION_PARITY_AUDIT.md` | Alinhamento de cabeçalho/versão para `v0.1.1` e vínculo ao snapshot `v0.1.0`. | Atualizado controle de versão para `v0.1.1` preservando integralmente as classificações (`EVIDÊNCIA INSUFICIENTE` / `CONFIRMADO`) e todos os 13 hashes. | `SUBMISSION_PARITY_AUDIT.md` `v0.1.1`. | Coerência de versionamento entre os 5 documentos do conjunto. |

---

## 2. Comparativo de Hashes SHA-256 (`v0.1.0` vs. `v0.1.1`)

| Documento | SHA-256 `v0.1.0` (Preservado em `archive/v0.1.0/`) | SHA-256 `v0.1.1` (Atual) |
| :--- | :--- | :--- |
| `COUNCIL_SYNTHESIS_001.md` | `28f38d541740d2941e812b3e22c00915af8ad854830a688bb7db1e0af8873d52` | `5f89d4a8477382785a1fa928ad3446c2715161b4fa860ef730e56c169280dcc6` |
| `COUNCIL_FINDINGS_MATRIX.md` | `7ff9fdb00d0ae8203e0446acc166b48971b6c29cfbf125111b49770cc1ca35ea` | `e55660378c9acfa55b16fb7c3023cce84fd623deeb2bf33e976baca4a491ce12` |
| `COUNCIL_DECISION_REGISTER.md` | `f544d5504b600db7bce5674b856e8400705514e1c2b40e58cd3ae849b6c93b78` | `3e3afdcce1810042f53220ff805336b5f4dd4074524ccd63525bbd0be3dd1d8b` |
| `COUNCIL_RESOLUTION_PLAN.md` | `1212792c060fc38f78a68714da236721a58fe043ce626590490c5d436e747443` | `6a9c3b07054f7799e0ace1da2230ea585e3733862cd4e6d369216ce0da2f7ec1` |
| `SUBMISSION_PARITY_AUDIT.md` | `73052cde06682b36abe1ce558f8f711a362e5f46c3f249830763e0be48528184` | `88ee08051ece1476748a8b36a835890a21f97806ec523289830ed342691d9f1b` |

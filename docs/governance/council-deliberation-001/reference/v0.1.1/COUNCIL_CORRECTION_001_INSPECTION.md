# RELATÓRIO DE INSPEÇÃO INICIAL — `COUNCIL-CORRECTION-001` (FASE 1)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-CORRECTION-001-INSPECTION` |
| **Data da Inspeção** | `2026-12-31` |
| **Raiz Real do Workspace** | `/home/asoares/Documentos/workspace/Hydra21/jonny-quest-ds2r` |
| **Repositório Git em `jonny-quest-ds2r`** | Não inicializado (`HAS_GIT = False`; preservado sem inicialização) |
| **Diagnóstico da Fase 1** | **ÍNTEGRO PARA CORREÇÃO CONTROLADA** *(zero corrupção, zero arquivos ausentes, zero duplicatas; todas as divergências identificadas são refinamentos documentais/semânticos corrigíveis)* |

---

## 1. Arquivos da Consolidação `v0.1.0` Encontrados

Nenhum arquivo ausente; nenhuma cópia duplicada encontrada em toda a árvore de `jonny-quest-ds2r/`. Todos os 5 documentos residem em `docs/governance/council-synthesis-001/`:

| Arquivo | Cópias | Tamanho | Última Modificação | SHA-256 (`v0.1.0`) |
| :--- | :---: | :---: | :---: | :--- |
| `COUNCIL_SYNTHESIS_001.md` | `1` | `11.392 B` | `2026-12-31T01:43:22` | `28f38d541740d2941e812b3e22c00915af8ad854830a688bb7db1e0af8873d52` |
| `COUNCIL_FINDINGS_MATRIX.md` | `1` | `12.408 B` | `2026-12-31T01:42:16` | `7ff9fdb00d0ae8203e0446acc166b48971b6c29cfbf125111b49770cc1ca35ea` |
| `COUNCIL_DECISION_REGISTER.md` | `1` | `13.552 B` | `2026-12-31T01:43:22` | `f544d5504b600db7bce5674b856e8400705514e1c2b40e58cd3ae849b6c93b78` |
| `COUNCIL_RESOLUTION_PLAN.md` | `1` | `5.209 B` | `2026-12-31T01:43:22` | `1212792c060fc38f78a68714da236721a58fe043ce626590490c5d436e747443` |
| `SUBMISSION_PARITY_AUDIT.md` | `1` | `5.719 B` | `2026-12-31T01:42:16` | `73052cde06682b36abe1ce558f8f711a362e5f46c3f249830763e0be48528184` |

> **Preservação Histórica:** Antes de qualquer edição da `v0.1.1`, cópia exata bit a bit destes 5 arquivos foi preservada em `docs/governance/council-synthesis-001/archive/v0.1.0/`.

---

## 2. Investigação de Inconsistências Observadas na `v0.1.0`

1. **`AUD-SYN-001` (Completude dos 14 findings na matriz):** verificado diretamente em disco que `COUNCIL_FINDINGS_MATRIX.md` (`v0.1.0`) contém integralmente todos os **14 registros** (`DS2R-FINDING-001` a `DS2R-FINDING-014`). Qualquer truncamento observado em cópia ou visualização anterior ocorreu fora do arquivo original do workspace.
2. **`AUD-SYN-003` (Ambiguidade do campo `Verif. Indep.`):** a coluna única `Verif. Indep.` (`Sim`/`Não`) em `COUNCIL_FINDINGS_MATRIX.md` `v0.1.0` mistura três dimensões distintas (`source_artifact_verified`, `submission_verified`, `technical_claim_verified`), exigindo decomposição explícita em `v0.1.1`.
3. **`DEC-DS2R-007` (Acoplamento de dois domínios decisórios):** `DEC-DS2R-007` combina (A) semântica de contratos de frequência (`rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz`, `null`, `center_frequency_hz`) e (B) interoperabilidade de aquisição (`cu8`, `cf32_le`, `file_iq`, `rtlsdr`), justificando separação explícita em subitens (`DEC-DS2R-007.A` e `DEC-DS2R-007.B`) com proposta formal de eventual divisão sem renumeração silenciosa.
4. **`COUNCIL_RESOLUTION_PLAN.md` (Estrutura de colunas e não-linearidade F0–F7):** a `v0.1.0` agrupava atividades `D/S/F` em coluna única e não explicava explicitamente dependências paralelas vs. bloqueantes entre `F0–F7` nem trazia colunas explícitas para `Gate Necessário`, `Entregável Verificável` e `Critério de Conclusão`.
5. **`COUNCIL_SYNTHESIS_001.md` (Separação epistêmica e lista fechada dos 10 critérios científicos abertos):** convém explicitar em tabela dedicada a fronteira entre *baseline Hydra21*, *propostas dos ADRs*, *recomendações do Conselho* e *decisões humanas aprovadas (nenhuma)*, além de consolidar explicitamente os 10 critérios científicos/instrumentais que não podem ser decididos nesta atividade.

---

## 3. Verificação do Pacote Congelado e dos Repositórios Irmãos

- **Pacote congelado `COUNCIL-PREP-003 v0.1.2`:** todos os `13/13` arquivos verificados por SHA-256 em disco — **100% íntegros e inalterados**.
- **Repositórios irmãos Hydra21 (`git status -sb`):**
  - `herculoids-capture`: `## main...origin/main` (apenas fixture pré-existente untracked `tests/fixtures/tone_pos2000hz_8ksps_4096_cu8.iq`).
  - `spaceGhost-spectrum`: `## main...origin/main` (limpo).
  - `impossibles-observatory`: `## main...origin/main` (limpo).
- **Limitações de acesso registradas:** os textos verbatim dos pareceres de Claude e Gemini e os bundles individuais efetivamente enviados aos conselheiros não estão presentes no workspace (`SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES`).

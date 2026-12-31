# Termo de Aceite e Ressalvas Formais de Governança — Fase F0 (Rascunho — Etapa 3)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F0-GOVERNANCE-WAIVERS-AND-CAVEATS-DRAFT` |
| **Status** | **`ASSINADO_COM_RESSALVAS`** *(por Alex Soares em `2026-12-31`)* |
| **Data** | `2026-12-31` |
| **Autoridade Decisória** | Exclusivamente humana — Alex Soares (`asoares`) |
| **Estado dos ADRs** | `8/8` permanecem **`PROPOSED`** |

> **Finalidade:** Formalizar, mediante assinatura explícita de Alex Soares, o reconhecimento e o tratamento de governança das limitações documentais e experimentais que **não** podem ser resolvidas apenas por revisão documental em F0, impedindo que qualquer limitação seja ocultada ou mascarada.

---

## 1. Ressalvas Formais da `DEC-DS2R-001` (Condições 3, 4 e 5)

| Item | Estado Preservado (Imutável sem Nova Evidência) | Condição de Aceite em F0 |
| :--- | :--- | :--- |
| **`SOURCE_REPORTS_STATUS`** | `REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES` | Impossibilidade de recuperação registrada em [DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md](DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md); proibida qualquer reconstrução de textos ou de `CLAUDE-AIC-2026-007..020`. |
| **`SUBMISSION_PARITY`** | `EVIDÊNCIA INSUFICIENTE` | Permanece permanentemente registrada como `EVIDÊNCIA INSUFICIENTE` para a rodada `COUNCIL-PREP-003 v0.1.2`, inclusive após eventual rodada complementar do Gemini. |
| **`SOURCE_REPORT_ARCHIVAL`** | `EVIDÊNCIA INSUFICIENTE` | Sem arquivos *verbatim* originais disponíveis no workspace; se recuperados futuramente de fonte externa, serão arquivados sem edição com SHA-256. |
| **`REVIEW_COVERAGE` (`ADR-DS2R-008.md`)** | `PARCIAL / PENDENTE` | Condicionada à execução da rodada complementar do Gemini ([GEMINI_COMPLEMENTARY_ROUND_ADR008_PACKAGE.md](GEMINI_COMPLEMENTARY_ROUND_ADR008_PACKAGE.md)) **ou** exceção humana explícita postergando a revisão dupla de `ADR-DS2R-008.md` para antes da Fase F6. |
| **Preservação de `ADR-DS2R-008.md`** | `PROPOSED` | Nenhuma ressalva de F0 promove `ADR-DS2R-008.md` (ou qualquer outro ADR) para `ACCEPTED`. |

---

## 2. Ressalvas Formais das Pendências Experimentais e Científicas

| Frente | Decisão / Gate | Estado Formal Preservado | Condição Obrigatória para Avançar sem Bloquear F1 |
| :--- | :--- | :--- | :--- |
| **Astropy / Tabelas IERS Offline** | `DEC-DS2R-006` (`AUD-004`) / Gate `G-F4` | `PENDENTE_DE_VALIDACAO_CIENTIFICA` | Não fechar fórmula Doppler definitiva nem assumir operação offline de IERS sem ensaio reproduzível sem acesso à rede e versionamento explícito de tabelas IERS na Fase F4. |
| **Revalidação DSP para H I Galáctico** | `DEC-DS2R-010` / Gate `G-F5` | `REQUER_PROTOCOLO_EXPERIMENTAL` | Manter `SG-003.2` (`16 kHz`, `N=256`, `M=32`) estritamente como teste de regressão de software; exigir protocolo sintético dedicado a perfis largos de H I galáctico antes de qualquer alegação científica em F5. |
| **Gates Científicos Experimentais** | `DEC-DS2R-003` (Cond. 4) / `G-SCI-4`, `G-SCI-5`, `G-F6` | `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL` | Proibido arbitrar limiares numéricos em F0; critérios quantitativos condicionados aos protocolos reproduzíveis das Fases F4–F6. |
| **Bancada RF, Calibração H I e Estudo OH** | `DEC-DS2R-011` / Gate `G-F6` | `SEM_EVIDENCIA_FISICA` | Nenhuma detecção física de H I ou OH demonstrada; qualquer campanha física em F6 condicionada a orçamento quantitativo pela equação do radiômetro ($T_{\text{sys}}$, linearidade, polarização, estabilidade LO, RFI) e estratégia de calibração; OH restrito a estudo de viabilidade em F7. |

---

## 3. Bloco de Assinatura Humana *(Assinado por Alex Soares em `2026-12-31`)*

- **Aceite formal das ressalvas da `DEC-DS2R-001` para fins de governança de F0:** `[x] ACEITO COM AS RESSALVAS ACIMA`  `[ ] NÃO ACEITO (exige ação adicional)`
- **Tratamento escolhido para `ADR-DS2R-008.md` (`REVIEW_COVERAGE`):** `[ ] Executar rodada complementar Gemini antes de encerrar F0`  `[x] Registrar exceção formal adiando revisão dupla de ADR-DS2R-008 para antes de F6` *(sem retroagir sobre `SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE`)*
- **Aceite formal da manutenção das 4 frentes experimentais como condicionantes de F4–F6 (sem bloqueio indevido de F1 documental/catálogo):** `[x] ACEITO`  `[ ] NÃO ACEITO`
- **Observações / condições adicionais de Alex:** Mantidos `SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE`, `G-SCI-4`/`G-SCI-5`/`G-F6` em `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`, `8/8` ADRs em `PROPOSED`, `.git` ausente em `jonny-quest-ds2r` e repositórios irmãos intactos.
- **Responsável:** Alex Soares (`asoares`)
- **Data / Assinatura:** `2026-12-31` / `Alex Soares (asoares)`

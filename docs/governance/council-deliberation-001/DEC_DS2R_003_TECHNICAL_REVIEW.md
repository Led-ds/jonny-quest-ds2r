# REVISÃO TÉCNICA PARA DELIBERAÇÃO HUMANA — `DEC-DS2R-003`
## Formalização da Máquina de Estados Científica e Definição dos Gates (`G-SCI-1..5`, `G-F6`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `DEC-DS2R-003-TECHNICAL-REVIEW` |
| **Decisão Avaliada** | `DEC-DS2R-003` *(permanece em **`PENDENTE_DE_DELIBERACAO`**)* |
| **Data** | `2026-12-31` |
| **Natureza** | Auditoria técnica e preparação documental para deliberação humana (sem alterar ADRs, contratos, código ou estado da decisão) |
| **Autoridade Decisória** | Exclusivamente humana — Alex Soares (`asoares`) |

> **Legenda de Classificação Epistêmica das Afirmações:**
> - `VERIFIED`: confirmada diretamente em artefato inspecionado em disco.
> - `PARTIALLY_VERIFIED`: parcialmente confirmada (há implementação ou definição parcial, porém com lacunas ou ambiguidades).
> - `NOT_VERIFIED`: não confirmada (mencionada apenas como proposta ou ausente no código/documentação).
> - `REQUIRES_EXPERIMENT`: depende de evidência experimental futura (computacional ou física).
> - `REQUIRES_HUMAN_DECISION`: depende de deliberação explícita do responsável humano.

---

## 1. Identificação e Escopo da Auditoria

Esta revisão audita a consistência entre a documentação do **Jonny Quest DS²R** e o código/schemas efetivamente implementados nos três repositórios irmãos **Hydra21** quanto à separação dos três eixos de estado (ciclo de vida operacional, resultado científico e nível de evidência), à definição verificável de `G-SCI-1..3`, à semântica de `is_scientifically_valid`, ao enquadramento de `G-SCI-4..5` e `G-F6`, às dependências da `DEC-DS2R-003` e à suficiência técnica da **Alt. B**.

---

## 2. Inventário dos Artefatos Efetivamente Inspecionados (Somente Leitura)

| # | Artefato | Repositório | O que foi verificado |
| :---: | :--- | :--- | :--- |
| 1 | `docs/adr/proposed/ADR-DS2R-004.md` | `jonny-quest-ds2r` | Proposta dos 5 estágios científicos e bloqueios (`PROPOSED`). |
| 2 | `docs/planning/VALIDATION_GATES.md` | `jonny-quest-ds2r` | Definições preliminares de `G-F0..G-F6` e `G-SCI-1..5`. |
| 3 | `docs/science/SCIENTIFIC_VALIDATION.md` | `jonny-quest-ds2r` | Tabela dos 5 estágios e 3 níveis (sintético, replay, físico). |
| 4 | `docs/master/MASTER_DOCUMENT.md` | `jonny-quest-ds2r` | Capítulos §22, §28, §30, §31 (estados, proveniência e gates). |
| 5 | `docs/governance/DOCUMENT_GOVERNANCE.md` | `jonny-quest-ds2r` | Hierarquia documental e taxonomia epistêmica. |
| 6 | `docs/governance/council-deliberation-001/COUNCIL_DELIBERATION_001.md` | `jonny-quest-ds2r` | Texto atual de `DEC-DS2R-003` e matriz da Seção D (`v0.1.1`). |
| 7 | `schemas/analysis.v1.schema.json` e `schemas/quality.v1.schema.json` | `spaceGhost-spectrum` | Campos `operational_status`, `scientific_outcome`, `is_scientifically_valid`, `quality_status`, `issues`. |
| 8 | `src/spaceghost_spectrum/quality.py` | `spaceGhost-spectrum` | Regra exata de cálculo de `is_scientifically_valid`, `OperationalStatus` e `ScientificOutcome`. |
| 9 | `src/spaceghost_spectrum/lifecycle.py` | `spaceGhost-spectrum` | `LifecycleState` (`INITIALIZED`..`COMPLETED`/`CANCELLED`/`FAILED`), `.ops/status/`. |
| 10 | `include/herculoids/domain/session_state.hpp` | `herculoids-capture` | `SessionState` (`Created`, `Staging`, `Ingesting`, `Finalizing`, `Completed`, `Cancelled`, `Failed`, `Interrupted`). |
| 11 | `src/main/java/.../domain/AnalysisPackageValidator.java` | `impossibles-observatory` | Invariantes de `analysis/1`, incluindo `!scientificallyValid() => INCONCLUSIVE`. |
| 12 | `src/main/java/.../domain/OperationalStatus.java` e `ScientificOutcome.java` | `impossibles-observatory` | Enums Java `OK`/`DEGRADED`/`FAILED` e `CANDIDATE`/`NO_CANDIDATE`/`INCONCLUSIVE`. |

---

## 3. Evidências Principais Encontradas

1. **`[VERIFIED]`** Existe separação efetiva em código entre execução operacional e resultado científico nos repositórios Hydra21: `herculoids-capture` (`SessionState`), `spaceGhost-spectrum` (`LifecycleState` em `.ops/status/` separado do pacote `analysis/1`) e `impossibles-observatory` (`JobStatus` separado de `ScientificOutcome`).
2. **`[VERIFIED]` — Achado crítico de colisão semântica no termo `operational_status`:** em `analysis/1` (`analysis.v1.schema.json`, `quality.py:16-20`, `OperationalStatus.java`), o campo `operational_status` possui valores `{OK, DEGRADED, FAILED}` derivados de erros/alertas de qualidade de sinal (ex.: `SEVERE_DIGITAL_CLIPPING`), e **não** `{STAGING, COMPLETED, FAILED, CANCELLED}`. Na execução real `E2E-001` sobre `hydra21-e2e-002`, `LifecycleState` foi `COMPLETED` enquanto `operational_status` no `quality.json` foi `FAILED`.
3. **`[VERIFIED]` — Regra real de `is_scientifically_valid`:** em `quality.py:276-289`, `is_scientifically_valid = not any(i.severity == "error" for i in issues)`. Se `false`, força `scientific_outcome = INCONCLUSIVE` (enforçado também por `AnalysisPackageValidator.java:195`). Contudo, `center_frequency_hz = null`, `utc_start = null` e `is_synthetic = True` apenas adicionam strings em `metadata_limitations` (`quality.py:263-273`), **sem** tornar `is_scientifically_valid = false`.
4. **`[VERIFIED]` — Eixo 3 (Nível de evidência) não implementado em código:** os 5 estágios (`Signal Detected` → `Validated Result`) e os gates `G-SCI-1..5` existem exclusivamente na documentação proposta de `jonny-quest-ds2r` (`ADR-DS2R-004`, `VALIDATION_GATES.md`, `SCIENTIFIC_VALIDATION.md`); não há código, enum ou schema implementando-os nos projetos Hydra21.

---

## 4. Tabela dos Três Eixos Ortogonais

| Eixo | Valores Permitidos (Observados vs. Propostos) | Significado | Transições Permitidas | Pré-condições | Condições de Bloqueio | Artefato que Sustenta | Lacunas Encontradas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Eixo 1 — Ciclo de vida operacional** *(subdividido em Execução vs. Saúde de Qualidade)* | **1A. Execução (real):** `herculoids`: `Created → Staging → Ingesting → Finalizing → {Completed, Cancelled, Failed, Interrupted}`; `spaceGhost`: `INITIALIZED → VALIDATING → PROCESSING → EXPORTING → PUBLISHING → {COMPLETED, COMPLETED_AFTER_CANCEL_SIGNAL, CANCELLED, FAILED}`; `impossibles`: `PENDING → RUNNING → {SUCCEEDED, FAILED, CANCELLED, TIMED_OUT, INTERRUPTED}`.<br>**1B. Saúde de qualidade (`analysis/1`):** `OK`, `DEGRADED`, `FAILED`. | **1A:** estado do processo/artefato no filesystem (staging, publicação atômica, cancelamento, falha de I/O).<br>**1B:** integridade técnica/numérica do sinal processado (`quality_status` / `operational_status`). | **1A:** monotônicas até estado terminal imutável (`session_state.hpp`, `lifecycle.py`).<br>**1B:** valor estático por execução publicada (imutável). | Lock exclusivo, validação de entrada e staging atômico (`VERIFIED`). | Conflito de lock, `SIGINT`/`SIGTERM`, erro de I/O, integridade SHA-256 quebrada (`VERIFIED`). | `session_state.hpp`, `lifecycle.py`, `OperationalStatus.java`, `quality.v1.schema.json` (`VERIFIED`). | **`[PARTIALLY_VERIFIED]`** `DEC-DS2R-003` citou `{STAGING, COMPLETED, FAILED, CANCELLED}` sob o rótulo "ciclo de vida operacional", sem desambiguar o campo `operational_status` (`OK`/`DEGRADED`/`FAILED`) já existente em `analysis/1`. |
| **Eixo 2 — Resultado científico** | `CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE`. | Desfecho determinístico de uma execução de análise espectral específica sobre os dados recebidos. | Não há transições *in-place*; artefato é imutável (reprocessamento gera novo `analysis_id`). | Execução 1A concluída (`COMPLETED`) e avaliação de qualidade executada (`VERIFIED`). | Se `is_scientifically_valid = false`, resultado é obrigatoriamente `INCONCLUSIVE` e `candidates = []` (`VERIFIED`). | `ScientificOutcome.java`, `quality.py`, `analysis.v1.schema.json`, `AnalysisPackageValidator.java` (`VERIFIED`). | **`[VERIFIED]`** Bem definido no código Hydra21; porém `CANDIDATE` em `analysis/1` pode ocorrer em dados sintéticos ou sem `fc`/`utc`, exigindo barreira explícita no Eixo 3. |
| **Eixo 3 — Nível de evidência** | Propostos (`ADR-DS2R-004`): `Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`. | Grau de corroboração científica acumulado sobre uma feição/observação ao longo de verificações, transformações, controles e repetições. | Proposta monotônica via gates `G-SCI-1` a `G-SCI-5` (com possibilidade de revisão/rebaixamento humano ainda não formalizada). | Eixo 1A = `COMPLETED`, Eixo 2 = `CANDIDATE` e `is_scientifically_valid = true` para iniciar promoção (`PARTIALLY_VERIFIED`). | `is_scientifically_valid = false`, `NO_CANDIDATE`, `INCONCLUSIVE`, origem `synthetic`, ausência de metadados obrigatórios ou reprovação em gate (`PARTIALLY_VERIFIED`). | `ADR-DS2R-004.md`, `SCIENTIFIC_VALIDATION.md`, `VALIDATION_GATES.md` (`NOT_VERIFIED` em código). | **`[NOT_VERIFIED]`** Sem schema formal, sem definição de transições de revisão/rebaixamento e sem distinção codificada entre `Signal Detected` e `Spectral Candidate` frente ao `CANDIDATE` do SpaceGhost. |

---

## 5. Auditoria de `G-SCI-1`, `G-SCI-2` e `G-SCI-3`

| Critério | `G-SCI-1` (→ `Signal Detected`) | `G-SCI-2` (→ `Spectral Candidate`) | `G-SCI-3` (→ `Spectral Line Identified`) |
| :--- | :--- | :--- | :--- |
| **Finalidade** | Confirmar excesso estatístico de potência sobre linha de base local em espectro numericamente íntegro (`PARTIALLY_VERIFIED`). | Confirmar feição espectral classificada por detector determinístico versionado fora de regiões mascaradas (`PARTIALLY_VERIFIED`). | Associar provisoriamente um candidato a uma `SpectralTransition` catalogada em referencial astronômico consistente (`PARTIALLY_VERIFIED`). |
| **Pré-condições** | Sessão `capture/1` com `SHA-256` íntegro; execução `COMPLETED`; `is_scientifically_valid = true` (`VERIFIED` em `analysis/1`). | `G-SCI-1` aprovado + `scientific_outcome = CANDIDATE` (`PARTIALLY_VERIFIED`). | `G-SCI-2` aprovado + origem física real (`physical_origin != synthetic` — depende de `DEC-DS2R-002`) (`PARTIALLY_VERIFIED`). |
| **Dados de entrada** | Pacote `analysis/1` (`spectrum.csv`, `quality.json`, `analysis-manifest.json`). | Saída do detector (`candidates.json`) + `mask_summary` (`quality.json`). | `SpectralCandidate` + `AstrophysicalCorrection` + `SpectralTransition` catalogada (`NOT_VERIFIED` em código). |
| **Metadados obrigatórios** | `sample_rate_hz`, `fft_size`, `window_name`, `units`, `config_sha256`, `raw_data_sha256` (`VERIFIED`). | Os de `G-SCI-1` + `detector_version`, `detector_config`, `mask_summary` (`VERIFIED`). | `rf_center_frequency_hz > 0` (`center_frequency_hz`), `utc_start`, `ObservingSite`, `SkyCoord`, `target_frame`, `velocity_convention`, `ephemeris_version` (`PARTIALLY_VERIFIED` — depende de `DEC-DS2R-006`/`007.A`). |
| **Verificações executadas** | Integridade SHA-256, ausência de `error` em `quality.json`, excesso acima do limiar congelado (`VERIFIED`). | Agrupamento/classificação por detector versionado + checagem de não coincidência com máscaras DC/bordas/RFI conhecida (`PARTIALLY_VERIFIED`). | Verificação de presença de metadados astrométricos + transformação `TOPO → BARY/LSRK` + compatibilidade de frequência/largura física plausível (`NOT_VERIFIED` em código). |
| **Resultado possível** | Aprovado (`Signal Detected`) ou Bloqueado (`NO_CANDIDATE`/`INCONCLUSIVE`). | Aprovado (`Spectral Candidate`) ou Rejeitado/Mascarado. | Aprovado (`Spectral Line Identified`) ou Bloqueado (`PENDENTE` / permanece em `Spectral Candidate`). |
| **Condições de aprovação / reprovação** | Aprova com `is_scientifically_valid=true` e excesso válido; reprova em `NaN/Inf`, clipping severo (`>=10%`), variância degenerada ou falha de hash (`VERIFIED`). | Aprova com candidato fora de máscaras; reprova se `candidates=[]` ou coincidente com máscara DC/RFI (`PARTIALLY_VERIFIED`). | Reprova automaticamente se qualquer metadado astrométrico for `null` ou se `physical_origin = synthetic` (`PARTIALLY_VERIFIED`). |
| **Evidências persistidas** | `analysis-manifest.json`, `quality.json`, `spectrum.csv` (`VERIFIED`). | `candidates.json` + hashes (`VERIFIED`). | Artefato derivado `AstrophysicalCorrection` + `ScientificEvidence` (`NOT_VERIFIED` — depende de `DEC-DS2R-005`). |
| **Dado ausente/inválido** | Bloqueia (`FAILED`/`INCONCLUSIVE` ou rejeição de schema) (`VERIFIED`). | Bloqueia (`INCONCLUSIVE` ou `NO_CANDIDATE`) (`VERIFIED`). | **Lacuna:** ainda não existe validador implementado que bloqueie `G-SCI-3` quando `physical_origin = synthetic` ou metadados astrométricos são `null` (`NOT_VERIFIED`). |
| **Lacuna principal** | Fronteira exata entre `G-SCI-1` e `G-SCI-2` é sobreposta no `spaceGhost-spectrum` atual, que já gera `CANDIDATE` diretamente em etapa única. | Critério de "RFI conhecida" ainda não possui catálogo ou schema de máscaras externas. | Critério de "compatibilidade de frequência e largura física plausível" não tem tolerância formal definida (`REQUIRES_EXPERIMENT` / `DEC-DS2R-006`/`009`). |

---

## 6. Auditoria de `is_scientifically_valid`

- **`[VERIFIED]` O que o código já garante (`quality.py` + `AnalysisPackageValidator.java`):**
  1. `is_scientifically_valid = false` obriga `scientific_outcome = INCONCLUSIVE` e `candidates = []`, impedindo promoção a resultado validado.
  2. `NO_CANDIDATE` ocorre apenas quando `is_scientifically_valid = true` e `operational_status in {OK, DEGRADED}` — nunca equivale a falha operacional do processo.
  3. `INCONCLUSIVE` nunca pode carregar candidatos (`AnalysisPackageValidator.java`).
  4. Falhas de I/O, integridade ou cancelamento pertencem a `LifecycleState` (`.ops/status/`), separadas de `is_scientifically_valid`.
- **`[PARTIALLY_VERIFIED]` Lacunas críticas que precisam ser fechadas na definição formal de `is_scientifically_valid`:**
  1. **Escopo exato da flag:** hoje, `is_scientifically_valid = true` significa **exclusivamente validade técnica/numérica da análise espectral** (ausência de `NaN/Inf`, clipping severo, dados vazios ou variância degenerada). Ela **pode ser `true`** em dados sintéticos ou com `center_frequency_hz = null` e `utc_start = null`.
  2. **Ausência de informação:** no código atual, ausência de `center_frequency_hz` ou `utc_start` gera apenas `metadata_limitations` (não gera erro). Portanto, a especificação da `DEC-DS2R-003` deve declarar explicitamente que `is_scientifically_valid = true` é condição **necessária, porém não suficiente**, para promoção além de `G-SCI-2`, e que ausência de metadados obrigatórios **nunca** equivale a aprovação em `G-SCI-3..5`.
  3. **Dados sintéticos:** impedir por regra formal que `is_scientifically_valid = true` em `physical_origin = synthetic` seja interpretado como observação astronômica real (depende de `DEC-DS2R-002`).

---

## 7. Tratamento de `G-SCI-4`, `G-SCI-5` e `G-F6`

| Gate | O que já está definido (`VERIFIED` na doc) | O que pode ser formalizado em F0 (`REQUIRES_HUMAN_DECISION`) | Evidência experimental faltante (`REQUIRES_EXPERIMENT`) | Parâmetros quantitativos proibidos de fixar prematuramente | Entregáveis para aprovação futura |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`G-SCI-4`** (→ `Scientific Interpretation`) | Exige `G-SCI-3`, controle observacional (ON/OFF ou *frequency switching*), exclusão documentada de RFI e análise de incertezas (`VALIDATION_GATES.md`). | Estrutura documental do gate, lista de artefatos obrigatórios (controle, relatório de RFI, orçamento de incertezas) e estado `PENDENTE_DE_PROTOCOLO_F5`. | Eficácia comparativa de ON/OFF vs. *frequency switching* em H I galáctico difuso (`DEC-DS2R-011`) e modelo validado de incertezas/covariâncias (`DEC-DS2R-009`). | Razão SNR mínima universal, largura de baseline ou limiar fixo de rejeição de RFI sem caracterização local. | Protocolo de calibração F5 + relatório de revalidação DSP (`DEC-DS2R-010`) + orçamento de incertezas (`DEC-DS2R-009`). |
| **`G-SCI-5`** (→ `Validated Result`) | Exige `G-SCI-4`, repetição independente em época/apontamento compatível (verificando deriva Doppler) e revisão humana documentada (`VALIDATION_GATES.md`). | Regra de obrigatoriedade de revisão humana explícita, histórico imutável de evidências e bloqueio absoluto para dados sintéticos/replay. | Demonstração física real da deriva Doppler prevista por rotação/órbita terrestre em épocas distintas e repetibilidade instrumental. | Número mínimo de repetições ou tolerância exata de deriva em Hz/km/s antes de medir estabilidade PPM real do hardware. | Relatório de campanha multi-época real (F6/F7) + parecer de revisão humana formal. |
| **`G-F6`** (Homologação física de hardware) | Exige estabilidade de taxa sem *drops*, acurácia de frequência, dinâmica sem clipping severo e verificação Doppler real (`VALIDATION_GATES.md`, `PHYSICAL_HOMOLOGATION_PLAN.md`). | Checklist estrutural do gate e reconhecimento explícito na arquitetura de que `G-F6` inicia bloqueado até disponibilidade de hardware. | Medições reais de bancada: $T_{\text{sys}}$, figura de ruído, ganho, perdas RF, linearidade, erro PPM, taxa USB sustentada e perfil de RFI local (`DEC-DS2R-011`). | Limite exato de $T_{\text{sys}}$ (K), tempo de integração $\tau$ ou sensibilidade mínima para H I/OH sem hardware medido. | Relatório de homologação física de bancada + orçamento de enlace pela equação do radiômetro (`DEC-DS2R-011`). |

---

## 8. Dependências e Impactos

| Relacionado | Tipo de Dependência | Natureza do Impacto |
| :--- | :--- | :--- |
| **`DEC-DS2R-002`** (Proveniência) | **Técnica e de Governança (Bloqueante)** | `G-SCI-3..5` dependem diretamente de `physical_origin` e `ancestry_sha256` para impedir promoção de replay sintético. |
| **`DEC-DS2R-005`** (Extensão `analysis/1`) | **Técnica (Bloqueante para persistência)** | Define onde residirão `ScientificEvidence` e os metadados de nível de evidência (sidecar em DAG vs. `analysis/2`). |
| **`DEC-DS2R-008`** (`ds2r-core`) | **Arquitetural (Bloqueante para F2/F3)** | A máquina de estados dos 3 eixos deve residir no núcleo de domínio (`ds2r-core`), fora da UI JavaFX. |
| **`DEC-DS2R-010`** (Perfis DSP H I) | **Científica / Experimental** | Fornece os critérios estatísticos futuros para perfis galácticos largos sem invalidar `G-SCI-1..2`. |
| **`DEC-DS2R-011`** (1ª Observação H I / RF) | **Científica / Instrumental** | Define os critérios quantitativos experimentais que alimentarão `G-SCI-4`, `G-SCI-5` e `G-F6`. |
| **`ADR-DS2R-004`** | **Documental** | Deverá ser revisado (permanecendo `PROPOSED` até aprovação humana própria) após deliberação de `DEC-DS2R-003`. |
| **`spaceGhost-spectrum`** | **Impacto futuro (nenhuma alteração agora)** | Já implementa Eixo 1A (`LifecycleState`), Eixo 1B (`OperationalStatus`) e Eixo 2 (`ScientificOutcome` + `is_scientifically_valid`). |
| **`impossibles-observatory`** | **Impacto futuro (nenhuma alteração agora)** | Já exibe Eixo 1B e Eixo 2; em F3 precisará exibir Eixo 3 (Nível de evidência) separadamente. |
| **`ds2r-core`** | **Impacto arquitetural (F2/F3)** | Consumirá os contratos formais dos 3 eixos e dos gates `G-SCI-1..5` (com `G-SCI-4..5` e `G-F6` marcados como `PENDENTE_DE_PROTOCOLO`). |

---

## 9. Lacunas e Riscos Identificados

1. **`[VERIFIED]` Colisão terminológica em `operational_status`:** risco alto de confundir `LifecycleState` (`COMPLETED`) com `analysis/1.operational_status` (`FAILED` por clipping).
2. **`[VERIFIED]` Escopo restrito de `is_scientifically_valid`:** pode ser `true` em dados sintéticos ou sem `fc`/`utc`; se usada isoladamente como "selo científico", permitiria promoção indevida.
3. **`[PARTIALLY_VERIFIED]` Sobreposição entre `G-SCI-1` e `G-SCI-2`:** no pipeline atual do SpaceGhost, detecção e classificação de candidato ocorrem em etapa única (`robust_baseline_cluster/v1`).
4. **`[NOT_VERIFIED]` Ausência de regras de revisão/rebaixamento:** a documentação atual não especifica como um registro promovido pode ser revisado ou rebaixado caso nova evidência revele RFI (mantendo histórico imutável).

---

## 10. Avaliação Fundamentada da Alt. B

**`[PARTIALLY_VERIFIED]` Avaliação técnica:** a **Alt. B** (*formalizar os três eixos, critérios verificáveis de `G-SCI-1..3` e semântica de `is_scientifically_valid` em F0, condicionando critérios quantitativos de `G-SCI-4..5` e `G-F6` aos protocolos experimentais de F4–F6*) é **suficiente e tecnicamente superior à Alt. A** para estabelecer os contratos arquiteturais iniciais, pois evita inventar limiares numéricos prematuros sem evidência física.

Contudo, **a Alt. B, isoladamente como redigida na `v0.1.1`, ainda deixa 4 ambiguidades** (Seção 9) que precisam ser eliminadas por condições explícitas para que não comprometam a futura implementação.

---

## 11. Condições Adicionais Recomendadas para Deliberação da Alt. B (`REQUIRES_HUMAN_DECISION`)

Caso o responsável humano opte por aprovar a **Alt. B** com condições (`DELIBERADA_COM_CONDICOES`), recomenda-se incluir formalmente:

1. **Desambiguação do Eixo 1:** distinguir explicitamente **Ciclo de Vida de Execução** (`LifecycleState`/`SessionState`/`JobStatus`) de **Saúde Técnica/Qualidade do Artefato** (`analysis/1.operational_status` = `OK`/`DEGRADED`/`FAILED`).
2. **Escopo restrito de `is_scientifically_valid`:** declarar formalmente que `is_scientifically_valid = true` atesta apenas validade técnico-numérica do espectro (necessária para `G-SCI-1..2`), jamais autorizando promoção para `G-SCI-3..5` na ausência de metadados astrométricos ou quando `physical_origin = synthetic`.
3. **Alinhamento de `G-SCI-1` vs. `G-SCI-2` e transições de revisão:** clarificar se `G-SCI-1` e `G-SCI-2` podem ser avaliados na mesma passagem do detector determinístico (mantendo ambos auditáveis) e definir que revisões/rebaixamentos no Eixo 3 ocorrem por registro *append-only* imutável.
4. **Estado explícito de gates pendentes:** exigir que o modelo arquitetural reconheça `G-SCI-4`, `G-SCI-5` e `G-F6` em estado `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL` até conclusão das Fases F4–F6.

---

## 12. Conclusão Técnica

A auditoria confirma que a separação entre execução operacional e resultado científico já possui base sólida no código Hydra21 (`VERIFIED`), mas o **Eixo 3 (Nível de evidência)** e os gates **`G-SCI-1..5`** ainda existem apenas como propostas documentais (`NOT_VERIFIED` em código), havendo ainda ambiguidades corrigíveis em `operational_status` e no escopo de `is_scientifically_valid`.

A **Alt. B**, acompanhada das 4 condições adicionais da Seção 11, oferece base arquitetural limpa e cientificamente honesta para avançar em F0 sem fabricar critérios experimentais prematuros. **`DEC-DS2R-003` permanece estritamente em `PENDENTE_DE_DELIBERACAO`**, aguardando deliberação exclusiva do responsável humano.

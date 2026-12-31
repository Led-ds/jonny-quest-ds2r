# Pauta Consolidada de Deliberação Humana — 10 Entradas Pendentes (Etapa 1)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `DELIBERATION-AGENDA-10-PENDING` |
| **Documento-base** | [COUNCIL_DELIBERATION_001.md](COUNCIL_DELIBERATION_001.md) (`v0.1.6`) |
| **Data** | `2026-12-31` |
| **Status das entradas** | **`12/12` entradas deliberadas com condições (`0` pendentes)** — pauta integralmente encerrada em `2026-12-31` *(registro canônico em `COUNCIL_DELIBERATION_001.md v0.1.6`; `8/8` ADRs permanecem `PROPOSED`)* |
| **Autoridade Decisória** | Exclusivamente humana — Alex Soares (`asoares`) |

> **Regra de Governança:** As recomendações abaixo são estritamente consultivas. Nenhuma entrada muda de estado sem assinatura explícita de Alex e registro formal em `COUNCIL_DELIBERATION_001.md`. Os 8 ADRs permanecem `PROPOSED`.

---

## 1. Quadro Sintético das 10 Deliberações Pendentes

| Ordem Sugerida | ID | Grupo | Recomendação Consultiva | Dependências Bloqueantes vs. Recomendáveis | Risco Principal se Mal Resolvida |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **1** | **`DEC-DS2R-004`** | A | **Alt. A** (`RECOMMENDED`) — rascunho já aplicado em `MASTER_DOCUMENT.md v0.1.1`, `DOCUMENT_GOVERNANCE.md v0.1.1` e `AGENTS.md` | **Bloqueante:** nenhuma.<br>**Recomendável:** fechar antes de `MASTER_DOCUMENT.md v1.0.0`. | Ambiguidade epistêmica entre baseline Hydra21 e propostas DS²R ainda `PROPOSED`. |
| **2** | **`DEC-DS2R-002`** | B | **Alt. B** (`RECOMMENDED`) — preservar `spectrum/v1` legado e impor `ingestion_modality` + `physical_origin` + `ancestry_sha256` em `analysis/1` (extensões) ou `analysis/2` | **Bloqueante:** desbloqueia Condição 3 da `DEC-DS2R-003` (`G-SCI-1`/`G-SCI-2`) e `rtlsdr` (`DEC-DS2R-007.B`). | Replay de fixture sintética (`file_iq`) confundido com observação astronômica real. |
| **3** | **`DEC-DS2R-005`** | B | **Alt. C** (`RECOMMENDED`) — sidecars versionados imutáveis em DAG para derivados + `analysis/2` somente para mudança estrutural do núcleo espectral | **Bloqueante:** define mecanismo de extensão para `DEC-DS2R-002`, `006`, `007.A` e `009`.<br>**Recomendável:** alinhar com `DEC-DS2R-003` (*append-only*). | Quebra retroativa do `AnalysisPackageReader` (`additionalProperties: false`) ou hashes autorreferenciais. |
| **4** | **`DEC-DS2R-007.A`** | B | **Alt. A1** (`CONDITIONAL`) — manter `center_frequency_hz` nos legados (documentando `null`) e separar `rf_`, `baseband_`, `lo_center_frequency_hz` em extensões DS²R | **Bloqueante:** nenhuma técnica.<br>**Recomendável:** decidir em conjunto com `DEC-DS2R-005` e `DEC-DS2R-006`. | Rejeição silenciosa ou interpretação incorreta de `center_frequency_hz = 0.0` entre `spectrum/v1` (`> 0`) e `capture/1`/`analysis/1` (`>= 0`). |
| **5** | **`DEC-DS2R-007.B`** | B | **Alt. B1** (`CONDITIONAL`) — suporte streaming aditivo a `cf32_le` no `spaceGhost-spectrum` + `rtlsdr` coordenado com `DEC-DS2R-002` antes de F6 | **Bloqueante:** parte `rtlsdr` depende de `DEC-DS2R-002`; parte `cf32_le` é independente.<br>**Recomendável:** não misturar formato float com ENOB físico. | Bloqueio de aquisição física em F6 ou interpretação errônea de que `cf32_le` aumenta ENOB. |
| **6** | **`DEC-DS2R-006`** | C | **`INSUFFICIENT_EVIDENCE`** *(divergência `AUD-004` aberta; exige validação offline Astropy/IERS antes de fechar fórmula definitiva)* | **Bloqueante:** impacta `DEC-DS2R-003` (`G-SCI-3`) e Fase F4.<br>**Recomendável:** validar empiricamente `Astropy.SpectralCoord` offline + tabelas IERS versionadas. | Erro de sinal Doppler, soma linear indevida de velocidades ou falha de efemérides em operação 100% offline. |
| **7** | **`DEC-DS2R-009`** | C | **Alt. B** (`CONDITIONAL`) — valor canônico único de $\nu_0(\text{H I})$ em F1 (fonte NIST/Splatalogue) + orçamento incremental de incertezas com covariâncias (F4 espectral/PPM → F5 radiométrico) | **Bloqueante:** impacta `G-SCI-3`/`G-SCI-4` (`DEC-DS2R-003`).<br>**Recomendável:** resolver divergência de `49 Hz` (`1420.4058` vs. `1420.405751 MHz`). | Estimativas de velocidade sem rastreabilidade metrológica ou soma quadrática indevida de termos correlacionados. |
| **8** | **`DEC-DS2R-008`** | D | **Alt. A** (`RECOMMENDED`) — `ds2r-core` como biblioteca Java 21+ pura (sem JavaFX) consumida pelo `impossibles-observatory` | **Bloqueante:** define fronteira de módulos para Fase F2/F3.<br>**Recomendável:** eliminar inversão de dependência `DS2R_CORE → JobCoordinator`. | Acoplamento indevido do núcleo científico à UI JavaFX ou duplicação de orquestrador/SQLite. |
| **9** | **`DEC-DS2R-010`** | D | **Alt. C** *(proposta Antigravity, `RECOMMENDED`)* — congelar `SG-003.2` como regressão de software + criar protocolo DSP galáctico obrigatório para saída de F5 | **Bloqueante:** nenhuma em F0; bloqueia alegações em perfis largos de H I na Fase F5.<br>**Recomendável:** alinhar com `DEC-DS2R-003` e `DEC-DS2R-011`. | Extrapolar validação sintética estreita (`16 kHz`, `N=256`, `M=32`) para perfis galácticos largos de H I. |
| **10** | **`DEC-DS2R-011`** | D | **Alt. C** *(proposta Antigravity, `CONDITIONAL`)* — estudo quantitativo pela equação do radiômetro + caracterização RFI como pré-requisito de `G-F6`; foco inicial exclusivo em H I (OH apenas estudo em F7) | **Bloqueante de governança:** fechamento conclusivo depende da resolução formal das pendências de `DEC-DS2R-001` + rodada complementar do Gemini sobre `ADR-DS2R-008.md`. | Promessa infundada de detecção física de H I ou OH sem orçamento de enlace ou calibração viável. |

---

## 2. Fichas Individuais de Assinatura para Alex Soares (`asoares`)

> Preencher apenas as decisões efetivamente deliberadas; nenhuma alteração ocorre automaticamente.

### Ficha 1 — `DEC-DS2R-004` (Taxonomia Epistêmica) — **`DELIBERADA_COM_CONDICOES`**
- **Estado atual:** `DELIBERADA_COM_CONDICOES` *(registrada em `COUNCIL_DELIBERATION_001.md v0.1.4`)*
- **Alternativa escolhida por Alex:** `[x] Alt. A`
- **Condições / ressalvas:** Mantidos snapshots históricos, `8/8` ADRs em `PROPOSED`, `.git` ausente em `jonny-quest-ds2r`, repositórios irmãos intactos, demais `9` entradas em `PENDENTE_DE_DELIBERACAO` e encerramento de `F0` / início de `F1` condicionados à leitura dos rascunhos e autorização final de Alex.
- **Data / Assinatura:** `2026-12-31` / `Alex Soares (asoares)`

### Ficha 2 — `DEC-DS2R-002` (Separação de Proveniência)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO`
- **Alternativa escolhida por Alex:** `[ ] Alt. A`  `[ ] Alt. B`  `[ ] Outra: ____`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 3 — `DEC-DS2R-005` (Extensão de `analysis/1` — `AUD-001`)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO`
- **Alternativa escolhida por Alex:** `[ ] Alt. A (Sidecars DAG)`  `[ ] Alt. B (analysis/2)`  `[ ] Alt. C (Híbrido)`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 4 — `DEC-DS2R-007.A` (Semântica de Frequências — `AUD-002`)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO`
- **Alternativa escolhida por Alex:** `[ ] Alt. A1`  `[ ] Alt. A2`  `[ ] Promover 007.B para DEC-DS2R-012? (Sim/Não)`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 5 — `DEC-DS2R-007.B` (Interoperabilidade `cf32_le` e `rtlsdr`)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO`
- **Alternativa escolhida por Alex:** `[ ] Alt. B1`  `[ ] Alt. B2`  `[ ] Outra: ____`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 6 — `DEC-DS2R-006` (Doppler, Referenciais e Offline IERS — `AUD-004`)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO` *(mantido aberto até evidência empírica offline Astropy/IERS)*
- **Alternativa escolhida por Alex:** `[ ] Alt. A (Astropy.SpectralCoord offline)`  `[ ] Alt. B (Composição explícita)`  `[ ] Condicionar à validação experimental em F4`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 7 — `DEC-DS2R-009` (Incertezas, Covariâncias e $\nu_0$ de H I — `AUD-003`)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO`
- **Alternativa escolhida por Alex:** `[ ] Alt. A`  `[ ] Alt. B`  `[ ] Outra: ____`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 8 — `DEC-DS2R-008` (Fronteira `ds2r-core` vs. `Impossibles-Observatory` — `AUD-005`)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO`
- **Alternativa escolhida por Alex:** `[ ] Alt. A (Biblioteca Java 21+ pura)`  `[ ] Alt. B (Processo/serviço externo)`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 9 — `DEC-DS2R-010` (Protocolo DSP para H I Galáctico)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO`
- **Alternativa escolhida por Alex:** `[ ] Alt. A`  `[ ] Alt. B`  `[ ] Alt. C (Híbrida)`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

### Ficha 10 — `DEC-DS2R-011` (Requisitos RF, Calibração e 1ª Observação Física de H I)
- **Estado atual:** `PENDENTE_DE_DELIBERACAO` *(fechamento conclusivo sujeito à governança da `DEC-DS2R-001`)*
- **Alternativa escolhida por Alex:** `[ ] Alt. A`  `[ ] Alt. B`  `[ ] Alt. C (Híbrida)`
- **Condições / ressalvas:** `________________________________________`
- **Data / Assinatura:** `____-__-__` / `Alex Soares (asoares)`

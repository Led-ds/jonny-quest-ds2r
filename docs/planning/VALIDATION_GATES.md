# Gates de Validação — Jonny Quest DS²R

> **Estado:** `Draft — Governance & Validation (v0.1.1 — alinhado à DEC-DS2R-003 Alt. B; snapshot v0.1.0 em archive/v0.1.0/VALIDATION_GATES.md)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§31)  
> **ADR relacionado:** [ADR-DS2R-004](../adr/accepted/ADR-DS2R-004.md) (`ACCEPTED`)

## 1. Gates de Fase de Engenharia (F0–F7)

| Gate | Transição | Evidências Obrigatórias para Aprovação |
| :--- | :--- | :--- |
| **G-F0** | F0 → F1 | Auditoria documental completa; pareceres independentes do Conselho de IAs (Claude + Gemini) sem apontamentos críticos abertos; aprovação humana do `MASTER_DOCUMENT.md` v1.0.0 e dos ADRs estruturais (`001`, `002`, `003`, `005`, `007`). |
| **G-F1** | F1 → F2 | Catálogo de transições (H I, OH) e perfis espectrais com schemas validados, fontes bibliográficas primárias e testes determinísticos aprovados. |
| **G-F2** | F2 → F3 | Máquina de estados multi-canal validada em testes automatizados (incluindo rejeição explícita de simultaneidade sem `AcquisitionCapability`). |
| **G-F3** | F3 → F4 | Integração ponta a ponta `herculoids-capture → spaceGhost-spectrum → impossibles-observatory` com lacunas de fronteira harmonizadas e 100% dos testes (incluindo JavaFX sob Xvfb) aprovados. |
| **G-F4** | F4 → F5 | Suíte matemática de redshift multiplicativo, convenções de velocidade e correção Doppler (`TOPO → BARY/LSRK`) validada offline com preservação da frequência medida original. |
| **G-F5** | F5 → F6 | Protocolos de calibração e tratamento de RFI validados em ensaios sintéticos e replay com controles negativos e inconclusivos preservados. |
| **G-F6** | F6 → F7 | **[`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Critérios quantitativos de homologação física SDR (estabilidade de taxa sem *drops*, acurácia de frequência, dinâmica sem clipping severo, equação do radiômetro e verificação Doppler real) condicionados aos protocolos experimentais das Fases F4–F6 (`DEC-DS2R-003` Condição 4 e `DEC-DS2R-011` Alt. C). |

## 2. Gates de Promoção de Evidência Científica

**[Decisão aprovada DS²R — `DEC-DS2R-003` Alt. B / `ADR-DS2R-004`]** A promoção no Eixo 4 (Nível de Evidência) respeita a separação dos 4 eixos ortogonais (execução operacional, saúde técnica/`operational_status`, resultado científico e nível de evidência), revisões *append-only* e bloqueio absoluto para `is_scientifically_valid = false`, `INCONCLUSIVE`, `NO_CANDIDATE`, metadados ausentes ou dados sintéticos:

1. **`G-SCI-1` (→ `Signal Detected`):** `SHA-256` íntegro + `is_scientifically_valid = true` (necessária, porém insuficiente isoladamente) + qualidade técnica não bloqueante + proveniência conforme `DEC-DS2R-002` (Alt. B) + excesso acima do limiar congelado.
2. **`G-SCI-2` (→ `Spectral Candidate`):** `G-SCI-1` + `scientific_outcome = CANDIDATE` por detector determinístico versionado + fora de regiões mascaradas + registro *append-only* de proveniência (`DEC-DS2R-002`).
3. **`G-SCI-3` (→ `Spectral Line Identified`):** `G-SCI-2` + origem física não sintética + metadados obrigatórios completos (`utc_start`, `ObservingSite`, `SkyCoord`, frequência RF válida conforme `DEC-DS2R-007.A` Alt. A1) + `AstrophysicalCorrection` rastreável (`DEC-DS2R-006`) + incertezas (`DEC-DS2R-009` Alt. B).
4. **`G-SCI-4` (→ `Scientific Interpretation`):** **[`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Pré-requisitos estruturais (`G-SCI-3` + controle observacional + exclusão documentada de RFI + incertezas); critérios quantitativos condicionados aos protocolos reproduzíveis das Fases F4–F6.
5. **`G-SCI-5` (→ `Validated Result`):** **[`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`]** Pré-requisitos estruturais (`G-SCI-4` + repetição independente compatível + aprovação humana documentada); critérios quantitativos condicionados aos protocolos reproduzíveis das Fases F4–F6.

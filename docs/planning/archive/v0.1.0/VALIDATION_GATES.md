# Gates de Validação — Jonny Quest DS²R

> **Estado:** `Draft — Governance & Validation (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§31)  
> **ADR relacionado:** [ADR-DS2R-004](../adr/proposed/ADR-DS2R-004.md) (`PROPOSED`)

## 1. Gates de Fase de Engenharia (F0–F7)

| Gate | Transição | Evidências Obrigatórias para Aprovação |
| :--- | :--- | :--- |
| **G-F0** | F0 → F1 | Auditoria documental completa; pareceres independentes do Conselho de IAs (Claude + Gemini) sem apontamentos críticos abertos; aprovação humana do `MASTER_DOCUMENT.md` v1.0.0 e dos ADRs estruturais (`001`, `002`, `003`, `005`, `007`). |
| **G-F1** | F1 → F2 | Catálogo de transições (H I, OH) e perfis espectrais com schemas validados, fontes bibliográficas primárias e testes determinísticos aprovados. |
| **G-F2** | F2 → F3 | Máquina de estados multi-canal validada em testes automatizados (incluindo rejeição explícita de simultaneidade sem `AcquisitionCapability`). |
| **G-F3** | F3 → F4 | Integração ponta a ponta `herculoids-capture → spaceGhost-spectrum → impossibles-observatory` com lacunas de fronteira harmonizadas e 100% dos testes (incluindo JavaFX sob Xvfb) aprovados. |
| **G-F4** | F4 → F5 | Suíte matemática de redshift multiplicativo, convenções de velocidade e correção Doppler (`TOPO → BARY/LSRK`) validada offline com preservação da frequência medida original. |
| **G-F5** | F5 → F6 | Protocolos de calibração e tratamento de RFI validados em ensaios sintéticos e replay com controles negativos e inconclusivos preservados. |
| **G-F6** | F6 → F7 | Relatório de homologação física de hardware SDR aprovado (estabilidade de taxa sem *drops*, acurácia de frequência, dinâmica sem clipping severo e verificação Doppler real). |

## 2. Gates de Promoção de Evidência Científica

**[Proposta arquitetural]** A promoção entre os 5 estados científicos ([SCIENTIFIC_VALIDATION.md](../science/SCIENTIFIC_VALIDATION.md)) exige cumprimento integral de cada gate:

1. **`G-SCI-1` (→ `Signal Detected`):** `SHA-256` íntegro + `is_scientifically_valid = true` + ausência de erro bloqueante de qualidade + excesso acima do limiar congelado.
2. **`G-SCI-2` (→ `Spectral Candidate`):** `G-SCI-1` + classificação por detector determinístico versionado + fora de regiões mascaradas (DC/bordas/RFI conhecida).
3. **`G-SCI-3` (→ `Spectral Line Identified`):** `G-SCI-2` + metadados completos (`utc_start`, `ObservingSite`, `SkyCoord`, `center_frequency_hz > 0`) + `AstrophysicalCorrection` rastreável + compatibilidade física com `SpectralTransition`.
4. **`G-SCI-4` (→ `Scientific Interpretation`):** `G-SCI-3` + observação de controle (ON/OFF ou *frequency switching*) + exclusão documentada de RFI + análise de incertezas.
5. **`G-SCI-5` (→ `Validated Result`):** `G-SCI-4` + repetição independente em época compatível (verificando deriva Doppler esperada) + aprovação humana documentada.

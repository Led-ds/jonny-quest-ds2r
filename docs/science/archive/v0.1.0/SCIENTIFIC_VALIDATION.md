# Validação Científica e Hierarquia de Evidências — Jonny Quest DS²R

> **Estado:** `Draft — Scientific Governance (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§29–§31)  
> **ADR relacionado:** [ADR-DS2R-004](../adr/proposed/ADR-DS2R-004.md) (`PROPOSED`)

## 1. Os Cinco Estados Científicos Progressivos

**[Proposta arquitetural]** Nenhum pico espectral pode saltar diretamente para uma alegação científica. O DS²R define cinco estágios estritamente ordenados, cada qual exigindo evidências independentes e auditáveis:

| Estágio | Estado Científico | Significado | Evidências Mínimas Exigidas |
| :---: | :--- | :--- | :--- |
| **1** | **`Signal Detected`** | Excesso estatístico de potência sobre a linha de base local em um espectro válido. | Integridade SHA-256 verificada; `is_scientifically_valid = true`; ausência de erro bloqueante de qualidade (ex.: sem `SEVERE_DIGITAL_CLIPPING`); excesso acima do limiar congelado. |
| **2** | **`Spectral Candidate`** | Feição espectral classificada pelo detector determinístico com localização, largura e métricas registradas. | Tudo do estágio 1 + agrupamento/classificação por detector versionado + checagem de não coincidência com máscaras de DC/bordas/RFI conhecida. |
| **3** | **`Spectral Line Identified`** | Associação provisória do candidato a uma `SpectralTransition` catalogada em referencial astronômico consistente. | Tudo do estágio 2 + metadados completos (`utc_start`, `ObservingSite`, `SkyCoord`, `center_frequency_hz > 0`) + transformação `AstrophysicalCorrection` rastreável + compatibilidade de frequência e largura física plausível. |
| **4** | **`Scientific Interpretation`** | Interpretação astrofísica contextualizada (ex.: velocidade radial galáctica em `LSRK`, perfil de linha, comparação multi-época). | Tudo do estágio 3 + controle observacional ON/OFF ou *frequency switching* + exclusão documentada de RFI terrestre/instrumental + avaliação de incertezas. |
| **5** | **`Validated Result`** | Resultado reproduzível e auditado, pronto para registro permanente como evidência observacional da estação. | Tudo do estágio 4 + repetição independente em época/apontamento compatível (comportamento Doppler consistente com movimento terrestre) + revisão humana documentada. |

## 2. Três Níveis de Validação Operacional e Científica

**[Decisão consolidada]** Os três níveis abaixo são complementares e **jamais intercambiáveis**:

1. **Validação Sintética:** sinais gerados matematicamente com semente fixa e verdade de referência isolada do detector (como `SG-001` e `SG-003.2` no `spaceGhost-spectrum`). Comprova matemática, precisão de frequência e taxas de erro sob hipóteses controladas; **jamais** comprova detecção celeste.
2. **Validação por Replay:** reprodução de arquivos I/Q (fixtures ou gravações externas) via `herculoids-capture replay` → `spaceGhost-spectrum` → `impossibles-observatory` (como `E2E-001` e `E2E-002`). Comprova integridade binária, contratos e reprodutibilidade determinística.
3. **Validação Física (`[Item que exige validação experimental]`):** aquisição real com hardware SDR e antena, sujeita a calibração, testes ON/OFF, verificação de deriva Doppler diurna/anual e monitoramento de RFI.

## 3. Política de Resultados Negativos e Inconclusivos

**[Decisão consolidada]** Resultados `NO_CANDIDATE` e `INCONCLUSIVE` são evidências científicas de primeira classe e devem ser preservados integralmente no catálogo. Conforme comprovado na integração `E2E-001` (sessão `hydra21-e2e-002`), um sinal com `SEVERE_DIGITAL_CLIPPING` é corretamente marcado como `INCONCLUSIVE` em `analysis/1`, e critérios de qualidade **nunca** podem ser relaxados retroativamente para forçar aprovação.

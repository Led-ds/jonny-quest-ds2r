# Requisitos Preliminares — Jonny Quest DS²R

> **Estado:** `Draft — Pending Requirements (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md)

## 1. Requisitos Funcionais Propostos (`RF`)

| ID | Requisito | Classificação | Fase Alvo |
| :--- | :--- | :--- | :---: |
| `RF-DS2R-01` | Manter catálogo versionado de transições espectrais (`SpectralTransition`), iniciando por H I (`1420.405751 MHz`) e OH (`1612.231`, `1665.402`, `1667.359`, `1720.530 MHz`). | `[Requisito pendente]` | F1 |
| `RF-DS2R-02` | Definir e validar perfis espectrais (`SpectralProfile`) parametrizando banda, taxa de amostragem, FFT, janela, máscaras e critérios de qualidade. | `[Requisito pendente]` | F1 |
| `RF-DS2R-03` | Coordenar canais lógicos nos modos individual, alternado, simultâneo (somente com `AcquisitionCapability` comprovada) e replay. | `[Requisito pendente]` | F2 |
| `RF-DS2R-04` | Orquestrar `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory` exclusivamente por contratos versionados sem duplicar código. | `[Proposta arquitetural]` | F2–F3 |
| `RF-DS2R-05` | Calcular transformações astrofísicas derivadas (`TOPO → GEO/HELIO/BARY/LSRK`) e velocidades (`radio`, `optical`, `relativistic`) compondo redshifts multiplicativamente sem sobrescrever a frequência original. | `[Requisito pendente]` | F4 |
| `RF-DS2R-06` | Bloquear automaticamente transformações que exijam `utc_start`, `ObservingSite` ou coordenadas do alvo quando qualquer um desses campos for `null`. | `[Proposta arquitetural]` | F4 |
| `RF-DS2R-07` | Suportar cadeia de calibração (ON/OFF, *frequency switching*) e registro explícito de máscaras de RFI sem alterar dados brutos. | `[Requisito pendente]` | F5 |
| `RF-DS2R-08` | Rastrear progressão de evidências nos 5 estados científicos (`Signal Detected` até `Validated Result`). | `[Proposta arquitetural]` | F3–F5 |

## 2. Requisitos Não Funcionais (`RNF`)

| ID | Requisito | Classificação |
| :--- | :--- | :--- |
| `RNF-DS2R-01` | **Operação 100% offline:** o fluxo científico e desktop deve funcionar sem dependência de acesso à internet em tempo de execução. | `[Decisão consolidada]` |
| `RNF-DS2R-02` | **Imutabilidade e integridade:** todo artefato de entrada e saída deve ser verificado por SHA-256 e `byte_count`, publicado atomicamente e protegido contra *path traversal*/symlinks. | `[Decisão consolidada]` |
| `RNF-DS2R-03` | **Reprodutibilidade determinística:** mesma entrada + mesma versão de software + mesma configuração + mesma semente (quando aplicável) devem produzir resultado numericamente equivalente. | `[Decisão consolidada]` |
| `RNF-DS2R-04` | **Compatibilidade retroativa com Hydra21:** evolução de contratos deve preservar `capture/1`, `spectrum/v1` e `analysis/1`, versionando mudanças incompatíveis (`major`). | `[Decisão consolidada]` |
| `RNF-DS2R-05` | **Separação de UI e processamento:** nenhum cálculo DSP ou transformação pesada pode bloquear a thread da interface gráfica JavaFX. | `[Decisão consolidada]` |
| `RNF-DS2R-06` | **Harmonização de fronteira pendente:** suportar `cf32_le` no SpaceGhost, `source_kind="rtlsdr"` no SpaceGhost/Impossibles e harmonizar `center_frequency_hz > 0` (ou `null`) nos três projetos. | `[Requisito pendente]` |

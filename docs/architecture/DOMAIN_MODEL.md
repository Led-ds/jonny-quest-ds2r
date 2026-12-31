# Modelo de Domínio Conceitual — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§18)  
> **Diagrama UML:** [DOMAIN_CLASS_DIAGRAM.md](../uml/DOMAIN_CLASS_DIAGRAM.md)

## 1. Entidades Conceituais

**[Proposta arquitetural]** O modelo de domínio do DS²R define 11 conceitos fundamentais independentes de banco de dados, UI ou linguagem de implementação:

| Entidade | Responsabilidade e Invariantes |
| :--- | :--- |
| **`ObservationSession`** | Agrupa uma campanha ou sessão observacional com identificador único (`session_id`), época UTC (quando conhecida), sítio observacional opcional, modo multi-canal e vínculo imutável aos artefatos de aquisição. |
| **`SpectralProfile`** | Define uma configuração reutilizável e versionada de observação para uma ou mais transições (`SpectralTransition`), frequência central nominal, taxa de amostragem alvo, `fft_size`, janela, política de máscaras e critérios de qualidade. |
| **`ObservationChannel`** | Representa um canal lógico vinculado a um `SpectralProfile` e a uma `AcquisitionSource`, mantendo explicitamente seu estado operacional (`CONFIGURED`, `AVAILABLE`, `SELECTED`, `ACQUIRING`, `ACQUIRED`, `SIMULTANEOUS`). |
| **`AcquisitionSource`** | Origem concreta de dados I/Q (`file_iq` / replay, `synthetic`, ou dispositivo físico `rtlsdr`/SDR), com identificação de versão de driver/ferramenta e metadados de proveniência. |
| **`AcquisitionCapability`** | Declaração verificável das capacidades físicas de uma `AcquisitionSource`: faixa de frequência, largura de banda instantânea, bits por amostra (`cu8`, `cf32_le`), número de canais físicos independentes, estabilidade de relógio (PPM) e suporte comprovado a simultaneidade. |
| **`SpectralResult`** | Produto espectral derivado imutável (referenciando `spectrum/v1` ou `analysis/1`), com eixo medido original (`offset_hz` / `frequency_hz`), unidade explícita, `OperationalStatus`, `ScientificOutcome` e hash SHA-256. |
| **`SpectralCandidate`** | Feição espectral identificada por detector determinístico versionado (`peak_offset_hz`, largura/FWHM, excesso/z-score, classe de feição), sempre subordinada a `is_scientifically_valid = true`. |
| **`AstrophysicalCorrection`** | Representação derivada imutável aplicada sobre um `SpectralResult` ou `SpectralCandidate`: referencial de origem (`TOPO`), referencial de destino (`BARY`, `LSRK`, etc.), convenção de velocidade (`radio`, `optical`, `relativistic`), época UTC, `ObservingSite`, biblioteca/efemérides e incertezas. Nunca sobrescreve a frequência original. |
| **`ObservingSite`** | Localização geodésica do observatório (latitude, longitude, altitude WGS84, identificador do sítio). Obrigatório para correções topocêntricas; pode ser `null` em sessões sintéticas/replay sem sítio. |
| **`SpectralTransition`** | Definição nominal de uma linha espectral (espécie, transição quântica, $\nu_0$, precisão e fonte primária). |
| **`ScientificEvidence`** | Registro auditável que vincula artefatos brutos (`capture/1`), resultados (`SpectralResult`), correções (`AstrophysicalCorrection`), controles e o estágio científico alcançado (`Signal Detected` a `Validated Result`). |

## 2. Invariantes Transversais

1. `SpectralResult` nunca altera ou substitui a `AcquisitionSource` original.
2. `AstrophysicalCorrection` exige `ObservingSite`, época UTC e coordenadas do alvo válidos; na ausência de qualquer um, a transformação é bloqueada.
3. Um `ObservationChannel` só pode assumir o estado `SIMULTANEOUS` quando a `AcquisitionCapability` associada comprovar capacidade física multi-canal.
4. `ScientificEvidence` só avança de estágio mediante evidências objetivas previstas em [VALIDATION_GATES.md](../planning/VALIDATION_GATES.md).

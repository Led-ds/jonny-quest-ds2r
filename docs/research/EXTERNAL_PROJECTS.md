# Pesquisa de Projetos Externos e Ecossistema Aberto — Jonny Quest DS²R

> **Estado:** `Draft — Research Survey (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§27)

> **Nota de Verificabilidade:** Este levantamento resume o papel técnico conhecido de projetos consolidados da comunidade científica e de SDR para orientar a pesquisa da Fase F0. Nenhuma dependência externa está sendo instalada ou tornada obrigatória nesta fase.

## 1. Projetos e Padrões Avaliados

| Projeto / Padrão | Domínio Principal | Relevância para o DS²R | Posição Inicial (Proposta) |
| :--- | :--- | :--- | :--- |
| **SigMF** (*Signal Metadata Format*) | Padronização de arquivos I/Q e metadados JSON (`.sigmf-data`, `.sigmf-meta`, `.sigmf-collection`) | Já adotado na versão `1.2.0` pelo `herculoids-capture` (`capture/1`) e validado pelo `spaceGhost-spectrum`. Garante interoperabilidade com ferramentas externas de RF/SDR. | **[Decisão consolidada]** Manter e preservar compatibilidade plena com SigMF 1.2.0. |
| **Astropy** | Astronomia computacional em Python (coordenadas celestes, escalas temporais, unidades, `SpectralCoord`, correção Doppler) | Referência comunitária padrão para `SkyCoord`, `EarthLocation`, `Time`, `radial_velocity_correction` e `SpectralCoord`. Evita reimplementação propensa a erro de astrometria e efemérides. | **[Proposta arquitetural]** Principal candidato para a camada de transformações astrofísicas (Fase F4), sujeito a validação offline ([ADR-DS2R-006](../adr/proposed/ADR-DS2R-006.md)). |
| **Specutils** | Estruturas e operações espectroscópicas sobre Astropy (`Spectrum1D`, regiões espectrais, manipulação de máscaras e incertezas) | Útil para padronizar exportação/intercâmbio de espectros 1D com metadados físicos e unidades Astropy em estágios avançados. | **[Requisito pendente]** Avaliar na Fase F4/F5 apenas se trouxer ganho concreto sem inflar dependências do núcleo DSP. |
| **GNU Radio** | Framework modular de fluxo DSP e SDR em C++/Python | Referência arquitetural para pipelines SDR, blocos de fluxo e ecossistema de drivers/gravações compatíveis com SigMF (`gr-sigmf`). | **[Proposta arquitetural]** Referência de interoperabilidade via SigMF; **não** adotar como dependência obrigatória do núcleo (`herculoids-capture` mantém núcleo C++20 enxuto). |
| **CASA** (*Common Astronomy Software Applications*, NRAO) | Redução e análise profissional de dados de radioastronomia (interferometria e *single-dish*) | Referência normativa de convenções de radioastronomia (referenciais `TOPO`/`BARY`/`LSRK`, convenções de velocidade rádio/óptica/relativística, calibração). | **[Proposta arquitetural]** Referência conceitual e de validação cruzada; não adotar como dependência de runtime desktop devido ao peso operacional. |

## 2. Critérios de Adoção Futura

Qualquer biblioteca ou padrão externo candidato a entrar em produção no DS²R deverá atender a:

1. Licença compatível com projeto aberto/científico e verificação de segurança/manutenção.
2. Operação determinística e **100% offline** (sem exigir consultas de rede em tempo de execução para o fluxo básico).
3. Isolamento atrás de portas/adaptadores de infraestrutura, sem contaminar o modelo de domínio puro.
4. Aprovação prévia via ADR formal ([DECISION_POLICY.md](../governance/DECISION_POLICY.md)).

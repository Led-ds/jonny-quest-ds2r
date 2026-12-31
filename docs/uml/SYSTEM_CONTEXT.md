# Diagrama de Contexto do Sistema — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§16, §26)

Este diagrama ilustra as fronteiras externas do **Jonny Quest DS²R** em relação ao pesquisador/operador, ao ambiente físico/arquivos I/Q, aos três repositórios especializados do ecossistema **Hydra21** e às referências científicas externas (sem implicar dependência de rede em tempo de execução).

```mermaid
flowchart TB
    USER["Operador / Pesquisador<br/>(Radioastronomia Amadora)"]
    COUNCIL["Conselho de IAs<br/>(Claude & Gemini — Revisão Independente)"]

    subgraph DS2R["Jonny Quest DS²R — Camada de Coordenação Científica (Proposta)"]
        COORD["Coordenação Científica, Perfis Espectrais,<br/>Multi-Canal, Transformações e Gates"]
    end

    subgraph HYDRA21["Ecossistema Hydra21 (Contratos Versionados Existentes)"]
        HC["Herculoids-Capture (C++20)<br/>Aquisição I/Q & Replay — capture/1"]
        SG["SpaceGhost-Spectrum (Python)<br/>DSP, PSD, Qualidade & Candidatos — spectrum/v1, analysis/1"]
        IO["Impossibles-Observatory (Java 21 / JavaFX)<br/>Catálogo SQLite, Histórico & Visualização Desktop"]
    end

    FILES["Arquivos I/Q / Fixtures<br/>(cu8, cf32_le, SigMF)"]
    SDR["Hardware SDR Futuro<br/>(Opcional — Fase F6, sem presunção atual)"]
    REFS["Referências Científicas Offline<br/>(Catálogo de Linhas, Efemérides Astropy)"]

    USER -->|"Configura perfis, opera sessões e aprova gates"| DS2R
    USER -->|"Inspeciona espectros e histórico"| IO
    COUNCIL -.->|"Audita documentos, contratos e ADRs"| DS2R

    DS2R -->|"Orquestra aquisição/replay"| HC
    DS2R -->|"Orquestra DSP e transformações derivadas"| SG
    DS2R -->|"Sincroniza catálogo, perfis e evidências"| IO

    FILES -->|"Entrada I/Q imutável"| HC
    SDR -.->|"Captura física futura (AcquisitionCapability)"| HC
    HC -->|"Sessão SigMF capture/1 (SHA-256/512)"| SG
    SG -->|"Artefatos spectrum/v1 e analysis/1"| IO
    REFS -.->|"Tabelas versionadas e efemérides locais"| DS2R
```

## Fronteiras Declaradas

- O **DS²R** não acessa diretamente hardware SDR nem reimplementa FFT/PSD ou renderização JavaFX.
- A comunicação entre os componentes ocorre exclusivamente por artefatos versionados e imutáveis em disco, com verificação criptográfica SHA-256.
- O Conselho de IAs atua estritamente na governança documental e técnica, nunca como ator operacional do pipeline em tempo de execução.

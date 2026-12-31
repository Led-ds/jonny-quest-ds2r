# Diagrama de Componentes — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [SYSTEM_ARCHITECTURE.md](../architecture/SYSTEM_ARCHITECTURE.md)

Este diagrama detalha as responsabilidades de cada componente lógico do **DS²R** e sua integração não invasiva com `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory`.

```mermaid
flowchart LR
    subgraph DS2R_CORE["Núcleo de Coordenação DS²R (Proposta — Java 21+ em ADR-DS2R-005)"]
        PROF["SpectralProfile &<br/>Transition Catalog"]
        MCHAN["Multi-Channel Coordinator<br/>(Individual / Alternado / Simultâneo / Replay)"]
        CAPVAL["Capability Validator<br/>(AcquisitionCapability)"]
        PROV["Provenance &<br/>Validation Gate Engine"]
    end

    subgraph ACQ["Herculoids-Capture (C++20 — Existente)"]
        HC_CLI["CLI / Replay / Acquire / Verify"]
        HC_SRC["ISampleSource<br/>(FileIQ / RTLSDR opcional)"]
        HC_SIGMF["SigMF 1.2.0 Writer &<br/>SHA-256/512 Verifier"]
        HC_CLI --> HC_SRC --> HC_SIGMF
    end

    subgraph DSP_SCI["SpaceGhost-Spectrum + Extensão Astrofísica (Python)"]
        SG_IN["capture/1 Streaming Reader"]
        SG_DSP["Bilateral PSD &<br/>Quality Evaluator"]
        SG_DET["Deterministic Detector<br/>(robust_baseline_cluster/v1)"]
        ASTRO["Astrophysical Transform Module<br/>(Proposta F4 — Astropy)"]
        SG_IN --> SG_DSP --> SG_DET
        SG_DET -.->|"Derivação imutável"| ASTRO
    end

    subgraph OBS["Impossibles-Observatory (Java 21 / JavaFX — Existente)"]
        IO_JOB["JobCoordinator<br/>(ProcessBuilder sem shell)"]
        IO_CAT["CatalogService &<br/>SQLite + ArtifactStore"]
        IO_UI["JavaFX Dashboard<br/>(Visualizador / Histórico / Comparação)"]
        IO_JOB --> IO_CAT --> IO_UI
    end

    PROF --> MCHAN
    CAPVAL --> MCHAN
    MCHAN -->|"Agenda execução"| IO_JOB
    IO_JOB -->|"Invoca processo"| HC_CLI
    HC_SIGMF -->|"capture/1 (imutável)"| SG_IN
    SG_DET -->|"analysis/1 & spectrum/v1"| IO_CAT
    ASTRO -.->|"AstrophysicalCorrection (derivado)"| IO_CAT
    IO_CAT --> PROV
```

## Notas Arquiteturais

- **[Proposta arquitetural]** Os blocos em `DS2R_CORE` e `ASTRO` representam módulos planejados (Fases F1–F4), sem implementação nesta etapa.
- **[Decisão consolidada]** Os blocos em `Herculoids-Capture`, `SpaceGhost-Spectrum` e `Impossibles-Observatory` refletem a arquitetura real já entregue no ecossistema Hydra21.

# Diagramas de Sequência — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [SYSTEM_ARCHITECTURE.md](../architecture/SYSTEM_ARCHITECTURE.md)

Os quatro diagramas abaixo descrevem os fluxos principais de **aquisição**, **processamento espectral**, **transformação astrofísica** e **visualização desktop**, respeitando estritamente as fronteiras dos projetos Hydra21.

---

## 1. Sequência de Aquisição (ou Replay Multi-Segmento)

```mermaid
sequenceDiagram
    actor Op as Operador
    participant DS2R as DS²R Multi-Channel Coordinator
    participant CAP as Capability Validator
    participant HC as Herculoids-Capture (C++)
    participant FS as Armazenamento Imutável (capture/1)

    Op->>DS2R: Seleciona SpectralProfile e canais
    DS2R->>CAP: Valida AcquisitionCapability da fonte
    alt Capacidade insuficiente ou simultaneidade não comprovada
        CAP-->>DS2R: Rejeita configuração com motivo explícito
        DS2R-->>Op: Exibe bloqueio sem iniciar aquisição
    else Capacidade validada
        CAP-->>DS2R: Canal marcado AVAILABLE -> SELECTED
        DS2R->>HC: Invoca replay/acquire com parâmetros explícitos
        HC->>FS: Grava segmentos SigMF em staging com lock exclusivo
        HC->>FS: Calcula SHA-256/SHA-512 e publica atomicamente (rename)
        HC-->>DS2R: Retorna session_id e status=completed
        DS2R->>HC: Executa verify --session <dir> --json
        HC-->>DS2R: valid=true (integridade comprovada)
        DS2R-->>Op: Canal marcado ACQUIRED
    end
```

---

## 2. Sequência de Processamento Espectral (DSP)

```mermaid
sequenceDiagram
    participant DS2R as DS²R Coordinator
    participant SG as SpaceGhost-Spectrum (Python)
    participant FS as Armazenamento (capture/1 -> analysis/1)

    DS2R->>SG: Invoca analyze-scientific (ou analyze-iq) com SpectralProfile
    SG->>FS: Lê manifest.json, .sigmf-meta e recording.sigmf-collection
    SG->>FS: Streaming dos segmentos CU8 com verificação SHA-256/SHA-512
    alt Falha de integridade ou contrato incompatível
        SG-->>DS2R: Aborta sem publicar pacote (exit code estruturado)
    else Integridade verificada
        SG->>SG: Calcula PSD bilateral (média linear) e métricas de qualidade
        SG->>SG: Executa detector determinístico (se is_scientifically_valid=true)
        SG->>FS: Publica pacote atômico analysis/1 (manifest, spectrum.csv, quality, candidates)
        SG-->>DS2R: Retorna analysis_id, operational_status e scientific_outcome
    end
```

---

## 3. Sequência de Transformação Astrofísica (Proposta Fase F4)

```mermaid
sequenceDiagram
    participant DS2R as DS²R Coordinator
    participant ASTRO as Módulo Astrofísico (Python / Astropy)
    participant FS as Armazenamento de Derivados

    DS2R->>ASTRO: Solicita AstrophysicalCorrection (SpectralResult, ObservingSite, SkyCoord, utc, targetFrame, velConv)
    ASTRO->>ASTRO: Valida presença de utc_start, ObservingSite, SkyCoord e center_frequency_hz > 0
    alt Metadados obrigatórios ausentes (null)
        ASTRO-->>DS2R: Recusa transformação (mantém eixo relativo/topocêntrico)
    else Metadados completos
        ASTRO->>ASTRO: Calcula correção Doppler (TOPO -> BARY/LSRK) via efemérides offline
        ASTRO->>ASTRO: Compõe redshift multiplicativamente (1+z_total = prod(1+z_i))
        ASTRO->>ASTRO: Calcula velocidade na convenção declarada (radio / optical / relativistic)
        ASTRO->>FS: Persiste artefato derivado imutável (preserva frequência original intacta)
        ASTRO-->>DS2R: Retorna correction_id, SHA-256 e incertezas
    end
```

---

## 4. Sequência de Visualização Desktop

```mermaid
sequenceDiagram
    actor Op as Operador
    participant UI as Impossibles-Observatory (JavaFX)
    participant CAT as CatalogService (SQLite + ArtifactStore)
    participant FS as Artefatos Validados

    Op->>UI: Seleciona análise no Histórico ou abre artefato local
    UI->>CAT: Solicita carregamento fora da JavaFX Application Thread (Task)
    CAT->>FS: Lê bytes originais e verifica SHA-256 + schema
    alt Artefato inválido ou corrompido
        CAT-->>UI: SpectrumValidationException
        UI->>UI: Limpa gráfico e metadados anteriores e exibe erro claro
    else Artefato íntegro
        CAT-->>UI: Retorna Spectrum / AnalysisPackage (+ AstrophysicalCorrection futura)
        UI->>UI: Renderiza gráfico com unidades, máscaras is_valid, alertas e proveniência (sem recalcular DSP)
        UI-->>Op: Exibe espectro, estado operacional, estado científico e evidências
    end
```

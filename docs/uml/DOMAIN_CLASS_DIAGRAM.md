# Diagrama de Classes Conceitual — Jonny Quest DS²R

> **Estado:** `Draft — Domain Model Proposal (v0.1.0)`  
> **Documento superior:** [DOMAIN_MODEL.md](../architecture/DOMAIN_MODEL.md)

Este diagrama representa o modelo conceitual de domínio das 11 entidades centrais do **Jonny Quest DS²R**, enfatizando relacionamentos, invariantes e separação de responsabilidades (sem antecipar detalhes de persistência ou ORM).

```mermaid
classDiagram
    class ObservationSession {
        +String sessionId
        +Instant utcStart
        +String operationMode
        +String status
    }

    class ObservingSite {
        +String siteId
        +double latitudeDeg
        +double longitudeDeg
        +double elevationMeters
        +String datum
    }

    class SpectralProfile {
        +String profileId
        +String version
        +double sampleRateHz
        +int fftSize
        +String windowName
        +String configSha256
    }

    class SpectralTransition {
        +String transitionId
        +String species
        +String quantumTransition
        +double restFrequencyHz
        +String referenceSource
    }

    class ObservationChannel {
        +String channelId
        +String channelState
        +boolean isSimultaneousProven
    }

    class AcquisitionSource {
        +String sourceId
        +String sourceKind
        +String scientificOrigin
        +String softwareVersion
    }

    class AcquisitionCapability {
        +double minFrequencyHz
        +double maxFrequencyHz
        +double maxBandwidthHz
        +int physicalChannelCount
        +boolean supportsTrueSimultaneous
        +String clockReferenceKind
    }

    class SpectralResult {
        +String analysisId
        +String contractVersion
        +String operationalStatus
        +String scientificOutcome
        +String units
        +String contentSha256
    }

    class SpectralCandidate {
        +String candidateId
        +String featureClass
        +double peakOffsetHz
        +double peakZScore
        +double fwhmHz
    }

    class AstrophysicalCorrection {
        +String correctionId
        +String sourceFrame
        +String targetFrame
        +String velocityConvention
        +double derivedVelocityMs
        +String ephemerisVersion
    }

    class ScientificEvidence {
        +String evidenceId
        +String scientificStage
        +String inputSha256
        +boolean humanReviewed
        +String notes
    }

    ObservationSession "1" --> "0..1" ObservingSite : ocorre em
    ObservationSession "1" *-- "1..*" ObservationChannel : coordena
    ObservationChannel "*" --> "1" SpectralProfile : aplica
    SpectralProfile "*" --> "1..*" SpectralTransition : mira
    ObservationChannel "*" --> "1" AcquisitionSource : utiliza
    AcquisitionSource "1" --> "1" AcquisitionCapability : declara
    ObservationChannel "1" --> "0..*" SpectralResult : produz
    SpectralResult "1" *-- "0..*" SpectralCandidate : identifica
    SpectralResult "1" --> "0..*" AstrophysicalCorrection : deriva sem sobrescrever
    SpectralCandidate "0..1" --> "0..*" AstrophysicalCorrection : associa
    AstrophysicalCorrection "*" --> "1" ObservingSite : requer
    AstrophysicalCorrection "*" --> "1" SpectralTransition : referencia
    ScientificEvidence "*" --> "1" SpectralResult : audita
    ScientificEvidence "*" --> "0..*" AstrophysicalCorrection : incorpora
```

## Invariantes Destacadas no Diagrama

- `AstrophysicalCorrection` é sempre uma derivação associada a `SpectralResult` / `SpectralCandidate` e exige `ObservingSite` + `SpectralTransition` (nunca altera o eixo medido original).
- `ObservationChannel.isSimultaneousProven` só pode ser verdadeiro quando `AcquisitionCapability.supportsTrueSimultaneous` for comprovadamente verdadeiro.
- `ScientificEvidence` consolida a trilha de auditoria para progressão nos 5 estágios científicos.

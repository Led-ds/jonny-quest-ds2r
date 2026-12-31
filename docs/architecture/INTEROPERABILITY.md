# Contratos e Interoperabilidade — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§26–§27)  
> **ADR relacionado:** [ADR-DS2R-002](../adr/proposed/ADR-DS2R-002.md) (`PROPOSED`)

## 1. Inventário de Contratos Existentes no Hydra21

**[Decisão consolidada]** Nenhum contrato abaixo é alterado nesta fase documental:

| Contrato | Produtor | Consumidor(es) | Schema de Referência | Status Real |
| :--- | :--- | :--- | :--- | :--- |
| **`capture/1`** | `herculoids-capture` (`v0.7.0`) | `spaceGhost-spectrum` (`v0.1.0`) | `herculoids-capture/schemas/manifest.capture-v1.schema.json` | Vigente (SigMF 1.2.0 + `manifest.json` + `recording.sigmf-collection`) |
| **`spectrum/v1`** | `spaceGhost-spectrum` (`analyze-iq`) | `impossibles-observatory` (`v0.6.0`) | `spaceGhost-spectrum/schemas/spectrum.v1.schema.json` e `impossibles-observatory/schemas/spectrum-v1.schema.json` | Provisório harmonizado |
| **`analysis/1`** | `spaceGhost-spectrum` (`analyze-scientific`) | `impossibles-observatory` (`v0.6.0`) | `spaceGhost-spectrum/schemas/analysis.v1.schema.json`, `quality.v1.schema.json`, `candidates.v1.schema.json` | Proposto e homologado em `IO-006` (pendente ratificação formal conjunta) |

## 2. Relação entre SigMF 1.2.0 e `capture/1`

**[Decisão consolidada]** O `herculoids-capture` adota uma arquitetura de envelope duplo:
- **Camada padrão aberta (SigMF 1.2.0):** cada segmento grava `<nome>.sigmf-data` e `<nome>.sigmf-meta` (`core:datatype`, `core:sample_rate`, `core:version="1.2.0"`, `core:sha512`, `core:recorder`, `captures[0].core:frequency`, `captures[0].core:datetime` apenas no segmento 0). Em modo multissegmento, grava `recording.sigmf-collection` listando `core:streams` com o SHA-512 de cada `.sigmf-meta`.
- **Camada operacional Hydra21 (`manifest.json`):** consolida metadados estruturados adicionais (`session_id`, `source_kind`, `gain_db`, `pointing`, `iq_encoding`, `segments[]` com `session_sample_offset` e hashes SHA-256/SHA-512 individuais e globais, `status="completed"`).

**[Proposta arquitetural]** O DS²R preserva a compatibilidade 100% com ferramentas SigMF externas (GNU Radio, leitores Python SigMF) mantendo metadados adicionais em `manifest.json` ou em extensões SigMF versionadas futuras (a avaliar em [ADR-DS2R-002](../adr/proposed/ADR-DS2R-002.md)).

## 3. Incompatibilidades de Fronteira Conhecidas (Comprovadas em E2E-001)

**[Restrição conhecida]** Estas divergências foram verificadas experimentalmente e constituem pendências formais para futuras etapas de implementação coordenada:

1. **`datatype = "cf32_le"`:** produzido e verificado pelo `herculoids-capture`, mas rejeitado pelo `spaceGhost-spectrum` (`iq_input.py` aceita apenas `cu8`).
2. **`source_kind = "rtlsdr"`:** suportado por `capture/1` no `herculoids-capture`, mas rejeitado por `spaceGhost-spectrum` e `impossibles-observatory` (que aceitam apenas `file_iq` e `synthetic`).
3. **`center_frequency_hz = 0.0`:** aceito por `herculoids-capture` (`minimum: 0`) e `spaceGhost-spectrum`, mas rejeitado por `impossibles-observatory` (`exclusiveMinimum: 0` em `spectrum-v1.schema.json` e `SpectrumValidator`).

## 4. Interoperabilidade com o Ecossistema Científico Aberto

Ver avaliação detalhada de **SigMF**, **Astropy**, **Specutils**, **GNU Radio**, **CASA** e documentação **NRAO** em [EXTERNAL_PROJECTS.md](../research/EXTERNAL_PROJECTS.md).

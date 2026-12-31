# Jonny Quest DS²R — Deep Space Spectral Research

> **Versão Documental:** `0.1.0`  
> **Estado:** `Draft — Scientific and Architectural Proposal`  
> **Natureza:** Plataforma documental, científica e arquitetural (nenhuma implementação executável autorizada nesta fase).

## Visão Geral

O **Jonny Quest DS²R (Deep Space Spectral Research)** é uma plataforma de investigação espectral voltada à radioastronomia amadora e à exploração de múltiplas assinaturas espectrais de origem astrofísica. Representa a evolução científica e arquitetural do ecossistema **Hydra21**, estabelecendo uma camada superior de coordenação científica, perfis espectrais, arquitetura multi-canal, transformações astrofísicas e governança de proveniência.

O ecossistema **Hydra21** preserva integralmente sua missão original focada na linha de 21 cm do hidrogênio neutro (H I) e mantém a autonomia e os contratos dos seus três projetos especializados:

| Projeto Irmão | Tecnologia | Papel no Ecossistema | Contrato Vigente |
| :--- | :--- | :--- | :--- |
| `herculoids-capture` (`v0.7.0`) | C++20 | Aquisição de amostras I/Q, replay e integração futura com hardware SDR | `capture/1` (SigMF 1.2.0 + `manifest.json`) |
| `spaceGhost-spectrum` (`v0.1.0`) | Python | Processamento digital de sinais (DSP), PSD, qualidade e candidatos | `spectrum/v1` (provisório) e `analysis/1` (proposto) |
| `impossibles-observatory` (`v0.6.0`) | Java 21 / JavaFX | Catálogo local SQLite, histórico, comparação e visualização científica desktop | Consome `spectrum/v1` e `analysis/1` |

## Documento Principal

- **[Documento Mestre — `MASTER_DOCUMENT.md` v0.1.0](docs/master/MASTER_DOCUMENT.md)**

## Mapa da Documentação

- **Ciência (`docs/science/`)**: [Linhas Espectrais](docs/science/SPECTRAL_LINES.md), [Redshift e Doppler](docs/science/REDSHIFT_AND_DOPPLER.md), [Referenciais Observacionais](docs/science/OBSERVATIONAL_REFERENCES.md), [Fundamentos de Radioastronomia](docs/science/RADIOASTRONOMY_FUNDAMENTALS.md), [Validação Científica](docs/science/SCIENTIFIC_VALIDATION.md).
- **Arquitetura (`docs/architecture/`)**: [Arquitetura do Sistema](docs/architecture/SYSTEM_ARCHITECTURE.md), [Modelo de Domínio](docs/architecture/DOMAIN_MODEL.md), [Proveniência de Dados](docs/architecture/DATA_PROVENANCE.md), [Interoperabilidade](docs/architecture/INTEROPERABILITY.md), [Integração de Hardware](docs/architecture/HARDWARE_INTEGRATION.md), [Arquitetura Multi-Canal](docs/architecture/MULTI_CHANNEL_ARCHITECTURE.md).
- **UML / Mermaid (`docs/uml/`)**: [Contexto do Sistema](docs/uml/SYSTEM_CONTEXT.md), [Diagrama de Componentes](docs/uml/COMPONENT_DIAGRAM.md), [Diagrama de Classes de Domínio](docs/uml/DOMAIN_CLASS_DIAGRAM.md), [Diagramas de Sequência](docs/uml/SEQUENCE_DIAGRAMS.md).
- **ADRs (`docs/adr/`)**: [Índice de ADRs](docs/adr/README.md) e 8 registros propostos (`ADR-DS2R-001` a `ADR-DS2R-008`, todos em estado `PROPOSED`).
- **Planejamento (`docs/planning/`)**: [Roadmap (F0–F7)](docs/planning/ROADMAP.md), [Requisitos](docs/planning/REQUIREMENTS.md), [Gates de Validação](docs/planning/VALIDATION_GATES.md), [Riscos](docs/planning/RISKS.md).
- **Pesquisa (`docs/research/`)**: [Projetos Externos](docs/research/EXTERNAL_PROJECTS.md), [Referências Científicas](docs/research/SCIENTIFIC_REFERENCES.md), [Pesquisa de Hardware](docs/research/HARDWARE_RESEARCH.md).
- **Governança (`docs/governance/`)**: [Conselho de IAs](docs/governance/AI_COUNCIL.md), [Governança Documental](docs/governance/DOCUMENT_GOVERNANCE.md), [Política de Decisões](docs/governance/DECISION_POLICY.md).

## Princípios Inegociáveis

1. **Ciência antes da implementação** — nenhum código executável é introduzido antes do fechamento arquitetural (Gate F0).
2. **Imutabilidade e proveniência** — dados I/Q e frequências medidas originais jamais são sobrescritos; transformações produzem representações derivadas rastreáveis.
3. **Honestidade experimental** — nenhuma capacidade física de hardware é presumida sem evidência e nenhuma detecção sintética é apresentada como descoberta astronômica.
4. **Compatibilidade com Hydra21** — os contratos existentes (`capture/1`, `spectrum/v1`, `analysis/1`) são respeitados e não são alterados unilateralmente.

# Arquitetura do Sistema — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§16, §26)  
> **ADR relacionado:** [ADR-DS2R-005](../adr/proposed/ADR-DS2R-005.md) (`PROPOSED`)

## 1. Papel Arquitetural do DS²R

**[Proposta arquitetural]** O **Jonny Quest DS²R** atua como **camada de coordenação científica, perfis espectrais, governança de proveniência e orquestração multi-canal** sobre o ecossistema **Hydra21**, sem reimplementar aquisição I/Q, DSP ou renderização desktop.

| Camada | Responsabilidade | Componente / Projeto | Linguagem |
| :--- | :--- | :--- | :--- |
| **Aquisição e Preservação I/Q** | Leitura de arquivos/SDR, segmentação SigMF 1.2.0, integridade SHA-256/SHA-512, publicação atômica | `herculoids-capture` (`v0.7.0`) | C++20/23 |
| **DSP e Análise Espectral** | Leitura incremental `capture/1`, FFT/PSD bilateral, qualidade, máscaras e detecção determinística | `spaceGhost-spectrum` (`v0.1.0`) | Python (NumPy, SciPy) |
| **Transformações Astrofísicas (F4)** | Conversão de referenciais (`TOPO → BARY/LSRK`), convenções de velocidade e composição de redshift | Módulo científico derivado DS²R (proposto) | Python (Astropy — candidato) |
| **Núcleo de Coordenação DS²R (F1–F2)** | Perfis espectrais, coordenação multi-canal, validação de capacidades e gates científicos | Núcleo DS²R (proposto) | Java 21+ (recomendação inicial em `ADR-DS2R-005`) |
| **Observatório Desktop** | Catálogo SQLite, histórico, comparação condicionada, visualização e orquestração de jobs | `impossibles-observatory` (`v0.6.0`) | Java 21 / JavaFX |

## 2. Princípios de Fronteira e Acoplamento

1. **[Decisão consolidada]** **Comunicação orientada a contratos versionados:** processos interagem via artefatos imutáveis em disco (`capture/1`, `spectrum/v1`, `analysis/1`, e futuras extensões versionadas) e invocação segura sem shell (`ProcessBuilder`), jamais por acoplamento de memória interna.
2. **[Decisão consolidada]** **Proibição de duplicação:** o DS²R delega captura ao `herculoids-capture`, processamento espectral ao `spaceGhost-spectrum` e visualização ao `impossibles-observatory`.
3. **[Proposta arquitetural]** **Avaliação poliglota (sem decisão definitiva):** Java 21+ é recomendado inicialmente para o núcleo de coordenação do DS²R pela sinergia direta com `impossibles-observatory` (`JobCoordinator`, SQLite, tipagem estrita e ecossistema JVM), mas alternativas (Python ou C++) permanecem em análise aberta em [ADR-DS2R-005](../adr/proposed/ADR-DS2R-005.md).

## 3. Diagramas Relacionados

- Contexto do sistema: [SYSTEM_CONTEXT.md](../uml/SYSTEM_CONTEXT.md)
- Diagrama de componentes: [COMPONENT_DIAGRAM.md](../uml/COMPONENT_DIAGRAM.md)
- Sequências de aquisição, processamento, transformação e visualização: [SEQUENCE_DIAGRAMS.md](../uml/SEQUENCE_DIAGRAMS.md)

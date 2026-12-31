# ADR-DS2R-005 — Linguagens e Arquitetura Poliglota

- **Status:** `ACCEPTED` *(promovido por autorização humana de Alex Soares em `2026-12-31`; proposta F0 congelada preservada em [../proposed/ADR-DS2R-005.md](../proposed/ADR-DS2R-005.md))*
- **Deliberação Base:** `DEC-DS2R-008` (`Alt. A`)
- **Data:** `2026-12-31`
- **Fase Alvo:** F1+
- **Documentos relacionados:** [SYSTEM_ARCHITECTURE.md](../../architecture/SYSTEM_ARCHITECTURE.md), [MASTER_DOCUMENT.md](../../master/MASTER_DOCUMENT.md) (§16)

## Contexto

O ecossistema Hydra21 consolida C++20 (`herculoids-capture`), Python (`spaceGhost-spectrum`) e Java 21 / JavaFX (`impossibles-observatory`). Era necessário definir a stack e a fronteira modular de `ds2r-core` sem acoplá-lo à interface JavaFX nem duplicar orquestração.

## Decisão Aprovada

1. Manter a arquitetura poliglota especializada:
   - **C++20/23:** aquisição I/Q e integração física (`herculoids-capture`).
   - **Python:** DSP, análise espectral e futuras transformações astrofísicas (`spaceGhost-spectrum` + extensão F4).
   - **Java 21+ puro (`ds2r-core`):** núcleo de domínio, catálogo, contratos e coordenação científica **sem dependência de JavaFX** (`DEC-DS2R-008` Alt. A).
2. Direção de dependência estrita: `impossibles-observatory` (UI desktop JavaFX) consome `ds2r-core`; **`ds2r-core` jamais chama ou depende de `JobCoordinator` nem de JavaFX**.
3. Integração com Python e C++ ocorre exclusivamente via processos isolados sem shell (`ProcessBuilder`) e contratos versionados imutáveis.

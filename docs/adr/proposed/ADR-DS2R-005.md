# ADR-DS2R-005 — Linguagens e Arquitetura Poliglota

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F0 (decisão tecnológica antes da Fase F1)
- **Documentos relacionados:** [SYSTEM_ARCHITECTURE.md](../../architecture/SYSTEM_ARCHITECTURE.md), [MASTER_DOCUMENT.md](../../master/MASTER_DOCUMENT.md) (§16)

## Contexto

O ecossistema Hydra21 já é consolidado em três linguagens especializadas: **C++20** (`herculoids-capture`), **Python** (`spaceGhost-spectrum`) e **Java 21 / JavaFX** (`impossibles-observatory`). Para o núcleo de coordenação do **Jonny Quest DS²R** (catálogo de perfis espectrais, coordenação multi-canal, validação de contratos e integração com o observatório), é necessário definir a stack tecnológica sem duplicar código nem elevar desnecessariamente a complexidade operacional.

## Análise Comparativa das Alternativas para o Núcleo de Coordenação DS²R

| Critério | Opção 1: **Java 21+** *(Recomendação Inicial)* | Opção 2: **Python 3.10+** | Opção 3: **C++20/23** |
| :--- | :--- | :--- | :--- |
| **Integração com `impossibles-observatory`** | Nativa (mesma JVM, SQLite, `JobCoordinator`, JavaFX, empacotamento `jpackage`) | Requer ponte IPC/CLI adicional entre UI Java e coordenador Python | Requer JNI/CLI adicional e maior custo de manutenção |
| **Tipagem e contratos de domínio** | Forte em tempo de compilação (`records`, `sealed interfaces`, `Optional`) | Dinâmica (tipagem opcional via `mypy`/Pydantic) | Forte, porém mais verbosa para regras de negócio/catálogo |
| **Integração com DSP/Astropy** | Via processo isolado sem shell (`ProcessBuilder`) + contratos versionados | Nativa no mesmo runtime Python | Via processo isolado ou embeddings complexos |
| **Risco de duplicação** | Baixo, desde que evolua sobre/junto aos módulos do observatório | Médio (criaria um segundo orquestrador paralelo ao `JobCoordinator` Java) | Alto (não é o propósito do `herculoids-capture`) |

## Proposta (Recomendação Inicial — Não Definitiva)

1. Manter a arquitetura poliglota especializada:
   - **C++20/23:** aquisição I/Q e integração física (`herculoids-capture`).
   - **Python:** DSP, análise espectral e transformações astrofísicas com NumPy, SciPy e Astropy (`spaceGhost-spectrum` + extensão F4).
   - **Java 21+ / JavaFX:** recomendação inicial para o núcleo de coordenação do DS²R e continuidade do `impossibles-observatory`.
2. Não duplicar o `JobCoordinator` nem o catálogo SQLite já existentes; avaliar no fechamento da Fase F0 se o núcleo DS²R será um módulo Java compartilhado (multi-módulo Maven) ou biblioteca consumida pelo `impossibles-observatory`.

## Pendências para Aprovação

- Parecer do Conselho de IAs sobre empacotamento, fronteira entre `jonny-quest-ds2r` e `impossibles-observatory` e decisão humana formal no Gate F0.

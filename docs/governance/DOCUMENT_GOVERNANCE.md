# Governança Documental — Jonny Quest DS²R

> **Estado:** `Draft — Governance Policy (v0.1.1)` *(taxonomia epistêmica aprovada com condições em `DEC-DS2R-004` Alt. A por Alex Soares em `2026-12-31`; `8/8` ADRs permanecem `PROPOSED`)*

## 1. Hierarquia Documental

1. **Nível 0 — Ecossistema Hydra21 (Referência Histórica e Contratos Vigentes):**
   - `RA21-DM-001` (`herculoids-capture/docs/Radioastronomia_21cm_Documento_Mestre_v0.1.0.md`)
   - `RA21-CT-001` (`herculoids-capture/docs/Herculoids-Capture_Caderno_Tecnico_v0.1.0.md`)
   - `RA21-CT-002` (`spaceGhost-spectrum/docs/SpaceGhost-Spectrum_Caderno_Tecnico_v0.1.0.md`)
   - `RA21-CT-003` (`impossibles-observatory/docs/Impossibles-Observatory_Caderno_Tecnico_v0.1.0.md`)
2. **Nível 1 — Documento Mestre DS²R:** `docs/master/MASTER_DOCUMENT.md` — visão integrada, princípios, contratos conceituais e mapa normativo do DS²R.
3. **Nível 2 — Especificações Temáticas:** `docs/science/`, `docs/architecture/`, `docs/planning/`, `docs/uml/`, `docs/governance/`.
4. **Nível 3 — Registros de Decisão (ADRs):** `docs/adr/proposed/` (propostas) e, após aprovação humana formal, `docs/adr/accepted/` (a ser criado somente quando houver primeira decisão aprovada).
5. **Nível 4 — Pesquisa e Referências:** `docs/research/`.

## 2. Taxonomia Epistêmica Obrigatória

Para evitar confusão entre a linha de base já implementada no Hydra21, fatos científicos estabelecidos e propostas ainda em revisão no DS²R, todo documento deve qualificar afirmações relevantes com os seguintes marcadores:

| Marcador | Significado |
| :--- | :--- |
| **Linha de base Hydra21** | Comportamento, contrato ou artefato já implementado e verificado nos repositórios oficiais do Hydra21 (`RA21-*`, `herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`). |
| **Fato científico estabelecido** | Conceito físico ou convenção astronômica padrão amplamente estabelecida, sem constituir decisão arquitetural aprovada do DS²R. |
| **Decisão aprovada DS²R** | Decisão formalmente deliberada pela autoridade humana e vinculada a ADR `ACCEPTED` ou registro de deliberação aprovado (não aplicável enquanto os ADRs permanecerem `PROPOSED`). |
| **Proposta arquitetural** | Diretriz sugerida para o DS²R que ainda depende de revisão do Conselho de IAs e/ou deliberação humana. |
| **Hipótese científica** | Premissa física ou observacional a ser investigada e corroborada por modelagem ou evidência. |
| **Requisito pendente** | Necessidade identificada cujo detalhamento, critério de aceite ou viabilidade ainda não foi fechado. |
| **Restrição conhecida** | Limitação técnica, física, contratual ou operacional já constatada. |
| **Item que exige validação experimental** | Comportamento que só pode ser afirmado após ensaio reproduzível (sintético, replay ou físico). |

## 3. Versionamento e Ciclo de Vida

- Versionamento semântico documental (`MAJOR.MINOR.PATCH`):
  - `0.x.y`: fase de proposta e consolidação (`Draft`).
  - `1.0.0`: primeira linha de base aprovada após conclusão do Gate F0.
- Estados permitidos para documentos: `Draft`, `In Review`, `Approved`, `Superseded`, `Deprecated`.
- Alterações em contratos compartilhados com Hydra21 exigem coordenação entre repositórios; nenhuma alteração unilateral em `jonny-quest-ds2r` altera o comportamento dos repositórios irmãos.

## 4. Regras de Manutenção

- Links internos devem ser relativos e verificados em auditoria.
- Não duplicar tabelas extensas entre `MASTER_DOCUMENT.md` e documentos auxiliares; manter fonte única de verdade por tópico.
- Pendências documentais descobertas (como documentos ausentes ou divergências contratuais) devem ser registradas explicitamente, nunca preenchidas por suposição.

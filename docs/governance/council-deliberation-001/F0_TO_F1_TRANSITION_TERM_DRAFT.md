# Termo de Transição F0 → F1 (Rascunho para Assinatura — Etapa 4)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F0-TO-F1-TRANSITION-TERM-DRAFT` |
| **Status** | **`ASSINADO — F0 ENCERRADO_COM_RESSALVAS_PARA_F1_DOC`** |
| **Data** | `2026-12-31` |
| **Fase Atual** | **`F1 — Catálogo, Perfis e Contratos DS²R (Escopo Exclusivamente Documental/Contratual)`** |
| **Autorização de Implementação** | **`F1 DOCUMENTAL/CONTRATUAL AUTORIZADA` (`código de runtime, .git e alterações nos 3 projetos irmãos permanecem NÃO AUTORIZADOS`)** |
| **Autoridade Decisória** | Exclusivamente humana — Alex Soares (`asoares`) |

---

## 1. Pré-Condições Obrigatórias para Saída de F0

Este termo **só produz efeito** após o cumprimento explícito de todos os itens abaixo por Alex Soares (`asoares`):

1. **Deliberação das 10 entradas pendentes** em [DELIBERATION_AGENDA_10_PENDING.md](DELIBERATION_AGENDA_10_PENDING.md) (`DEC-DS2R-004`, `002`, `005`, `007.A`, `007.B`, `006`, `009`, `008`, `010`, `011`) e seu registro formal em [COUNCIL_DELIBERATION_001.md](COUNCIL_DELIBERATION_001.md).
2. **Decisão individual sobre os 8 ADRs** atualmente em `PROPOSED` (`ADR-DS2R-001` a `ADR-DS2R-008`), indicando explicitamente quais são promovidos para `ACCEPTED` (e migrados para `docs/adr/accepted/`) e quais permanecem `PROPOSED` para fases posteriores (ex.: `ADR-DS2R-008` até F6).
3. **Assinatura do Termo de Aceite e Ressalvas** em [F0_GOVERNANCE_WAIVERS_AND_CAVEATS_DRAFT.md](F0_GOVERNANCE_WAIVERS_AND_CAVEATS_DRAFT.md), preservando `SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE`, `SOURCE_REPORTS_STATUS` e `G-SCI-4`/`G-SCI-5`/`G-F6` em `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`.
4. **Autorização expressa** para aplicar os diffs documentais pendentes listados na Seção 4 abaixo (com arquivamento prévio de snapshots).

---

## 2. Escopo Exato de Escrita Permitido em F1 *(Apenas Após Assinatura)*

| Categoria | Permitido em F1? | Limites e Condições |
| :--- | :---: | :--- |
| **Documentação e ADRs em `jonny-quest-ds2r/`** | **Sim** *(sob aprovação)* | Aplicar diffs autorizados, consolidar `MASTER_DOCUMENT.md v1.0.0`, criar `docs/adr/accepted/` apenas para ADRs explicitamente aprovados. |
| **Catálogo de linhas espectrais e schemas DS²R** | **Sim** *(escopo F1)* | Especificação de `SpectralTransition` (H I e quarteto OH com fontes primárias NIST/Splatalogue), `SpectralProfile` e schemas de sidecars/contratos conforme deliberado no Grupo B. |
| **Código de aplicação em `jonny-quest-ds2r/`** | **Condicionado** | Somente após deliberação de `DEC-DS2R-008` (`ds2r-core`), aprovação de `ADR-DS2R-005` e ordem expressa de início de código por Alex. |
| **Repositórios irmãos (`herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`)** | **NÃO em F1** | Permanecem intactos até autorização dedicada nas fases correspondentes (ex.: `cf32_le`/sidecars em F3; `rtlsdr`/hardware em F6). |

---

## 3. Política Explícita de Inicialização de Git em `jonny-quest-ds2r`

- **Estado atual (`[FATO]`):** `.git` está **ausente** em `/home/asoares/Documentos/workspace/Hydra21/jonny-quest-ds2r`.
- **Regra vigente:** é **proibido** executar `git init`, criar branches, commits, tags ou remotes em `jonny-quest-ds2r` sem ordem expressa de Alex na assinatura abaixo.
- **Quando autorizado:** inicializar `.git` com branch `main`, registrar commit inicial da linha de base documental F0 (preservando todos os snapshots e manifestos SHA-256) e só publicar em remoto mediante nova autorização explícita.

---

## 4. Lista Exata de Diffs/Arquivos Bloqueados Até Assinatura de Alex

Nenhum dos arquivos abaixo pode ser modificado antes da assinatura explícita de Alex:

1. **[docs/planning/VALIDATION_GATES.md](../../planning/VALIDATION_GATES.md)** — aplicar diff da Seção 3.1 de [ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md](ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md) *(arquivar snapshot `v0.1.0` antes)*.
2. **[docs/science/SCIENTIFIC_VALIDATION.md](../../science/SCIENTIFIC_VALIDATION.md)** — aplicar diff da Seção 3.2 de [ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md](ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md) *(arquivar snapshot `v0.1.0` antes)*.
3. **[docs/adr/proposed/ADR-DS2R-004.md](../../adr/proposed/ADR-DS2R-004.md)** — aplicar diff da Seção 3.3 de [ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md](ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md) *(mantendo `PROPOSED` até aprovação individual do ADR)*.
4. **`docs/adr/proposed/ADR-DS2R-001.md` a `ADR-DS2R-008.md`** — revisão e eventual promoção individual para `docs/adr/accepted/` apenas conforme assinatura de Alex.
5. **[COUNCIL_DELIBERATION_001.md](COUNCIL_DELIBERATION_001.md)** — gravação das deliberações das 10 fichas pendentes *(com snapshot `v0.1.3` arquivado antes)*.
6. **Documentos temáticos pós-Grupo B** (`DATA_PROVENANCE.md`, `INTEROPERABILITY.md`, `DOMAIN_MODEL.md`, `RADIOASTRONOMY_FUNDAMENTALS.md`, `HARDWARE_INTEGRATION.md`) — somente após deliberação de `DEC-DS2R-002`, `005`, `007.A`, `007.B`.
7. **Repositórios irmãos** (`herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`) — permanecem bloqueados nesta transição.

---

## 5. Bloco de Assinatura Formal — Encerramento de F0 e Abertura de F1 *(Assinado em `2026-12-31`)*

- **Encerramento do Gate `F0`:** `[x] AUTORIZADO (ENCERRADO_COM_RESSALVAS_PARA_F1_DOC)`  `[ ] NÃO AUTORIZADO`
- **Abertura da Fase `F1` (exclusivamente escopo documental/contratual em `jonny-quest-ds2r/`):** `[x] AUTORIZADA (SOMENTE DOCUMENTAL/CONTRATUAL)`  `[ ] NÃO AUTORIZADA`
- **Aplicação dos diffs pendentes (`VALIDATION_GATES.md`, `SCIENTIFIC_VALIDATION.md`, `ADR-DS2R-004.md`):** `[ ] AUTORIZADA`  `[x] PENDENTE DE AUTORIZAÇÃO DEDICADA` *(mantidos intocados nesta rodada)*
- **Inicialização de `.git` em `jonny-quest-ds2r`:** `[ ] AUTORIZADA`  `[x] NÃO AUTORIZADA NESTA RODADA`
- **ADRs aprovados para promoção (`PROPOSED → ACCEPTED`):** `Nenhum (8/8 ADRs permanecem PROPOSED até deliberação individual)`
- **Observações / restrições adicionais:** Grupo B deliberado (`DEC-DS2R-002` Alt. B, `005` Alt. C, `007.A` Alt. A1, `007.B` Alt. B1); `5` decisões pendentes (`DEC-DS2R-006`, `009`, `008`, `010`, `011`); repositórios irmãos e código de runtime estritamente intocados.
- **Responsável:** Alex Soares (`asoares`)
- **Data / Assinatura:** `2026-12-31` / `Alex Soares (asoares)`

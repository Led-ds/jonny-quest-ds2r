# Proveniência e Integridade de Dados — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§28)  
> **ADR relacionado:** [ADR-DS2R-007](../adr/proposed/ADR-DS2R-007.md) (`PROPOSED`)

## 1. Requisitos Obrigatórios de Proveniência

**[Proposta arquitetural]** Todo artefato científico no ecossistema DS²R deve ser rastreável até sua origem bruta mediante o registro imutável dos seguintes elementos:

| Requisito | Descrição | Estado Atual no Hydra21 |
| :--- | :--- | :--- |
| **Hash SHA-256** | Integridade verificada sobre bytes originais de cada segmento I/Q, manifesto e artefato de análise. | **[Decisão consolidada]** Implementado em `capture/1`, `analysis/1` e `CatalogService`. |
| **Versão do software** | Nome e versão semântica exata do binário/pacote produtor (`herculoids-capture/0.7.0`, `spaceghost-spectrum 0.1.0`, etc.). | **[Decisão consolidada]** Registrado em `.sigmf-meta` e `analysis-manifest.json`. |
| **Versão da configuração** | Hash SHA-256 canônico da configuração DSP / `SpectralProfile` aplicado. | **[Decisão consolidada]** `config_sha256` presente em `analysis/1` e no catálogo SQLite. |
| **Origem dos dados** | Separação explícita entre modalidade de ingestão (`file_iq`, `rtlsdr`) e origem científica (`synthetic`, `file_iq`, `physical_capture`). | **[Restrição conhecida]** Parcialmente harmonizado; `rtlsdr` ainda pendente no SpaceGhost/Impossibles. |
| **Parâmetros de aquisição** | `sample_rate_hz`, `center_frequency_hz`, `gain_db`, `datatype`, `iq_encoding`, `pointing`, `utc_start`. Desconhecidos permanecem `null`. | **[Decisão consolidada]** Implementado em `capture/1`. |
| **Referencial astronômico** | Declaração explícita de `TOPO`, `GEO`, `HELIO`, `BARY`, `LSRK` ou `LSRD` e convenção de velocidade. | **[Requisito pendente]** Previsto para Fase F4 (`AstrophysicalCorrection`). |
| **Transformações aplicadas** | Cadeia ordenada de operações derivadas (DSP, calibração, correção Doppler) com biblioteca, versão e parâmetros. | **[Requisito pendente]** Previsto para Fases F4–F5. |
| **Máscaras de qualidade** | Registro de bins mascarados (`is_valid`, DC, bordas, RFI) e alertas (`quality.json`). | **[Decisão consolidada]** Implementado em `analysis/1` e exibido no Impossibles. |
| **Incertezas** | Incerteza instrumental, estatística (resolução/ENBW, ruído) e de transformação de coordenadas. | **[Requisito pendente]** A formalizar em F4–F5. |
| **Integridade dos arquivos** | Publicação atômica (staging + `rename`), verificação de `byte_count` e proteção contra *path traversal* e symlinks. | **[Decisão consolidada]** Implementado nos três repositórios Hydra21. |

## 2. Política de Imutabilidade

1. Dados brutos I/Q (`capture/1`) são **somente leitura após publicação**; reprocessamentos criam novas execuções (`analysis_id` distintos) referenciando o mesmo `session_id` e `recording_data_sha256`.
2. Frequências medidas originais (topocêntricas ou relativas) jamais são sobrescritas por transformações astrofísicas.
3. Sessões sintéticas, replays e capturas físicas carregam rótulo explícito propagado em toda a cadeia até a interface gráfica.

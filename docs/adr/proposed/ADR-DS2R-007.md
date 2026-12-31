# ADR-DS2R-007 — Política de Proveniência e Imutabilidade

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F0 / F1–F5
- **Documentos relacionados:** [DATA_PROVENANCE.md](../../architecture/DATA_PROVENANCE.md), [MASTER_DOCUMENT.md](../../master/MASTER_DOCUMENT.md) (§28)

## Contexto

A reprodutibilidade científica exige que qualquer gráfico, tabela ou velocidade radial apresentada no observatório possa ser auditada de volta aos bytes I/Q originais, à versão exata do software, aos parâmetros de configuração e às transformações aplicadas.

## Proposta

1. Estabelecer imutabilidade absoluta sobre: (a) sessões `capture/1` publicadas, (b) resultados `analysis/1` / `spectrum/v1` importados e (c) frequências originais medidas.
2. Exigir verificação de **SHA-256** e `byte_count` sobre bytes originais em todas as fronteiras de leitura e publicação atômica (staging + `rename`).
3. Registrar obrigatoriamente em toda cadeia derivada: versão de software, hash de configuração (`config_sha256`), origem (`synthetic`, `file_iq`, captura física), parâmetros de aquisição, referencial astronômico, transformações aplicadas, máscaras de qualidade e incertezas.
4. Proibir qualquer reescrita silenciosa de artefatos existentes em reprocessamentos (cada reprocessamento gera novo `analysis_id` ou `correction_id` vinculado ao artefato pai).

## Alternativas Consideradas

- **Alternativa A:** Atualizar espectros e frequências *in-place* no catálogo ao aplicar novas correções ou recalibrações. *Risco:* destrói auditabilidade e impede comparação entre versões de algoritmo.
- **Alternativa B (Proposta):** Modelo *append-only* de derivados imutáveis encadeados por hash SHA-256.

## Consequências e Pendências

- **Positivas:** alinhamento integral com as garantias já implementadas nos três repositórios Hydra21 (`LocalArtifactStore`, `capture/1`, `analysis/1`).
- **Pendências para aprovação:** definir esquema formal de propagação de incertezas e retenção/arquivamento de sessões I/Q volumosas.

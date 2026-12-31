# ADR-DS2R-006 — Modelo de Referencial e Correção Doppler

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F4
- **Documentos relacionados:** [OBSERVATIONAL_REFERENCES.md](../../science/OBSERVATIONAL_REFERENCES.md), [EXTERNAL_PROJECTS.md](../../research/EXTERNAL_PROJECTS.md)

## Contexto

Frequências medidas por um receptor terrestre são topocêntricas e variam com a rotação diurna ($\pm 0{,}465\text{ km/s}$) e o movimento orbital da Terra ($\pm 29{,}78\text{ km/s}$). Implementar astronomia posicional, escalas de tempo (`UTC` → `TDB`) e efemérides planetárias manualmente é altamente propenso a erros sutis.

## Proposta

1. Suportar explicitamente os referenciais `TOPO`, `GEO`, `HELIO`, `BARY` (preferencial moderno) e `LSRK` / `LSRD` (com ápice solar declarado).
2. Utilizar **Astropy** (`SpectralCoord`, `SkyCoord`, `EarthLocation`, `Time`, `radial_velocity_correction`) como motor candidato na camada Python (Fase F4) para cálculos de correção Doppler.
3. Exigir obrigatoriamente `utc_start`, `ObservingSite` e coordenadas celestes do alvo antes de executar qualquer correção; na ausência de qualquer um, bloquear a transformação e preservar o eixo medido original.
4. Garantir operação **100% offline** (efemérides integradas ou empacotadas localmente, sem chamadas de rede em tempo de execução).

## Alternativas Consideradas

- **Alternativa A:** Implementar fórmulas analíticas simplificadas de correção baricêntrica em Java ou Python puro. *Risco:* divergência em segundos bissextos, nutação/precessão e baricentro Terra–Lua.
- **Alternativa B (Proposta):** Delegar a astrometria ao Astropy na camada Python isolada, validando o comportamento offline e a precisão em testes automatizados antes da adoção definitiva.

## Consequências e Pendências

- **Pendências para aprovação:** validar experimentalmente o comportamento offline do Astropy (política de cache IERS/efemérides) e verificar tolerância numérica frente a referências NRAO/CASA.

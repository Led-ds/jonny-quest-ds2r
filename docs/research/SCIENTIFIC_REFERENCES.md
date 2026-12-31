# Referências Científicas e Bibliográficas — Jonny Quest DS²R

> **Estado:** `Draft — Bibliography (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§36)

> **Regra de Integridade Bibliográfica:** Nenhuma referência, DOI ou URL foi inventada. As fontes abaixo distinguem estritamente o que foi **consultado diretamente no workspace** do que compõe a **bibliografia primária recomendada para consulta e verificação técnica** durante a Fase F0 e fases seguintes.

## 1. Documentação Interna Consultada no Workspace (Hydra21)

1. **RA21-DM-001 (v0.1.0, 2026-12-22):** *Radioastronomia Amadora — Hidrogênio 21 cm — Documento Mestre de Projeto e Arquitetura*. Arquivo: `herculoids-capture/docs/Radioastronomia_21cm_Documento_Mestre_v0.1.0.md`.
2. **RA21-CT-001 (v0.1.0, 2026-12-22):** *Herculoids-Capture — Caderno Técnico — Aquisição e preservação de I/Q*. Arquivo: `herculoids-capture/docs/Herculoids-Capture_Caderno_Tecnico_v0.1.0.md`.
3. **RA21-CT-002 (v0.1.0, 2026-12-22):** *SpaceGhost-Spectrum — Caderno Técnico — Processamento e análise espectral*. Arquivo: `spaceGhost-spectrum/docs/SpaceGhost-Spectrum_Caderno_Tecnico_v0.1.0.md`.
4. **RA21-CT-003 (v0.1.0, 2026-12-22):** *Impossibles-Observatory — Caderno Técnico — Painel desktop e histórico de observações*. Arquivo: `impossibles-observatory/docs/Impossibles-Observatory_Caderno_Tecnico_v0.1.0.md`.
5. **Schemas e Contratos Consultados no Workspace:**
   - `herculoids-capture/schemas/manifest.capture-v1.schema.json` (`capture/1`)
   - `spaceGhost-spectrum/schemas/spectrum.v1.schema.json` e `impossibles-observatory/schemas/spectrum-v1.schema.json` (`spectrum/v1`)
   - `spaceGhost-spectrum/docs/analysis_v1_contract.md` e `spaceGhost-spectrum/schemas/analysis.v1.schema.json` (`analysis/1`)
   - `impossibles-observatory/docs/homologation-IO-006.md` e `impossibles-observatory/docs/acceptance-and-backlog.md`

## 2. Bibliografia Primária e Documentação Oficial Recomendada para Investigação

| Referência | Autor / Instituição | Escopo no DS²R | Status de Consulta |
| :--- | :--- | :--- | :--- |
| *Essential Radio Astronomy* | Condon, J. J. & Ransom, S. M. / **NRAO** (National Radio Astronomy Observatory) | Fundamentos de radiometria, temperatura de brilho/sistema, linha de H I 21 cm, linhas moleculares OH, convenções de velocidade e calibração. | Recomendada para consulta direta em F0/F4 |
| *Astropy Documentation* (`astropy.coordinates`, `SpectralCoord`, `SkyCoord`, `Time`, `radial_velocity_correction`) | The Astropy Collaboration | Referenciais `TOPO`/`BARY`/`LSRK`, escalas temporais, correções Doppler e coordenadas espectrais. | Recomendada para investigação prática em F0/F4 |
| *Specutils Documentation* | Astropy / Specutils Developers | Estruturas de dados 1D para espectros com unidades físicas, máscaras e incertezas. | Recomendada para avaliação em F4/F5 |
| *SigMF — Signal Metadata Format Specification* | GNU Radio / SigMF Contributors | Especificação oficial de `.sigmf-data`, `.sigmf-meta` e `.sigmf-collection` (v1.2.0) e extensões de namespace. | Recomendada para auditoria de `capture/1` em F0 |
| *GNU Radio Documentation* | GNU Radio Project | Boas práticas de pipelines I/Q em banda base complexa, janelamento e integração com SigMF. | Recomendada para referência de interoperabilidade |
| *Distance Measures in Cosmology* (1999) | Hogg, D. W. | Definições rigorosas de redshift cosmológico, distâncias em cosmologia FLRW e distinção entre $cz$ e velocidade de recessão. | Recomendada para revisão matemática de F0/F4 |
| *Interferometry and Synthesis in Radio Astronomy* | Thompson, A. R., Moran, J. M. & Swenson, G. W. Jr. | Rigor eletromagnético, ruído térmico, receptor heteródino, calibração e resposta espectral em radioastronomia. | Recomendada para referência técnica de RF/calibração |
| *The Use of Fast Fourier Transform for the Estimation of Power Spectra: A Method Based on Time Averaging Over Short, Modified Periodograms* (1967) | Welch, P. D. (IEEE Transactions on Audio and Electroacoustics) | Fundamento matemático da estimação de PSD por média de periodogramas modificados com sobreposição. | Recomendada para revisão DSP |
| *On the Use of Windows for Harmonic Analysis with the Discrete Fourier Transform* (1978) | Harris, F. J. (Proceedings of the IEEE) | Propriedades de funções de janela (Hann, Blackman, etc.), ENBW, vazamento espectral e perda de recorte (*scalloping loss*). | Recomendada para revisão DSP |
| *CASA Documentation* (Velocity Frames & Doppler Conventions) | NRAO / CASA Team | Padronização de referenciais (`TOPO`, `GEO`, `BARY`, `LSRK`, `LSRD`) e convenções de velocidade (`RADIO`, `OPTICAL`, `TRUE`/`RELATIVISTIC`). | Recomendada para validação cruzada em F4 |

## 3. Pendências Bibliográficas Registradas

- **[Requisito pendente]** Validar na Fase F1 a fonte primária exata (versão e precisão em Hz) para as tabelas de frequências nominais de H I e OH a serem embarcadas no catálogo de `SpectralTransition` (ex.: Splatalogue / Lovas / NIST).

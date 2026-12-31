# Registro de Riscos — Jonny Quest DS²R

> **Estado:** `Draft — Risk Register (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md)

| ID | Categoria | Risco Identificado | Impacto | Mitigação Proposta |
| :--- | :--- | :--- | :---: | :--- |
| `RSK-01` | **Científico / RF** | Confundir interferência terrestre (RFI), harmônicos do oscilador local ou artefatos de clipping com emissão astrofísica de H I ou OH. | Crítico | Exigir os 5 estágios de evidência (`G-SCI-1`..`G-SCI-5`), preservação de alertas (`SEVERE_DIGITAL_CLIPPING`), controles ON/OFF e verificação de deriva Doppler temporal. |
| `RSK-02` | **Matemático** | Soma indevida de redshifts ($z_1 + z_2$) ou mistura silenciosa entre $v_{\text{radio}}$, $v_{\text{optical}}$, $v_{\text{rel}}$ e recessão cosmológica. | Alto | Impor composição multiplicativa $(1+z_{\text{total}})=\prod(1+z_i)$ ([ADR-DS2R-001](../adr/proposed/ADR-DS2R-001.md)), rotulagem obrigatória de convenção/referencial e suíte de testes no regime relativístico. |
| `RSK-03` | **Contratual** | Quebra de compatibilidade ou divergência silenciosa entre os três repositórios Hydra21 (`cf32_le`, `source_kind="rtlsdr"`, `center_frequency_hz=0.0`). | Alto | Manter contratos versionados, não alterar schemas unilateralmente e exigir testes integrados E2E sem mocks no Gate F3. |
| `RSK-04` | **Hardware / Multi-Canal** | Assumir aquisição simultânea quando o hardware só possui 1 receptor físico ou perder amostras USB silenciosamente. | Alto | Exigir contrato `AcquisitionCapability` verificável ([ADR-DS2R-003](../adr/proposed/ADR-DS2R-003.md), [ADR-DS2R-008](../adr/proposed/ADR-DS2R-008.md)) e parada conservadora em *overflow*. |
| `RSK-05` | **Observacional (OH)** | Baixa relação sinal-ruído (SNR) e forte RFI satelital/GNSS na banda `1612–1720 MHz` inviabilizando detecção de OH com equipamento amador simples. | Médio–Alto | Classificar OH explicitamente como `[Item que exige validação experimental]`, sem prometer detecção antes de estudo de orçamento de enlace e testes de campo (F6/F7). |
| `RSK-06` | **Dependências Offline** | Astropy tentar baixar tabelas IERS/efemérides pela internet em ambiente offline. | Médio | Validar operação 100% offline com efemérides embarcadas/empacotadas antes de aprovar [ADR-DS2R-006](../adr/proposed/ADR-DS2R-006.md). |
| `RSK-07` | **Arquitetural** | Duplicação de código de orquestração entre o núcleo proposto do DS²R e o `JobCoordinator` já existente no `impossibles-observatory`. | Médio | Avaliar evolução incremental sobre o núcleo Java já existente vs. módulo dedicado no fechamento de [ADR-DS2R-005](../adr/proposed/ADR-DS2R-005.md). |
| `RSK-08` | **Governança** | Promover propostas (`PROPOSED`) ou resultados sintéticos como se fossem decisões aprovadas ou descobertas reais. | Alto | Taxonomia epistêmica obrigatória, revisão independente pelo Conselho de IAs e aprovação humana explícita em cada gate. |

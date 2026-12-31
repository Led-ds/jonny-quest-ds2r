# Catálogo Proposto de Transições e Perfis Espectrais — F1 (`v0.1.0`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F1-SPECTRAL-TRANSITION-CATALOG` |
| **Versão** | `0.1.1` *(ratificação inicial F1 pós-`DEC-DS2R-009` Alt. B; snapshot `v0.1.0` em [archive/v0.1.0/SPECTRAL_TRANSITION_CATALOG_v0.1.0.md](archive/v0.1.0/SPECTRAL_TRANSITION_CATALOG_v0.1.0.md))* |
| **Data** | `2026-12-31` |
| **Status Epistêmico** | `**[Fato científico estabelecido]**` para valores nominais verificados em literatura/NIST/Splatalogue + `**[Decisão aprovada DS²R — `DEC-DS2R-009` Alt. B]**` para valor canônico único de $\nu_0(\text{H I})$; perfis e condicionantes experimentais permanecem vinculados a F4–F7. |

> **Aviso Científico Obrigatório:** Este catálogo define metadados nominais de referência para software e validação computacional. **Não** comprova capacidade física de detecção de H I ou OH pela estação. A linha de H I depende de homologação futura (F6) e o quarteto OH permanece restrito a estudo de orçamento de enlace (F7 / `DEC-DS2R-011`).

---

## 1. Tabela Ratificada Inicialmente — `SpectralTransition` (`v0.1.1`)

| `transition_id` | Espécie | Transição Quântica | $\nu_0$ Canônico (Hz) | Incerteza $\sigma(\nu_0)$ (Hz) | Fonte Primária Verificada | Prioridade Operacional |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `HI-1420` | H I (Hidrogênio Neutro) | $1\,{}^2\text{S}_{1/2},\ F=1 \to 0$ (hiperfina 21 cm) | **`1420405751.768`** | `0.002` *(1$\sigma$, 2 mHz)* | **Hellwig et al. (1970)**, *IEEE Trans. Instrum. Meas.* IM-19(4), 200–209 (NBS/NIST & Harvard); NIST ASD / Splatalogue | **Primária (F1–F6)** |
| `OH-1612` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=1 \to 2$ (satélite) | `1612231000.0` | `200.0` *(0,0002 MHz)* | NIST Lovas Catalog / Splatalogue / NRAO-CASA | **Estudo futuro (F7)** |
| `OH-1665` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=1 \to 1$ (principal) | `1665401800.0` | `200.0` *(0,0002 MHz)* | NIST Lovas Catalog / Splatalogue / NRAO-CASA | **Estudo futuro (F7)** |
| `OH-1667` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=2 \to 2$ (principal) | `1667359000.0` | `200.0` *(0,0002 MHz)* | NIST Lovas Catalog / Splatalogue / NRAO-CASA | **Estudo futuro (F7)** |
| `OH-1720` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=2 \to 1$ (satélite) | `1720530000.0` | `200.0` *(0,0002 MHz)* | NIST Lovas Catalog / Splatalogue / NRAO-CASA | **Estudo futuro (F7)** |

> **Nota 1 — Conciliação da diferença de `49 Hz` (`AUD-003` / `DEC-DS2R-009` Alt. B):** O valor `1420.4058 MHz` (`1420405800 Hz`) do `RA21-DM-001` corresponde ao arredondamento de 4 casas decimais em MHz de `1420.405751768 MHz` (desvio de `+48,232 Hz`, equivalente a $\approx +10{,}18\text{ m/s}$ na convenção rádio). Em cumprimento à `DEC-DS2R-009` (`Alt. B`), adota-se **`1420405751.768 Hz`** ($\pm 0{,}002\text{ Hz}$) como valor canônico único no DS²R.
> **Nota 2 — Escopo condicionado a F4/F5/F6:** Os `schemas/proposed/*.json` permanecem em revisão até integração com o orçamento incremental de incertezas e covariâncias (F4/F5), validação offline de Astropy/IERS (`DEC-DS2R-006`, F4) e homologação física (`G-F6`, F6). Nenhuma viabilidade prática de OH em bancada está demonstrada.

---

## 2. Tabela Proposta — `SpectralProfile` (`v0.1.0`)

| `profile_id` | `transition_ids` | Referencial Alvo Proposto | Escopo de Uso | Limitações Explícitas |
| :--- | :--- | :--- | :--- | :--- |
| `HI-GALACTIC-DRAFT-V1` | `["HI-1420"]` | `LSRK` *(pendente `DEC-DS2R-006`)* | Referência conceitual para futuro protocolo DSP galáctico (`DEC-DS2R-010`, bandas $\ge 2\text{ MHz}$) e futura campanha H I (F6). | Não substitui `SG-003.2` (regressão de software) e não autoriza detecção física sem `G-F6`. |
| `OH-LBAND-STUDY-V1` | `["OH-1612", "OH-1665", "OH-1667", "OH-1720"]` | `LSRK` *(pendente `DEC-DS2R-006`)* | Estudo documental e de orçamento de enlace (F7 / `DEC-DS2R-011`). | Sem viabilidade instrumental demonstrada; proibido apresentar como alvo operacional em F1–F6. |
| `SYNTHETIC-BASEBAND-REGRESSION-V1` | `[]` *(banda base relativa)* | `TOPOCENTRIC_BASEBAND` | Ensaios sintéticos e replay de regressão (ex.: `hydra21-e2e-002`, `SG-003.2`). | `physical_origin = synthetic`; permanentemente bloqueado de atingir `Validated Result` astronômico (`DEC-DS2R-002` + `DEC-DS2R-003`). |

---

## 3. Integração com o Envelope DAG de Sidecars (`DEC-DS2R-005` Alt. C)

- Todo artefato derivado de `SpectralProfile` ou `AstrophysicalCorrection` em F1+ utiliza o envelope imutável [ds2r-sidecar-envelope.v1.schema.json](../../schemas/proposed/ds2r-sidecar-envelope.v1.schema.json), referenciando `analysis_id` e `analysis_manifest_sha256` sem alterar `analysis/1` e sem hashes autorreferenciais.
- A proveniência ortogonal (`ingestion_modality`, `physical_origin`, `ancestry_sha256` — `DEC-DS2R-002` Alt. B) e a semântica explícita de frequências/nulos (`rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz`, `null_reasons` — `DEC-DS2R-007.A` Alt. A1) são obrigatórias no envelope.

# Catálogo Proposto de Transições e Perfis Espectrais — F1 (`v0.1.0`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F1-SPECTRAL-TRANSITION-CATALOG` |
| **Versão** | `0.1.0` (`Draft — Proposta Contratual F1`) |
| **Data** | `2026-12-31` |
| **Status Epistêmico** | `**[Proposta arquitetural]**` com valores nominais de referência `**[Fato científico estabelecido]**` sujeitos à confirmação da fonte primária em `DEC-DS2R-009`. |

> **Aviso Científico Obrigatório:** Este catálogo define metadados nominais de referência para software e validação computacional. **Não** comprova capacidade física de detecção de H I ou OH pela estação. A linha de H I depende de homologação futura (F6) e o quarteto OH permanece restrito a estudo de orçamento de enlace (F7 / `DEC-DS2R-011`).

---

## 1. Tabela Proposta — `SpectralTransition` (`v0.1.0`)

| `transition_id` | Espécie | Transição Quântica | $\nu_0$ Nominal (Hz) | Incerteza $\sigma(\nu_0)$ (Hz) | Status da Fonte Primária | Prioridade Operacional |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `HI-1420` | H I (Hidrogênio Neutro) | $1\,{}^2\text{S}_{1/2},\ F=1 \to 0$ (hiperfina 21 cm) | `1420405751.768` *(provisório; nota 1)* | `NÃO VERIFICADO` *(pendente consulta direta NIST/Splatalogue em `DEC-DS2R-009`)* | `PENDENTE_DE_VERIFICACAO_PRIMARIA` (NIST / Splatalogue / Hellwig et al. 1970) | **Primária (F1–F6)** |
| `OH-1612` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=1 \to 2$ (satélite) | `1612231000.0` *(nominal aproximado)* | `NÃO VERIFICADO` *(pendente consulta direta NIST/Splatalogue)* | `PENDENTE_DE_VERIFICACAO_PRIMARIA` | **Estudo futuro (F7)** |
| `OH-1665` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=1 \to 1$ (principal) | `1665401800.0` *(nominal aproximado)* | `NÃO VERIFICADO` *(pendente consulta direta NIST/Splatalogue)* | `PENDENTE_DE_VERIFICACAO_PRIMARIA` | **Estudo futuro (F7)** |
| `OH-1667` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=2 \to 2$ (principal) | `1667359000.0` *(nominal aproximado)* | `NÃO VERIFICADO` *(pendente consulta direta NIST/Splatalogue)* | `PENDENTE_DE_VERIFICACAO_PRIMARIA` | **Estudo futuro (F7)** |
| `OH-1720` | OH (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=2 \to 1$ (satélite) | `1720530000.0` *(nominal aproximado)* | `NÃO VERIFICADO` *(pendente consulta direta NIST/Splatalogue)* | `PENDENTE_DE_VERIFICACAO_PRIMARIA` | **Estudo futuro (F7)** |

> **Nota 1 (Divergência `AUD-003` / `DEC-DS2R-009`):** `RA21-DM-001` adotou `1420.4058 MHz` (`1420405800 Hz`), enquanto `MASTER_DOCUMENT.md` citou `1420.405751 MHz` (`49 Hz` / $\approx 10{,}3\text{ m/s}$ de diferença). Nenhum valor é declarado canônico definitivo até deliberação humana de `DEC-DS2R-009` com verificação direta da tabela primária.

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

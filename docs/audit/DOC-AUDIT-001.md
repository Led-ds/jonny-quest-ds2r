# JONNY QUEST DS²R — DOC-AUDIT-001
## Relatório de Auditoria Científica, Arquitetural, Tecnológica e Documental

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `DOC-AUDIT-001` |
| **Data** | `2026-12-30` |
| **Escopo Auditado** | 38 arquivos produzidos na atividade `DOC-INIT-001` em `jonny-quest-ds2r/` + inspeção somente leitura dos contratos dos 3 repositórios Hydra21 |
| **Natureza** | Auditoria técnica independente pré-Conselho de IAs (exclusivamente documental; zero alterações de código ou contratos) |
| **Gate de Aprovação** | **`PASS_WITH_WARNINGS`** *(apta para avaliação pelo Conselho de IAs com ressalvas explícitas; não representa aprovação científica definitiva nem autorização de implementação)* |

---

## 1. Resumo Executivo

A documentação inicial do **Jonny Quest DS²R (`v0.1.0`, `Draft`)** apresenta base científica correta nas equações fundamentais (H I, OH, redshift multiplicativo, convenções de velocidade e referenciais), estrutura completa dos 37 capítulos do `MASTER_DOCUMENT.md`, 140 links relativos íntegros, 7 diagramas Mermaid consistentes e 8 ADRs rigorosamente mantidos no estado `PROPOSED`.

A auditoria independente identificou **9 achados** (**0 `CRITICAL`**, **1 `HIGH`**, **4 `MEDIUM`**, **2 `LOW`**, **2 `INFO`**). O achado mais relevante (`AUD-001`, `HIGH`) decorre do confronto direto entre a documentação proposta e os schemas/validadores reais de `analysis/1`: o `AnalysisPackageReader` (`impossibles-observatory`) opera com `FAIL_ON_UNKNOWN_PROPERTIES = true`, `additionalProperties: false` e constantes fixas (`window_name = "hann_periodic"`, `doppler_correction = "NONE"`, `units = "normalized_iq_power_per_hz"`), o que impede extensões aditivas dentro de `analysis-manifest.json` sem sidecars ou evolução para `analysis/2`. Outros achados `MEDIUM` tratam de: assimetria interna de `center_frequency_hz = 0.0` entre `spectrum/v1` e `analysis/1` (`AUD-002`), formalização de incertezas quantitativas (`AUD-003`), acoplamento relativístico exato na aplicação de `radial_velocity_correction` (`AUD-004`) e inversão de dependência no diagrama de componentes entre o núcleo DS²R e o `JobCoordinator` do `impossibles-observatory` (`AUD-005`).

**Parecer:** **`PASS_WITH_WARNINGS`** — a documentação está apta para submissão ao Conselho de IAs (Claude e Gemini), desde que os achados `AUD-001` a `AUD-005` componham explicitamente a pauta de revisão e sejam endereçados antes do fechamento do Gate F0.

---

## 2. Escopo e Metodologia

- **Documentos examinados integralmente (38 arquivos em `jonny-quest-ds2r/`):**
  - Raiz (3): `README.md`, `AGENTS.md`, `.gitignore`.
  - Mestre (1): `docs/master/MASTER_DOCUMENT.md`.
  - Ciência (5): `SPECTRAL_LINES.md`, `REDSHIFT_AND_DOPPLER.md`, `OBSERVATIONAL_REFERENCES.md`, `RADIOASTRONOMY_FUNDAMENTALS.md`, `SCIENTIFIC_VALIDATION.md`.
  - Arquitetura (6): `SYSTEM_ARCHITECTURE.md`, `DOMAIN_MODEL.md`, `DATA_PROVENANCE.md`, `INTEROPERABILITY.md`, `HARDWARE_INTEGRATION.md`, `MULTI_CHANNEL_ARCHITECTURE.md`.
  - UML (4): `SYSTEM_CONTEXT.md`, `COMPONENT_DIAGRAM.md`, `DOMAIN_CLASS_DIAGRAM.md`, `SEQUENCE_DIAGRAMS.md`.
  - ADRs (9): `docs/adr/README.md` e `ADR-DS2R-001.md` a `ADR-DS2R-008.md`.
  - Planejamento (4): `ROADMAP.md`, `REQUIREMENTS.md`, `VALIDATION_GATES.md`, `RISKS.md`.
  - Pesquisa (3): `EXTERNAL_PROJECTS.md`, `SCIENTIFIC_REFERENCES.md`, `HARDWARE_RESEARCH.md`.
  - Governança (3): `AI_COUNCIL.md`, `DOCUMENT_GOVERNANCE.md`, `DECISION_POLICY.md`.
- **Artefatos de referência inspecionados (somente leitura) nos repositórios Hydra21:**
  - `herculoids-capture/schemas/manifest.capture-v1.schema.json`, `RA21-DM-001`, `RA21-CT-001`.
  - `spaceGhost-spectrum/schemas/spectrum.v1.schema.json`, `schemas/analysis.v1.schema.json`, `src/spaceghost_spectrum/iq_input.py`, `src/spaceghost_spectrum/export.py`, `RA21-CT-002`.
  - `impossibles-observatory/schemas/spectrum-v1.schema.json`, `SpectrumValidator.java`, `AnalysisPackageReader.java`, `AnalysisPackageValidator.java`, `JobCoordinator.java`, `RA21-CT-003`.
- **Metodologia:** verificação automatizada de integridade estrutural/links/capítulos/ADRs + revisão crítica linha a linha contra os schemas e validadores reais do ecossistema Hydra21. Nenhuma divergência foi corrigida silenciosamente.

---

## 3. Resultado da Auditoria Documental

| Critério Auditado | Resultado | Evidência |
| :--- | :---: | :--- |
| Cobertura dos 38 arquivos esperados (sem vazios) | ✅ Conforme | 38/38 arquivos presentes e preenchidos. |
| Consistência entre `README.md`, `AGENTS.md` e `MASTER_DOCUMENT.md` | ⚠️ Ressalva menor (`AUD-006`) | Alinhados em escopo, identidade e princípios; pequena divergência tipográfica nos marcadores epistêmicos (`[DECISÃO CONSOLIDADA]` em `AGENTS.md` vs. `**[Decisão consolidada]**` em `DOCUMENT_GOVERNANCE.md` e `MASTER_DOCUMENT.md`). |
| Integridade dos 37 capítulos do `MASTER_DOCUMENT.md` | ✅ Conforme | Capítulos `1` a `37` presentes em sequência exata e sem omissões. |
| Referências cruzadas e links internos | ✅ Conforme | 140 links Markdown relativos verificados; **0 links quebrados**. |
| Consistência terminológica | ⚠️ Ressalva menor (`AUD-007`) | `MULTI_CHANNEL_ARCHITECTURE.md` arredonda OH para `1667.4 MHz` enquanto os demais documentos usam `1667.359 MHz`; `DOMAIN_CLASS_DIAGRAM.md` não modela enum explícito para os 6 estados de canal. |
| Coerência entre requisitos, roadmap, riscos e gates | ✅ Conforme | Fases `F0–F7`, requisitos `RF/RNF`, riscos `RSK-01..08` e gates `G-F0..G-F6` / `G-SCI-1..5` são mutuamente consistentes. |
| Correspondência entre UML e arquitetura | ⚠️ Ressalva (`AUD-005`) | 7 diagramas Mermaid válidos; porém `COMPONENT_DIAGRAM.md` mostra `DS2R_CORE` chamando `IO_JOB` dentro do `impossibles-observatory` (inversão de dependência a resolver em F0). |
| Correspondência entre ADRs e status | ✅ Conforme | 8/8 ADRs em `docs/adr/proposed/` com status `PROPOSED`; nenhuma decisão proposta apresentada como aprovada. |

---

## 4. Resultado da Auditoria Científica

### 4.1 Verificação de Fundamentos Físicos e Matemáticos

- **Fatos científicos estabelecidos (validados na documentação):**
  - Frequência nominal de repouso de H I (`1420.405751 MHz`; arredondada para `1420.4058 MHz` em `RA21-DM-001`) e do quarteto OH (`1612.231`, `1665.402`, `1667.359`, `1720.530 MHz`) corretamente enquadradas como valores nominais sujeitos a tabela primária versionada na Fase F1.
  - Definição de redshift $\nu_{\text{obs}} = \nu_0 / (1 + z)$ e composição multiplicativa $1 + z_{\text{total}} = \prod_i (1 + z_i)$ corretas e rigorosamente separadas de somas lineares.
  - Convenções de velocidade radial $v_{\text{radio}} = c(\nu_0 - \nu)/\nu_0$, $v_{\text{optical}} = c(\nu_0 - \nu)/\nu$ e $v_{\text{rel}} = c(\nu_0^2 - \nu^2)/(\nu_0^2 + \nu^2)$ matematicamente corretas, com distinção explícita frente à velocidade de recessão cosmológica ($v_{\text{rec}} = H(t)D_p$).
  - Referenciais `TOPO`, `GEO`, `HELIO`, `BARY` e `LSRK`/`LSRD` corretamente diferenciados, incluindo a obrigatoriedade de `utc_start`, `ObservingSite` e `SkyCoord` para qualquer correção Doppler.
  - Regra DSP de média espectral em potência linear antes da conversão para dB, separação entre espaçamento de bins e ENBW, e distinção rigorosa entre detecção instrumental (`Signal Detected`) e identificação/interpretação astronômica (`Spectral Line Identified` → `Validated Result`).

### 4.2 Lacunas Científicas Identificadas

1. **Precisão numérica e propagação de incertezas (`AUD-003` — `MEDIUM`):** embora citadas como requisitos pendentes, faltam equações ou critérios mínimos das contribuições de incerteza (resolução de bin $\Delta f$, estabilidade de relógio em PPM, SNR do centróide, incerteza temporal $\sigma_t$ e erro de apontamento), bem como a unificação da precisão de $\nu_0(\text{H I})$ entre `1420.4058 MHz` (`RA21-DM-001`) e `1420.405751 MHz` (diferença de `49 Hz` $\approx 10{,}3\text{ m/s}$).
2. **Acoplamento relativístico na correção Doppler do observatório (`AUD-004` — `MEDIUM`):** `OBSERVATIONAL_REFERENCES.md` cita `SkyCoord.radial_velocity_correction`, mas não explicita que a aplicação dessa velocidade $v_{\text{obs}}$ sobre um espectro deve operar via fator relativístico $(1 + z_{\text{obs}}) = \sqrt{(1+\beta)/(1-\beta)}$ (ou `SpectralCoord` diretamente) e nunca por adição linear a $v_{\text{radio}}$ ou $v_{\text{optical}}$.

### 4.3 Avaliação da Expansão para Linhas OH (`1612–1720 MHz`)

- **Fato estabelecido:** as quatro frequências nominais de OH pertencem à banda L próxima a H I (`1420.4 MHz`), compartilhando parte da arquitetura de software e DSP.
- **Hipótese científica:** o pipeline DS²R multi-perfil pode analisar transições OH com parâmetros de resolução mais finos (sub-kHz para masers).
- **Proposta de implementação:** inclusão de OH no catálogo `SpectralTransition` (Fase F1) e modos multi-canal alternado/simultâneo (Fase F2).
- **Aspectos que exigem validação experimental:** emissão térmica de OH é substancialmente mais fraca que H I e a faixa `1612–1720 MHz` sofre maior pressão de RFI satelital/GNSS; a viabilidade prática em estação amadora de pequena abertura permanece não comprovada até ensaios de orçamento de enlace e campo (Fases F6/F7). A documentação enquadrou corretamente essa limitação.

---

## 5. Resultado da Auditoria Arquitetural

### 5.1 Avaliação das 9 Dimensões Arquiteturais

1. **Fronteiras de responsabilidade:** bem definidas entre aquisição (`herculoids-capture`), DSP (`spaceGhost-spectrum`), coordenação científica (DS²R) e visualização (`impossibles-observatory`).
2. **Orquestração e gerenciamento de tarefas:** ponto de atenção crítico (`AUD-005`) na fronteira entre o núcleo DS²R e o `JobCoordinator` existente no `impossibles-observatory`.
3. **Contratos de integração:** respeitados sem alteração, porém com incompatibilidade documental em relação à rigidez de `analysis/1` (`AUD-001`).
4. **Independência tecnológica:** preservada pelo desacoplamento via contratos de arquivos/diretórios e execução de processos sem shell.
5. **Proveniência e rastreabilidade:** sólido (`SHA-256`, `byte_count`, `config_sha256`, versão de software, separação de origem/modalidade).
6. **Imutabilidade das observações originais:** garantida como invariante central em todos os documentos.
7. **Processamento multicanal:** separação exemplar entre canal lógico (`ObservationChannel`) e capacidade física (`AcquisitionCapability`), bloqueando alegação falsa de simultaneidade.
8. **Operação offline:** exigida de ponta a ponta; risco `RSK-06` (tabelas IERS do Astropy) adequadamente identificado.
9. **Evolução independente dos repositórios:** viável, desde que a relação de dependência entre o núcleo DS²R e o `impossibles-observatory` seja invertida em relação ao que sugere `COMPONENT_DIAGRAM.md`.

### 5.2 Análise da Fronteira: Núcleo DS²R vs. `JobCoordinator` (`impossibles-observatory`)

Atualmente, `JobCoordinator` (`impossibles-observatory/src/main/java/com/hydra21/observatory/application/JobCoordinator.java`):
- É um componente interno da aplicação desktop JavaFX, acoplado diretamente a `SqliteProcessJobRepository`, `CatalogService`, `PropertiesModuleConfigStore` e `LocalProcessAdapter`.
- Impõe bloqueio estrito de **1 job por vez** (`activeExecutionGuard`).
- Invoca especificamente `herculoids-capture replay/verify` e `spaceghost-spectrum analyze-scientific`.

No diagrama [COMPONENT_DIAGRAM.md](../uml/COMPONENT_DIAGRAM.md), `MCHAN` (dentro de `DS2R_CORE`) chama `IO_JOB` (dentro de `impossibles-observatory`). Isso configura uma **inversão de dependência arquitetural**: a camada de coordenação científica superior não deve depender de um componente interno da aplicação desktop.

**Recomendação arquitetural fundamentada (`AUD-005`, sem alterar código):**
- **Direção correta de dependência:** `impossibles-observatory` (UI desktop) **depende de** um núcleo de coordenação reutilizável (`ds2r-core`, biblioteca Java 21+ sem JavaFX), e **não** o contrário.
- **Caminho evolutivo recomendado para F0/F2:** extrair/definir contratos de orquestração (`ProcessRunnerPort`, `SessionCoordinator`, `CapabilityValidator`) no núcleo DS²R, permitindo que o `impossibles-observatory` atue como adaptador de apresentação e persistência desktop que consome esse núcleo (e evolua o limite de 1 job por vez somente quando `AcquisitionCapability` justificar concorrência controlada).

---

## 6. Resultado da Auditoria de Interoperabilidade

Análise detalhada das três divergências conhecidas + o novo achado sobre a rigidez de `analysis/1`, cruzando `capture/1`, `spectrum/v1` e `analysis/1`:

### 6.1 Divergência 1 — `datatype = "cf32_le"` no `spaceGhost-spectrum`

- **Origem:** `herculoids-capture` (`v0.7.0`, `ADR-0008`, `manifest.capture-v1.schema.json`) adicionou `cf32_le` (`8 B/amostra`, IEEE-754 little-endian), mas `spaceGhost-spectrum/src/spaceghost_spectrum/iq_input.py:248` valida estritamente `manifest["datatype"] != "cu8"`.
- **Contratos envolvidos:** `capture/1` (produtor aceita `cu8` e `cf32_le`) → `spaceGhost-spectrum` (consumidor aceita apenas `cu8`, impactando tanto `spectrum/v1` quanto `analysis/1`).
- **Impacto:** bloqueia o uso de qualquer captura ou fixture em ponto flutuante (`cf32_le`), indispensável para futuros SDRs 12–16 bits (Fase F6).
- **Alternativas:** (A) implementar decodificador streaming `<f4` em `iq_input.py` (recomendada); (B) manter restrição a `cu8` e converter externamente (perde resolução dinâmica).
- **Quebra de compatibilidade:** nenhuma quebra retroativa para sessões `cu8`; evolução puramente aditiva no consumidor Python.
- **Exigência formal:** ADR dedicado no `spaceGhost-spectrum` (ou extensão de `ADR-DS2R-002` + `ADR-DS2R-008`), sem alteração de `capture/1`.

### 6.2 Divergência 2 — `source_kind = "rtlsdr"` no `spaceGhost-spectrum` e `impossibles-observatory`

- **Origem:** `herculoids-capture` (`v0.7.0`, `ADR-0009`) inclui `"rtlsdr"` em `manifest.capture-v1.schema.json`. Em contrapartida:
  - `spaceGhost-spectrum/src/spaceghost_spectrum/iq_input.py:44` fixa `SUPPORTED_SOURCE_KINDS = frozenset({"file_iq"})`.
  - `spaceGhost-spectrum/schemas/analysis.v1.schema.json:55` restringe `provenance.ingestion_modality` a `["file_iq", "synthetic"]` e `provenance.scientific_origin` a `["synthetic", "file_iq"]`.
  - `impossibles-observatory/schemas/spectrum-v1.schema.json` e `SourceKind.java` aceitam apenas `"synthetic"` e `"file_iq"`.
- **Impacto:** **bloqueante para qualquer captura física RTL-SDR** (`herculoids-capture acquire`), impedindo a passagem de sessões reais pelo SpaceGhost e pelo Impossibles.
- **Alternativas:** (A) manter `scientific_origin` separado de `ingestion_modality` (adicionando `"rtlsdr"` / `"sdr_capture"` em `ingestion_modality` e `"physical_capture"` ou `"observed_uncalibrated"` em `scientific_origin` de `analysis/1`, sem presumir confirmação astronômica); (B) mapear `"rtlsdr"` para `"file_iq"` (não recomendada — perde proveniência).
- **Quebra de compatibilidade:** altera enum de schema em `analysis/1` e `spectrum/v1`; consumidores antigos rejeitariam novos valores.
- **Exigência formal:** exige **ADR conjunto** (`ADR-DS2R-002` / ratificação de `analysis/1` ou `analysis/2`) coordenado entre os três repositórios antes da Fase F6.

### 6.3 Divergência 3 — `center_frequency_hz = 0.0` no `impossibles-observatory`

- **Origem e comportamento real (achado `AUD-002`):**
  - `herculoids-capture` (`capture/1`): `"minimum": 0` (aceita `0.0`).
  - `spaceGhost-spectrum` (`iq_input.py:216` e `analysis.v1.schema.json:166`): aceita `>= 0.0`; `spectrum.v1.schema.json` não restringe mínimo.
  - `impossibles-observatory` em **`spectrum/v1`** (`spectrum-v1.schema.json:66` e `SpectrumValidator.java:132`): exige `exclusiveMinimum: 0` (`center <= 0.0` lança `SpectrumValidationException`).
  - `impossibles-observatory` em **`analysis/1`** (`AnalysisPackageValidator.java:164`): exige `center < 0.0` rejeitado — portanto **aceita `0.0`**!
- **Impacto:** erro tardio em `spectrum/v1` se uma sessão for gravada com `--center-freq 0`, além de inconsistência interna entre `spectrum/v1` e `analysis/1` no próprio Impossibles.
- **Alternativas:** (A) padronizar `exclusiveMinimum: 0` (ou `null` para banda base sem RF) em `capture/1`, `spectrum/v1` e `analysis/1` (fisicamente mais limpa); (B) relaxar `SpectrumValidator.java` para `>= 0` (menos rigorosa semanticamente).
- **Quebra de compatibilidade:** mínima (frequência de RF física é sempre $> 0\text{ Hz}$; banda base usa `null`).
- **Exigência formal:** harmonização contratual via `ADR-DS2R-002` antes da ratificação final.

### 6.4 Rigidez Estrutural de `analysis/1` frente às Extensões DS²R (`AUD-001` — `HIGH`)

- **Origem:** `analysis.v1.schema.json` define `additionalProperties: false` em todos os objetos e constantes fixas (`window_name: "hann_periodic"`, `estimator_version: "psd_bilateral_exp/v1"`, `units: "normalized_iq_power_per_hz"`, `doppler_correction: "NONE"`). O `AnalysisPackageReader.java:86` reforça `FAIL_ON_UNKNOWN_PROPERTIES = true` e `AnalysisPackageValidator.java` valida cada constante por igualdade estrita.
- **Impacto:** contradiz a sugestão de `ADR-DS2R-002` e `MASTER_DOCUMENT.md` §21/§27 de adicionar campos/janelas/transformações de forma "aditiva" dentro de `analysis/1`. Qualquer extensão direta dentro de `analysis-manifest.json` quebrará o `impossibles-observatory` v0.6.0.
- **Alternativas:** (A) manter `analysis/1` congelado para o pipeline atual e publicar extensões DS²R (`AstrophysicalCorrection`, `SpectralProfile`, calibração) como **artefatos irmãos versionados** (sidecars imutáveis referenciando `analysis_id` + `manifest_sha256`); (B) versionar formalmente `analysis/2` na Fase F3/F4.
- **Exigência formal:** exige atualização explícita em `ADR-DS2R-002` e `INTEROPERABILITY.md` antes do fechamento de F0.

---

## 7. Resultado da Auditoria Tecnológica (Reavaliação de `ADR-DS2R-005`)

| Dimensão | C++20/23 (`herculoids-capture`) | Python (`spaceGhost-spectrum` + Astrofísica) | Java 21+ (`impossibles-observatory` + Núcleo DS²R proposto) |
| :--- | :--- | :--- | :--- |
| **Concorrência** | Excelente para streaming determinístico em tempo real, filas limitadas (`bounded queue`) e locks POSIX (`flock`). | Limitada pelo GIL em CPU puro (contornada por NumPy/SciPy vetorizados em C e processos isolados). | Madura (`ExecutorService`, `Virtual Threads` em Java 21, `ProcessBuilder`, `CompletableFuture`, isolamento de UI JavaFX). |
| **Integração entre processos** | CLI enxuta com `--json` e exit codes estruturados (0, 1, 2, 3, 4, 130). | CLI estruturada em `analyze-scientific` (pendente padronizar `analyze-iq`, que ainda expõe traceback bruto). | `ProcessBuilder` sem shell + drenagem assíncrona + cancelamento cooperativo + reconciliação por PID já provados em `IO-005/006`. |
| **Comunicação e contratos** | `nlohmann/json` + OpenSSL SHA-256/512; excelente para validação de contrato `capture/1`. | `jsonschema`/validadores Python nativos; ideal para prototipação e validação científica. | Jackson tipado (`records`) + validação de domínio pura; excelente segurança de contrato em tempo de compilação. |
| **Desempenho** | Máximo desempenho de I/O e memória controlada para captura contínua I/Q. | Adequado para DSP vetorizado (NumPy/SciPy) e transformações Astropy offline. | Excelente para catálogo SQLite, indexação, histórico paginado e coordenação de sessões. |
| **Bibliotecas científicas** | Menor ergonomia para astrometria e efemérides de alto nível. | **Insubstituível** no ecossistema aberto (NumPy, SciPy, Astropy, Specutils). | Ecossistema astronômico limitado; **não** deve reimplementar DSP nem efemérides. |
| **Integração futura com SDR** | **Única camada adequada** (`librtlsdr`, futuros drivers C/C++ sem overhead de GC). | Inadequada como camada primária de captura em tempo real. | Inadequada para drivers USB/SDR diretos. |
| **Manutenção e operação offline** | Binário nativo autocontido (`CMake` presets + sanitizers). | Requer gestão de `.venv` e validação explícita de dados offline do Astropy (`RSK-06`). | Empacotável offline via `jpackage` (já validado em Linux `x86_64` no `IO-006`). |

**Recomendação fundamentada (mantendo `ADR-DS2R-005` como `PROPOSED`):** a divisão poliglota proposta em `ADR-DS2R-005` (C++20 aquisição, Python DSP/Astropy, Java 21+ núcleo de coordenação + JavaFX observatório) é **tecnicamente sólida e minimiza duplicação**, desde que o núcleo de coordenação Java seja desenhado como **módulo de domínio/aplicação independente de JavaFX** consumido pelo `impossibles-observatory` (resolvendo `AUD-005`), evitando criar dois orquestradores concorrentes.

---

## 8. Matriz de Achados

| ID | Severidade | Documento e Seção | Descrição | Evidência | Impacto | Recomendação | Ação Formal |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `AUD-001` | **HIGH** | `ADR-DS2R-002` (§Proposta), `INTEROPERABILITY.md` (§2), `MASTER_DOCUMENT.md` (§21, §27) | Premissa de extensões "aditivas" dentro de `analysis/1` colide com `additionalProperties: false`, `FAIL_ON_UNKNOWN_PROPERTIES=true` e constantes fixas (`hann_periodic`, `doppler_correction="NONE"`, `normalized_iq_power_per_hz`). | `analysis.v1.schema.json`, `AnalysisPackageReader.java:86`, `AnalysisPackageValidator.java:18-22`. | Qualquer novo campo, janela ou correção Doppler em `analysis-manifest.json` quebrará o consumidor Java atual. | Esclarecer que extensões DS²R serão **artefatos sidecar versionados** (referenciando `analysis_id` + `manifest_sha256`) ou exigirão `analysis/2`. | Atualizar `ADR-DS2R-002` e `INTEROPERABILITY.md` |
| `AUD-002` | **MEDIUM** | `INTEROPERABILITY.md` (§3), `MASTER_DOCUMENT.md` (§26) | Documentação afirma que o Impossibles rejeita `center_frequency_hz = 0.0`, sem distinguir que `spectrum/v1` rejeita (`<= 0`) enquanto `analysis/1` aceita (`>= 0`). | `SpectrumValidator.java:132` (`<= 0.0`) vs. `AnalysisPackageValidator.java:164` (`< 0.0`). | Diagnóstico incompleto da divergência contratual entre os dois contratos do próprio Impossibles. | Registrar a assimetria exata entre `spectrum/v1` e `analysis/1` e propor convergência para `> 0` ou `null`. | Alteração documental + `ADR-DS2R-002` |
| `AUD-003` | **MEDIUM** | `MASTER_DOCUMENT.md` (§8, §28–§29), `SPECTRAL_LINES.md`, `DATA_PROVENANCE.md` | Propagação de incertezas citada apenas qualitativamente; pequena diferença de precisão em $\nu_0(\text{H I})$ (`1420.4058` vs `1420.405751 MHz`, `49 Hz` $\approx 10{,}3\text{ m/s}$). | `RA21-DM-001` §3.1 vs. `MASTER_DOCUMENT.md` §8; ausência de modelo mínimo de fontes de incerteza. | Risco de heterogeneidade de referência em velocidade radial e ausência de orçamento de erro em F4/F5. | Definir na revisão de F0 a lista mínima de fontes de incerteza ($\Delta f$, PPM, SNR, $\sigma_t$, apontamento) e fixar precisão nominal única para H I. | Alteração documental + pauta do Conselho |
| `AUD-004` | **MEDIUM** | `REDSHIFT_AND_DOPPLER.md`, `OBSERVATIONAL_REFERENCES.md`, `ADR-DS2R-001`, `ADR-DS2R-006` | Não explicita que a correção `radial_velocity_correction` do observatório deve ser composta via fator relativístico $(1+z_{\text{obs}})=\sqrt{(1+\beta)/(1-\beta)}$ (ou `SpectralCoord`), nunca somada linearmente a $v_{\text{radio}}$/$v_{\text{optical}}$. | `OBSERVATIONAL_REFERENCES.md` §4 e `ADR-DS2R-001` §Proposta. | Risco de implementação futura somar `radial_velocity_correction` diretamente sobre $v_{\text{radio}}$. | Explicitar a regra de composição relativística entre correção do observatório e velocidade da fonte em `REDSHIFT_AND_DOPPLER.md` e `ADR-DS2R-006`. | Alteração documental + `ADR-DS2R-006` |
| `AUD-005` | **MEDIUM** | `docs/uml/COMPONENT_DIAGRAM.md`, `SYSTEM_ARCHITECTURE.md`, `ADR-DS2R-005` | `COMPONENT_DIAGRAM.md` mostra `DS2R_CORE (MCHAN)` acionando `IO_JOB (JobCoordinator)` dentro do `impossibles-observatory`, invertendo a direção de dependência. | `COMPONENT_DIAGRAM.md` (`MCHAN --> IO_JOB`); `JobCoordinator.java` acoplado a SQLite/CatalogService e limitado a 1 job. | Acoplamento circular ou duplicação de orquestrador entre DS²R e Impossibles. | Definir que o `impossibles-observatory` consome um módulo `ds2r-core` independente de JavaFX (ou evolui `JobCoordinator` para módulo compartilhado). | Atualizar `COMPONENT_DIAGRAM.md` e `ADR-DS2R-005` |
| `AUD-006` | **LOW** | `AGENTS.md` (§2), `DOCUMENT_GOVERNANCE.md` (§2), `MASTER_DOCUMENT.md` | Formatação inconsistente dos marcadores epistêmicos (caixa alta em `AGENTS.md` vs. capitalização de frase nos demais). | `AGENTS.md`: `` `[EXIGE VALIDAÇÃO EXPERIMENTAL]` `` vs. `MASTER_DOCUMENT.md`: `**[Item que exige validação experimental]**`. | Ruído menor em futuras verificações automatizadas de governança. | Padronizar a grafia exata dos 6 marcadores em `AGENTS.md` e `DOCUMENT_GOVERNANCE.md`. | Alteração documental simples |
| `AUD-007` | **LOW** | `DOMAIN_CLASS_DIAGRAM.md`, `MULTI_CHANNEL_ARCHITECTURE.md` | `DOMAIN_CLASS_DIAGRAM.md` usa `+String channelState` sem enumerar os 6 estados; `MULTI_CHANNEL_ARCHITECTURE.md` arredonda OH para `1667.4 MHz`. | `DOMAIN_CLASS_DIAGRAM.md` vs. `DOMAIN_MODEL.md`; `MULTI_CHANNEL_ARCHITECTURE.md` §2 (`1667.4 MHz`). | Pequena perda de precisão terminológica entre texto e diagrama. | Adicionar enum `ChannelState` ao diagrama de classes e usar `1667.359 MHz` em `MULTI_CHANNEL_ARCHITECTURE.md`. | Alteração documental simples |
| `AUD-008` | **INFO** | Workspace `Hydra21/` | Coexistência de diretório vazio `jonny-quest-ds²r` (Unicode) ao lado de `jonny-quest-ds2r` (ASCII). | Listagem do workspace `Hydra21/`. | Risco operacional baixo de confusão de pasta pelo operador. | Usuário pode remover manualmente a pasta vazia `jonny-quest-ds²r`. | Nenhuma alteração documental exigida |
| `AUD-009` | **INFO** | `impossibles-observatory/AGENTS.md` *(repositório irmão, somente leitura)* | `AGENTS.md` do repositório irmão ainda lista restrições de `IO-001` ("sem SQLite") apesar do código estar em `v0.6.0` (`IO-006`). | Leitura comparativa entre `AGENTS.md` e `docs/acceptance-and-backlog.md` do Impossibles. | Nenhuma no DS²R; pode confundir agentes futuros atuando no Impossibles. | Registrar para futura manutenção no repositório `impossibles-observatory` (fora deste escopo). | Nenhuma ação neste repositório |

---

## 9. Recomendações Priorizadas

1. **Prioridade 1 (Antes de fechar Gate F0 — `AUD-001`):** Revisar `ADR-DS2R-002` e `INTEROPERABILITY.md` para adotar explicitamente o padrão de **artefatos sidecar versionados** (ou planejar `analysis/2`) frente à rigidez de `analysis/1` (`additionalProperties: false` + `FAIL_ON_UNKNOWN_PROPERTIES=true`).
2. **Prioridade 2 (Antes de fechar Gate F0 — `AUD-005`):** Corrigir a direção de dependência em `COMPONENT_DIAGRAM.md` e detalhar em `ADR-DS2R-005` a fronteira entre `ds2r-core` (biblioteca Java pura) e `impossibles-observatory` (`JobCoordinator` / JavaFX).
3. **Prioridade 3 (Para pauta científica do Conselho — `AUD-003`, `AUD-004`):** Explicitar a composição relativística na aplicação de `radial_velocity_correction` e definir o orçamento mínimo de fontes de incerteza + precisão única de $\nu_0(\text{H I})$.
4. **Prioridade 4 (Harmonização contratual — `AUD-002` + divergências E2E):** Documentar a assimetria `spectrum/v1` vs. `analysis/1` para `center_frequency_hz = 0.0` e planejar no Gate F3/F6 a harmonização coordenada de `cf32_le` e `source_kind="rtlsdr"`.
5. **Prioridade 5 (Polimento documental — `AUD-006`, `AUD-007`):** Padronizar marcadores epistêmicos, adicionar `ChannelState` ao UML e uniformizar `1667.359 MHz`.

---

## 10. Pendências para o Conselho de IAs (Claude e Gemini)

Submeter o `MASTER_DOCUMENT.md` v0.1.0, os 8 ADRs propostos e este relatório `DOC-AUDIT-001.md` com foco explícito nos seguintes quesitos:

1. **Interoperabilidade (`AUD-001`, `ADR-DS2R-002`):** Extensões DS²R (`AstrophysicalCorrection`, `SpectralProfile`, calibração) devem viver como artefatos sidecar versionados sobre `analysis/1` ou justificar `analysis/2`?
2. **Arquitetura (`AUD-005`, `ADR-DS2R-005`):** Qual o modelo ideal de empacotamento entre o núcleo Java proposto do DS²R e o `impossibles-observatory` (multi-módulo Maven compartilhado vs. biblioteca externa consumida pelo observatório)?
3. **Física e Astrometria (`AUD-003`, `AUD-004`, `ADR-DS2R-001`, `ADR-DS2R-006`):** Validar a estratégia de composição relativística com `Astropy.SpectralCoord`, política de operação offline de efemérides IERS e orçamento mínimo de incertezas.
4. **Viabilidade Observacional de OH (`SPECTRAL_LINES.md`, `RSK-05`):** Avaliar critérios mínimos de abertura/sensibilidade/RFI para que OH (`1612–1720 MHz`) permaneça realista em radioastronomia amadora.
5. **Gates Científicos (`ADR-DS2R-004`):** Avaliar suficiência dos critérios de `G-SCI-3` a `G-SCI-5` (especialmente testes ON/OFF e verificação de deriva Doppler diurna/anual).

---

## 11. Parecer Final

### Estado do Gate: **`PASS_WITH_WARNINGS`**

A documentação criada em `DOC-INIT-001` está estruturalmente íntegra, cientificamente honesta, sem decisões propostas mascaradas como aprovadas e **apta para encaminhamento ao Conselho de IAs (Claude e Gemini)** acompanhada deste relatório de auditoria (`DOC-AUDIT-001.md`).

> **Ressalva Obrigatória:** Este parecer **`PASS_WITH_WARNINGS`** refere-se exclusivamente à prontidão documental para revisão pelo Conselho de IAs; **não** constitui aprovação científica definitiva, **não** aprova nenhum ADR proposto e **não** autoriza o início de implementação de código.

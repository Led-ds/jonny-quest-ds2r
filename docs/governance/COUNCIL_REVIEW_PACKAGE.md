# JONNY QUEST DS²R — Pacote de Revisão Independente do Conselho de IAs (`COUNCIL-PREP-003`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-PREP-003` |
| **Versão do Pacote** | `0.1.2` |
| **Documento Anterior** | `COUNCIL-PREP-002 v0.1.1` *(base inicial: `COUNCIL-PREP-001 v0.1.0`)* |
| **Data** | `2026-12-30` |
| **Destinatários** | Conselho de IAs — **Claude** e **Gemini** (revisão independente em paralelo com o mesmo conjunto congelado de 13 arquivos) |
| **Gate de Entrada** | `DOC-AUDIT-001` = **`PASS_WITH_WARNINGS`** |
| **Estado Decisório** | **NENHUMA DECISÃO ESTÁ APROVADA** *(todos os 8 ADRs permanecem em `PROPOSED`; fase F0 exclusivamente documental; implementação NÃO autorizada)* |

> **AVISO OBRIGATÓRIO DE GOVERNANÇA:** Este pacote submete propostas científicas e arquiteturais em estado de rascunho (`Draft` / `PROPOSED`) para auditoria crítica independente. **Nenhuma decisão técnica, tecnológica, contratual ou científica aqui descrita está aprovada**, nenhuma capacidade física de hardware está presumida e nenhuma implementação de código está autorizada. Os pareceres do Conselho (`PARECER FAVORÁVEL`, `PARECER FAVORÁVEL COM RESSALVAS` ou `REVISÃO NECESSÁRIA`) **não** aprovam ADRs, contratos ou implementação; toda decisão final pertence exclusivamente ao responsável humano ([DECISION_POLICY.md](DECISION_POLICY.md)).

---

## 1. Contexto Geral

O **Jonny Quest DS²R (*Deep Space Spectral Research*)**, repositório `jonny-quest-ds2r`, é a evolução científica e arquitetural do ecossistema **Hydra21** voltada à radioastronomia amadora e à investigação de múltiplas assinaturas espectrais de origem astrofísica.

Enquanto o **Hydra21** preserva integralmente sua missão dedicada à linha de 21 cm do hidrogênio neutro (H I) e os contratos existentes dos seus três repositórios validados em integração ponta a ponta offline (`E2E-001`, `E2E-002`, `IO-006`), o **DS²R** propõe uma camada superior de coordenação científica para:

- Catálogo versionado de linhas e perfis espectrais (`SpectralTransition`, `SpectralProfile`);
- Arquitetura multi-canal rigorosa (distinguindo canais lógicos de receptores físicos reais via `AcquisitionCapability`);
- Transformações astrofísicas rastreáveis (composição multiplicativa de fatores de redshift, referenciais astronômicos e correção Doppler preservando sempre a frequência medida original);
- Governança de proveniência, imutabilidade e máquina de estados de evidência científica.

---

## 2. Objetivos Científicos

1. **Linha base H I (21 cm):** consolidar a observação passiva da transição hiperfina do hidrogênio neutro ($\nu_0 \approx 1420.405751\text{ MHz}$; arredondada para `1420.4058 MHz` no `RA21-DM-001`), mantendo separação rigorosa entre detecção instrumental e confirmação astrofísica.
2. **Expansão proposta para OH em banda L:** avaliar a inclusão das quatro transições do radical hidroxila (`1612.231`, `1665.402`, `1667.359`, `1720.530 MHz`), distinguindo explicitamente **viabilidade teórica**, **viabilidade instrumental** e **detecção experimental demonstrada** (a estação atual **não** possui detecção de OH comprovada).
3. **Rigor matemático de redshift, referenciais e velocidades:** exigir distinção clara entre redshift cosmológico, deslocamento Doppler, deslocamento gravitacional (quando pertinente), correções entre referenciais astronômicos (`TOPO`, `GEO`, `HELIO`, `BARY`, `LSRK`/`LSRD`) e convenções de velocidade (`radio`, `optical`, `relativistic`), sem somar velocidades indiscriminadamente.
4. **Progressão auditável de evidências:** estruturar uma máquina de estados formal (`Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`) preservando `NO_CANDIDATE` e `INCONCLUSIVE` sem ajuste retroativo de critérios.

---

## 3. Arquitetura Atual do Ecossistema (Quatro Projetos)

### 3.1 Estado Verificado dos Repositórios

| Projeto | Linguagem / Stack | Versão no Código | Tag Git Local | Tag Remota | GitHub Release (Remota) | Classificação Local | Testes Executados Localmente | Responsabilidade Central |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :---: | :--- |
| **`herculoids-capture`** | C++20 (`CMake`, `OpenSSL`, `nlohmann/json`) | `0.7.0` (`CMakeLists.txt`) | `v0.7.0` (`f95cdde` → `596983e`) | `NÃO VERIFICADO` *(ambiente offline)* | `NÃO VERIFICADO` *(ambiente offline; contexto informado: `v0.7.0` em preparação para publicação; `origin`: `https://github.com/Led-ds/herculoids-capture.git`)* | Pré-release técnica offline (`RELEASE_v0.7.0.md`, `HERCULOIDS_ENABLE_RTLSDR=OFF`) | `63/63` (CTest) | Aquisição I/Q, replay, segmentação SigMF 1.2.0, SHA-256/512, adaptador RTL-SDR opcional |
| **`spaceGhost-spectrum`** | Python 3 (`NumPy`, `SciPy`, `Matplotlib`) | `0.1.0` (`pyproject.toml`) | `v0.1.0` (`4d7117a` → `5e36231`) | `NÃO VERIFICADO` *(ambiente offline)* | `NÃO VERIFICADO` *(ambiente offline; contexto informado: pré-release técnica `v0.1.0` publicada; `origin`: `https://github.com/Led-ds/spaceghost-spectrum-Python.git`)* | Preparação de pré-release técnica (`CHANGELOG.md` `0.1.0-rel-prep`) | `95/95` (pytest) | Leitura streaming `capture/1`, PSD bilateral linear, avaliação de qualidade e detecção determinística |
| **`impossibles-observatory`** | Java 21 / JavaFX 21 / SQLite / Jackson | `0.6.0` (`pom.xml`) | `v0.6.0` (`fa7c828` → `a985c7c`) | `NÃO VERIFICADO` *(ambiente offline)* | `NÃO VERIFICADO` *(ambiente offline; contexto informado: pré-release técnica `v0.6.0` publicada; `origin`: `https://github.com/Led-ds/impossibles-observatory.git`)* | Pré-release técnica (`v0.6.0-notes.md`) | `70/70` (Maven + JavaFX sob Xvfb) | Catálogo SQLite, histórico paginado, comparação lado a lado, `JobCoordinator` e visualização desktop |
| **`jonny-quest-ds2r`** | Poliglota *(decisão em aberto em `ADR-DS2R-005`)* | `0.1.0` (documental) | *Sem tag* | `Não aplicável` | `Não aplicável` | `Draft` documental (Fase F0) | `Não aplicável` (somente auditoria documental) | Coordenação científica, perfis espectrais, multi-canal, transformações astrofísicas e gates |

> **Nota sobre verificação remota de releases:** neste ambiente de auditoria offline, não há acesso de rede ao GitHub para consultar tags remotas ou páginas de GitHub Releases. Conforme política de rigor documental, tag local, tag remota e GitHub Release são mantidas estritamente separadas e o estado remoto permanece registrado como **`NÃO VERIFICADO`** até conferência direta com acesso à rede.

### 3.2 Separação entre Contratos, Formatos de Amostras, Modalidades e Fontes

| Categoria | Itens Implementados e Validados | Itens Propostos / Em Governança (Não Aprovados) |
| :--- | :--- | :--- |
| **Contratos de dados (`capture/1`, `spectrum/v1`)** | `capture/1` (SigMF 1.2.0 + `manifest.json`, vigente no `herculoids-capture` e consumido em `cu8`+`file_iq` pelo `spaceGhost-spectrum`); `spectrum/v1` (provisório harmonizado entre SpaceGhost e Impossibles). | Extensões DS²R (sidecars versionados vs. `analysis/2`, em aberto em `AUD-001`). |
| **Contrato científico `analysis/1`** | **Estado de implementação:** implementado e validado no contexto de `IO-006`, conforme evidências documentais disponíveis (`impossibles-observatory/docs/homologation-IO-006.md`). | **Estado de governança:** ratificação formal conjunta do contrato ainda pendente (não declarada concluída). |
| **Formatos de amostras** | `cu8` (inteiros 8 bits por componente I/Q, 2 B/amostra — suportado em Herculoids e SpaceGhost); `cf32_le` (float32 IEEE-754 little-endian por componente, 8 B/amostra — suportado apenas no Herculoids). | Suporte a `cf32_le` no `spaceGhost-spectrum` (pendente). |
| **Modalidades de ingestão** | `file_iq` (replay de arquivo I/Q local); `synthetic` (geração sintética controlada em SpaceGhost). | `rtlsdr` / captura física em `spaceGhost-spectrum` e `impossibles-observatory` (atualmente suportado apenas em `herculoids-capture` sob `HERCULOIDS_ENABLE_RTLSDR=OFF` por padrão, sem homologação física). |
| **Tipos de fonte de aquisição** | `FileIqSampleSource` (replay de arquivo); gerador sintético (`SG-001`/`SG-003.2`); `FakeRtlSdrDriver` (testes offline). | Fontes físicas SDR homologadas (RTL-SDR e futuros receptores multi-bit/multi-canal na Fase F6, sujeitas a `AcquisitionCapability`). |

---

## 4. Estado Documental e Congelamento do Conjunto de Submissão

### 4.1 Regras de Congelamento e Paridade de Envio ao Conselho

- **Conjunto mínimo obrigatório e congelado (13 arquivos):** esta rodada de revisão (`COUNCIL-PREP-003`, pacote `v0.1.2`) é composta **exatamente pelos 13 arquivos** listados no Manifesto de Submissão da Seção 4.2, incluindo este próprio pacote (`COUNCIL_REVIEW_PACKAGE.md`).
- **Paridade estrita:** Claude e Gemini devem receber **exatamente os mesmos 13 arquivos, com conteúdo idêntico** (verificado pelos hashes SHA-256).
- **Exclusão explícita de documentos complementares nesta rodada:** os demais documentos do repositório (`docs/science/*`, `docs/architecture/*`, `docs/uml/*`, `docs/planning/*`, `docs/research/*`, `docs/governance/DOCUMENT_GOVERNANCE.md`) **permanecem fora desta rodada de revisão**. Qualquer inclusão futura de documento complementar exige atualização formal do manifesto abaixo e envio idêntico aos dois conselheiros.
- **Natureza dos links relativos:** os links relativos presentes neste arquivo servem exclusivamente como **referências de navegação dentro da árvore do repositório `jonny-quest-ds2r/`**, não substituindo o anexo integral dos 13 arquivos congelados.

### 4.2 Manifesto Explícito de Submissão *(Conjunto Congelado — 13 Arquivos)*

- **Identificador da rodada:** `COUNCIL-PREP-003`
- **Versão do pacote:** `0.1.2`
- **Quantidade de arquivos:** `13`
- **Estado do conjunto:** **CONGELADO** *(representa exatamente o conjunto documental reproduzível autorizado para inspeção humana final e envio simultâneo a Claude e Gemini; nenhuma inclusão ad hoc permitida)*

| # | Nome | Caminho Relativo (a partir da raiz `jonny-quest-ds2r/`) | Status | Tamanho | SHA-256 Completo (64 hex) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| 1 | [COUNCIL_REVIEW_PACKAGE.md](COUNCIL_REVIEW_PACKAGE.md) | `docs/governance/COUNCIL_REVIEW_PACKAGE.md` | `Draft (v0.1.2)` | *Calculado após gravação* | `N/A — hash autorreferencial (verificado externamente via sha256sum sobre o arquivo final publicado)` |
| 2 | [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) | `docs/master/MASTER_DOCUMENT.md` | `Draft (v0.1.0)` | `30.504 B` | `a78395efdadb24ca1701dd0ed4651afd1c539e0f4e5fa7e7d9253e5770fea35e` |
| 3 | [DOC-AUDIT-001.md](../audit/DOC-AUDIT-001.md) | `docs/audit/DOC-AUDIT-001.md` | `PASS_WITH_WARNINGS` | `30.086 B` | `69bee07c6cc56e662fdb40804474018fdf4bf8de9904a95f5c13f2eb6a463bd4` |
| 4 | [ADR-DS2R-001.md](../adr/proposed/ADR-DS2R-001.md) | `docs/adr/proposed/ADR-DS2R-001.md` | `PROPOSED` | `2.116 B` | `31c09bc1b2d8c4f4434daabf377c08bc14ab2351444640d1e8414efec7533746` |
| 5 | [ADR-DS2R-002.md](../adr/proposed/ADR-DS2R-002.md) | `docs/adr/proposed/ADR-DS2R-002.md` | `PROPOSED` | `2.071 B` | `3a5631a0c99d77dc462a67738e1eca561243fcda19627d6b9252dcac3554da15` |
| 6 | [ADR-DS2R-003.md](../adr/proposed/ADR-DS2R-003.md) | `docs/adr/proposed/ADR-DS2R-003.md` | `PROPOSED` | `2.023 B` | `32af25792d592661f95c776de5b4a003fea15ee83b4badb95d8f7c5c4de0fd83` |
| 7 | [ADR-DS2R-004.md](../adr/proposed/ADR-DS2R-004.md) | `docs/adr/proposed/ADR-DS2R-004.md` | `PROPOSED` | `1.817 B` | `ec78b157dcb71d384538b7f221452614155abe6bd7db5e3ed5c12fd9d59d22c3` |
| 8 | [ADR-DS2R-005.md](../adr/proposed/ADR-DS2R-005.md) | `docs/adr/proposed/ADR-DS2R-005.md` | `PROPOSED` | `2.879 B` | `06628aa8296ef2120f4a8644fc18cb3038765b78d6ccf613c6fb2e86a417e250` |
| 9 | [ADR-DS2R-006.md](../adr/proposed/ADR-DS2R-006.md) | `docs/adr/proposed/ADR-DS2R-006.md` | `PROPOSED` | `2.027 B` | `f7447a1efa3f1bec8fe0a01333a3ff61bc867a96a24bd1685d4c122702f0980a` |
| 10 | [ADR-DS2R-007.md](../adr/proposed/ADR-DS2R-007.md) | `docs/adr/proposed/ADR-DS2R-007.md` | `PROPOSED` | `2.071 B` | `8480ffe8c82bfcc4de7a141d3ad1719973a9b487c133c46e9bf87f2dadd7dbb0` |
| 11 | [ADR-DS2R-008.md](../adr/proposed/ADR-DS2R-008.md) | `docs/adr/proposed/ADR-DS2R-008.md` | `PROPOSED` | `2.156 B` | `81e5efc121604113fc6735738bd4bb0128c04afbd8a380f7d74b2b8a29e3be8e` |
| 12 | [AI_COUNCIL.md](AI_COUNCIL.md) | `docs/governance/AI_COUNCIL.md` | `Draft (v0.1.0)` | `3.829 B` | `cf9d6b0575c3fe331f985009e49aef556e9216af502aa6f984ffb5898fa676c9` |
| 13 | [DECISION_POLICY.md](DECISION_POLICY.md) | `docs/governance/DECISION_POLICY.md` | `Draft (v0.1.0)` | `2.172 B` | `0d8915247a463efd1238191b4c48499dd1c39e9f728e9b391ecc611208943119` |

---

## 5. Achados da Auditoria (`DOC-AUDIT-001`)

A auditoria independente concluiu com **`PASS_WITH_WARNINGS`** e **9 achados** (0 `CRITICAL`, 1 `HIGH`, 4 `MEDIUM`, 2 `LOW`, 2 `INFO`):

| ID | Severidade | Síntese do Achado |
| :--- | :---: | :--- |
| **`AUD-001`** | **HIGH** | `analysis/1` impõe `additionalProperties: false`, `FAIL_ON_UNKNOWN_PROPERTIES=true` (`AnalysisPackageReader.java:86`) e constantes fixas (`hann_periodic`, `doppler_correction="NONE"`, `normalized_iq_power_per_hz`), impedindo extensões aditivas dentro de `analysis-manifest.json` sem sidecars versionados ou `analysis/2`. |
| **`AUD-002`** | **MEDIUM** | Assimetria interna não documentada no `impossibles-observatory`: `spectrum/v1` rejeita `center_frequency_hz = 0.0` (`<= 0`), enquanto `analysis/1` (`AnalysisPackageValidator.java:164`) aceita (`>= 0`), assim como `herculoids-capture` e `spaceGhost-spectrum`. |
| **`AUD-003`** | **MEDIUM** | Falta formulação de orçamento quantitativo de incertezas e uniformização da precisão nominal de $\nu_0(\text{H I})$ (`1420.4058 MHz` em `RA21-DM-001` vs. `1420.405751 MHz` no DS²R — diferença de `49 Hz` $\approx 10{,}3\text{ m/s}$). |
| **`AUD-004`** | **MEDIUM** | Falta aprofundar a composição relativística de fatores de redshift, suas condições de validade e a integração exata com `SkyCoord.radial_velocity_correction` / `SpectralCoord` e dados auxiliares IERS offline. |
| **`AUD-005`** | **MEDIUM** | Inversão de dependência em `COMPONENT_DIAGRAM.md`: `DS2R_CORE (MCHAN)` aparece chamando `IO_JOB (JobCoordinator)` dentro da aplicação desktop `impossibles-observatory`. |
| **`AUD-006`** | **LOW** | Inconsistência tipográfica menor nos marcadores epistêmicos entre `AGENTS.md` e `DOCUMENT_GOVERNANCE.md`/`MASTER_DOCUMENT.md`. |
| **`AUD-007`** | **LOW** | `DOMAIN_CLASS_DIAGRAM.md` usa `+String channelState` sem `enum ChannelState`; `MULTI_CHANNEL_ARCHITECTURE.md` arredonda OH para `1667.4 MHz` em vez de `1667.359 MHz`. |
| **`AUD-008`** | **INFO** | Diretório vazio legado `jonny-quest-ds²r` (Unicode) coexistindo com `jonny-quest-ds2r` (ASCII). |
| **`AUD-009`** | **INFO** | `impossibles-observatory/AGENTS.md` (repositório irmão) ainda lista restrições de `IO-001` apesar do código estar em `v0.6.0`. |

---

## 6. Questões Científicas Prioritárias

### 6.1 Formatos de Amostras versus Resolução Física do ADC

É tecnicamente inadequado associar `cu8` diretamente a "receptores de 8 bits" ou `cf32_le` a "receptores de 12–16 bits". Os conselheiros devem operar sob a distinção rigorosa abaixo:

| Conceito | Significado |
| :--- | :--- |
| **Resolução nominal do ADC** | Número nominal de bits do conversor analógico-digital |
| **ENOB** | Número efetivo de bits (*Effective Number of Bits*) considerando ruído e distorção reais do conversor |
| **`cu8`** | Representação complexa de amostras inteiras de 8 bits por componente ($I, Q$) |
| **`cf32_le`** | Representação complexa em ponto flutuante IEEE-754 de 32 bits little-endian por componente ($I, Q$) |
| **Faixa dinâmica** | Faixa de amplitudes representável/utilizável antes de saturação ou piso de ruído |
| **Ruído de quantização** | Ruído introduzido pela discretização das amplitudes |
| **Clipping** | Saturação ou truncamento da amplitude no ADC ou na representação numérica |

**Invariante fundamental:** converter amostras para `cf32_le` **não** aumenta a resolução física do ADC nem recupera informação perdida na aquisição.

### 6.2 `AUD-003` — Orçamento de Incertezas e Precisão Metrológica

Solicita-se proposta fundamentada de orçamento de incertezas considerando, quando aplicável: resolução espectral, largura de banda equivalente de ruído (ENBW), estabilidade do oscilador em PPM, incerteza da frequência de referência ($\nu_0$), SNR, estimativa da posição da linha, incerteza da época UTC, erro de apontamento, temperatura de sistema ($T_{\text{sys}}$) e calibração instrumental.

Os conselheiros devem distinguir explicitamente **resolução**, **precisão**, **exatidão**, **repetibilidade**, **estabilidade** e **incerteza de medição**, analisar possíveis **correlações entre fontes de incerteza** e explicitar as condições sob as quais a combinação por soma quadrática é válida (não assumir independência estatística sem justificativa), fornecendo unidades, equações, hipóteses e referências verificáveis.

### 6.3 `AUD-004` — Composição Relativística, Referenciais e Operação Offline

Preserva-se a proposta de composição multiplicativa dos fatores de redshift:

$$1 + z_{\text{total}} = \prod_i (1 + z_i)$$

Os conselheiros devem distinguir explicitamente: **redshift cosmológico**, **deslocamento Doppler**, **deslocamento gravitacional** (quando pertinente), **correções entre referenciais astronômicos** e **convenções de velocidade** (rádio, óptica e relativística), avaliando as hipóteses e condições de validade (geometria e referenciais sucessivos) dessa composição — sem tratá-la como regra universal para somar velocidades.

Deve-se analisar: `SkyCoord.radial_velocity_correction`, `SpectralCoord`, convenções de sinal, preservação da frequência topocêntrica original frente à frequência transformada, referenciais de origem e destino, dependência de dados auxiliares IERS, estratégia de operação offline e versionamento/rastreabilidade desses dados auxiliares (sem presumir garantias offline ou precisões não demonstradas). Toda transformação proposta deve preservar a frequência medida original e registrar parâmetros, versões de bibliotecas e dados auxiliares utilizados.

### 6.4 Máquina de Estados Científica e Gates (`ADR-DS2R-004`)

Avaliar uma máquina de estados formal para a progressão:

`Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`

Deve-se especificar e criticar: estados permitidos, transições permitidas, critérios de entrada/saída, evidências obrigatórias, condições de bloqueio, possibilidade de revisão, histórico imutável e tratamento explícito de `NO_CANDIDATE` e `INCONCLUSIVE`. Distinguir rigorosamente **dados sintéticos**, **dados de replay**, **testes instrumentais** e **observações astronômicas reais**, avaliando riscos de **RFI**, **clipping**, **saturação**, **interferências persistentes**, **artefatos instrumentais**, **falsos positivos**, **identificação incorreta de linhas** e **promoção indevida de evidências sintéticas**. Os conselheiros devem propor critérios mensuráveis e indicar quais dependem de experimentos futuros (sem inventar limiares numéricos sem fundamentação).

### 6.5 Viabilidade Observacional das Linhas OH (`1612.231`, `1665.402`, `1667.359`, `1720.530 MHz`)

Avaliar a viabilidade observacional das quatro transições de OH distinguindo **viabilidade teórica**, **viabilidade instrumental** e **detecção experimental demonstrada**, com base em: temperatura de sistema, figura de ruído, ganho do front-end, largura de banda, tempo de integração, polarizações, eficiência da antena, área efetiva, perdas da cadeia RF, estabilidade de frequência, ambiente de RFI e sensibilidade prevista pela equação do radiômetro, propondo pré-requisitos experimentais objetivos para o Gate G-F6.

---

## 7. Questões Arquiteturais Prioritárias

### 7.1 `AUD-001` — Sidecars Versionados versus `analysis/2` *(Questão Aberta)*

Nenhuma alternativa está pré-selecionada. Solicita-se comparação técnica fundamentada entre:

- **Alternativa A — Sidecars versionados** (exemplos ilustrativos: `astrophysics.v1.json`, `profile.v1.json`): avaliar vínculo com `analysis_id`, vínculo com o hash do manifesto, integridade criptográfica, versionamento independente, descoberta e indexação dos artefatos, evolução de schemas, risco de fragmentação, compatibilidade retroativa, validação e recuperação de pacotes incompletos.
- **Alternativa B — Novo contrato `analysis/2`**: avaliar compatibilidade, migração, versionamento major, impacto nos consumidores, manutenção de versões anteriores, risco de duplicação de metadados e interoperabilidade.
- **Requisito específico de auditoria:** analisar explicitamente o **problema de hash autorreferencial** e como evitar ciclos na cadeia de integridade criptográfica em ambas as alternativas.

### 7.2 `AUD-002` — Semântica de Frequência Central e Significado de `null` *(Questão Aberta)*

Não assumir que zero é sempre inválido em todos os domínios nem adotar `exclusiveMinimum: 0` como regra universal sem análise semântica e de compatibilidade dos contratos existentes (`capture/1`, `spectrum/v1`, `analysis/1`). Distinguir:

- Frequência absoluta de RF;
- Frequência central ou referência de banda base;
- Frequência do oscilador local (LO), quando aplicável;
- Frequência central do espectro digital.

Avaliar a conveniência de separar semanticamente os campos — por exemplo, `rf_center_frequency_hz`, `baseband_center_frequency_hz` e `lo_frequency_hz` *(nomes propostos apenas para avaliação, não decisões aprovadas)* — bem como definir com rigor a semântica de `null` (`desconhecido`, `não aplicável`, `não informado`, `não disponível`), sem alterar os schemas atuais.

### 7.3 `AUD-005` — Fronteira entre `ds2r-core` e `Impossibles-Observatory` *(Questão Aberta)*

Não presumir que Java 21+ seja a decisão final e não propor duplicação de responsabilidades sem justificativa explícita. Avaliar: núcleo independente de JavaFX, responsabilidade de coordenação científica, responsabilidade do `JobCoordinator`, catálogo SQLite, persistência, interfaces e contratos, dependências entre módulos, execução independente da aplicação desktop, modos alternado e simultâneo, concorrência e isolamento de sessões. Comparar se `ds2r-core` deve ser **biblioteca Java independente**, **serviço externo** ou **outra arquitetura**.

---

## 8. Perguntas Individualizadas para Cada Conselheiro

> **Instrução comum obrigatória:** Avalie este pacote de forma **independente** usando **exclusivamente o conjunto congelado de 13 arquivos** definido no Manifesto da Seção 4.2 (os documentos complementares permanecem fora desta rodada). Em toda resposta, **diferencie explicitamente**: **(1) Fatos estabelecidos**, **(2) Hipóteses**, **(3) Recomendações**, **(4) Decisões propostas (não aprovadas)**, **(5) Bloqueios**, **(6) Pontos que exigem experimentos** e **(7) Divergências entre fontes**. Forneça **referências verificáveis** (título, autores, publicação, ano, DOI, URL oficial e seção/página quando aplicável). **É estritamente proibido inventar referências.**

### 8.1 Perguntas Específicas para **Claude**

1. **Contratos e Cadeia de Integridade (`AUD-001`, `ADR-DS2R-002`):** Compare **Alternativa A (sidecars versionados)** versus **Alternativa B (`analysis/2`)** cobrindo todos os critérios da Seção 7.1 — incluindo descoberta/indexação, recuperação de pacotes incompletos, risco de fragmentação e a solução formal para evitar **hashes autorreferenciais e ciclos** na cadeia de integridade.
2. **Fronteira `ds2r-core` vs. `Impossibles-Observatory` (`AUD-005`, `ADR-DS2R-005`):** Avalie sem pressupor Java 21+ como decisão final se `ds2r-core` deve ser biblioteca Java independente, serviço externo ou outra arquitetura. Como delimitar responsabilidades frente ao `JobCoordinator`, ao catálogo SQLite e à persistência sem duplicar orquestração nem inverter dependências, garantindo execução independente da UI JavaFX, isolamento de sessões e suporte futuro aos modos alternado e simultâneo (`ADR-DS2R-003`)?
3. **Semântica de Frequência Central e `source_kind` (`AUD-002`):** Analise a distinção entre frequência absoluta de RF, banda base, LO e espectro digital (avaliando a proposta de campos separados `rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz`), os significados de `null` (`desconhecido`, `não aplicável`, `não informado`, `não disponível`) e o impacto de compatibilidade nos schemas atuais sem impor `exclusiveMinimum: 0` indistintamente.
4. **Máquina de Estados Científica e Governança (`ADR-DS2R-004`, `ADR-DS2R-007`):** Proponha e critique a máquina de estados formal dos 5 estágios científicos (Seção 6.4), definindo transições, bloqueios, revisão, histórico imutável e tratamento de `NO_CANDIDATE`/`INCONCLUSIVE`, distinguindo dados sintéticos, replay, testes instrumentais e observações reais frente a RFI, clipping, saturação e promoção indevida.

### 8.2 Perguntas Específicas para **Gemini**

1. **Composição Relativística, Referenciais e Astropy Offline (`AUD-004`, `ADR-DS2R-001`, `ADR-DS2R-006`):** Distinga redshift cosmológico, deslocamento Doppler, deslocamento gravitacional (quando pertinente), correções entre referenciais e convenções de velocidade (`radio`, `optical`, `relativistic`). Avalie as condições de validade (geometria e referenciais) de $1 + z_{\text{total}} = \prod(1 + z_i)$ e analise `SkyCoord.radial_velocity_correction`, `SpectralCoord`, convenções de sinal, preservação da frequência topocêntrica original, dependência de dados auxiliares IERS, estratégia offline e rastreabilidade/versionamento dos dados auxiliares (sem presumir garantias não demonstradas).
2. **Orçamento de Incertezas e Metrologia Espectral (`AUD-003`):** Elabore uma proposta de orçamento de incertezas (resolução espectral, ENBW, PPM do oscilador, incerteza de $\nu_0$, SNR, posição da linha, época UTC, apontamento, $T_{\text{sys}}$ e calibração instrumental), distinguindo resolução, precisão, exatidão, repetibilidade, estabilidade e incerteza de medição, e analisando correlações entre fontes e condições de validade da soma quadrática (com equações, unidades, hipóteses e referências verificáveis).
3. **Arquiteturas de Aquisição, ADC/ENOB, Formatos e Viabilidade de OH (`AUD-003`, `ADR-DS2R-008`):** Respeitando a tabela da Seção 6.1 (sem equiparar formato de armazenamento à resolução física do ADC), avalie arquiteturas de aquisição com diferentes resoluções nominais/ENOB, formatos (`cu8`, `cf32_le`), faixa dinâmica, ruído de quantização e clipping para detecção de sinais fracos. Em seguida, avalie a viabilidade observacional das 4 linhas OH (`1612.231`, `1665.402`, `1667.359`, `1720.530 MHz`) com base nos parâmetros da Seção 6.5 (equação do radiômetro, $T_{\text{sys}}$, figura de ruído, ganho, polarizações, área efetiva/eficiência, perdas RF, estabilidade e RFI), distinguindo viabilidade teórica, instrumental e detecção demonstrada, e proponha pré-requisitos objetivos para o Gate G-F6.
4. **Arquitetura Poliglota, Contratos e Interoperabilidade (`AUD-001`, `AUD-005`, `ADR-DS2R-005`):** Avalie criticamente a arquitetura poliglota proposta (sem assumir Java 21+ como decisão fechada), comparando sidecars versionados vs. `analysis/2` sob a ótica de interoperabilidade com SigMF, Astropy e Specutils, integridade criptográfica sem ciclos e ausência de gargalos no processamento multi-canal.

---

## 9. Formato Esperado dos Pareceres e Critérios do Gate F0

### 9.1 Estrutura Obrigatória do Parecer

Cada conselheiro (`Claude` e `Gemini`) deverá entregar parecer independente contendo:

1. **Identificação e veredito do parecer:** conselheiro, data, versão do pacote (`COUNCIL-PREP-003 v0.1.2`) e exatamente um dos três vereditos:
   - **`PARECER FAVORÁVEL`**
   - **`PARECER FAVORÁVEL COM RESSALVAS`**
   - **`REVISÃO NECESSÁRIA`**
   *(Nota de governança: esta nomenclatura substitui `APROVADO` no contexto deste pacote para deixar inequívoco que o Conselho emite parecer consultivo e **não** aprova ADRs, contratos ou implementação; a harmonização textual de `AI_COUNCIL.md` permanece registrada para revisão humana posterior.)*
2. **Avaliação nas 9 dimensões obrigatórias** ([AI_COUNCIL.md](AI_COUNCIL.md)): correção científica, correção matemática, arquitetura, engenharia de RF, DSP, interoperabilidade, testabilidade, proveniência e viabilidade observacional.
3. **Posicionamento fundamentado** sobre `AUD-001` a `AUD-005`, máquina de estados científica, orçamento de incertezas, viabilidade de OH e respostas às perguntas individualizadas da Seção 8, distinguindo explicitamente: fatos estabelecidos, hipóteses, recomendações, decisões propostas, bloqueios, pontos que exigem experimentos e divergências entre fontes.
4. **Tabela rastreável de apontamentos:**
   `| ID (AIC-2026-XXX) | Dimensão | Documento / Seção | Severidade (Crítica/Alta/Média/Baixa) | Classificação (Fato/Hipótese/Recomendação/Decisão Proposta/Bloqueio) | Descrição e Justificativa | Referência Verificável |`
5. **Lista de referências verificáveis** contendo, quando aplicável: título, autores, publicação, ano, DOI, URL oficial e seção ou página que sustenta a afirmação.

### 9.2 Critérios de Entrada e Saída do Gate F0 *(Propostos — Gate F0 Pendente e Nenhuma Decisão Aprovada)*

- **Critérios de entrada do Gate F0 (separados por dimensão):**
  - **Integridade documental:** hashes SHA-256 verificados para os 12 documentos de referência e hash externo verificável do pacote `v0.1.2`. *(A mera presença de hashes não declara revisão de conteúdo concluída.)*
  - **Revisão de conteúdo:** auditoria técnica `DOC-AUDIT-001` (`PASS_WITH_WARNINGS`) e revisões corretivas `COUNCIL-PREP-002` / `COUNCIL-PREP-003` concluídas; **inspeção humana final antes do envio ainda pendente**.
  - **Prontidão para submissão:** conjunto congelado de 13 arquivos definido e reproduzível no Manifesto da Seção 4.2.
- **Critérios de saída do Gate F0 (pendentes de conclusão):** inspeção humana final do pacote `v0.1.2`; envio simultâneo dos 13 arquivos congelados e recebimento dos pareceres independentes de Claude e Gemini; consolidação humana de convergências e divergências; resolução de todos os bloqueios críticos/altos (incluindo `AUD-001` a `AUD-005`); aprovação formal humana do `MASTER_DOCUMENT.md` v1.0.0 e decisão formal sobre os ADRs estruturais (`PROPOSED` → `ACCEPTED`/`REJECTED`). **O Gate F0 continua pendente de conclusão e nenhuma decisão está aprovada.**

---

## 10. Diretriz para o Futuro Documento Científico-Técnico Mestre

Registra-se a intenção futura de produzir, **somente após a conclusão das revisões do Conselho de IAs e das aprovações humanas formais**, um documento científico-técnico mestre com profundidade e rigor comparáveis aos de um artigo científico, contemplando:

- Fundamentação física e fundamentação matemática;
- Metodologia científica e arquitetura de software e hardware;
- Modelos de processamento e exemplos completos reproduzíveis;
- Equações e unidades explícitas;
- Orçamento formal de incertezas;
- Diagramas técnicos, UML, fluxogramas e gráficos espectrais;
- Resultados experimentais documentados (distinguindo sintético, replay e físico);
- Limitações explícitas, referências bibliográficas verificáveis e apêndices técnicos.

> **Restrição Explícita:** O registro desta intenção **não** autoriza a redação final desse documento nem qualquer implementação de código nesta atividade.

---

## 11. Restrições e Governança

- **Nenhuma decisão aprovada:** todos os 8 ADRs permanecem `PROPOSED`; nenhum parecer do Conselho aprova automaticamente ADRs, contratos ou implementação.
- **Imutabilidade dos projetos Hydra21:** `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory` permanecem integralmente preservados e inalterados.
- **Sem implementação:** nenhum código, teste executável, dependência, commit, tag ou release está autorizado nesta fase.
- **Autoridade final humana:** toda decisão definitiva e transição de fase pertence exclusivamente ao responsável humano ([DECISION_POLICY.md](DECISION_POLICY.md)).

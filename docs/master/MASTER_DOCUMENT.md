# Jonny Quest DS²R — Deep Space Spectral Research
## Documento Mestre Científico e Arquitetural (`MASTER_DOCUMENT.md`)

| Controle | Valor |
| :--- | :--- |
| **Projeto** | Jonny Quest DS²R — Deep Space Spectral Research |
| **Repositório** | `jonny-quest-ds2r` |
| **Versão** | `0.1.1` *(snapshot `0.1.0` congelado para `COUNCIL-PREP-003 v0.1.2` preservado em [archive/v0.1.0/MASTER_DOCUMENT.md](archive/v0.1.0/MASTER_DOCUMENT.md))* |
| **Estado** | `Draft — Scientific and Architectural Proposal` |
| **Data** | `2026-12-31` |
| **Responsável** | Alex Soares (`asoares`) |
| **Base Histórica** | Ecossistema Hydra21 (`RA21-DM-001`, `RA21-CT-001`, `RA21-CT-002`, `RA21-CT-003`) |

> **Nota Epistêmica Obrigatória:** Este documento é uma proposta científica e arquitetural em estágio de rascunho (`Draft`). Nenhuma capacidade física de hardware é presumida sem evidência experimental, nenhuma detecção sintética representa descoberta astronômica e nenhum ADR proposto neste documento constitui decisão aprovada. Toda afirmação estrutural está qualificada segundo a taxonomia definida em [DOCUMENT_GOVERNANCE.md](../governance/DOCUMENT_GOVERNANCE.md): **Linha de base Hydra21**, **Fato científico estabelecido**, **Decisão aprovada DS²R** *(somente após deliberação humana formal)*, **Proposta arquitetural**, **Hipótese científica**, **Requisito pendente**, **Restrição conhecida** ou **Item que exige validação experimental**.

---

## 1. Identidade, Visão e Propósito

- **[Proposta arquitetural]** **Nome:** Jonny Quest DS²R (*Deep Space Spectral Research*); repositório `jonny-quest-ds2r`.
- **[Proposta arquitetural]** **Visão:** estabelecer uma plataforma científica, modular e auditável de investigação espectral em radioastronomia amadora, capaz de coordenar múltiplos perfis espectrais (iniciando por H I e OH), múltiplos canais lógicos e físicos (condicionados a evidência de hardware), transformações astrofísicas rastreáveis e preservação rigorosa de proveniência.
- **[Proposta arquitetural]** **Princípios estruturantes:** ciência antes da implementação; separação estrita entre aquisição, processamento, interpretação e visualização; imutabilidade dos dados brutos; reprodutibilidade integral; compatibilidade com os três repositórios do Hydra21.

## 2. Contexto Histórico do Hydra21

- **[Linha de base Hydra21]** O ecossistema **Hydra21** nasceu sob o Documento Mestre `RA21-DM-001` (`v0.1.0`) e os cadernos técnicos `RA21-CT-001` (`herculoids-capture`), `RA21-CT-002` (`spaceGhost-spectrum`) e `RA21-CT-003` (`impossibles-observatory`), com foco na observação passiva da linha de 21 cm do hidrogênio neutro (H I).
- **[Linha de base Hydra21]** Os três projetos evoluíram para versões funcionais independentes e já validadas em integração ponta a ponta offline (`E2E-001`, `E2E-002`, `IO-006`):
  - `herculoids-capture` (`v0.7.0`, C++20, 9 ADRs): replay e captura I/Q em `capture/1` (SigMF 1.2.0 multissegmento, `cu8` e `cf32_le`, SHA-256/SHA-512, adaptador RTL-SDR opcional).
  - `spaceGhost-spectrum` (`v0.1.0`, Python, 10 ADRs): DSP em streaming, PSD bilateral, avaliação de qualidade, detecção determinística e exportação `spectrum/v1` (provisório) e `analysis/1` (proposto).
  - `impossibles-observatory` (`v0.6.0`, Java 21 / JavaFX / SQLite, 8 ADRs): catálogo local, histórico paginado, comparação lado a lado, orquestração de processos (`JobCoordinator`) e visualização desktop.

## 3. Evolução Científica Proposta

- **[Proposta arquitetural]** O **Jonny Quest DS²R** não substitui o Hydra21: o Hydra21 preserva sua missão dedicada a H I 21 cm, enquanto o DS²R introduz uma camada superior de coordenação científica capaz de:
  1. Generalizar a definição de alvos e bandas por meio de **perfis espectrais** (`SpectralProfile`) e transições catalogadas (`SpectralTransition`).
  2. Estruturar uma **arquitetura multi-canal** rigorosa que distingue canais lógicos de receptores físicos reais.
  3. Incorporar **transformações astrofísicas** (correção Doppler do observatório, mudanças de referencial e convenções de velocidade) sempre como representações derivadas que preservam a frequência medida original.
  4. Consolidar **gates científicos**, governança de proveniência e revisão independente pelo Conselho de IAs.

## 4. Objetivos Científicos

- **[Proposta arquitetural]** `OBJ-DS2R-01`: catalogar transições espectrais nominais de interesse (iniciando por H I e o quarteto OH em banda L) com rastreabilidade de fonte e precisão.
- **[Proposta arquitetural]** `OBJ-DS2R-02`: estabelecer modelagem rigorosa de redshift, movimento peculiar e correções Doppler entre referenciais astronômicos padrão.
- **[Proposta arquitetural]** `OBJ-DS2R-03`: definir uma arquitetura multi-canal que suporte operação individual, alternada, simultânea (condicionada a hardware comprovado) e replay.
- **[Proposta arquitetural]** `OBJ-DS2R-04`: integrar `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory` sem duplicar código nem quebrar contratos existentes.
- **[Proposta arquitetural]** `OBJ-DS2R-05`: instituir critérios progressivos de evidência científica (`Signal Detected` até `Validated Result`) e gates verificáveis antes de qualquer afirmação observacional.

## 5. Limites e Não Objetivos

- **[Proposta arquitetural]** Estão **explicitamente fora do escopo** desta fase (`DOC-INIT-001` / F0):
  - Implementação de código executável, criação de pacotes/builds ou instalação de bibliotecas.
  - Modificação de código, schemas ou contratos nos repositórios `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory`.
  - Transmissão de RF (o ecossistema permanece estritamente passivo/receptor).
  - Compra, seleção definitiva ou homologação de hardware físico de antena/LNA/SDR.
  - Declaração de descoberta astronômica a partir de dados sintéticos ou replay de fixtures.
  - Adoção de aprendizado de máquina como critério primário de detecção (métodos determinísticos e auditáveis têm precedência).

## 6. Fundamentos de Radioastronomia

- **[Fato científico estabelecido]** Em radioastronomia espectral, o sinal recebido por um receptor heteródino ou SDR em banda base complexa ($I + jQ$) consiste em ruído térmico do sistema ($T_{\text{sys}} = T_{\text{rx}} + T_{\text{ant}} + T_{\text{atm}} + T_{\text{cmb}} + \dots$), eventual emissão contínua, interferência de radiofrequência (RFI) e eventuais linhas espectrais estreitas ou alargadas por dispersão de velocidades.
- **[Restrição conhecida]** Amostras I/Q em banda base **não** possuem calibração física intrínseca em Kelvin ($\text{K}$), Jansky ($\text{Jy}$) ou $\text{dBm}$; a potência digital só pode ser expressa em unidades físicas após cadeia de calibração documentada (ex.: carga fria/quente, diodo de ruído ou fonte calibradora).
- **[Item que exige validação experimental]** A sensibilidade prática de uma estação amadora obedece à equação do radiômetro ($\Delta T_{\text{rms}} \propto T_{\text{sys}} / \sqrt{\Delta \nu \cdot \tau}$), exigindo integração temporal $\tau$ compatível com a largura de canal $\Delta \nu$ e estabilidade de ganho do receptor. Detalhamento em [RADIOASTRONOMY_FUNDAMENTALS.md](../science/RADIOASTRONOMY_FUNDAMENTALS.md).

## 7. Catálogo de Linhas Espectrais

- **[Proposta arquitetural]** O DS²R organiza alvos espectrais como entidades `SpectralTransition` contendo espécie química, transição quântica, frequência nominal de repouso $\nu_0$, incerteza/precisão declarada, fonte primária de referência e requisitos típicos de largura de banda e resolução.
- **[Restrição conhecida]** Frequências nominais aqui listadas são valores de referência para planejamento; implementações futuras deverão carregar tabelas versionadas com proveniência explícita (ex.: Splatalogue / NIST / literatura primária). Detalhamento em [SPECTRAL_LINES.md](../science/SPECTRAL_LINES.md).

## 8. H I — Hidrogênio Neutro e Linha de 21 cm

- **[Fato científico estabelecido]** A transição hiperfina *spin-flip* do estado fundamental do hidrogênio neutro (H I, $F = 1 \to 0$) possui frequência nominal de repouso aproximada de **`1420.405751 MHz`** ($\lambda \approx 21{,}106\text{ cm}$). No `RA21-DM-001`, a referência adotada para o Hydra21 foi arredondada para `1420.4058 MHz` (`1.420.405.800 Hz`).
- **[Hipótese científica]** Em observações galácticas amadoras, a emissão de H I apresenta perfis alargados por rotação diferencial da Via Láctea (tipicamente dezenas a centenas de $\text{km/s}$), exigindo resolução espectral da ordem de alguns $\text{kHz}$ e controle rigoroso de linha de base (*baseline*) e RFI.

## 9. OH — Transições de 1612, 1665, 1667 e 1720 MHz

- **[Proposta arquitetural]** Como primeira expansão multi-linha do DS²R em banda L (próxima a H I), propõe-se o estudo das quatro transições do estado fundamental do radical hidroxila ($\text{OH}$, ${}^2\Pi_{3/2}, J=3/2$, $\Lambda$-doubling):
  - **`1612.231 MHz`** (linha satélite — associada a envelopes circunstelares e masers OH/IR).
  - **`1665.402 MHz`** (linha principal — regiões de formação estelar e nuvens moleculares).
  - **`1667.359 MHz`** (linha principal — frequentemente a mais intensa em emissão térmica/maser).
  - **`1720.530 MHz`** (linha satélite — associada a choques em remanescentes de supernovas).
- **[Item que exige validação experimental]** A viabilidade observacional das linhas de OH com hardware amador de pequena abertura é significativamente mais exigente que H I (fluxos geralmente fracos fora de masers intensos e maior proximidade de bandas de satélite/GNSS), requerendo validação de orçamento de enlace e ambiente de RFI.

## 10. Outras Transições Espectrais Futuras

- **[Requisito pendente]** O modelo de catálogo deve permanecer extensível a futuras transições em outras bandas (ex.: linhas de recombinação de rádio — RRLs — em banda L/S/C, formaldeído $\text{H}_2\text{CO}$ a $4829.66\text{ MHz}$, metanol $\text{CH}_3\text{OH}$ a $6668.52\text{ MHz}$), condicionadas à disponibilidade de front-end RF adequado e aprovação em fase F6/F7.

## 11. Redshift Cosmológico

- **[Fato científico estabelecido]** A relação fundamental entre frequência de repouso $\nu_0$ e frequência observada $\nu_{\text{obs}}$ sob redshift $z$ é:

$$\nu_{\text{obs}} = \frac{\nu_0}{1 + z} \quad \Longleftrightarrow \quad 1 + z = \frac{\nu_0}{\nu_{\text{obs}}}$$

- **[Fato científico estabelecido]** Na álgebra padrão de redshifts entre referenciais sucessivos compatíveis (por exemplo, expansão cosmológica, movimento peculiar da fonte e movimento do observatório), os fatores combinam-se **multiplicativamente**, nunca por soma direta *(nota: as condições geométricas de validade e o modelo operacional de composição de referenciais/Doppler no DS²R permanecem em revisão científica em `DEC-DS2R-006` / `AUD-004`)*:

$$1 + z_{\text{total}} = \prod_i (1 + z_i)$$

- **[Restrição conhecida]** Somar redshifts ($z_1 + z_2$) ou velocidades ($v_1 + v_2$) constitui apenas aproximação de primeira ordem para $|z| \ll 1$ e é **proibido** como regra geral do DS²R. Detalhamento em [REDSHIFT_AND_DOPPLER.md](../science/REDSHIFT_AND_DOPPLER.md) e [ADR-DS2R-001](../adr/proposed/ADR-DS2R-001.md).

## 12. Movimento Peculiar da Fonte

- **[Hipótese científica]** O desvio espectral observado de uma fonte extragaláctica ou galáctica combina a componente cosmológica (quando aplicável) com a velocidade peculiar local da fonte (rotação galáctica, dispersão em aglomerados, *infall* ou *outflow*). A separação entre essas componentes depende de modelo físico/cosmológico explícito e **não** pode ser inferida automaticamente apenas da medição de $\nu_{\text{obs}}$.

## 13. Correções Doppler do Observatório

- **[Proposta arquitetural]** Uma frequência medida no receptor é intrinsecamente **topocêntrica** e sofre modulação temporal contínua devido a:
  1. **Rotação da Terra** (até $\approx \pm 0{,}465\text{ km/s}$ no equador).
  2. **Movimento orbital da Terra em torno do baricentro Terra-Lua e do Sistema Solar** (até $\approx \pm 29{,}78\text{ km/s}$).
- **[Requisito pendente]** Para calcular a correção Doppler com rastreabilidade, o sistema exige obrigatoriamente: coordenadas celestes do alvo (`SkyCoord`), época UTC precisa (`utc_start` / época efetiva da integração) e coordenadas geodésicas do sítio observacional (`ObservingSite`: latitude, longitude, altitude).
- **[Proposta arquitetural]** A frequência original medida **nunca** é sobrescrita; toda correção gera uma representação derivada rastreável (`AstrophysicalCorrection`).

## 14. Referenciais Topocêntrico, Geocêntrico, Heliocêntrico, Baricêntrico e LSR

- **[Proposta arquitetural]** O DS²R padroniza explicitamente os cinco referenciais clássicos de velocidade radial:
  - **Topocêntrico (`TOPO`)**: fixo ao sítio do observador na superfície terrestre (referencial nativo da medição bruta).
  - **Geocêntrico (`GEO`)**: centro de massa da Terra (remove rotação diurna).
  - **Heliocêntrico (`HELIO`)**: centro de massa do Sol (aproximação histórica; difere do baricêntrico por $\sim 12\text{ m/s}$).
  - **Baricêntrico (`BARY` / ICRS)**: baricentro do Sistema Solar (referencial preferencial moderno para reprodutibilidade precisa).
  - **Local Standard of Rest (`LSRK` / `LSRD`)**: referencial cinemático ou dinâmico do movimento solar médio na vizinhança galáctica (obrigatório declarar explicitamente se `LSRK` ou `LSRD` e qual ápice solar foi adotado). Detalhamento em [OBSERVATIONAL_REFERENCES.md](../science/OBSERVATIONAL_REFERENCES.md) e [ADR-DS2R-006](../adr/proposed/ADR-DS2R-006.md).

## 15. Convenções de Velocidade Rádio, Óptica e Relativística

- **[Fato científico estabelecido]** As três convenções padrão de velocidade radial a partir de $\nu_0$ (repouso) e $\nu$ (observada no referencial alvo) são:
  - **Convenção Rádio:**
    $$v_{\text{radio}} = c \cdot \frac{\nu_0 - \nu}{\nu_0}$$
  - **Convenção Óptica:**
    $$v_{\text{optical}} = c \cdot \frac{\nu_0 - \nu}{\nu}$$
  - **Convenção Relativística (Doppler especial 1D):**
    $$v_{\text{rel}} = c \cdot \frac{\nu_0^2 - \nu^2}{\nu_0^2 + \nu^2}$$
- **[Restrição conhecida]** Estas expressões definem **coordenadas convencionais de velocidade** a partir de razão de frequências e **não** equivalem automaticamente à velocidade de recessão cosmológica (definida pela derivada do tempo próprio da distância própria $v_{\text{rec}} = H(t) D_p$). Toda saída tabular ou gráfica deve declarar explicitamente qual convenção e qual referencial foram aplicados.

## 16. Arquitetura Geral

- **[Proposta arquitetural]** O DS²R atua como **camada de coordenação científica e orquestração** acima dos três projetos Hydra21, adotando uma arquitetura poliglota orientada a contratos versionados:
  - **C++20/23 (`herculoids-capture`)**: aquisição I/Q, replay, drivers SDR e preservação atômica SigMF.
  - **Python (`spaceGhost-spectrum` + extensões astrofísicas DS²R)**: DSP, PSD, qualidade, detecção determinística e transformações astrofísicas (NumPy, SciPy, Astropy).
  - **Java 21+ (núcleo de orquestração proposto do DS²R + `impossibles-observatory` JavaFX)**: coordenação de sessões multi-canal, gestão de perfis espectrais, catálogo, proveniência e visualização desktop.
- **[Proposta arquitetural]** A recomendação inicial de Java 21+ para o núcleo de orquestração do DS²R **não** é decisão definitiva e está formalizada para debate em [ADR-DS2R-005](../adr/proposed/ADR-DS2R-005.md). Detalhamento em [SYSTEM_ARCHITECTURE.md](../architecture/SYSTEM_ARCHITECTURE.md) e [COMPONENT_DIAGRAM.md](../uml/COMPONENT_DIAGRAM.md).

## 17. Arquitetura Multi-Canal

- **[Proposta arquitetural]** Suporte conceitual a quatro modos operacionais: (1) operação individual, (2) operação alternada (*time-multiplexed*), (3) operação simultânea e (4) replay de sessões anteriores.
- **[Proposta arquitetural]** É obrigatório distinguir seis estados de um canal: **configurado**, **disponível**, **selecionado**, **em aquisição**, **efetivamente adquirido** e **simultâneo a outros canais**.
- **[Restrição conhecida]** Múltiplos canais lógicos **não** implicam múltiplos receptores físicos. A operação simultânea exige comprovação explícita de `AcquisitionCapability` (ex.: múltiplos dispositivos sincronizados ou receptor multi-canal real com largura de banda e taxa de transferência verificadas). Detalhamento em [MULTI_CHANNEL_ARCHITECTURE.md](../architecture/MULTI_CHANNEL_ARCHITECTURE.md) e [ADR-DS2R-003](../adr/proposed/ADR-DS2R-003.md).

## 18. Modelo de Domínio

- **[Proposta arquitetural]** Entidades conceituais centrais do DS²R: `ObservationSession`, `SpectralProfile`, `ObservationChannel`, `AcquisitionSource`, `AcquisitionCapability`, `SpectralResult`, `SpectralCandidate`, `AstrophysicalCorrection`, `ObservingSite`, `SpectralTransition` e `ScientificEvidence`. Detalhamento completo de atributos, invariantes e fronteiras em [DOMAIN_MODEL.md](../architecture/DOMAIN_MODEL.md) e [DOMAIN_CLASS_DIAGRAM.md](../uml/DOMAIN_CLASS_DIAGRAM.md).

## 19. Integração com Hardware SDR

- **[Linha de base Hydra21]** O `herculoids-capture` (`v0.7.0`, `ADR-0009`) já implementa adaptador opcional RTL-SDR com fila limitada (*bounded queue*) e parada conservadora sem promover sessões com perda de amostras, mantendo o núcleo independente de hardware.
- **[Proposta arquitetural]** No DS²R, toda fonte física é descrita por um contrato de capacidades (`AcquisitionCapability`: faixa de sintonia, largura de banda instantânea, profundidade de bits, ganho, estabilidade de relógio/PPM, suporte a múltiplos canais físicos), validado antes de autorizar um `SpectralProfile`. Detalhamento em [HARDWARE_INTEGRATION.md](../architecture/HARDWARE_INTEGRATION.md), [HARDWARE_RESEARCH.md](../research/HARDWARE_RESEARCH.md) e [ADR-DS2R-008](../adr/proposed/ADR-DS2R-008.md).

## 20. Aquisição e Preservação de Dados I/Q

- **[Linha de base Hydra21]** A camada de aquisição (`herculoids-capture`, contrato `capture/1`) garante: publicação atômica via staging + lock exclusivo por `session_id`, suporte a múltiplos segmentos com `recording.sigmf-collection` (SigMF 1.2.0), integridade dupla SHA-256 e SHA-512 por segmento e global, formatos `cu8` e `cf32_le`, e preservação explícita de metadados desconhecidos como `null` (jamais inventados).
- **[Restrição conhecida]** Em validação `E2E-001`, constatou-se que o `spaceGhost-spectrum` (`v0.1.0`) atualmente consome apenas `cu8` + `file_iq`, rejeitando `cf32_le` e `source_kind="rtlsdr"`. Essas lacunas de interoperabilidade estão registradas como requisitos pendentes para evolução coordenada.

## 21. Processamento Digital de Sinais

- **[Linha de base Hydra21]** O núcleo DSP do `spaceGhost-spectrum` opera em streaming com janela periódica de Hann, normalização explícita pela norma $L_2$ da janela, acumulação de potência/PSD em **escala linear** antes de qualquer conversão logarítmica, e separação estrita entre espaçamento de bins ($\Delta f = f_s / N_{\text{FFT}}$) e resolução espectral efetiva (influenciada pela janela).
- **[Proposta arquitetural]** No DS²R, cada `SpectralProfile` parametrizará `fft_size`, sobreposição (*overlap*), função de janela e política de mascaramento de DC/bordas sem violar as invariantes numéricas do `spaceGhost-spectrum`.

## 22. Análise Espectral e Identificação de Candidatos

- **[Linha de base Hydra21]** O `spaceGhost-spectrum` separa `OperationalStatus` (`OK`, `DEGRADED`, `FAILED`) de `ScientificOutcome` (`CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE`), com detector determinístico `robust_baseline_cluster/v1` (ajuste iterativo de linha de base por MAD e agrupamento por z-score) validado sob o protocolo estatístico `SG-003.2`.
- **[Restrição conhecida]** O protocolo `SG-003.2` valida exclusivamente a configuração congelada (`fs=16 kHz`, `N=256`, `M=32`, `overlap=0`) sobre famílias sintéticas; novas configurações de perfis DS²R exigirão revalidação estatística própria.

## 23. Calibração e Tratamento de RFI

- **[Requisito pendente]** O estágio atual opera em potência relativa (`spectrum/v1`) ou PSD digital normalizada (`normalized_iq_power_per_hz` em `analysis/1`). A transição para temperatura de antena ($T_A$), temperatura de brilho ($T_B$) ou densidade de fluxo ($\text{Jy}$) exige:
  - Calibração de ganho/bandpass (ex.: *frequency switching*, *position switching ON/OFF*, ou carga de referência).
  - Detecção, mascaramento e registro explícito de RFI (sem apagar os dados brutos).
- **[Item que exige validação experimental]** Estratégias de mitigação de RFI (máscaras espectrais, filtros temporais por bloco, comparação multi-época) devem ser validadas em ensaios controlados antes de compor critérios de aceite científico.

## 24. Transformações Astrofísicas

- **[Proposta arquitetural]** As transformações astrofísicas (conversão de eixo topocêntrico para baricêntrico/LSR e cálculo de velocidade rádio/óptica/relativística) serão executadas como estágio derivado isolado em Python, utilizando bibliotecas científicas auditáveis (investigação prioritária de **Astropy**: `SpectralCoord`, `SkyCoord`, `EarthLocation`, `Time` e `radial_velocity_correction`).
- **[Proposta arquitetural]** Cada transformação registra entrada imutável, biblioteca/versão, modelo de efemérides, referencial de origem, referencial de destino, convenção de velocidade, constantes físicas e incerteza propagada.

## 25. Dashboard Científico

- **[Linha de base Hydra21]** O `impossibles-observatory` (`v0.6.0`) já provê visualização desktop offline em JavaFX para `spectrum/v1` e `analysis/1`, catálogo persistente SQLite, histórico paginado, comparação condicionada lado a lado e orquestração local de processos (`JobCoordinator`).
- **[Proposta arquitetural]** A evolução do dashboard sob o DS²R (Fase F3) adicionará visualização de perfis espectrais, estado multi-canal, alternância transparente entre eixo medido original (Hz topocêntricos) e eixos derivados (referencial/velocidade), mantendo a regra absoluta de **nunca** recalcular DSP na camada de apresentação.

## 26. Integração dos Três Projetos Existentes

- **[Linha de base Hydra21]** A integração entre `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory` ocorre exclusivamente via contratos de arquivos/diretórios versionados e invocação de processos sem interpolação de shell (`ProcessBuilder`), jamais por acoplamento de memória ou leitura de estruturas internas privadas.
- **[Restrição conhecida]** Divergências de fronteira já mapeadas em `E2E-001` que exigem harmonização futura (sem alteração nesta etapa):
  1. `cf32_le` aceito pelo Herculoids, rejeitado pelo SpaceGhost.
  2. `source_kind="rtlsdr"` aceito pelo Herculoids, rejeitado pelo SpaceGhost e pelo Impossibles.
  3. `center_frequency_hz = 0.0` aceito por Herculoids e SpaceGhost, rejeitado pelo Impossibles (`exclusiveMinimum: 0`).

## 27. Contratos e Interoperabilidade

- **[Linha de base Hydra21]** Contratos vigentes preservados intactos: `capture/1` (SigMF 1.2.0 + `manifest.json`), `spectrum/v1` (provisório) e `analysis/1` (proposto, pendente de ratificação conjunta formal).
- **[Proposta arquitetural]** Investigação de alinhamento com padrões abertos da comunidade (**SigMF**, **Astropy**, **Specutils**, **GNU Radio**, **CASA** e documentação **NRAO**) sem introduzir dependências obrigatórias prematuras. Detalhamento em [INTEROPERABILITY.md](../architecture/INTEROPERABILITY.md) e [ADR-DS2R-002](../adr/proposed/ADR-DS2R-002.md).

## 28. Proveniência e Integridade dos Dados

- **[Proposta arquitetural]** Toda evidência científica no DS²R deve formar uma cadeia criptográfica e documental verificável: hash SHA-256 dos artefatos, versão de software, hash de configuração, origem (`synthetic`, `file_iq`, `rtlsdr` / captura física), parâmetros de aquisição, referencial astronômico, transformações aplicadas, máscaras de qualidade e incertezas. Detalhamento em [DATA_PROVENANCE.md](../architecture/DATA_PROVENANCE.md) e [ADR-DS2R-007](../adr/proposed/ADR-DS2R-007.md).

## 29. Testes Matemáticos e Científicos

- **[Proposta arquitetural]** Antes de qualquer interpretação física, os módulos do DS²R deverão passar por suítes determinísticas de verificação matemática:
  - Identidades algébricas de redshift e composição multiplicativa $(1+z_{\text{total}}) = \prod (1+z_i)$.
  - Conversões entre $v_{\text{radio}}$, $v_{\text{optical}}$ e $v_{\text{rel}}$, incluindo regime relativístico ($z \sim 0{,}1\text{–}1{,}0$) onde as aproximações lineares divergem significativamente.
  - Validação cruzada de correções Doppler (`TOPO → BARY → LSRK`) contra referências conhecidas do Astropy e efemérides padrão.
  - Preservação de potência (teorema de Parseval / normalização de Welch-Hann) e controles negativos (ruído puro, clipping, RFI estreita).

## 30. Validação Sintética, Replay e Física

- **[Proposta arquitetural]** A validação progride estritamente em três níveis não intercambiáveis:
  1. **Validação Sintética:** sinais gerados com verdade conhecida e sementes registradas (verifica matemática e algoritmos; **nunca** prova detecção astronômica).
  2. **Validação por Replay:** reprodução de arquivos I/Q reais ou fixtures via `herculoids-capture replay` (verifica integridade de ponta a ponta e reprodutibilidade).
  3. **Validação Física (`[Item que exige validação experimental]`):** aquisição com hardware SDR calibrado, testes ON/OFF, repetição em épocas distintas (verificando deslocamento Doppler esperado pela rotação/órbita terrestre) e mitigação documentada de RFI.
- Detalhamento em [SCIENTIFIC_VALIDATION.md](../science/SCIENTIFIC_VALIDATION.md).

## 31. Gates de Validação

- **[Proposta arquitetural]** O avanço entre fases e a promoção de estados científicos (`Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`) são controlados por gates objetivos definidos em [VALIDATION_GATES.md](../planning/VALIDATION_GATES.md) e [ADR-DS2R-004](../adr/proposed/ADR-DS2R-004.md).

## 32. Roadmap

- **[Proposta arquitetural]** Evolução estruturada em 8 fases com critérios explícitos de entrada e saída (documentadas em [ROADMAP.md](../planning/ROADMAP.md)):
  - **F0:** Discovery e fechamento arquitetural (fase atual — exclusivamente documental).
  - **F1:** Catálogo e perfis espectrais.
  - **F2:** Modelo multi-canal.
  - **F3:** Integração com o observatório (`impossibles-observatory`).
  - **F4:** Transformações astrofísicas.
  - **F5:** Calibração e qualidade científica.
  - **F6:** Expansão da capacidade física de aquisição.
  - **F7:** Investigação experimental avançada.
- **[Proposta arquitetural]** A documentação das fases F1–F7 **não** autoriza implementação automática.

## 33. ADRs (Architecture Decision Records)

- **[Proposta arquitetural]** O projeto inicia com 8 ADRs propostos em `docs/adr/proposed/`, todos no estado **`PROPOSED`** (índice completo em [docs/adr/README.md](../adr/README.md)):
  - `ADR-DS2R-001` — Composição de redshift e convenções de velocidade.
  - `ADR-DS2R-002` — Interoperabilidade de metadados.
  - `ADR-DS2R-003` — Fronteiras de responsabilidade multi-canal.
  - `ADR-DS2R-004` — Gates de validação científica.
  - `ADR-DS2R-005` — Linguagens e arquitetura poliglota.
  - `ADR-DS2R-006` — Modelo de referencial e correção Doppler.
  - `ADR-DS2R-007` — Política de proveniência e imutabilidade.
  - `ADR-DS2R-008` — Integração de hardware SDR.

## 34. Governança Científica

- **[Proposta arquitetural]** A governança científica segue [DOCUMENT_GOVERNANCE.md](../governance/DOCUMENT_GOVERNANCE.md) e [DECISION_POLICY.md](../governance/DECISION_POLICY.md): separação de evidência e hipótese, congelamento de critérios antes de avaliação de teste, registro imutável de resultados negativos e inconclusivos, e autoridade decisória exclusivamente humana.

## 35. Conselho de IAs

- **[Proposta arquitetural]** Revisão independente em paralelo por **Claude** e **Gemini** sobre 9 dimensões obrigatórias (correção científica, matemática, arquitetura, RF, DSP, interoperabilidade, testabilidade, proveniência e viabilidade observacional), com vereditos `APROVADO`, `APROVADO COM RESSALVAS` ou `REVISÃO NECESSÁRIA` e rastreabilidade integral. Detalhamento em [AI_COUNCIL.md](../governance/AI_COUNCIL.md).

## 36. Referências Bibliográficas

- A relação verificável de fontes primárias — distinguindo claramente **bibliografia consultada no workspace** de **bibliografia recomendada para investigação aprofundada** (incluindo NRAO, Astropy, Specutils, GNU Radio, SigMF, Hogg 1999, Thompson–Moran–Swenson, Welch 1967 e Harris 1978) — encontra-se consolidada em [SCIENTIFIC_REFERENCES.md](../research/SCIENTIFIC_REFERENCES.md).

## 37. Glossário

| Termo | Definição no Contexto DS²R / Hydra21 |
| :--- | :--- |
| **Banda base complexa (I/Q)** | Representação de um sinal passa-faixa deslocado para frequência zero em componentes em fase ($I$) e quadratura ($Q$), formando amostras $z[n] = I[n] + jQ[n]$. |
| **CU8 / CF32_LE** | Formatos binários intercalados SigMF: `cu8` (2 bytes/amostra, `uint8` com offset/escala `127.5`) e `cf32_le` (8 bytes/amostra, IEEE-754 `float32` little-endian). |
| **Espaçamento de bins ($\Delta f$)** | Distância nominal entre pontos adjacentes da FFT ($\Delta f = f_s / N_{\text{FFT}}$); difere da resolução espectral efetiva devido à largura de lóbulo da janela. |
| **LSR (`LSRK` / `LSRD`)** | *Local Standard of Rest* — referencial cinemático ou dinâmico associado ao movimento solar médio na vizinhança galáctica. |
| **PSD** | *Power Spectral Density* — densidade espectral de potência (em `analysis/1`, expressa em `normalized_iq_power_per_hz`, não calibrada em unidades físicas). |
| **Redshift ($z$)** | Deslocamento relativo de frequência/comprimento de onda definido por $1 + z = \nu_0 / \nu_{\text{obs}}$. |
| **RFI** | *Radio Frequency Interference* — interferência eletromagnética de origem terrestre, orbital ou instrumental. |
| **SigMF** | *Signal Metadata Format* — especificação aberta para arquivos de dados I/Q e metadados JSON (`.sigmf-data`, `.sigmf-meta`, `.sigmf-collection`). |
| **Topocêntrico (`TOPO`)** | Referencial fixo ao local do observador na superfície terrestre. |

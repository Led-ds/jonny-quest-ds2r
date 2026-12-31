# Protocolo de Validação Offline — `Astropy.SpectralCoord` e Tabelas IERS (F4 / `v0.1.0`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `F4-ASTROPY-IERS-OFFLINE-PROTOCOL` |
| **Versão** | `0.1.0` (`Draft — Especificação de Protocolo F4; sem código de produção`) |
| **Data** | `2026-12-31` |
| **Deliberação Base** | `DEC-DS2R-006` (`DELIBERADA_COM_CONDICOES` — condicionada à validação experimental em F4) e `DEC-DS2R-009` (`Alt. B`) |
| **ADRs Subsidiados** | `ADR-DS2R-001` (`PROPOSED`) e `ADR-DS2R-006` (`PROPOSED`) — **permanecem `PROPOSED` até conclusão empírica deste protocolo** |
| **Gates Relacionados** | `G-F4` (validação matemática/offline); `G-SCI-4`, `G-SCI-5` e `G-F6` permanecem em **`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`** |

> **Aviso de Governança e Fidelidade Científica:** Este documento especifica os critérios de validação determinística offline para a Fase `F4`. **Nenhuma** garantia de operação offline ou precisão numérica de `Astropy`/`IERS` é declarada comprovada antes da execução reproduzível desta matriz e do arquivamento de seus resultados.

---

## 1. Objetivo e Escopo

Subsidiar a futura deliberação técnica e eventual promoção de `ADR-DS2R-001` e `ADR-DS2R-006` (achado `AUD-004`), verificando de forma determinística e 100% offline:

1. Que a transformação de frequência/velocidade entre referenciais (`TOPOCENTRIC → BARYCENTRIC` e `TOPOCENTRIC → LSRK`) preserva integralmente a frequência topocêntrica original medida (imutabilidade).
2. Que a operação em ambiente **sem acesso à rede** com tabelas IERS locais empacotadas e versionadas é reproduzível e não dispara downloads silenciosos nem degradação não registrada.
3. Que as convenções de sinal, as três convenções de velocidade (`RADIO`, `OPTICAL`, `RELATIVISTIC`) e a composição multiplicativa $(1 + z_{\text{total}}) = \prod_i (1 + z_i)$ concordam dentro das tolerâncias definidas contra referências independentes (ex.: NRAO/CASA ou efemérides analíticas de referência).

---

## 2. Requisitos de Isolamento Offline e Versionamento de Dados Auxiliares

Antes de executar qualquer caso da Seção 3, o ambiente de teste da Fase F4 deverá garantir e registrar no sidecar `astrophysical_correction`:

| Parâmetro Obrigatório | Regra de Isolamento / Rastreabilidade |
| :--- | :--- |
| **Isolamento de rede** | Execução em sandbox sem acesso à rede (`auto_download = False`, `auto_max_age = None`, bloqueio de saída TCP/DNS). |
| **Tabelas IERS congeladas** | Pacote local explícito (`IERS-A` / `IERS-B` + tabela de segundos bissextos) com versão, data de validade e **SHA-256** registrados no relatório e no sidecar. |
| **Versões de software** | Versões exatas de `Python`, `astropy`, `numpy`, `scipy` e `erfa` registradas por execução. |
| **Constante canônica H I** | $\nu_0(\text{H I}) = 1\,420\,405\,751{,}768 \pm 0{,}002\text{ Hz}$ (`DEC-DS2R-009` Alt. B; Hellwig et al. 1970 / NIST / Splatalogue). |
| **Imutabilidade da entrada** | A frequência topocêntrica de entrada ($\nu_{\text{topo}}$) nunca é sobrescrita; toda saída é persistida em novo sidecar DAG (`DEC-DS2R-005` Alt. C). |

---

## 3. Matriz de Casos de Teste Determinísticos Offline (F4)

Todos os casos utilizam sítio observacional fixo de referência (ex.: latitude `-23.5505°`, longitude `-46.6333°`, altitude `760 m`, WGS84) e coordenadas celestes fixas em `ICRS` (ex.: plano galáctico / Cygnus-X e polo galáctico norte), com épocas UTC fixas distribuídas ao longo do ano para excitar as componentes orbital ($\approx \pm 30\text{ km/s}$) e diurna ($\approx \pm 0{,}46\text{ km/s}$).

| ID | Cenário / Referencial | Época UTC Fixa | Convenção de Velocidade | Verificação Principal | Tolerância Numérica Alvo *(provisória F4)* |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **`F4-TC-01`** | `TOPO → BARY` (solstício de junho) | `2026-06-21T00:00:00Z` | `RADIO` | Comparação de $v_{\text{bary}}$ e $\nu_{\text{bary}}$ contra referência independente (CASA/ERFA) + verificação de sinal. | $\|\Delta v\| \le 1{,}0\text{ m/s}$ ($\|\Delta \nu\| \le 5\text{ mHz}$ em 1420 MHz) |
| **`F4-TC-02`** | `TOPO → BARY` (solstício de dezembro) | `2026-12-21T00:00:00Z` | `RADIO` | Inversão sazonal do vetor velocidade orbital da Terra ($\approx 180^\circ$ em relação a `F4-TC-01`). | $\|\Delta v\| \le 1{,}0\text{ m/s}$ + sinal oposto verificado |
| **`F4-TC-03`** | `TOPO → LSRK` (equinócio de março) | `2026-03-20T12:00:00Z` | `RADIO`, `OPTICAL`, `RELATIVISTIC` | Definição padrão IAU de `LSRK` ($20\text{ km/s}$ rumo a $\alpha_{1900}=18^{\text{h}}$, $\delta_{1900}=+30^\circ$) + consistência entre as 3 convenções. | $\|\Delta v\| \le 5{,}0\text{ m/s}$ entre implementações de referência |
| **`F4-TC-04`** | Deriva diurna (`TOPO → BARY`) | `2026-09-22T00:00:00Z` vs. `+06:00:00` | `RADIO` | Sensibilidade à rotação terrestre ($\le 0{,}465\text{ km/s} \cdot \cos\phi$) sem erro de fuso horário ou segundo bissexto. | $\|\Delta v\| \le 0{,}5\text{ m/s}$ |
| **`F4-TC-05`** | Composição multiplicativa $(1+z_{\text{total}})=\prod(1+z_i)$ | `2026-06-21T00:00:00Z` | `RELATIVISTIC` | Comparação entre `SpectralCoord` e composição multiplicativa explícita em regime de alta velocidade ($z \in \{10^{-4}, 10^{-2}, 0{,}1\}$), comprovando divergência da soma linear ingênua. | Concordância exata à precisão `float64` ($\le 10^{-9}$ relativo) em geometria colinear |
| **`F4-TC-06`** | Reprodutibilidade determinística offline | Qualquer época fixa acima | Todas | Duas execuções isoladas sem rede produzem saída bit a bit idêntica e mesmo SHA-256 do sidecar. | Diferença nula (`0` ULPs) |

---

## 4. Critérios de Reprovação (`FAIL`) e Inconclusividade (`INCONCLUSIVE`)

Qualquer uma das ocorrências abaixo impede a aprovação do Gate `G-F4` e bloqueia a promoção de `ADR-DS2R-001` e `ADR-DS2R-006`:

| Código | Condição Observada | Classificação | Ação Obrigatória |
| :--- | :--- | :---: | :--- |
| **`F4-ERR-01`** | Tentativa de conexão de rede durante execução offline (`URLError`, download implícito de IERS) | **`FAIL`** | Rejeitar configuração; corrigir empacotamento offline antes de reexecutar. |
| **`F4-ERR-02`** | Tabela IERS ausente, corrompida (SHA-256 divergente) ou fora da janela de validade sem política explícita | **`INCONCLUSIVE`** | Bloquear promoção científica (`is_scientifically_valid = false`); registrar alerta de efemérides. |
| **`F4-ERR-03`** | Inversão de sinal Doppler ou divergência acima das tolerâncias da Seção 3 contra referência independente | **`FAIL`** | Revisar convenções de sinal (`radial_velocity_correction` vs. `SpectralCoord`) antes de qualquer código de produção. |
| **`F4-ERR-04`** | Sobrescrita ou mutação da frequência topocêntrica medida original | **`FAIL`** | Violação direta de `ADR-DS2R-007` (imutabilidade); bloqueio imediato. |
| **`F4-ERR-05`** | Saída `NaN`, `±Inf` ou ausência de registro de versões (`astropy`, `erfa`, hash IERS) | **`FAIL`** | Rejeitar artefato; exigir metadados completos de rastreabilidade. |

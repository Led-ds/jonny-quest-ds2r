# CONSOLIDAÇÃO INDEPENDENTE DOS PARECERES DO CONSELHO DE IAs — `COUNCIL-SYNTHESIS-001`

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-SYNTHESIS-001` |
| **Versão** | `0.1.0` |
| **Natureza** | Consolidação documental preliminar |
| **Data** | `2026-12-31` |
| **Pacote Avaliado** | `COUNCIL-PREP-003 v0.1.2` ([COUNCIL_REVIEW_PACKAGE.md](../COUNCIL_REVIEW_PACKAGE.md)) |
| **Status dos Pareceres Originais** | `SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES` |
| **Estado desta Atividade** | **`COUNCIL-SYNTHESIS-001 = PRELIMINARY_DOCUMENTAL_CONSOLIDATION_COMPLETED`** |
| **Estado do Projeto** | **F0 permanece em avaliação · Todos os 8 ADRs permanecem `PROPOSED` · Implementação NÃO AUTORIZADA** |

> **Aviso de Governança e Rastreabilidade:** Os pareceres independentes de **Claude** e **Gemini** (ambos com veredito relatado **`REVISÃO NECESSÁRIA`**) são avaliações estritamente consultivas; mesmo quando convergentes, **não** aprovam ADRs, contratos, gates ou implementação. Como os arquivos verbatim dos pareceres e os bundles individuais enviados não foram encontrados no workspace durante a inspeção, esta consolidação utiliza exclusivamente fatos observados localmente e os achados técnicos consolidados fornecidos para registro preliminar — **sem reconstruir textos originais nem inventar citações ou hashes**.

---

## 1. Mapa dos Artefatos desta Consolidação

1. **Documento Principal (este arquivo):** [COUNCIL_SYNTHESIS_001.md](COUNCIL_SYNTHESIS_001.md)
2. **Matriz Consolidada de Achados (`DS2R-FINDING-001..014`):** [COUNCIL_FINDINGS_MATRIX.md](COUNCIL_FINDINGS_MATRIX.md)
3. **Registro de Deliberações Humanas (`DEC-DS2R-001..011`):** [COUNCIL_DECISION_REGISTER.md](COUNCIL_DECISION_REGISTER.md)
4. **Plano de Resolução por Dependência e Fase:** [COUNCIL_RESOLUTION_PLAN.md](COUNCIL_RESOLUTION_PLAN.md)
5. **Auditoria de Paridade das Submissões (13 vs. 12 arquivos):** [SUBMISSION_PARITY_AUDIT.md](SUBMISSION_PARITY_AUDIT.md)

---

## 2. Estado Inicial Inspecionado e Limitações de Rastreabilidade

- **Fatos observados na inspeção do workspace (`/home/asoares/Documentos/workspace/Hydra21`):**
  - Diretório `jonny-quest-ds2r/` possuía exatamente `40` arquivos antes desta atividade e **não** possui repositório Git inicializado (preservado sem inicialização).
  - Todos os `13` arquivos congelados do manifesto `COUNCIL-PREP-003 v0.1.2` — incluindo `ADR-DS2R-008.md` — estão presentes e íntegros em disco com hashes SHA-256 conferidos.
  - Os três repositórios irmãos (`herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`) permanecem intactos.
- **Limitações de rastreabilidade registradas:**
  - `SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES`.
  - Os textos verbatim de ambos os pareceres e as cópias dos bundles submetidos a Claude e Gemini não estão arquivados no workspace.
  - Os achados adicionais relatados do Claude (`CLAUDE-AIC-2026-007` a `CLAUDE-AIC-2026-020`) são registrados apenas como referências pendentes de arquivamento (`DS2R-FINDING-014`), sem descrições individuais não verificáveis.
  - A auditoria de paridade ([SUBMISSION_PARITY_AUDIT.md](SUBMISSION_PARITY_AUDIT.md)) classificou a entrega individual como **`EVIDÊNCIA INSUFICIENTE`** e confirmou **`CONFIRMADO`** para a integridade dos 13 arquivos no workspace local.

---

## 3. Convergências, Divergências e Achados Exclusivos

> **Regra de separação:** convergência de preocupação sobre um problema **não** implica concordância sobre a solução técnica.

### A. Convergências Principais (Identificadas Independentemente por Ambos os Conselheiros)

1. **Proveniência e ancestralidade científica (`DS2R-FINDING-002`):** necessidade de separar modalidade de ingestão de origem física do sinal, impedir promoção de replay sintético a evidência astronômica e rastrear ancestralidade por hash.
2. **Extensibilidade dos contratos `analysis/1` (`DS2R-FINDING-005`):** frente a `additionalProperties: false` e validadores estritos, qualquer extensão DS²R exige estratégia versionada compatível (avaliar sidecars versionados vs. `analysis/2`) e cadeia de hashes sem ciclos.
3. **Incerteza e metrologia (`DS2R-FINDING-009`):** necessidade de especificar orçamento formal de incertezas, covariâncias (condições de validade da soma quadrática) e precisão nominal única para a frequência de repouso de H I.
4. **Interoperabilidade (`DS2R-FINDING-007`):** necessidade de tratar compatibilidade de formatos (`cu8`/`cf32_le`), modalidades (`file_iq`/`rtlsdr`), distinção entre frequências RF/LO/banda base e o fato de que conversões de representação não aumentam ENOB nem recuperam informação perdida.
5. **Fronteiras arquiteturais (`DS2R-FINDING-008`):** necessidade de eliminar acoplamento indevido/inversão de dependência entre o núcleo DS²R e o `JobCoordinator` do `impossibles-observatory`.
6. **Validação DSP (`DS2R-FINDING-010`):** reconhecimento de que validações sintéticas com parâmetros restritos (`16 kHz / N=256 / M=32`) não substituem validação em perfis espectrais realistas de H I galáctico.
7. **Viabilidade instrumental H I / OH (`DS2R-FINDING-011`):** exigência de fundamentação física pela equação do radiômetro ($T_{\text{sys}}$, polarização, linearidade, saturação, RFI, estabilidade) e limites do método ON/OFF em H I galáctico, sem afirmar demonstração física atual de H I ou OH.
8. **Referenciais espectrais e política offline (`DS2R-FINDING-006`, `DS2R-FINDING-012`):** necessidade de especificação explícita de referenciais (`BARY`, `LSRK`, `LSRD`) e política offline verificada para Astropy e tabelas IERS.

---

### B. Divergências Técnicas — Tratamento Especial de `AUD-004`

- **Identificador consolidado:** `DS2R-FINDING-006` (`DEC-DS2R-006`)
- **Status técnico:** **`PENDENTE_DE_VALIDACAO_CIENTIFICA`** *(nenhuma fórmula escolhida por votação; `ADR-DS2R-004` e `ADR-DS2R-006` não alterados)*
- **Posição relatada do Claude (`CLAUDE-AIC-2026-005`):** questionou a aplicação simplificada de uma fórmula Doppler relativística 1D diretamente sobre a correção do observatório, destacando a necessidade de composição explícita das transformações, convenções de sinal rigorosas e tratamento correto do referencial LSR.
- **Posição relatada do Gemini (`AUD-004`):** recomendou composição relativística por fatores $(1 + z_i)$ ou utilização direta de `Astropy.SpectralCoord` com frames explícitos (`BARY` e `LSRK` discutidos como alternativas, não decisões aprovadas).
- **Plano de investigação científica registrado:**
  1. **Definição de referenciais:** formalizar `TOPO`, `GEO`, `HELIO`, `BARY` (ICRS), `LSRK` (cinemático) e `LSRD` (dinâmico), especificando o ápice solar adotado.
  2. **Convenções de sinal:** padronizar sinal de velocidade de aproximação vs. afastamento entre observador e alvo.
  3. **Velocidade radial e composição das correções:** verificar rigorosamente a transformação de frequência entre `TOPO → BARY → LSRK` e a conversão final para $v_{\text{radio}}$, $v_{\text{optical}}$ e $v_{\text{rel}}$, sem soma linear de velocidades.
  4. **Fontes científicas a consultar:** documentação oficial Astropy (`SpectralCoord`, `SkyCoord.radial_velocity_correction`), documentação CASA/NRAO (*Velocity Frames & Doppler Conventions*) e Hogg (1999).
  5. **Testes numéricos de referência:** suíte comparativa (regime galáctico $|v| \sim 100\text{ km/s}$ e regime relativístico $z \sim 0{,}1\text{–}1{,}0$) verificando preservação da frequência topocêntrica original.
  6. **Operação offline e IERS:** testar empiricamente Astropy em ambiente 100% sem rede, documentando versionamento e empacotamento local de tabelas IERS/efemérides.

---

### C. Achados Exclusivos (Preservados sem Descarte)

- **Exclusivos do Claude:**
  - `DS2R-FINDING-003` (`CLAUDE-AIC-2026-002`): formalização dos critérios verificáveis e metadados obrigatórios de `G-SCI-1..5`, `G-F6` e `is_scientifically_valid`.
  - `DS2R-FINDING-004` (`CLAUDE-AIC-2026-003`): revisão do uso de "Decisão consolidada" no `MASTER_DOCUMENT.md` enquanto os ADRs permanecem `PROPOSED`.
  - `DS2R-FINDING-010` (`CLAUDE-AIC-2026-004`): insuficiência da baseline `16 kHz / N=256 / M=32` (`SG-003.2`) para demonstrar adequação a H I galáctico.
  - `DS2R-FINDING-013`: separação explícita em três eixos (nível de evidência, resultado científico e ciclo de vida operacional).
  - Pontos específicos sobre limitações do método ON/OFF em H I galáctico difuso e planejamento explícito da primeira observação física de H I.
  - `DS2R-FINDING-014`: referências relatadas `CLAUDE-AIC-2026-007` a `CLAUDE-AIC-2026-020` (pendentes de arquivamento verbatim).
- **Exclusivos do Gemini:**
  - `DS2R-FINDING-001` (`GEMINI-AIC-2026-001`): relato de recebimento de 12 arquivos com ausência de `ADR-DS2R-008.md`.
  - `DS2R-FINDING-008` (`GEMINI-AIC-2026-004`): foco explícito na inversão de dependência entre o núcleo DS²R e `JobCoordinator` (`impossibles-observatory`).

---

## 4. Classificação dos Achados por Fase e Gate

| Categoria de Fase / Gate | Findings Consolidados | Observação |
| :--- | :--- | :--- |
| **1. Bloqueios potenciais da F0** | `DS2R-FINDING-001`, `DS2R-FINDING-002`, `DS2R-FINDING-003`, `DS2R-FINDING-004`, `DS2R-FINDING-014` | Paridade/arquivamento verbatim, proveniência sem ambiguidade, formalização mínima de gates e limpeza epistêmica antes de encerrar F0. |
| **2. Questões arquiteturais pré-implementação** | `DS2R-FINDING-005`, `DS2R-FINDING-007`, `DS2R-FINDING-008`, `DS2R-FINDING-013` | Estratégia de extensão `analysis/1` (sidecars vs. `analysis/2`), semântica de frequências/formatos, fronteira `ds2r-core` vs. `JobCoordinator` e separação de eixos de estado. |
| **3. Requisitos de engenharia e validação instrumental (F4–F6)** | `DS2R-FINDING-006`, `DS2R-FINDING-009`, `DS2R-FINDING-012` | Composição relativística/Doppler (`AUD-004`), orçamento de incertezas/covariâncias (`AUD-003`) e política offline de Astropy/IERS. |
| **4. Experimentos científicos e observacionais futuros (F5–F7)** | `DS2R-FINDING-010`, `DS2R-FINDING-011` | Revalidação DSP para perfis largos de H I galáctico, estudo pela equação do radiômetro, calibração/ON-OFF, 1ª observação física de H I e viabilidade experimental de OH. |
| **5. Melhorias recomendadas não bloqueantes** | Refinamentos menores de `DOC-AUDIT-001` (`AUD-006`, `AUD-007`, `AUD-008`) | Padronização tipográfica de marcadores, `enum ChannelState` no UML e limpeza manual da pasta vazia legada. |

---

## 5. Síntese de Encerramento

- **Estado da atividade:** `COUNCIL-SYNTHESIS-001 = PRELIMINARY_DOCUMENTAL_CONSOLIDATION_COMPLETED`.
- **Estado do projeto:** Fase `F0` permanece em avaliação; todos os 8 ADRs (`ADR-DS2R-001` a `ADR-DS2R-008`) permanecem `PROPOSED`; todas as 11 deliberações (`DEC-DS2R-001` a `DEC-DS2R-011`) permanecem `PENDENTE_DE_DELIBERACAO`; **nenhuma implementação está autorizada**.
- **Próximo passo condicionado à deliberação humana:** arquivamento dos pareceres verbatim e decisão humana sobre a ordem de resolução proposta em [COUNCIL_RESOLUTION_PLAN.md](COUNCIL_RESOLUTION_PLAN.md).

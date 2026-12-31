# PLANO DE RESOLUÇÃO PRIORIZADO — `COUNCIL-SYNTHESIS-001` (`v0.1.1`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-RESOLUTION-PLAN-001` |
| **Versão** | `0.1.1` *(evolução corretiva de `v0.1.0`, preservada em [archive/v0.1.0/COUNCIL_RESOLUTION_PLAN.md](archive/v0.1.0/COUNCIL_RESOLUTION_PLAN.md))* |
| **Data** | `2026-12-31` |
| **Autorização de Execução** | **NÃO AUTORIZADA** *(aguarda deliberação humana sobre `DEC-DS2R-001` a `DEC-DS2R-011`)* |

> **Preservação de Ordem:** A sequência das 8 etapas prioritárias da `v0.1.0` foi integralmente preservada, sendo enriquecida com separação explícita entre trabalho documental **(D)**, experimentação de software **(S)** e experimentação física **(F)**, além da análise não linear de dependências entre as fases `F0–F7`.

---

## 1. Matriz Explícita de Resolução (8 Etapas)

| Etapa | Pré-requisitos | Atividade Documental (D) | Atividade de Software (S) *(depende de autorização)* | Atividade Física (F) *(depende de hardware + autorização)* | Gate Necessário | Deliberação Humana Necessária | Entregável Verificável | Critério de Conclusão |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **1. Integridade e paridade das submissões** | Nenhum | Arquivar pareceres verbatim de Claude (`AIC-2026-001..020`) e Gemini; apurar entrega de `ADR-DS2R-008.md`; complementar matriz com `007..020`. | *Não aplicável* | *Não aplicável* | Gate F0 | `DEC-DS2R-001` | Pareceres verbatim arquivados + `SUBMISSION_PARITY_AUDIT` e matriz atualizadas | `SOURCE_REPORTS_STATUS` atualizado para arquivado e paridade deliberada. |
| **2. Proveniência e ancestralidade dos dados** | Etapa 1 | Revisar `ADR-DS2R-007` e `DATA_PROVENANCE.md` separando modalidade de ingestão, origem física e ancestralidade por hash. | Testes contratuais verificando bloqueio de promoção de replay sintético. | *Não aplicável* | Gate F0 (D) / Gate F3 (S) | `DEC-DS2R-002` | `ADR-DS2R-007` revisado + especificação de dimensões ortogonais de proveniência | Dimensões ortogonais definidas sem ambiguidade e validadas em testes (em F3). |
| **3. Governança documental e definição dos gates** | Etapa 1 | Revisar marcadores `Decisão consolidada` em `MASTER_DOCUMENT.md`; formalizar eixos (evidência, resultado, ciclo de vida) e critérios verificáveis de `G-SCI-1..5`, `G-F6` e `is_scientifically_valid`. | *Não aplicável* | *Não aplicável* | Gate F0 | `DEC-DS2R-003`, `DEC-DS2R-004` | `MASTER_DOCUMENT.md` revisado + `ADR-DS2R-004` e `VALIDATION_GATES.md` formalizados | Zero ambiguidade entre baseline Hydra21 e propostas DS²R; gates auditáveis. |
| **4. Contratos e interoperabilidade** | Etapas 2 e 3 | Especificar sidecars versionados vs. `analysis/2` (DAG de hashes sem ciclos), semântica de frequências RF/LO/baseband (`007.A`) e plano `cf32_le`/`rtlsdr` (`007.B`). | Evolução coordenada de leitores/schemas e testes E2E sem mocks nos 3 repositórios. | *Não aplicável* | Gate F0 (D) / Gate F3 (S) | `DEC-DS2R-005`, `DEC-DS2R-007` (`007.A`, `007.B`) | `ADR-DS2R-002` revisado + matriz de compatibilidade + suíte E2E (em F3) | Estratégia de extensão decidida sem quebra silenciosa nos consumidores existentes. |
| **5. Metrologia e referenciais espectrais (`AUD-003`, `AUD-004`)** | Etapas 3 e 4 | Executar plano de investigação científica de `AUD-004` (frames `TOPO`/`GEO`/`BARY`/`LSRK`/`LSRD`, sinais, composição relativística vs. `SpectralCoord`, política offline IERS) e orçamento de incertezas/covariâncias + $\nu_0(\text{H I})$. | Suíte numérica offline de referência (Astropy + casos analíticos relativísticos) em F4. | *Não aplicável* | Gate F0 (D) / Gate F4 (S) | `DEC-DS2R-006`, `DEC-DS2R-009` | Nota técnica `AUD-004` + orçamento de incertezas + suíte matemática offline (em F4) | Divergência `AUD-004` resolvida por validação numérica offline preservando frequência original. |
| **6. Arquitetura e fronteiras entre projetos (`AUD-005`)** | Etapas 3 e 4 | Corrigir inversão de dependência em `COMPONENT_DIAGRAM.md` e definir fronteira `ds2r-core` vs. `JobCoordinator`/SQLite (`ADR-DS2R-005` e `ADR-DS2R-003`). | Implementação modular e testes de concorrência/isolamento multi-canal em F2–F3. | *Não aplicável* | Gate F0 (D) / Gate F2–F3 (S) | `DEC-DS2R-008` | `COMPONENT_DIAGRAM.md`, `ADR-DS2R-005` e `ADR-DS2R-003` revisados | Fronteira sem acoplamento circular nem duplicação de orquestração. |
| **7. DSP e validação experimental** | Etapas 4 e 5 | Especificar perfis científicos realistas para H I galáctico (além de `16 kHz / N=256 / M=32`). | Ensaios sintéticos e replay com perfis largos, linha de base realista, RFI e clipping controlado. | *Não aplicável* | Gate F1 (D) / Gate F5 (S) | `DEC-DS2R-010` | Protocolo de perfis H I + relatório estatístico de revalidação DSP (em F5) | Detector validado em perfis galácticos realistas sem ajuste retroativo de limiares. |
| **8. Planejamento da 1ª observação física de H I (e avaliação de OH)** | Etapas 5, 6 e 7 | Formalizar orçamento de enlace pela equação do radiômetro ($T_{\text{sys}}$, polarização, linearidade, RFI) e estratégia de calibração (limites de ON/OFF vs. *frequency switching*). | *Suporte via pipeline validado em F3–F5* | Caracterização de bancada SDR/front-end, homologação física (`G-F6`) e 1ª campanha física controlada de H I; estudo experimental de OH em F7. | Gate F5 (D) / Gate F6–F7 (F) | `DEC-DS2R-011` | Plano de campanha H I + relatório de homologação física (`G-F6`) | Critérios físicos objetivos comprovados antes de qualquer alegação observacional. |

---

## 2. Análise de Dependências e Não-Linearidade das Fases (`F0–F7`)

As fases `F0` a `F7` **não** representam execução estritamente linear:

1. **Caminho bloqueante obrigatório:** `F0` (fechamento documental e deliberações `DEC-DS2R-001..009`) bloqueia qualquer implementação de software (`S`) em `F1–F5`. Da mesma forma, `F5` (calibração/qualidade) + disponibilidade de hardware bloqueiam experimentação física (`F`) em `F6` e `F7`.
2. **Frentes documentais paralelizáveis já preparáveis após `DEC-DS2R-001`:**
   - Governança e proveniência (Etapas 2 e 3) podem avançar em paralelo com a preparação técnica da investigação `AUD-004` e do orçamento de incertezas (Etapa 5 — parte documental `D`).
3. **Frentes de software paralelizáveis após aprovação do Gate F0:**
   - `F1` (Catálogo e Perfis) e `F2` (Modelo Multi-Canal) podem evoluir parcialmente em paralelo com o protótipo isolado de `F4` (módulo Python de transformações astrofísicas offline), convergindo na integração desktop de `F3` (`impossibles-observatory`).
4. **Separação estrita de autorização:** trabalho documental **(D)** pode ser preparado sob autorização de F0; experimentação de software **(S)** exige aprovação explícita de transição de gate; experimentação física **(F)** exige hardware real + aprovação dedicada do Gate `G-F6`.

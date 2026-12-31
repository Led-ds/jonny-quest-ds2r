# REGISTRO DE DELIBERAÇÕES HUMANAS PENDENTES — `COUNCIL-SYNTHESIS-001` (`v0.1.1`)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-DECISION-REGISTER-001` |
| **Versão** | `0.1.1` *(evolução corretiva de `v0.1.0`, preservada em [archive/v0.1.0/COUNCIL_DECISION_REGISTER.md](archive/v0.1.0/COUNCIL_DECISION_REGISTER.md))* |
| **Data** | `2026-12-31` |
| **Status dos Originais** | `SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES` |
| **Estado Geral** | **TODAS AS DECISÕES PERMANECEM `PENDENTE_DE_DELIBERACAO`** *(nenhuma decisão aprovada; nenhuma renumeração silenciosa executada)* |

---

## Decisões Submetidas à Deliberação Humana (`DEC-DS2R-001` a `DEC-DS2R-011`)

### `DEC-DS2R-001` — Arquivamento dos Pareceres Integrais e Paridade de `ADR-DS2R-008.md`
- **Questão a deliberar:** Como encerrar a pendência de paridade (13 vs. 12 arquivos) e arquivar os pareceres verbatim do Claude (`AIC-2026-001..020`) e do Gemini?
- **Achados relacionados:** `DS2R-FINDING-001` (`GEMINI-AIC-2026-001`), `DS2R-FINDING-014` (`CLAUDE-AIC-2026-007..020`).
- **Alternativas consideradas:**
  - *Alt. A:* Arquivar ambos os pareceres verbatim no repositório e submeter rodada complementar focada em `ADR-DS2R-008.md` ao Gemini para paridade plena.
  - *Alt. B:* Arquivar os pareceres verbatim e registrar exceção formal humana aceitando avaliação apenas do Claude para `ADR-DS2R-008.md` em F0 (reavaliando na Fase F6).
- **Consequências técnicas:** Sem os pareceres integrais, `CLAUDE-AIC-2026-007..020` permanecem sem rastreabilidade individual.
- **Evidências necessárias:** Arquivos verbatim dos dois pareceres e confirmação de envio/leitura de `ADR-DS2R-008.md`.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-002` — Separação de Proveniência (`source_kind`, Modalidade de Ingestão e Ancestralidade por Hash)
- **Questão a deliberar:** Adotar separação formal em dimensões ortogonais (`ingestion_modality`, `physical_origin`, `ancestry_sha256`) impedindo que replay de dados sintéticos seja promovido a evidência astronômica?
- **Achados relacionados:** `DS2R-FINDING-002` (`CLAUDE-AIC-2026-001`), `DS2R-FINDING-007` (`GEMINI-AIC-2026-005`).
- **Alternativas consideradas:**
  - *Alt. A:* Decompor `source_kind` em dimensões independentes + campo de ancestralidade por hash nos contratos futuros (`ADR-DS2R-007` / `ADR-DS2R-002`).
  - *Alt. B:* Manter `source_kind` legado em `spectrum/v1` e aplicar separação estrita apenas em `analysis/1` (ou `analysis/2`) e extensões DS²R.
- **Consequências técnicas:** Afeta validação de promoção nos gates científicos e compatibilidade com `SourceKind.java` e `iq_input.py`.
- **Evidências necessárias:** Revisão de `ADR-DS2R-007` e `ADR-DS2R-002` após arquivamento dos pareceres integrais.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-003` — Formalização da Máquina de Estados Científica e Definição dos Gates (`G-SCI-1..5`, `G-F6`)
- **Questão a deliberar:** Como formalizar critérios verificáveis, metadados obrigatórios e a separação entre nível de evidência, resultado científico (`CANDIDATE`/`NO_CANDIDATE`/`INCONCLUSIVE`) e ciclo de vida operacional?
- **Achados relacionados:** `DS2R-FINDING-003` (`CLAUDE-AIC-2026-002`), `DS2R-FINDING-013`.
- **Alternativas consideradas:**
  - *Alt. A:* Criar especificação formal da máquina de estados em revisão de `ADR-DS2R-004` e `VALIDATION_GATES.md` antes de encerrar F0.
  - *Alt. B:* Fechar critérios mínimos para `G-SCI-1..3` em F0 e condicionar `G-SCI-4..5` / `G-F6` a protocolos experimentais nas Fases F4–F6.
- **Consequências técnicas:** Define exatamente quando `is_scientifically_valid` bloqueia promoções e impede mistura de estados operacionais com alegações científicas.
- **Evidências necessárias:** Proposta revisada de `ADR-DS2R-004` sem limiares numéricos inventados.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-004` — Revisão Epistêmica de "Decisão Consolidada" no `MASTER_DOCUMENT.md`
- **Questão a deliberar:** Revisar os marcadores `**[Decisão consolidada]**` no `MASTER_DOCUMENT.md` para distinguir estritamente o que é baseline herdada do Hydra21 do que depende de aprovação formal dos ADRs `PROPOSED`?
- **Achados relacionados:** `DS2R-FINDING-004` (`CLAUDE-AIC-2026-003`).
- **Alternativas consideradas:**
  - *Alt. A:* Substituir `Decisão consolidada` por `Linha de base Hydra21` (para o já implementado) e `Proposta arquitetural` (para tudo que depende de `ADR-DS2R-001..008`).
  - *Alt. B:* Manter a taxonomia de `DOCUMENT_GOVERNANCE.md` adicionando sub-rótulo explícito de escopo (`Hydra21 existente` vs. `DS²R aprovado`).
- **Consequências técnicas:** Elimina ambiguidade de governança antes da publicação de `MASTER_DOCUMENT.md` v1.0.0.
- **Evidências necessárias:** Auditoria textual dos marcadores em `MASTER_DOCUMENT.md` e `AGENTS.md`.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-005` — Estratégia de Extensão de `analysis/1` (`AUD-001`: Sidecars Versionados vs. `analysis/2`)
- **Questão a deliberar:** Adotar artefatos sidecar versionados imutáveis vinculados por `analysis_id` + `manifest_sha256` ou evoluir o contrato científico para `analysis/2`?
- **Achados relacionados:** `DS2R-FINDING-005` (`CLAUDE-AIC-2026-006`, `GEMINI-AIC-2026-002`).
- **Alternativas consideradas:**
  - *Alt. A:* Sidecars versionados (ex.: `astrophysics.v1.json`, `profile.v1.json`) preservando `analysis/1` imutável e evitando hash autorreferencial via grafo acíclico direcionado (DAG).
  - *Alt. B:* Novo contrato major `analysis/2` com plano formal de migração e coexistência no `impossibles-observatory`.
  - *Alt. C:* Abordagem híbrida (sidecars para derivados astrofísicos/perfis + `analysis/2` apenas quando houver mudança estrutural de unidades/janelas).
- **Consequências técnicas:** Impacta `AnalysisPackageReader.java`, `CatalogService`, `spaceGhost-spectrum` e `ADR-DS2R-002`.
- **Evidências necessárias:** Especificação de cadeia de hashes sem ciclos e avaliação de impacto em `impossibles-observatory` v0.6.0.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-006` — Modelo Científico de Correção Doppler, Referenciais e Operação Offline (`AUD-004`)
- **Questão a deliberar:** Qual formulação exata de composição de redshift/correção Doppler, tratamento de `BARY`/`LSRK`/`LSRD` e política offline de Astropy/IERS será adotada?
- **Achados relacionados:** `DS2R-FINDING-006` (`CLAUDE-AIC-2026-005` vs. `GEMINI`), `DS2R-FINDING-012`.
- **Alternativas consideradas:**
  - *Alt. A:* Delegação integral a `Astropy.SpectralCoord` com frames explícitos (`TOPO → BARY/LSRK`), política offline empacotada e validação cruzada contra CASA/NRAO.
  - *Alt. B:* Composição relativística explícita por fatores $(1 + z_i)$ combinada com efemérides baricêntricas verificadas e testes numéricos de referência.
- **Consequências técnicas:** Define `ADR-DS2R-001` e `ADR-DS2R-006` e os testes matemáticos da Fase F4.
- **Evidências necessárias:** Conclusão do plano de investigação científica de `AUD-004` (`PENDENTE_DE_VALIDACAO_CIENTIFICA`) e testes numéricos offline de Astropy/IERS.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-007` — Semântica de Contratos de Frequência (`007.A`) e Interoperabilidade de Aquisição (`007.B`)
- **Nota de Revisão (`COUNCIL-CORRECTION-001`):** A investigação identificou que `DEC-DS2R-007` acopla dois domínios distintos com ciclos de decisão diferentes. Para preservar a rastreabilidade dos identificadores existentes **sem renumeração silenciosa**, mantém-se `DEC-DS2R-007` desdobrada explicitamente em dois subitens independentes (`007.A` e `007.B`). **Proposta de governança para deliberação humana:** aprovar a divisão formal em duas deliberações autônomas (criando `DEC-DS2R-012` para o item B e restringindo `DEC-DS2R-007` ao item A) ou manter permanentemente a notação `007.A` / `007.B`.
- **Achados relacionados:** `DS2R-FINDING-007` (`GEMINI-AIC-2026-005` + pontos do Claude), `DS2R-FINDING-002`.

#### `DEC-DS2R-007.A` — Semântica dos Contratos de Frequência (`AUD-002`)
- **Questão a deliberar:** Como modelar `rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz`, o significado de `null` (`desconhecido`, `não aplicável`, `não informado`, `não disponível`) e a compatibilidade retroativa de `center_frequency_hz` entre `capture/1`, `spectrum/v1` e `analysis/1`?
- **Alternativas consideradas:**
  - *Alt. A1:* Manter `center_frequency_hz` nos contratos legados e introduzir campos semanticamente separados em extensões DS²R / `analysis/2`.
  - *Alt. A2:* Harmonizar imediatamente a regra de `center_frequency_hz` (`> 0` vs. `>= 0` vs. `null`) entre `spectrum/v1` e `analysis/1` no `impossibles-observatory`.
- **Consequências técnicas:** Elimina a assimetria interna entre `SpectrumValidator.java` e `AnalysisPackageValidator.java` sem quebrar leitores existentes.
- **Evidências necessárias:** Matriz de compatibilidade retroativa dos 3 contratos sem alterar schemas nesta etapa.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

#### `DEC-DS2R-007.B` — Interoperabilidade de Formatos e Modalidades de Aquisição
- **Questão a deliberar:** Como coordenar o suporte multi-repositório a formatos de amostras (`cu8`, `cf32_le`) e modalidades/fontes (`file_iq`, `rtlsdr`) entre `herculoids-capture`, `spaceGhost-spectrum` e `impossibles-observatory` (preservando hashes, flags científicas e o fato de que conversão não aumenta ENOB)?
- **Alternativas consideradas:**
  - *Alt. B1:* Adicionar suporte streaming `cf32_le` no `spaceGhost-spectrum` (aditivo, sem quebra retroativa) e planejar `rtlsdr` junto com `DEC-DS2R-002` antes da Fase F6.
  - *Alt. B2:* Consolidar ambas as evoluções em pacote único de harmonização contratual na Fase F3.
- **Consequências técnicas:** Desbloqueia futuros receptores 12–16 bits (`cf32_le`) e aquisição física `rtlsdr` sem quebra nos testes atuais.
- **Evidências necessárias:** Especificação de compatibilidade cruzada entre os três repositórios Hydra21.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

- **Status consolidado de `DEC-DS2R-007`:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-008` — Fronteira Arquitetural entre `ds2r-core` e `Impossibles-Observatory` (`AUD-005`, `ADR-DS2R-005`)
- **Questão a deliberar:** Como estruturar `ds2r-core` (biblioteca Java independente de JavaFX, serviço externo ou outra arquitetura) eliminando a inversão de dependência com `JobCoordinator`?
- **Achados relacionados:** `DS2R-FINDING-008` (`GEMINI-AIC-2026-004`).
- **Alternativas consideradas:**
  - *Alt. A:* `ds2r-core` como módulo biblioteca Java 21+ puro (sem JavaFX) consumido pelo `impossibles-observatory`.
  - *Alt. B:* Coordenador em processo/serviço separado (Python ou Java) com interface CLI/IPC.
- **Consequências técnicas:** Define empacotamento, isolamento de sessões, evolução do bloqueio de 1 job por vez e fronteira de persistência SQLite.
- **Evidências necessárias:** Revisão de `COMPONENT_DIAGRAM.md` e fechamento de `ADR-DS2R-005` e `ADR-DS2R-003`.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-009` — Orçamento Formal de Incertezas, Covariâncias e Precisão Nominal de H I (`AUD-003`)
- **Questão a deliberar:** Qual orçamento mínimo de incertezas (com análise de covariâncias) e qual valor nominal canônico de $\nu_0(\text{H I})$ serão adotados como padrão?
- **Achados relacionados:** `DS2R-FINDING-009` (`GEMINI-AIC-2026-003` + ponto do Claude).
- **Alternativas consideradas:**
  - *Alt. A:* Padronizar $\nu_0(\text{H I})$ com fonte primária verificada (NIST/Splatalogue) e exigir orçamento explícito com covariâncias quando independência não for comprovada.
  - *Alt. B:* Adotar orçamento incremental (incerteza espectral + relógio PPM em F4; temperatura de sistema e calibração em F5).
- **Consequências técnicas:** Elimina divergência de `49 Hz` ($\approx 10{,}3\text{ m/s}$) entre `RA21-DM-001` e DS²R e padroniza reporte metrológico.
- **Evidências necessárias:** Consulta a fonte primária de espectroscopia e revisão metrológica formal.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-010` — Novo Protocolo de Validação DSP para Perfis Galácticos de H I
- **Questão a deliberar:** Autorizar o desenho de novos perfis científicos e protocolo de revalidação DSP (além da baseline `fs=16 kHz`, `N=256`, `M=32` do `SG-003.2`) antes de alegar prontidão do detector para H I galáctico?
- **Achados relacionados:** `DS2R-FINDING-010` (`CLAUDE-AIC-2026-004`).
- **Alternativas consideradas:**
  - *Alt. A:* Definir protocolo sintético dedicado a perfis largos de H I galáctico (bandas $\ge 2\text{ MHz}$, controle de linha de base e RFI) na Fase F1/F5.
  - *Alt. B:* Manter `SG-003.2` explicitamente restrito a teste de regressão de software e criar suíte científica separada para perfis astronômicos.
- **Consequências técnicas:** Evita extrapolação indevida da validação `SG-003.2` para sinais galácticos reais.
- **Evidências necessárias:** Especificação de perfis espectrais na Fase F1 e experimentos de software controlados.
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

---

### `DEC-DS2R-011` — Requisitos Instrumentais RF, Calibração (Limites de ON/OFF) e Autorização da 1ª Observação Física de H I
- **Questão a deliberar:** Quais requisitos mínimos de RF (equação do radiômetro, $T_{\text{sys}}$, polarização, linearidade, estabilidade, RFI) e qual estratégia de calibração (considerando limites de ON/OFF em H I galáctico difuso) serão exigidos antes de autorizar observações físicas de H I e estudos de OH?
- **Achados relacionados:** `DS2R-FINDING-011` (`GEMINI-AIC-2026-006` + pontos do Claude).
- **Alternativas consideradas:**
  - *Alt. A:* Priorizar exclusivamente a 1ª observação física controlada de H I (avaliando *frequency switching* vs. ON/OFF em alta latitude galáctica) em F6, mantendo OH restrito a estudo de orçamento de enlace em F7.
  - *Alt. B:* Condicionar qualquer campanha física a estudo prévio quantitativo pela equação do radiômetro e caracterização de RFI local.
- **Consequências técnicas:** Garante realismo observacional e impede promessas infundadas sobre detecção de H I ou OH.
- **Evidências necessárias:** Estudo quantitativo de orçamento de enlace e caracterização instrumental de bancada (Fase F6).
- **Decisor responsável:** Responsável humano (`Alex Soares / asoares`).
- **Status:** `PENDENTE_DE_DELIBERACAO`

# JONNY QUEST DS²R — Registro Formal de Deliberação Humana

---

## A. Identificação e Governança

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `COUNCIL-DELIBERATION-001` |
| **Versão** | `v0.1.6` |
| **Data** | `2026-12-31` |
| **Objetivo** | Organizar e fundamentar as 11 deliberações humanas (`DEC-DS2R-001` a `DEC-DS2R-011`, com `007` desdobrada em `007.A` e `007.B`) em 4 grupos temáticos para decisão individual pelo responsável humano. |
| **Escopo** | Exclusivamente governança documental da Fase `F0`. **Não** autoriza aprovação automática de ADRs, alteração de contratos, modificação de código ou início de implementação. |
| **Responsável pela Deliberação** | Alex Soares (`asoares`) |
| **Autoridade Decisória** | **Exclusivamente humana.** Recomendações do Antigravity e pareceres de Claude/Gemini são consultivos e nunca alteram o estado de uma decisão. |
| **Referências Documentais Congeladas** | Snapshot `COUNCIL-SYNTHESIS-001 v0.1.1` em [reference/v0.1.1/](reference/v0.1.1/) ([manifests/SHA256SUMS](manifests/SHA256SUMS)) + pacote `COUNCIL-PREP-003 v0.1.2` ([COUNCIL_REVIEW_PACKAGE.md](../COUNCIL_REVIEW_PACKAGE.md)). |
| **Regras de Alteração e Histórico** | `v0.1.0` (`2026-12-31`, SHA-256 `74a3d81944ccb7f83fc9b7419a77dbe5489597eabc815199d2b014d565f89cbc`): criação inicial com todas as 12 entradas em `PENDENTE_DE_DELIBERACAO`. `v0.1.1` (`2026-12-31`, SHA-256 `c3aefa7f7006fb9a2c1e29de8e033e4b8feedfa586402eddc473eebd66933bc7`, snapshot preservado em `archive/v0.1.1/`): registro exclusivo da deliberação humana de `DEC-DS2R-001` (`DELIBERADA_COM_CONDICOES`, Alt. A). `v0.1.2` (`2026-12-31`, SHA-256 `b9c569a764bdf505b7547970a1f7d61b5ec4fc85a8c84216c3872f0a52a44326`, snapshot preservado em `archive/v0.1.2/`): registro exclusivo da deliberação humana de `DEC-DS2R-003` (`DELIBERADA_COM_CONDICOES`, Alt. B e 5 condições, apoiada em `DEC_DS2R_003_TECHNICAL_REVIEW.md`). `v0.1.3` (`2026-12-31`, SHA-256 `3afe716d3bdc07ebfc3ea8c31d251da4d5a67a86dd347c791420f7904a5b48a4`, snapshot preservado em `archive/v0.1.3/`): referência ao registro formal da Condição 2 da `DEC-DS2R-001` ([DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md](DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md)). `v0.1.4` (`2026-12-31`, SHA-256 `f4a8ce79f06cd3eed185fb1c4ee3d2373ec0977d0d41f1d273eb7f301045bc16`, snapshot preservado em `archive/v0.1.4/`): registro exclusivo da deliberação humana de `DEC-DS2R-004` (`DELIBERADA_COM_CONDICOES`, Alt. A). `v0.1.5` (`2026-12-31`, SHA-256 `4728afdfaed0c49a6ef430888839c9171edbe46321863bbc2ff79e193539450b`, snapshot preservado em `archive/v0.1.5/`): registro das 4 deliberações humanas do Grupo B (`DEC-DS2R-002` Alt. B, `DEC-DS2R-005` Alt. C, `DEC-DS2R-007.A` Alt. A1, `DEC-DS2R-007.B` Alt. B1) e encerramento condicional do Gate `F0` como `ENCERRADO_COM_RESSALVAS_PARA_F1_DOC`. `v0.1.6` (`2026-12-31`): registro das 5 deliberações humanas finais dos Grupos C e D (`DEC-DS2R-009` Alt. B, `DEC-DS2R-006` condicionada a F4, `DEC-DS2R-008` Alt. A, `DEC-DS2R-010` Alt. C, `DEC-DS2R-011` Alt. C), encerrando todas as 12 entradas deliberativas (`12/12 DELIBERADA_COM_CONDICOES`, `0` pendentes), mantendo `8/8` ADRs em `PROPOSED`, `.git` ausente e repositórios irmãos intactos. Qualquer transição de estado exige instrução humana explícita e registro de justificativa, data e versão. |

---

## B. Estado Inicial Validado

Verificado diretamente nos documentos congelados em `reference/v0.1.1/` e em `docs/adr/proposed/`:

- **`COUNCIL-SYNTHESIS-001`:** `v0.1.1` (congelada e verificada em [COUNCIL_DELIBERATION_001_REFERENCE_FREEZE.md](COUNCIL_DELIBERATION_001_REFERENCE_FREEZE.md)).
- **Findings consolidados:** `14` (`DS2R-FINDING-001` a `DS2R-FINDING-014`).
- **Estado das decisões (`11` decisões originais / `12` entradas deliberativas com `007.A` e `007.B`):**
  - **`12/12` deliberadas com condições (`0` pendentes):** **`DEC-DS2R-001`** (`Alt. A`), **`DEC-DS2R-002`** (`Alt. B`), **`DEC-DS2R-003`** (`Alt. B`), **`DEC-DS2R-004`** (`Alt. A`), **`DEC-DS2R-005`** (`Alt. C`), **`DEC-DS2R-006`** *(condicionada à validação offline F4)*, **`DEC-DS2R-007.A`** (`Alt. A1`), **`DEC-DS2R-007.B`** (`Alt. B1`), **`DEC-DS2R-008`** (`Alt. A`), **`DEC-DS2R-009`** (`Alt. B`), **`DEC-DS2R-010`** (`Alt. C`) e **`DEC-DS2R-011`** (`Alt. C`).
- **ADRs:** `8/8` (`ADR-DS2R-001` a `ADR-DS2R-008`) permanecem em estado **`PROPOSED`** *(nenhuma promoção automática)*.
- **Fase do projeto:** Gate **`F0` = `ENCERRADO_COM_RESSALVAS_PARA_F1_DOC`** (abertura exclusiva de F1 em escopo documental/contratual em `jonny-quest-ds2r/`; **código de runtime e alterações nos 3 projetos irmãos permanecem NÃO AUTORIZADOS**).
- **Status dos pareceres originais:** `SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES`.

---

## C. Deliberações Organizadas por Grupo Temático

> **Legenda das Recomendações Técnicas do Antigravity (estritamente consultivas):**
> - `RECOMMENDED`: existe fundamentação técnica suficiente para recomendar a alternativa indicada.
> - `CONDITIONAL`: a adoção depende de validação técnica ou condição específica prévia.
> - `INSUFFICIENT_EVIDENCE`: evidências insuficientes para recomendar uma alternativa definitiva.

---

# GRUPO A — GOVERNANÇA E CRITÉRIOS DE EVIDÊNCIA

**Decisões:** `DEC-DS2R-001`, `DEC-DS2R-003`, `DEC-DS2R-004`  
**Objetivo:** Estabelecer regras de governança, rastreabilidade de evidências, separação estrita dos estados científicos/operacionais e distinção entre baseline Hydra21 e propostas DS²R.

---

## `DEC-DS2R-001` — Arquivamento dos Pareceres Integrais e Paridade de `ADR-DS2R-008.md`

1. **Identificador:** `DEC-DS2R-001`
2. **Título:** Arquivamento dos pareceres verbatim do Conselho e encerramento da divergência de paridade (13 vs. 12 arquivos / `ADR-DS2R-008.md`).
3. **Problema que precisa ser resolvido:** Os pareceres integrais de Claude e Gemini não estão arquivados no repositório (`CLAUDE-AIC-2026-007..020` sem texto verificável), e Gemini relatou ter recebido 12 arquivos (apontando ausência de `ADR-DS2R-008.md`), enquanto Claude relatou 13.
4. **Contexto e motivação:** A rastreabilidade integral de F0 e a paridade entre os dois conselheiros são pré-requisitos de governança definidos em `AI_COUNCIL.md` e `COUNCIL_REVIEW_PACKAGE.md` (§4.1).
5. **Finding(s) relacionados:** `DS2R-FINDING-001` (`GEMINI-AIC-2026-001`), `DS2R-FINDING-014` (`CLAUDE-AIC-2026-007..020`).
6. **ADR(s) relacionados:** `ADR-DS2R-008` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Arquivar ambos os pareceres verbatim no repositório e submeter rodada complementar focada em `ADR-DS2R-008.md` ao Gemini para paridade plena.
   - **Alt. B:** Arquivar os pareceres verbatim e registrar exceção formal humana aceitando avaliação apenas do Claude para `ADR-DS2R-008.md` em F0 (reavaliando na Fase F6).
8. **Vantagens:** *Alt. A* restaura paridade completa dos 13 arquivos e fecha `DS2R-FINDING-001`/`014` sem lacunas. *Alt. B* acelera F0 adiando revisão dupla de hardware para F6.
9. **Desvantagens e riscos:** *Alt. A* exige uma rodada adicional curta ao Gemini. *Alt. B* mantém assimetria documental sobre `ADR-DS2R-008.md` até F6.
10. **Consequências arquiteturais:** Impacta a confiabilidade da governança de `ADR-DS2R-008` (integração SDR e `AcquisitionCapability`).
11. **Consequências científicas:** Garante que nenhum apontamento oculto em `CLAUDE-AIC-2026-007..020` seja perdido.
12. **Projetos Hydra21 potencialmente afetados:** Nenhum imediatamente (`herculoids-capture` indiretamente em F6).
13. **Dependências de outras decisões:**
    - **Dependência técnica:** nenhuma. A `DEC-DS2R-001` não constitui pré-requisito técnico para a execução das demais decisões.
    - **Dependência de governança:** sua conclusão é recomendável para assegurar rastreabilidade e contexto completo nas demais deliberações.
    - **Bloqueio de governança:** o fechamento final de `F0` e a deliberação conclusiva da `DEC-DS2R-011` dependem da resolução formal das pendências da `DEC-DS2R-001`, conforme os critérios estabelecidos.
14. **Evidências disponíveis:** `SUBMISSION_PARITY_AUDIT.md` confirma 13/13 arquivos íntegros em disco (`ADR-DS2R-008.md` presente); paridade individual classificada como `EVIDÊNCIA INSUFICIENTE`.
15. **Evidências ainda necessárias:** Arquivos verbatim de Claude e Gemini + confirmação de leitura de `ADR-DS2R-008.md`.
16. **Recomendação técnica do Antigravity (`RECOMMENDED`):** **Alt. A.** *Justificativa:* baixo custo documental e elimina permanentemente a ressalva `EVIDÊNCIA INSUFICIENTE` e a lacuna de `CLAUDE-AIC-2026-007..020`. *Condição:* arquivar os pareceres originais sem edição.
17. **Critérios verificáveis para aceitar a decisão:** Pareceres verbatim salvos com SHA-256 registrado; matriz atualizada com `CLAUDE-AIC-2026-007..020`; status de `ADR-DS2R-008` no Gemini explicitamente deliberado.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. A`, `DELIBERADA_COM_CONDICOES` *(ver bloco formal abaixo; execução das condições ainda pendente)*.
19. **Justificativa humana:** Priorizar rastreabilidade documental, recuperação dos pareceres originais e cobertura complementar de `ADR-DS2R-008.md`, sem aceitar como comprovada uma paridade histórica que não possui evidência suficiente.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-001`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. A` *(aprovação da alternativa e das condições de governança; **não** significa que o arquivamento ou a revisão complementar já tenham sido executados)*
> - Justificativa: Priorizar rastreabilidade documental, recuperação dos pareceres originais e cobertura complementar de `ADR-DS2R-008.md`, sem aceitar como comprovada uma paridade histórica que não possui evidência suficiente.
> - Condições e restrições:
>   - **Condição 1 — Arquivamento verbatim:** Arquivar os pareceres originais de Claude e Gemini sem edição, normalização, reconstrução ou paráfrase. Quando recuperados, registrar SHA-256 individual e metadados mínimos de origem, data, conselheiro e identificação da rodada. Não criar arquivos que simulem pareceres originais enquanto os textos autênticos não estiverem disponíveis.
>   - **Condição 2 — Impossibilidade de recuperação:** Caso algum parecer original não possa ser recuperado: registrar formalmente a impossibilidade; identificar qual parecer não foi recuperado; registrar as tentativas de recuperação e as evidências disponíveis; não reconstruir o conteúdo com base em resumos, lembranças ou transcrições parciais; não classificar conteúdo reconstruído como parecer integral; preservar o estado `EVIDÊNCIA INSUFICIENTE` para o eixo afetado.
>   - **Condição 3 — Três dimensões independentes de auditoria:** Formalizar três dimensões que não podem ser confundidas: (1) `SUBMISSION_PARITY` — conjunto de arquivos efetivamente entregue a cada conselheiro (não declarar paridade histórica sem evidência verificável da submissão); (2) `REVIEW_COVERAGE` — documentos efetivamente avaliados por cada conselheiro, comprovados por seus pareceres ou registros verificáveis; (3) `SOURCE_REPORT_ARCHIVAL` — integridade, autenticidade e arquivamento dos pareceres originais, com SHA-256. Uma rodada complementar poderá melhorar `REVIEW_COVERAGE`, mas não comprova retroativamente `SUBMISSION_PARITY` da submissão original.
>   - **Condição 4 — Rodada complementar do Gemini:** Preparar uma revisão complementar focada em `ADR-DS2R-008.md`. O registro futuro deverá identificar: documento submetido; versão e SHA-256 do documento; escopo da solicitação; parecer original recebido; ressalvas e recomendações; confirmação explícita de cobertura do ADR. Essa revisão será consultiva e não representa aprovação, rejeição ou alteração automática de `ADR-DS2R-008`.
>   - **Condição 5 — Preservação do estado do ADR:** `ADR-DS2R-008` permanece em `PROPOSED` até deliberação humana própria. Nenhuma atualização do registro `DEC-DS2R-001` poderá alterar o estado de qualquer ADR.
> - Impactos aceitos: Manutenção das ressalvas de rastreabilidade (`SOURCE_REPORTS_STATUS = REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES` e `SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE`) e necessidade de execução posterior das atividades condicionantes antes do fechamento de `F0` e da deliberação conclusiva de `DEC-DS2R-011`.
> - Registro de execução da Condição 2: [DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md](DEC_DS2R_001_VERBATIM_RECOVERY_RECORD.md) (impossibilidade de recuperação dos pareceres *verbatim* formalmente registrada em `2026-12-31`, preservando `SOURCE_REPORTS_STATUS`, `SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE` e `SOURCE_REPORT_ARCHIVAL = EVIDÊNCIA INSUFICIENTE`, sem reconstrução de textos).
> - Pendências remanescentes *(em aberto)*:
>   - Caso cópias autênticas externas sejam localizadas futuramente: arquivamento *verbatim*, validação de autenticidade, cálculo de SHA-256 e complementação de `CLAUDE-AIC-2026-007..020`;
>   - Preparação e execução da revisão complementar do Gemini focada exclusivamente em `ADR-DS2R-008.md` (Condição 4 — melhora `REVIEW_COVERAGE`, mas não comprova retroativamente `SUBMISSION_PARITY`);
>   - Atualização final das dimensões `REVIEW_COVERAGE` e avaliação de impacto das limitações no fechamento de `F0` e na `DEC-DS2R-011`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR atualizado (`ADR-DS2R-008` e os demais 7 ADRs permanecem `PROPOSED`).

---

## `DEC-DS2R-003` — Formalização da Máquina de Estados Científica e Definição dos Gates (`G-SCI-1..5`, `G-F6`)

1. **Identificador:** `DEC-DS2R-003`
2. **Título:** Separação ortogonal entre nível de evidência, resultado científico e ciclo de vida operacional, com critérios verificáveis para `G-SCI-1..5`, `G-F6` e `is_scientifically_valid`.
3. **Problema que precisa ser resolvido:** `G-SCI-1..5`, `G-F6` e `is_scientifically_valid` foram citados sem especificação formal completa de transições, pré-condições e metadados obrigatórios, havendo risco de um único estado misturar ciclo de vida operacional, resultado científico e nível de evidência.
4. **Contexto e motivação:** Um único estado não pode representar simultaneamente: (a) **Nível de evidência** (`Signal Detected` → `Validated Result`), (b) **Resultado científico** (`CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE`), (c) **Ciclo de vida operacional** (`STAGING`, `COMPLETED`, `FAILED`, `CANCELLED`), (d) **Gates científicos** (`G-SCI-1..5`) e (e) **Validade científica** (`is_scientifically_valid`).
5. **Finding(s) relacionados:** `DS2R-FINDING-003` (`CLAUDE-AIC-2026-002`), `DS2R-FINDING-013`.
6. **ADR(s) relacionados:** `ADR-DS2R-004` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Criar especificação formal da máquina de estados com 3 eixos ortogonais + critérios verificáveis para `G-SCI-1..5` e `is_scientifically_valid` em revisão de `ADR-DS2R-004` e `VALIDATION_GATES.md` antes de encerrar F0.
   - **Alt. B:** Fechar formalmente os 3 eixos e critérios mínimos para `G-SCI-1..3` e `is_scientifically_valid` em F0, condicionando critérios quantitativos de `G-SCI-4..5` e `G-F6` a protocolos experimentais nas Fases F4–F6.
8. **Vantagens:** *Alt. A* fecha tudo em F0. *Alt. B* evita inventar limiares numéricos prematuros para `G-SCI-4..5`/`G-F6` enquanto fecha imediatamente a semântica ortogonal de estados e `G-SCI-1..3`.
9. **Desvantagens e riscos:** *Alt. A* corre risco de definir critérios rígidos para fases físicas antes de experimentos. *Alt. B* exige revisão formal posterior de `G-SCI-4..5`/`G-F6` antes de F5/F6.
10. **Consequências arquiteturais:** Define o modelo de domínio de `ScientificEvidence` e as regras de bloqueio no `impossibles-observatory` / `ds2r-core`.
11. **Consequências científicas:** Impede promoção indevida de `INCONCLUSIVE`, `NO_CANDIDATE`, artefatos com clipping ou dados sintéticos.
12. **Projetos Hydra21 potencialmente afetados:** `spaceGhost-spectrum` (`quality.json` / `is_scientifically_valid`), `impossibles-observatory` (exibição de estados), `jonny-quest-ds2r`.
13. **Dependências de outras decisões:** Depende de `DEC-DS2R-002` (proveniência), `DEC-DS2R-005` (contratos), `DEC-DS2R-006` (Doppler e referenciais científicos) e `DEC-DS2R-009` (incertezas e metrologia); impacta `DEC-DS2R-008`, `DEC-DS2R-010`, `DEC-DS2R-011`, `ADR-DS2R-004`, `spaceGhost-spectrum`, `impossibles-observatory` e `ds2r-core`. *(A deliberação da `DEC-DS2R-003` estabelece diretrizes e condições, mas **não** resolve nem substitui as deliberações dependentes.)*
14. **Evidências disponíveis:** Auditoria técnica de apoio [DEC_DS2R_003_TECHNICAL_REVIEW.md](DEC_DS2R_003_TECHNICAL_REVIEW.md) (SHA-256 `30e4823ada90a9dc1b455e9d608143c9174d4b34f6e2b2a40f13f946e45e85c5`), preservando integralmente a distinção entre `VERIFIED`, `PARTIALLY_VERIFIED`, `NOT_VERIFIED`, `REQUIRES_EXPERIMENT` e `REQUIRES_HUMAN_DECISION` (sem converter achados parciais em fatos confirmados); `analysis/1` já separa `operational_status` (`OK`/`DEGRADED`/`FAILED`), `scientific_outcome` e `is_scientifically_valid` (`quality.py`, `AnalysisPackageValidator.java`).
15. **Evidências ainda necessárias:** Especificação formal das transições, pré-condições e bloqueios dos quatro eixos; deliberações dependentes (`DEC-DS2R-002`, `005`, `006`, `009`); protocolos experimentais e evidências reproduzíveis das fases F4–F6 para critérios quantitativos de `G-SCI-4`, `G-SCI-5` e `G-F6`.
16. **Recomendação técnica do Antigravity (`RECOMMENDED`):** **Alt. B.** *Justificativa:* garante separação rigorosa dos eixos e critérios verificáveis para `G-SCI-1..3` e `is_scientifically_valid` já em F0 sem inventar limiares numéricos não comprovados para `G-SCI-4..5` e `G-F6`. *(Nota: a deliberação abaixo é escolha exclusivamente humana, não reclassificada como recomendação.)*
17. **Critérios verificáveis para aceitar a decisão:** Tabela formal separando os quatro eixos sem sobreposição, regras explícitas de bloqueio para `is_scientifically_valid=false`, `NO_CANDIDATE`, `INCONCLUSIVE` e dados sintéticos, e manutenção de `G-SCI-4`, `G-SCI-5` e `G-F6` como `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`.
18. **Campo reservado à deliberação humana:** Deliberado pelo responsável humano pelo projeto (Alex Soares / `asoares`) em `2026-12-31` — `Alt. B`, `DELIBERADA_COM_CONDICOES` *(ver bloco formal abaixo)*.
19. **Justificativa humana:** A alternativa B foi aprovada porque estabelece em F0 a separação semântica necessária entre execução operacional, qualidade técnica, resultado científico e nível de evidência, além de critérios verificáveis para os gates iniciais. Os critérios quantitativos dos gates dependentes de experimentação não devem ser arbitrados antecipadamente. Sua definição deverá ocorrer mediante protocolos e evidências reproduzíveis nas fases experimentais apropriadas. A decisão também estabelece limites explícitos para a interpretação de `is_scientifically_valid` e para a promoção de evidências.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-003`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. B` *(decisão humana aprovada; **não** autoriza implementação nem altera ADRs ou contratos nesta atividade)*
> - Justificativa: A alternativa B foi aprovada porque estabelece em F0 a separação semântica necessária entre execução operacional, qualidade técnica, resultado científico e nível de evidência, além de critérios verificáveis para os gates iniciais. Os critérios quantitativos dos gates dependentes de experimentação não devem ser arbitrados antecipadamente. Sua definição deverá ocorrer mediante protocolos e evidências reproduzíveis nas fases experimentais apropriadas. A decisão também estabelece limites explícitos para a interpretação de `is_scientifically_valid` e para a promoção de evidências.
> - Condições e restrições:
>   - **Condição 1 — Separação dos eixos:** Formalizar separadamente: (1) Ciclo de vida da execução operacional (`STAGING`, `COMPLETED`, `FAILED`, `CANCELLED`); (2) Saúde técnica/qualidade do sinal (`OK`, `DEGRADED`, `FAILED`); (3) Resultado científico (`CANDIDATE`, `NO_CANDIDATE`, `INCONCLUSIVE`); (4) Nível de evidência (`Signal Detected`, `Validated Result`). Não permitir que `operational_status` seja interpretado como ciclo de vida operacional quando sua semântica implementada representa qualidade técnica. Não presumir que esses conjuntos estejam completos ou que todas as transições já estejam aprovadas; a especificação formal deverá explicitar as transições permitidas, pré-condições e bloqueios.
>   - **Condição 2 — Escopo de `is_scientifically_valid`:** Definir `is_scientifically_valid` como condição necessária para os gates iniciais, mas insuficiente, isoladamente, para comprovar validade científica integral ou autorizar promoção para `Validated Result`. Regras obrigatórias: `false` bloqueia a promoção científica; `true` não representa aprovação automática dos gates posteriores; ausência de informação obrigatória não pode ser interpretada como aprovação; dados sintéticos devem permanecer identificados como sintéticos; a validade do processamento não pode ser confundida com a validade de uma observação astronômica. Não modificar a semântica dos contratos implementados nesta atividade.
>   - **Condição 3 — Proveniência e revisões:** Alinhar `G-SCI-1` e `G-SCI-2` com as regras de proveniência a serem deliberadas na `DEC-DS2R-002`. Preservar o princípio de revisão *append-only*, sem sobrescrever evidências, resultados ou revisões anteriores. A implementação concreta e os metadados definitivos continuam condicionados à aprovação dos contratos correspondentes.
>   - **Condição 4 — Gates experimentais:** Manter `G-SCI-4`, `G-SCI-5` e `G-F6` no estado `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`. Os critérios quantitativos deverão depender de protocolos experimentais, resultados reproduzíveis e evidências adequadas das fases F4–F6. Não inventar limiares numéricos ou declarar esses gates validados antecipadamente.
>   - **Condição 5 — Bloqueio de promoção indevida:** Impedir que: dados sintéticos sejam apresentados como observações astronômicas reais; resultados `INCONCLUSIVE` sejam promovidos a resultados validados; `NO_CANDIDATE` seja interpretado como falha operacional ou como evidência positiva; `is_scientifically_valid=true`, isoladamente, autorize a promoção para `Validated Result`. A promoção deverá respeitar todos os pré-requisitos científicos, metrológicos e de proveniência aplicáveis.
> - Referência à auditoria técnica de apoio: [DEC_DS2R_003_TECHNICAL_REVIEW.md](DEC_DS2R_003_TECHNICAL_REVIEW.md) (SHA-256 `30e4823ada90a9dc1b455e9d608143c9174d4b34f6e2b2a40f13f946e45e85c5`; classificações `VERIFIED`, `PARTIALLY_VERIFIED`, `NOT_VERIFIED`, `REQUIRES_EXPERIMENT` e `REQUIRES_HUMAN_DECISION` preservadas).
> - Impactos aceitos: Dependências abertas permanecem não resolvidas (`DEC-DS2R-002` proveniência, `DEC-DS2R-005` contratos, `DEC-DS2R-006` Doppler/referenciais, `DEC-DS2R-009` incertezas/metrologia) e impactos preservados sobre `DEC-DS2R-008`, `DEC-DS2R-010`, `DEC-DS2R-011`, `ADR-DS2R-004`, `spaceGhost-spectrum`, `impossibles-observatory` e `ds2r-core`.
> - Pendências remanescentes *(todas pendentes de deliberação ou especificação futura autorizada)*:
>   - Deliberações dependentes (`DEC-DS2R-002`, `DEC-DS2R-005`, `DEC-DS2R-006`, `DEC-DS2R-009`);
>   - Redação e aprovação futura da especificação formal de transições, pré-condições e bloqueios dos quatro eixos (`ADR-DS2R-004`, `VALIDATION_GATES.md`, `SCIENTIFIC_VALIDATION.md` — não modificados nesta atividade);
>   - Definição dos protocolos experimentais e evidências reproduzíveis das fases F4–F6 para `G-SCI-4`, `G-SCI-5` e `G-F6` (`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`).
> - Responsável pela decisão: Alex Soares (`asoares`) — responsável humano pelo projeto
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR atualizado (`ADR-DS2R-004` e os demais 7 ADRs permanecem `PROPOSED`).

---

## `DEC-DS2R-004` — Revisão Epistêmica de "Decisão Consolidada" no `MASTER_DOCUMENT.md`

1. **Identificador:** `DEC-DS2R-004`
2. **Título:** Eliminação de ambiguidade entre baseline existente do Hydra21 e propostas DS²R nos marcadores epistêmicos do `MASTER_DOCUMENT.md`.
3. **Problema que precisa ser resolvido:** O `MASTER_DOCUMENT.md` v0.1.0 utiliza o marcador `**[Decisão consolidada]**` em múltiplos capítulos enquanto todos os 8 ADRs do DS²R permanecem `PROPOSED`.
4. **Contexto e motivação:** A governança exige que nenhum leitor confunda fatos já implementados no Hydra21 com decisões aprovadas do DS²R.
5. **Finding(s) relacionados:** `DS2R-FINDING-004` (`CLAUDE-AIC-2026-003`).
6. **ADR(s) relacionados:** Transversal a `ADR-DS2R-001` a `ADR-DS2R-008` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Substituir `Decisão consolidada` por `Linha de base Hydra21` (para o já implementado e verificado) e `Proposta arquitetural` (para tudo que depende de `ADR-DS2R-001..008`).
   - **Alt. B:** Manter a taxonomia de `DOCUMENT_GOVERNANCE.md` adicionando sub-rótulo explícito de escopo (`Hydra21 existente` vs. `DS²R aprovado`).
8. **Vantagens:** *Alt. A* é mais clara e elimina o termo "consolidada" antes de haver ADRs `ACCEPTED`. *Alt. B* exige menos alteração na taxonomia já escrita em `DOCUMENT_GOVERNANCE.md`.
9. **Desvantagens e riscos:** *Alt. A* requer atualização sincronizada em `MASTER_DOCUMENT.md`, `DOCUMENT_GOVERNANCE.md` e `AGENTS.md`. *Alt. B* mantém termo potencialmente ambíguo.
10. **Consequências arquiteturais:** Nenhum impacto em código; clarifica governança documental antes da v1.0.0.
11. **Consequências científicas:** Garante rigor epistêmico entre convenções físicas estabelecidas, baseline de software e propostas pendentes.
12. **Projetos Hydra21 potencialmente afetados:** Apenas `jonny-quest-ds2r`.
13. **Dependências de outras decisões:** Independente; recomendada antes de publicar `MASTER_DOCUMENT.md` v1.0.0.
14. **Evidências disponíveis:** Inspeção direta de `MASTER_DOCUMENT.md`, `DOCUMENT_GOVERNANCE.md` e `AGENTS.md` (`AUD-006`).
15. **Evidências ainda necessárias:** Deliberação humana sobre a taxonomia preferida.
16. **Recomendação técnica do Antigravity (`RECOMMENDED`):** **Alt. A.** *Justificativa:* distingue de forma inequívoca o que é fato físico/baseline Hydra21 do que aguarda aprovação de ADR no DS²R, resolvendo também `AUD-006`.
17. **Critérios verificáveis para aceitar a decisão:** Taxonomia única definida em `DOCUMENT_GOVERNANCE.md` e `AGENTS.md`, sem nenhuma proposta `PROPOSED` rotulada como aprovada/consolidada.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. A`, `DELIBERADA_COM_CONDICOES` *(ver bloco formal abaixo)*.
19. **Justificativa humana:** Eliminar a ambiguidade epistêmica do termo "Decisão consolidada" antes de existirem ADRs aprovados, preservando integralmente os snapshots históricos, o estado `PROPOSED` dos 8 ADRs, a ausência de `.git` em `jonny-quest-ds2r`, a integridade dos repositórios irmãos e o condicionamento do encerramento de `F0` / início de `F1` à revisão dos rascunhos e autorização final humana.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-004`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. A`
> - Justificativa: Formalizar a substituição de `Decisão consolidada` pela distinção explícita entre `Linha de base Hydra21`, `Fato científico estabelecido`, `Decisão aprovada DS²R` *(apenas após deliberação humana)* e `Proposta arquitetural`, com sincronização já aplicada em [MASTER_DOCUMENT.md](../../master/MASTER_DOCUMENT.md) (`v0.1.1`), [DOCUMENT_GOVERNANCE.md](../DOCUMENT_GOVERNANCE.md) (`v0.1.1`) e [AGENTS.md](../../../AGENTS.md).
> - Condições e restrições:
>   - **Condição 1 — Snapshots históricos preservados:** manter intacto o snapshot `v0.1.0` de `MASTER_DOCUMENT.md` ([archive/v0.1.0/MASTER_DOCUMENT.md](../../master/archive/v0.1.0/MASTER_DOCUMENT.md), SHA-256 `a78395efdadb24ca1701dd0ed4651afd1c539e0f4e5fa7e7d9253e5770fea35e`) e todos os snapshots de `COUNCIL_DELIBERATION_001.md` (`v0.1.1`, `v0.1.2`, `v0.1.3`).
>   - **Condição 2 — Preservação de ADRs e Git:** manter `8/8` ADRs (`ADR-DS2R-001` a `ADR-DS2R-008`) em `PROPOSED`, manter `.git` ausente em `jonny-quest-ds2r` e manter os três repositórios irmãos intactos.
>   - **Condição 3 — Escopo restrito da deliberação:** manter todas as demais `9` entradas (`DEC-DS2R-002`, `005`, `006`, `007.A`, `007.B`, `008`, `009`, `010`, `011`) em `PENDENTE_DE_DELIBERACAO` e manter o encerramento de `F0` / início de `F1` condicionados à leitura dos rascunhos da rodada e à autorização final de Alex Soares.
> - Impactos aceitos: Atualização sincronizada da taxonomia epistêmica na documentação base do `jonny-quest-ds2r`, sem qualquer impacto em código, schemas ou repositórios irmãos.
> - Pendências remanescentes: Aplicar remoção das 2 ocorrências residuais de `Decisão consolidada` em `SCIENTIFIC_VALIDATION.md` somente quando Alex autorizar o diff proposto em [ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md](ADR_CONSOLIDATION_AND_4_AXES_DRAFT.md).
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR atualizado (`8/8` ADRs permanecem `PROPOSED`).

---

# GRUPO B — PROVENIÊNCIA E CONTRATOS

**Decisões:** `DEC-DS2R-002`, `DEC-DS2R-005`, `DEC-DS2R-007.A`, `DEC-DS2R-007.B`  
**Objetivo:** Definir origem dos dados, ancestralidade por hash, extensibilidade de contratos (`analysis/1` vs. `analysis/2`) e semântica rigorosa de frequências e formatos.

---

## `DEC-DS2R-002` — Separação de Proveniência (`ingestion_modality`, `physical_origin`, `ancestry_sha256`)

1. **Identificador:** `DEC-DS2R-002`
2. **Título:** Decomposição de `source_kind` em dimensões ortogonais de proveniência e cadeia de ancestralidade por hash.
3. **Problema que precisa ser resolvido:** Nos contratos atuais, `source_kind` mistura modalidade de ingestão (`file_iq`, `rtlsdr`) com origem física/científica (`synthetic`, captura física), abrindo risco de replay de dados sintéticos ser confundido com observação real.
4. **Contexto e motivação:** A separação explícita entre `ingestion_modality`, `physical_origin` e `ancestry_sha256` garante que replay (`file_iq`) de uma fixture sintética preserve eternamente `physical_origin = synthetic`, bloqueando promoção a evidência astronômica.
5. **Finding(s) relacionados:** `DS2R-FINDING-002` (`CLAUDE-AIC-2026-001`), `DS2R-FINDING-007` (`GEMINI-AIC-2026-005`).
6. **ADR(s) relacionados:** `ADR-DS2R-007` (`PROPOSED`), `ADR-DS2R-002` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Decompor `source_kind` em dimensões ortogonais (`ingestion_modality`, `physical_origin`, `ancestry_sha256`) nos contratos futuros (`ADR-DS2R-007` / `ADR-DS2R-002`).
   - **Alt. B:** Manter `source_kind` legado intacto em `spectrum/v1` e aplicar a separação ortogonal estrita em `analysis/1` (extensões) ou `analysis/2`.
8. **Vantagens:** *Alt. B* preserva 100% de compatibilidade retroativa com `spectrum/v1` enquanto impõe rigor total na trilha científica DS²R. *Alt. A* unifica todos os contratos mas exige migração em `spectrum/v1`.
9. **Desvantagens e riscos:** *Alt. A* quebra compatibilidade com `spectrum/v1`. *Alt. B* mantém campo legado simplificado em `spectrum/v1` (mitigado por `spectrum/v1` já ser classificado como legado/provisório).
10. **Consequências arquiteturais:** Impacta validação de proveniência em `spaceGhost-spectrum`, `impossibles-observatory` e `ds2r-core`.
11. **Consequências científicas:** Impede categoricamente que replay de dados sintéticos avance para `Spectral Line Identified` ou `Validated Result`.
12. **Projetos Hydra21 potencialmente afetados:** `herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`.
13. **Dependências de outras decisões:** Alimenta `DEC-DS2R-003` (gates científicos), `DEC-DS2R-005` (contratos) e `DEC-DS2R-007.B` (`rtlsdr`).
14. **Evidências disponíveis:** `analysis.v1.schema.json` já possui `ingestion_modality` e `scientific_origin` separados, porém restritos a `["file_iq", "synthetic"]`; `SourceKind.java` aceita apenas `synthetic` e `file_iq`.
15. **Evidências ainda necessárias:** Esquema formal de ancestralidade (`ancestry_sha256`) e taxonomia final de `physical_origin`.
16. **Recomendação técnica do Antigravity (`RECOMMENDED`):** **Alt. B.** *Justificativa:* preserva `spectrum/v1` intacto como contrato legado e introduz dimensões ortogonais + `ancestry_sha256` na camada científica DS²R/`analysis`, alinhando-se ao que já existe em `analysis/1`.
17. **Critérios verificáveis para aceitar a decisão:** Definição exata de `ingestion_modality`, `physical_origin` e `ancestry_sha256` em `ADR-DS2R-007`, com regra formal bloqueando promoção astronômica quando `physical_origin = synthetic`.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. B`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Preservar compatibilidade retroativa com `spectrum/v1` legado enquanto impõe separação ortogonal estrita (`ingestion_modality`, `physical_origin`, `ancestry_sha256`) na camada DS²R/`analysis`.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-002`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. B`
> - Justificativa: Preservar `spectrum/v1` legado e aplicar `ingestion_modality`, `physical_origin` e `ancestry_sha256` na camada DS²R/`analysis`.
> - Condições e restrições: Não modificar `spaceGhost-spectrum` nem `impossibles-observatory` nesta rodada; manter `ADR-DS2R-007` e `ADR-DS2R-002` em `PROPOSED` até deliberação individual; garantir bloqueio de promoção de dados `synthetic` mesmo sob `file_iq`.
> - Impactos aceitos: Coexistência controlada entre `source_kind` legado em `spectrum/v1` e dimensões ortogonais nos contratos/sidecars DS²R.
> - Pendências remanescentes: Spec formal dos sidecars em F1 e futura coordenação nos projetos irmãos somente em F3/F6 autorizadas.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-002` e `ADR-DS2R-007` permanecem `PROPOSED`).

---

## `DEC-DS2R-005` — Estratégia de Extensão de `analysis/1` (`AUD-001`: Sidecars Versionados vs. `analysis/2`)

1. **Identificador:** `DEC-DS2R-005`
2. **Título:** Escolha da estratégia de extensão do contrato científico `analysis/1` preservando integridade criptográfica sem ciclos.
3. **Problema que precisa ser resolvido:** `analysis/1` define `additionalProperties: false`, `FAIL_ON_UNKNOWN_PROPERTIES = true` (`AnalysisPackageReader.java:86`) e constantes fixas (`hann_periodic`, `doppler_correction="NONE"`, `normalized_iq_power_per_hz`), impedindo adições diretas dentro de `analysis-manifest.json`.
4. **Contexto e motivação:** O DS²R precisará persistir `AstrophysicalCorrection`, `SpectralProfile`, incertezas, novas janelas e futuras unidades calibradas sem quebrar os consumidores existentes nem introduzir hashes autorreferenciais.
5. **Finding(s) relacionados:** `DS2R-FINDING-005` (`CLAUDE-AIC-2026-006`, `GEMINI-AIC-2026-002`).
6. **ADR(s) relacionados:** `ADR-DS2R-002` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Sidecars versionados imutáveis (ex.: `astrophysics.v1.json`, `profile.v1.json`) vinculados por `analysis_id` + `manifest_sha256` em grafo acíclico direcionado (DAG), preservando `analysis/1` congelado.
   - **Alt. B:** Novo contrato major `analysis/2` com plano formal de migração e coexistência no `impossibles-observatory`.
   - **Alt. C:** Abordagem híbrida — sidecars versionados para derivados independentes (transformações astrofísicas, perfis, evidências) + `analysis/2` apenas quando houver mudança estrutural do núcleo espectral (novas janelas, unidades calibradas, `doppler_correction != "NONE"`).
8. **Vantagens:** *Alt. A* evita quebrar `impossibles-observatory v0.6.0`. *Alt. B* mantém pacote único autocontido. *Alt. C* isola derivados mutáveis/incrementais (sidecars) sem inflar `analysis/1`, reservando `analysis/2` para mudanças estruturais reais de DSP/calibração.
9. **Desvantagens e riscos:** *Alt. A* não resolve troca de janela/unidades dentro de `analysis/1` e traz risco de fragmentação se sem indexação. *Alt. B* exige migração antecipada no Java/Python antes mesmo de F4/F5. *Alt. C* exige governança clara sobre o que é sidecar vs. `analysis/2`.
10. **Consequências arquiteturais:** Define schema de catálogo SQLite, `LocalArtifactStore` e validadores no `impossibles-observatory` e `spaceGhost-spectrum`.
11. **Consequências científicas:** Garante que transformações astrofísicas nunca alterem o pacote espectral original (`analysis/1`), preservando imutabilidade e DAG sem ciclos.
12. **Projetos Hydra21 potencialmente afetados:** `spaceGhost-spectrum`, `impossibles-observatory`, `jonny-quest-ds2r`.
13. **Dependências de outras decisões:** Depende de `DEC-DS2R-002` (proveniência) e influencia `DEC-DS2R-007.A`, `DEC-DS2R-006` e `DEC-DS2R-008`.
14. **Evidências disponíveis:** `analysis.v1.schema.json`, `AnalysisPackageReader.java:86` e `AnalysisPackageValidator.java:18-22` comprovam rigidez estrita de `analysis/1`.
15. **Evidências ainda necessárias:** Especificação de descoberta/indexação de sidecars no catálogo SQLite e regra formal do DAG criptográfico (sem auto-hash).
16. **Recomendação técnica do Antigravity (`CONDITIONAL`):** **Alt. C (Híbrida).** *Justificativa:* transformações astrofísicas e evidências são naturalmente artefatos derivados em DAG apontando para `analysis_id` + `manifest_sha256` (zero ciclo de hash, zero quebra de `analysis/1`); já novas janelas DSP e unidades físicas calibradas (F5) justificam `analysis/2`. *Condição:* especificar formalmente o esquema de indexação e recuperação de pacotes incompletos em `ADR-DS2R-002`.
17. **Critérios verificáveis para aceitar a decisão:** Modelo de DAG de hashes sem autorreferência documentado + critério objetivo separando escopo de sidecar vs. `analysis/2`.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. C (Híbrida)`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Adotar sidecars imutáveis em DAG sem auto-hash para derivados independentes, reservando `analysis/2` apenas para mudanças estruturais reais do núcleo espectral.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-005`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. C (Híbrida)`
> - Justificativa: Sidecars imutáveis em DAG sem auto-hash para derivados; `analysis/2` reservado para mudanças estruturais reais.
> - Condições e restrições: Preservar `analysis/1` congelado sem quebra retroativa; garantir grafo estritamente acíclico (`analysis_id` + `analysis_manifest_sha256` + `parent_sidecar_sha256[]`) e revisões *append-only*; não alterar código dos projetos irmãos nesta rodada.
> - Impactos aceitos: Necessidade de especificar schema formal de envelope de sidecar DS²R em F1.
> - Pendências remanescentes: Aprovação individual de `ADR-DS2R-002` e eventual definição futura de gatilho de `analysis/2`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-002` permanece `PROPOSED`).

---

## `DEC-DS2R-007.A` — Semântica dos Contratos de Frequência (`AUD-002`)

1. **Identificador:** `DEC-DS2R-007.A` *(subitem preservado de `DEC-DS2R-007` sem renumeração silenciosa; deliberação inclui opção de promovê-lo a ID isolado mantendo `007.B` como `DEC-DS2R-012`)*
2. **Título:** Semântica explícita de `rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz`, `null` e compatibilidade de `center_frequency_hz`.
3. **Problema que precisa ser resolvido:** Existe assimetria contratual (`spectrum/v1` no Impossibles rejeita `center_frequency_hz = 0.0`, enquanto `capture/1`, `spaceGhost-spectrum` e `analysis/1` no próprio Impossibles aceitam `>= 0.0`) e sobrecarga semântica do campo único `center_frequency_hz`.
4. **Contexto e motivação:** Frequência absoluta de RF, referência de banda base, frequência do oscilador local (LO) e centro do espectro digital têm significados físicos distintos; da mesma forma, `null` pode significar desconhecido, não aplicável, não informado ou não disponível.
5. **Finding(s) relacionados:** `DS2R-FINDING-007` (parte A — `AUD-002` + ponto do Claude sobre RF/LO/baseband).
6. **ADR(s) relacionados:** `ADR-DS2R-002` (`PROPOSED`), `ADR-DS2R-006` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A1:** Manter `center_frequency_hz` nos contratos legados (`capture/1`, `spectrum/v1`, `analysis/1`) documentando a semântica de `null` e introduzir campos separados (`rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz`) em extensões DS²R / `analysis/2`.
   - **Alt. A2:** Harmonizar imediatamente a regra de `center_frequency_hz` (`> 0` vs. `>= 0` vs. `null`) entre `spectrum/v1` e `analysis/1` no `impossibles-observatory` além de separar os campos em DS²R.
8. **Vantagens:** *Alt. A1* evita tocar contratos implementados prematuramente. *Alt. A2* elimina também a assimetria interna já existente entre `SpectrumValidator.java` e `AnalysisPackageValidator.java`.
9. **Desvantagens e riscos:** Sem explicitar referenciais, unidades e sinais, qualquer convenção de frequência gera ambiguidade em transformações Doppler (`DEC-DS2R-006`).
10. **Consequências arquiteturais:** Define schemas de metadados de frequência e regras de validação em `DEC-DS2R-005`.
11. **Consequências científicas:** Evita confusão entre banda base digital (`0 Hz`) e sintonia RF real (`> 0 Hz`), garantindo rastreabilidade para `AstrophysicalCorrection`.
12. **Projetos Hydra21 potencialmente afetados:** `herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`.
13. **Dependências de outras decisões:** Depende de `DEC-DS2R-005` (onde vivem os novos campos); interage com `DEC-DS2R-006` (referenciais/sinais) e é ortogonal a `DEC-DS2R-007.B` (formatos binários).
14. **Evidências disponíveis:** `SpectrumValidator.java:132` (`<= 0.0` rejeitado) vs. `AnalysisPackageValidator.java:164` (`< 0.0` rejeitado) e `manifest.capture-v1.schema.json` (`minimum: 0`).
15. **Evidências ainda necessárias:** Definição de taxonomia para `null` (ex.: campo opcional `frequency_status` ou convenção estrita) e impacto de compatibilidade nos testes existentes.
16. **Recomendação técnica do Antigravity (`CONDITIONAL`):** **Alt. A1 + aprovação da separação formal de `007.A` e `007.B`.** *Justificativa:* preserva contratos atuais intactos durante F0 e introduz `rf_center_frequency_hz`, `baseband_center_frequency_hz` e `lo_frequency_hz` com referencial/unidade explícitos no contrato DS²R/`analysis/2`. *Condição:* explicitar semântica de `null` e coordenar com `DEC-DS2R-006`.
17. **Critérios verificáveis para aceitar a decisão:** Semântica de cada campo de frequência + significado de `null` documentados com unidades e referencial, sem quebra retroativa nos contratos vigentes.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. A1`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Manter `center_frequency_hz` nos contratos legados sem quebra retroativa e introduzir campos semânticos separados (`rf_center_frequency_hz`, `baseband_center_frequency_hz`, `lo_frequency_hz`) e semântica explícita de `null` em extensões/DS²R.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-007.A`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. A1`
> - Justificativa: Mantém `center_frequency_hz` legado; introduz campos semânticos separados e `null` explícito em extensões/DS²R.
> - Condições e restrições: Não alterar `spectrum-v1.schema.json`, `analysis.v1.schema.json` ou `SpectrumValidator.java` nesta rodada; documentar explicitamente os quatro significados possíveis de `null` (`unknown`, `not_applicable`, `not_provided`, `unavailable`).
> - Impactos aceitos: Assimetria histórica (`> 0` vs. `>= 0`) permanece isolada na camada legada e documentada.
> - Pendências remanescentes: Integração com `DEC-DS2R-006` (Doppler/referenciais) e aprovação individual de `ADR-DS2R-002`/`006`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-002` e `ADR-DS2R-006` permanecem `PROPOSED`).

---

## `DEC-DS2R-007.B` — Interoperabilidade de Formatos e Modalidades de Aquisição

1. **Identificador:** `DEC-DS2R-007.B` *(subitem preservado de `DEC-DS2R-007`; proposta de eventual promoção a `DEC-DS2R-012` mediante aprovação humana)*
2. **Título:** Harmonização multi-repositório de formatos de amostras (`cu8`, `cf32_le`) e modalidades/fontes (`file_iq`, `rtlsdr`).
3. **Problema que precisa ser resolvido:** `herculoids-capture` já produz `cf32_le` e `source_kind="rtlsdr"` em `capture/1`, mas `spaceGhost-spectrum` rejeita ambos e `impossibles-observatory` rejeita `rtlsdr`.
4. **Contexto e motivação:** Suportar `cf32_le` é necessário para futuros SDRs com maior ENOB/faixa dinâmica (mantendo explícito que converter `cu8 → cf32_le` não aumenta ENOB nem recupera informação), e suportar `rtlsdr` é bloqueante para aquisição física em F6.
5. **Finding(s) relacionados:** `DS2R-FINDING-007` (parte B — `GEMINI-AIC-2026-005`).
6. **ADR(s) relacionados:** `ADR-DS2R-002` (`PROPOSED`), `ADR-DS2R-008` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. B1:** Implementar suporte streaming `cf32_le` no `spaceGhost-spectrum` (aditivo, sem quebra retroativa) e coordenar `rtlsdr` em conjunto com `DEC-DS2R-002` antes da Fase F6.
   - **Alt. B2:** Consolidar ambas as harmonizações (`cf32_le` + `rtlsdr`) em pacote único de integração na Fase F3.
8. **Vantagens:** *Alt. B1* desacopla evolução binária (`cf32_le`, baixo risco) de mudança de enum de proveniência (`rtlsdr`, depende de `DEC-DS2R-002`). *Alt. B2* sincroniza releases dos 3 repositórios de uma só vez.
9. **Desvantagens e riscos:** *Alt. B2* atrasa suporte a `cf32_le` até o fechamento completo de proveniência de hardware.
10. **Consequências arquiteturais:** Altera apenas adaptadores de entrada (`iq_input.py`) e enums de proveniência nos consumidores após autorização de implementação.
11. **Consequências científicas:** Preserva faixa dinâmica real de ADCs de 12–16 bits sem quantização artificial em 8 bits, mantendo rastreabilidade de ENOB e clipping.
12. **Projetos Hydra21 potencialmente afetados:** `herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`.
13. **Dependências de outras decisões:** `rtlsdr` depende de `DEC-DS2R-002` (separação de proveniência); `cf32_le` é tecnicamente independente de `DEC-DS2R-007.A`.
14. **Evidências disponíveis:** Validado experimentalmente em `E2E-001` (`iq_input.py:249` rejeita `cf32_le`; `iq_input.py:44` e `SourceKind.java` rejeitam `rtlsdr`).
15. **Evidências ainda necessárias:** Plano de testes integrados `capture/1 (cf32_le) → spaceGhost → impossibles` sem mocks.
16. **Recomendação técnica do Antigravity (`RECOMMENDED`):** **Alt. B1.** *Justificativa:* `cf32_le` é evolução puramente aditiva no leitor Python sem quebra de schema, enquanto `rtlsdr` deve seguir exatamente o modelo ortogonal decidido em `DEC-DS2R-002`.
17. **Critérios verificáveis para aceitar a decisão:** Cronograma de harmonização aprovado sem alteração unilateral de schemas e com testes E2E definidos.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. B1`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Desacoplar a evolução aditiva de suporte a `cf32_le` da coordenação multi-repositório de `rtlsdr`, reservando `rtlsdr` para a preparação coordenada antes de F6.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-007.B`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. B1`
> - Justificativa: Desacopla evolução aditiva de `cf32_le` da coordenação de `rtlsdr` para F6.
> - Condições e restrições: Nenhuma modificação nos repositórios irmãos nesta rodada; preservar distinção rigorosa entre formato `cf32_le` e ENOB físico do ADC; condicionar `rtlsdr` nos consumidores à trilha de proveniência da `DEC-DS2R-002` antes de F6.
> - Impactos aceitos: `cf32_le` e `rtlsdr` permanecem não suportados no `spaceGhost-spectrum` até a fase autorizada de implementação (F3/F6).
> - Pendências remanescentes: Aprovação individual de `ADR-DS2R-002` e `ADR-DS2R-008` (após exceção/revisão complementar do Gemini antes de F6).
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-002` e `ADR-DS2R-008` permanecem `PROPOSED`).

---

# GRUPO C — CIÊNCIA E METROLOGIA

**Decisões:** `DEC-DS2R-006`, `DEC-DS2R-009`  
**Objetivo:** Preparar decisões sobre referenciais espectrais, composição Doppler (`AUD-004`), operação offline de Astropy/IERS, frequência nominal de H I e orçamento formal de incertezas e covariâncias.

---

## `DEC-DS2R-006` — Modelo Científico de Correção Doppler, Referenciais e Operação Offline (`AUD-004`)

1. **Identificador:** `DEC-DS2R-006`
2. **Título:** Definição do modelo de transformação de referenciais (`TOPO`/`GEO`/`HELIO`/`BARY`/`LSRK`/`LSRD`), composição Doppler e política offline Astropy/IERS.
3. **Problema que precisa ser resolvido:** Existe **divergência científica aberta (`AUD-004`)**: Claude questionou fórmula Doppler relativística 1D simplificada sobre a correção do observatório e exigiu composição explícita e tratamento rigoroso de LSR; Gemini recomendou composição relativística por fatores ou `Astropy.SpectralCoord` com frames explícitos. Adicionalmente, a dependência de tabelas IERS em ambiente 100% offline ainda não foi testada empiricamente.
4. **Contexto e motivação:** Erros de convenção de sinal, soma linear indevida de velocidades ou falha de efemérides offline comprometem toda a interpretação astrofísica na Fase F4.
5. **Finding(s) relacionados:** `DS2R-FINDING-006` (`CLAUDE-AIC-2026-005` vs. `GEMINI`), `DS2R-FINDING-012`.
6. **ADR(s) relacionados:** `ADR-DS2R-001` (`PROPOSED`), `ADR-DS2R-006` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Delegar transformações de referencial e velocidade a `Astropy.SpectralCoord` com frames explícitos (`TOPO → BARY/LSRK`), política offline empacotada e validação cruzada contra referências NRAO/CASA.
   - **Alt. B:** Implementar composição relativística explícita por fatores $(1 + z_i)$ combinada com efemérides baricêntricas verificadas e testes numéricos de referência.
8. **Vantagens:** *Alt. A* reduz risco de erro em astrometria posicional, segundos bissextos e precessão/nutação. *Alt. B* dá controle algébrico total sobre cada fator $(1 + z_i)$.
9. **Desvantagens e riscos:** *Alt. A* depende de empacotamento/versionamento offline de tabelas IERS (`RSK-06`). *Alt. B* aumenta complexidade de manutenção e risco de divergência astrométrica.
10. **Consequências arquiteturais:** Define dependências Python da Fase F4 e o schema do sidecar/derivado `AstrophysicalCorrection`.
11. **Consequências científicas:** Determina exatidão das velocidades radiais (`radio`, `optical`, `relativistic`) preservando a frequência topocêntrica original imutável.
12. **Projetos Hydra21 potencialmente afetados:** `spaceGhost-spectrum` (ou módulo astrofísico Python irmão), `impossibles-observatory` (exibição de eixos derivados).
13. **Dependências de outras decisões:** Relaciona-se com `DEC-DS2R-005` (persistência de `AstrophysicalCorrection`), `DEC-DS2R-007.A` (campos de frequência) e `DEC-DS2R-009` (incertezas de época/apontamento).
14. **Evidências disponíveis:** Equações de redshift e velocidades documentadas em `REDSHIFT_AND_DOPPLER.md`; divergência registrada como `PENDENTE_DE_VALIDACAO_CIENTIFICA`.
15. **Evidências ainda necessárias:** Plano de investigação científica de `AUD-004` executado: testes numéricos em regime galáctico e relativístico, verificação de sinais, comparação `BARY`/`LSRK`/`LSRD` e ensaio empírico offline do Astropy sem acesso à internet.
16. **Recomendação técnica do Antigravity (`INSUFFICIENT_EVIDENCE`):** **Adiar escolha definitiva de fórmula/biblioteca até execução dos testes numéricos de referência e teste offline de Astropy/IERS.** *Justificativa:* há divergência científica explícita entre os conselheiros (`AUD-004`) e nenhuma validação empírica offline de IERS executada ainda; não escolher fórmula por votação ou recomendação.
17. **Critérios verificáveis para aceitar a decisão:** Relatório de validação numérica comparando `SpectralCoord` e composição relativística em casos de referência (galáctico e relativístico) + prova de execução 100% offline com versão IERS registrada.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — **Diretriz condicionada à validação experimental em F4**, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Condicionar a escolha definitiva da fórmula e da biblioteca de correção Doppler/referenciais a testes numéricos e validação offline reproduzível de `Astropy.SpectralCoord` com tabelas IERS versionadas na Fase F4, sem fechar fórmula ou biblioteca antes da evidência.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES` *(Status científico: `PENDENTE_DE_VALIDACAO_CIENTIFICA` até evidência empírica em F4)*

> **Bloco de Deliberação Humana (`DEC-DS2R-006`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Condicionada à validação experimental em F4` *(sem escolha definitiva antecipada entre Alt. A e Alt. B)*
> - Justificativa: Diretriz de referenciais/Doppler condicionada a testes numéricos e validação offline de `Astropy.SpectralCoord` + tabelas IERS versionadas na Fase F4 (sem fechar fórmula/biblioteca antes da evidência).
> - Condições e restrições: Preservar sempre a frequência topocêntrica medida original; comprovar empiricamente operação 100% offline com empacotamento/versionamento de tabelas IERS; validar sinais e transformações `TOPO → BARY/LSRK` contra referências externas antes de encerrar `G-F4`.
> - Impactos aceitos: `AUD-004` permanece aberta como condicionante técnica de F4 sem bloquear o trabalho documental/contratual de F1.
> - Pendências remanescentes: Execução da suíte numérica e teste offline de Astropy/IERS na Fase F4; deliberação individual posterior de `ADR-DS2R-001` e `ADR-DS2R-006`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-001` e `ADR-DS2R-006` permanecem `PROPOSED`).

---

## `DEC-DS2R-009` — Orçamento Formal de Incertezas, Covariâncias e Frequência Nominal de H I (`AUD-003`)

1. **Identificador:** `DEC-DS2R-009`
2. **Título:** Definição da fonte primária para $\nu_0(\text{H I})$ e do orçamento formal de incertezas (instrumentais, observacionais e computacionais) com análise de covariâncias.
3. **Problema que precisa ser resolvido:** Existe diferença nominal de `49 Hz` ($\approx 10{,}3\text{ m/s}$) entre `RA21-DM-001` (`1420.4058 MHz`) e DS²R (`1420.405751 MHz`), e falta orçamento quantitativo de incertezas (ENBW, PPM, SNR, UTC, apontamento, $T_{\text{sys}}$, calibração) com tratamento explícito de covariâncias.
4. **Contexto e motivação:** Sem distinguir incertezas instrumentais, observacionais e computacionais e sem verificar independência estatística antes de aplicar soma quadrática, as estimativas de frequência e velocidade não são metrologicamente auditáveis.
5. **Finding(s) relacionados:** `DS2R-FINDING-009` (`GEMINI-AIC-2026-003` + ponto do Claude sobre incertezas/covariâncias).
6. **ADR(s) relacionados:** `ADR-DS2R-001` (`PROPOSED`), `ADR-DS2R-007` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Adotar fonte primária verificada (NIST/Splatalogue) para $\nu_0(\text{H I})$ e OH e especificar orçamento completo com matriz/termos de covariância desde F4.
   - **Alt. B:** Adotar valor canônico único de $\nu_0(\text{H I})$ em F1 e aplicar orçamento incremental (incertezas espectrais/computacionais + relógio PPM em F4; incertezas radiométricas $T_{\text{sys}}$/calibração em F5).
8. **Vantagens:** *Alt. B* alinha a maturidade do orçamento de incertezas à chegada real dos modelos de calibração (F5) sem atrasar F1/F4, mantendo covariâncias explícitas em ambos os estágios.
9. **Desvantagens e riscos:** *Alt. B* exige versionamento claro do esquema de incertezas entre F4 e F5.
10. **Consequências arquiteturais:** Define campos de incerteza nos derivados `AstrophysicalCorrection` e nos relatórios de calibração.
11. **Consequências científicas:** Garante distinção rigorosa entre resolução, precisão, exatidão, repetibilidade, estabilidade e incerteza de medição.
12. **Projetos Hydra21 potencialmente afetados:** `spaceGhost-spectrum`, `impossibles-observatory` (exibição de incertezas), `jonny-quest-ds2r`.
13. **Dependências de outras decisões:** Interage com `DEC-DS2R-006` (incertezas de época/apontamento na correção Doppler) e `DEC-DS2R-011` (incerteza de $T_{\text{sys}}$ e calibração RF).
14. **Evidências disponíveis:** Divergência nominal `1420.4058` vs. `1420.405751 MHz` verificada em disco (`RA21-DM-001` vs. `MASTER_DOCUMENT.md`).
15. **Evidências ainda necessárias:** Verificação direta de fonte primária (NIST / Splatalogue / literatura de espectroscopia) para H I e OH e revisão metrológica formal.
16. **Recomendação técnica do Antigravity (`CONDITIONAL`):** **Alt. B.** *Justificativa:* unifica imediatamente a referência primária de $\nu_0$ em F1 e introduz incertezas espectrais/astrométricas com covariâncias em F4, completando com termos radiométricos em F5. *Condição:* verificação direta da fonte primária antes de fixar o valor numérico canônico.
17. **Critérios verificáveis para aceitar a decisão:** Fonte primária verificada citada com precisão em Hz + equações explícitas de orçamento de incerteza e condições de validade da soma quadrática documentadas.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. B`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Adotar valor canônico único de $\nu_0(\text{H I})$ verificado em fonte primária e aplicar orçamento incremental de incertezas com covariâncias explícitas nas Fases F4 e F5.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-009`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. B`
> - Justificativa: Valor canônico único de $\nu_0(\text{H I})$ verificado em fonte primária; orçamento incremental de incertezas com covariâncias explícitas em F4/F5.
> - Condições e restrições: Confirmar $\nu_0(\text{H I})$ (e OH) diretamente em fonte primária (NIST/Splatalogue) antes de ratificar o catálogo F1; não aplicar soma quadrática sem análise de independência/covariância; manter `schemas/proposed/*` como propostos até ratificação.
> - Impactos aceitos: Resolução definitiva da divergência nominal de `49 Hz` (`RA21-DM-001` vs. DS²R) no catálogo F1 e versionamento explícito do esquema de incertezas entre F4 (espectral/PPM) e F5 (radiométrico).
> - Pendências remanescentes: Consulta verificável da fonte primária para $\nu_0$ e $\sigma(\nu_0)$; deliberação individual posterior de `ADR-DS2R-001` e `ADR-DS2R-007`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-001` e `ADR-DS2R-007` permanecem `PROPOSED`).

---

# GRUPO D — ARQUITETURA, DSP E INSTRUMENTAÇÃO

**Decisões:** `DEC-DS2R-008`, `DEC-DS2R-010`, `DEC-DS2R-011`  
**Objetivo:** Preparar decisões sobre fronteira arquitetural de `ds2r-core`, perfis DSP adequados para H I galáctico e requisitos instrumentais/experimentais para a primeira observação física de H I (e futura avaliação de OH).

---

## `DEC-DS2R-008` — Fronteira Arquitetural entre `ds2r-core` e `Impossibles-Observatory` (`AUD-005`)

1. **Identificador:** `DEC-DS2R-008`
2. **Título:** Definição da fronteira modular, independência de JavaFX e direção de dependência entre `ds2r-core` e `JobCoordinator`.
3. **Problema que precisa ser resolvido:** `COMPONENT_DIAGRAM.md` ilustra `DS2R_CORE` chamando `IO_JOB (JobCoordinator)` dentro do `impossibles-observatory` (inversão de dependência), enquanto `JobCoordinator` é hoje interno à aplicação desktop JavaFX e travado em 1 job por vez.
4. **Contexto e motivação:** O domínio científico e a coordenação multi-canal do DS²R devem ser independentes de JavaFX, executáveis fora da UI desktop e livres de duplicação de orquestração/persistência SQLite.
5. **Finding(s) relacionados:** `DS2R-FINDING-008` (`GEMINI-AIC-2026-004`).
6. **ADR(s) relacionados:** `ADR-DS2R-005` (`PROPOSED`), `ADR-DS2R-003` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** `ds2r-core` como biblioteca Java 21+ pura (sem dependência de JavaFX) consumida pelo `impossibles-observatory` (UI desktop aponta para `ds2r-core`; integração com Python via processos isolados sem shell e contratos versionados).
   - **Alt. B:** Coordenador DS²R como processo/serviço externo (Python ou Java) com interface CLI/IPC consumida pelo `impossibles-observatory`.
8. **Vantagens:** *Alt. A* reutiliza o investimento já validado em Java 21/SQLite/`ProcessBuilder` (`IO-005`/`IO-006`) sem criar um segundo orquestrador nem IPC adicional. *Alt. B* desacopla completamente o ciclo de vida da JVM se o coordenador precisar rodar headless em servidor dedicado.
9. **Desvantagens e riscos:** *Alt. A* exige refatoração futura controlada para extrair portas de orquestração sem JavaFX. *Alt. B* introduz custo operacional de daemon/IPC para uma estação offline local.
10. **Consequências arquiteturais:** Define empacotamento, isolamento de sessões, evolução do bloqueio de 1 job por vez e fronteira do catálogo SQLite.
11. **Consequências científicas:** Garante que regras científicas/gates residam no núcleo de domínio testável headless, jamais acoplados à camada visual.
12. **Projetos Hydra21 potencialmente afetados:** `impossibles-observatory`, `jonny-quest-ds2r` (indiretamente `spaceGhost-spectrum` e `herculoids-capture` via CLI).
13. **Dependências de outras decisões:** Depende de `DEC-DS2R-003` (gates) e `DEC-DS2R-005` (contratos); não bloqueia trabalho documental de `DEC-DS2R-006`/`009`.
14. **Evidências disponíveis:** Inspeção de `JobCoordinator.java` (acoplado a SQLite/CatalogService/1 job) e `COMPONENT_DIAGRAM.md` (`AUD-005`).
15. **Evidências ainda necessárias:** Deliberação humana sobre `ADR-DS2R-005` (stack tecnológica) e desenho de módulos sem JavaFX.
16. **Recomendação técnica do Antigravity (`CONDITIONAL`):** **Alt. A.** *Justificativa:* evita duplicar `JobCoordinator` e catálogo SQLite, preserva empacotamento desktop offline (`jpackage`) e corrige a inversão de dependência mantendo `ds2r-core` 100% independente de JavaFX. *Condição:* aprovação humana formal de Java 21+ em `ADR-DS2R-005` (ainda em aberto).
17. **Critérios verificáveis para aceitar a decisão:** Diagrama de componentes revisado com dependência unidirecional `impossibles-observatory → ds2r-core` e fronteira de persistência/concorrência definida em `ADR-DS2R-005`.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. A`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Estruturar `ds2r-core` como biblioteca Java 21+ pura sem dependência de JavaFX, consumida pelo `impossibles-observatory`, eliminando qualquer inversão de dependência contra `JobCoordinator`.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-008`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. A`
> - Justificativa: `ds2r-core` como biblioteca Java 21+ pura sem JavaFX, consumida pelo observatório; sem inversão de dependência.
> - Condições e restrições: Nenhuma criação de código ou alteração em `impossibles-observatory` nesta rodada; integração com Python/C++ estritamente por processos sem shell (`ProcessBuilder`) e contratos versionados; manter `ADR-DS2R-003` e `ADR-DS2R-005` em `PROPOSED` até deliberação individual.
> - Impactos aceitos: Futura refatoração controlada de fronteiras de orquestração apenas em fase de código autorizada (F2/F3).
> - Pendências remanescentes: Atualização futura de `COMPONENT_DIAGRAM.md` e deliberação individual de `ADR-DS2R-003` e `ADR-DS2R-005`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-003` e `ADR-DS2R-005` permanecem `PROPOSED`).

---

## `DEC-DS2R-010` — Novo Protocolo de Validação DSP para Perfis Galácticos de H I

1. **Identificador:** `DEC-DS2R-010`
2. **Título:** Definição de perfis DSP científicos e protocolo de revalidação estatística para H I galáctico (além da baseline `SG-003.2`).
3. **Problema que precisa ser resolvido:** A validação estatística existente no `spaceGhost-spectrum` (`SG-003.2`: `fs=16 kHz`, `N=256`, `M=32`) utiliza parâmetros sintéticos restritos que não demonstram adequação a perfis largos de H I galáctico (tipicamente dezenas a centenas de km/s em bandas $\ge 2\text{ MHz}$).
4. **Contexto e motivação:** Separar rigorosamente testes de regressão de software (baseline congelada) de validação computacional em perfis astronômicos realistas com linha de base, RFI e clipping.
5. **Finding(s) relacionados:** `DS2R-FINDING-010` (`CLAUDE-AIC-2026-004`).
6. **ADR(s) relacionados:** `ADR-DS2R-004` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Definir protocolo sintético dedicado a perfis largos de H I galáctico (bandas $\ge 2\text{ MHz}$, múltiplos componentes gaussianos, linha de base realista, RFI e clipping) para execução na Fase F1/F5.
   - **Alt. B:** Manter `SG-003.2` explicitamente restrito a teste de regressão de software e criar suíte científica separada de perfis galácticos antes de qualquer alegação em H I real.
   - **Alt. C *(proposta do Antigravity)*:** Combinar Alt. A e Alt. B — congelar `SG-003.2` como regressão de software e exigir o novo protocolo galáctico como critério obrigatório de saída do Gate F5 (experimento computacional separado de validação física).
8. **Vantagens:** *Alt. C* preserva 100% da regressão existente no `spaceGhost-spectrum` enquanto impede extrapolação indevida para H I galáctico real.
9. **Desvantagens e riscos:** Requer esforço computacional e desenho cuidadoso de famílias sintéticas na Fase F5 (não pode alterar limiares retroativamente).
10. **Consequências arquiteturais:** Introduz `SpectralProfile` parametrizado em F1 e protocolo estatístico adicional no `spaceGhost-spectrum`.
11. **Consequências científicas:** Evita falsos negativos/positivos em perfis largos de H I galáctico cuja largura excede janelas estreitas.
12. **Projetos Hydra21 potencialmente afetados:** `spaceGhost-spectrum`, `jonny-quest-ds2r`.
13. **Dependências de outras decisões:** Depende de `DEC-DS2R-003` (gates) e `DEC-DS2R-005` (suporte a parâmetros de perfil); é pré-requisito computacional de `DEC-DS2R-011`.
14. **Evidências disponíveis:** `candidates.json` do `spaceGhost-spectrum` já declara explicitamente que `SG-PROTO-003.2` não se estende a outras configurações DSP.
15. **Evidências ainda necessárias:** Desenho dos perfis galácticos realistas e execução de experimentos computacionais controlados (Fase F1/F5).
16. **Recomendação técnica do Antigravity (`RECOMMENDED`):** **Alt. C (proposta combinada).** *Justificativa:* mantém intacta a suíte de regressão `SG-003.2` e estabelece honestidade estatística para H I galáctico antes de qualquer campanha física.
17. **Critérios verificáveis para aceitar a decisão:** Protocolo de perfis galácticos especificado com sementes fixas, controles negativos/RFI e critérios congelados antes da avaliação.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. C`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Congelar `SG-003.2` estritamente como teste de regressão de software e exigir novo protocolo DSP dedicado a perfis galácticos largos de H I como critério obrigatório na Fase F5.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-010`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. C`
> - Justificativa: Congelar `SG-003.2` como regressão de software; exigir protocolo DSP galáctico para H I na Fase F5.
> - Condições e restrições: Não alterar `spaceGhost-spectrum` nesta rodada; não extrapolar `SG-003.2` (`16 kHz`, `N=256`, `M=32`) para alegações em H I galáctico real; manter separação estrita entre validação computacional (F5) e validação física (F6).
> - Impactos aceitos: Necessidade de projetar e congelar protocolo sintético galáctico (bandas $\ge 2\text{ MHz}$, múltiplos componentes, linha de base, RFI e clipping) antes da saída de F5.
> - Pendências remanescentes: Especificação experimental do protocolo galáctico em F5 e deliberação individual de `ADR-DS2R-004`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-004` permanece `PROPOSED`).

---

## `DEC-DS2R-011` — Requisitos Instrumentais RF, Calibração e Autorização da 1ª Observação Física de H I

1. **Identificador:** `DEC-DS2R-011`
2. **Título:** Definição de requisitos instrumentais RF (equação do radiômetro, $T_{\text{sys}}$, polarização, linearidade, estabilidade, RFI), estratégia de calibração (limites de ON/OFF) e critérios da 1ª observação física de H I (com OH mantido em estudo futuro).
3. **Problema que precisa ser resolvido:** Ainda não há caracterização instrumental de bancada, orçamento quantitativo de enlace pela equação do radiômetro nem protocolo de calibração definido (considerando que H I galáctico é difuso no céu, limitando o método ON/OFF clássico).
4. **Contexto e motivação:** Impedir qualquer promessa infundada de detecção física de H I ou OH, separando estritamente requisitos de software, experimentos computacionais e validações físicas de hardware.
5. **Finding(s) relacionados:** `DS2R-FINDING-011` (`GEMINI-AIC-2026-006` + pontos do Claude sobre RF/RFI/ON-OFF/OH/H I).
6. **ADR(s) relacionados:** `ADR-DS2R-008` (`PROPOSED`), `ADR-DS2R-004` (`PROPOSED`).
7. **Alternativas disponíveis:**
   - **Alt. A:** Priorizar exclusivamente a 1ª observação física controlada de H I em F6 (avaliando *frequency switching* vs. ON/OFF em alta latitude galáctica), mantendo OH restrito a estudo de orçamento de enlace em F7.
   - **Alt. B:** Condicionar qualquer campanha física (H I ou OH) a estudo quantitativo prévio pela equação do radiômetro ($T_{\text{sys}}$, ganho, área efetiva, perdas RF, polarização, linearidade, estabilidade) e caracterização de RFI local.
   - **Alt. C *(proposta do Antigravity)*:** Adotar Alt. B como pré-requisito documental/bancada obrigatório de `G-F6` e aplicar o foco sequencial da Alt. A (1ª campanha física exclusivamente em H I; OH somente após validação experimental de sensibilidade em F7).
8. **Vantagens:** *Alt. C* combina rigor físico quantitativo com escopo realista para estação amadora.
9. **Desvantagens e riscos:** Exige tempo de bancada, instrumentos de teste RF (ex.: carga fria/quente ou gerador calibrado) e ambiente de RFI caracterizado antes da primeira campanha.
10. **Consequências arquiteturais:** Define metadados obrigatórios de `AcquisitionCapability` e critérios físicos do Gate `G-F6`.
11. **Consequências científicas:** Garante que a 1ª observação física de H I possua controle de linha de base válido, exclusão de RFI e verificação de deriva Doppler.
12. **Projetos Hydra21 potencialmente afetados:** `herculoids-capture` (homologação física), `spaceGhost-spectrum` (calibração F5), `jonny-quest-ds2r`.
13. **Dependências de outras decisões:** Depende de `DEC-DS2R-001` (`ADR-DS2R-008`), `DEC-DS2R-003` (`G-F6`), `DEC-DS2R-006` (Doppler), `DEC-DS2R-007.B` (`rtlsdr`/`cf32_le`), `DEC-DS2R-009` (incertezas) e `DEC-DS2R-010` (perfis DSP H I).
14. **Evidências disponíveis:** Plano offline existente (`herculoids-capture/docs/PHYSICAL_HOMOLOGATION_PLAN.md`); nenhuma medição física executada até o momento.
15. **Evidências ainda necessárias:** Orçamento quantitativo pela equação do radiômetro, caracterização de front-end RF/RFI local e testes de bancada (Fase F6).
16. **Recomendação técnica do Antigravity (`CONDITIONAL`):** **Alt. C (proposta combinada).** *Justificativa:* impõe fundamentação física quantitativa antes de qualquer campanha e evita dispersão prematura para OH. *Condição:* disponibilidade de hardware real, orçamento de enlace aprovado e aprovação humana explícita do Gate `G-F6`.
17. **Critérios verificáveis para aceitar a decisão:** Orçamento quantitativo de enlace (H I) + protocolo de calibração (justificando escolha entre *frequency switching* e ON/OFF) + checklist de bancada `G-F6` aprovados por humano.
18. **Campo reservado à deliberação humana:** Deliberado por Alex Soares (`asoares`) em `2026-12-31` — `Alt. C`, `DELIBERADA_COM_CONDICOES`.
19. **Justificativa humana:** Condicionar o Gate `G-F6` a orçamento quantitativo pela equação do radiômetro e caracterização de RFI local, priorizando a primeira campanha física em H I e mantendo o quarteto OH restrito a estudo de viabilidade na Fase F7.
20. **Estado atual:** `DELIBERADA_COM_CONDICOES`

> **Bloco de Deliberação Humana (`DEC-DS2R-011`)**
> - Status: `DELIBERADA_COM_CONDICOES`
> - Alternativa escolhida: `Alt. C`
> - Justificativa: Condicionar `G-F6` a orçamento quantitativo pela equação do radiômetro + caracterização de RFI; 1ª campanha física em H I; OH em estudo F7.
> - Condições e restrições: Manter `G-F6`, `G-SCI-4` e `G-SCI-5` em `PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`; manter a exceção formal da rodada complementar do Gemini sobre `ADR-DS2R-008.md` como pré-requisito antes de F6 (sem retroagir sobre `SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE`); nenhuma promessa de detecção física sem bancada.
> - Impactos aceitos: Foco sequencial disciplinado em H I (F6) antes de qualquer iniciativa observacional em OH (F7).
> - Pendências remanescentes: Revisão complementar do Gemini sobre `ADR-DS2R-008.md` antes de F6; medições de bancada ($T_{\text{sys}}$, linearidade, polarização, estabilidade LO, RFI); deliberação individual de `ADR-DS2R-004` e `ADR-DS2R-008`.
> - Responsável pela decisão: Alex Soares (`asoares`)
> - Data da deliberação: `2026-12-31`
> - Referência ao ADR atualizado, quando aplicável: Nenhum ADR promovido (`ADR-DS2R-004` e `ADR-DS2R-008` permanecem `PROPOSED`).

---

## D. Matriz de Dependências entre Decisões (Fase 4)

> **Distinção Obrigatória:** A organização em Grupos A–D é uma **sequência administrativa conveniente** para deliberação humana; a tabela abaixo registra exclusivamente as **dependências técnicas reais** (diferenciando bloqueantes de recomendáveis).

| Decisão de Origem | Decisão Dependente | Motivo da Dependência | Tipo | Bloqueante? | Evidência Necessária para Liberar |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `DEC-DS2R-001` | Fechamento final de `F0` e deliberação conclusiva de `DEC-DS2R-011` *(recomendável para `DEC-DS2R-002..010`)* | **Dependência técnica: nenhuma.** **Dependência de governança:** recomendável para assegurar rastreabilidade e contexto completo nas demais deliberações (`CLAUDE-AIC-2026-007..020`). **Bloqueio de governança:** fechamento final de `F0` e deliberação conclusiva de `DEC-DS2R-011`. | Governança *(não é dependência técnica)* | **Não bloqueante tecnicamente** *(Bloqueio de governança para fechamento de `F0` e deliberação conclusiva de `DEC-DS2R-011`)* | Cumprimento das Condições 1–5 de `DEC-DS2R-001` (ou registro formal de impossibilidade) e atualização independente de `SUBMISSION_PARITY`, `REVIEW_COVERAGE` e `SOURCE_REPORT_ARCHIVAL`. |
| `DEC-DS2R-002` | `DEC-DS2R-003` | Os gates científicos (`G-SCI-1..5`) exigem dimensões ortogonais de proveniência (`physical_origin`, `ancestry_sha256`) para bloquear promoção de replay sintético. | Científica / Contratual | **Bloqueante** | Esquema de proveniência ortogonal aprovado em `ADR-DS2R-007`. |
| `DEC-DS2R-002` | `DEC-DS2R-005` | Extensões de `analysis/1` (sidecars vs. `analysis/2`) devem incorporar os campos de proveniência e ancestralidade decididos em `002`. | Contratual | **Bloqueante** | Definição de `ingestion_modality`, `physical_origin` e `ancestry_sha256`. |
| `DEC-DS2R-002` | `DEC-DS2R-007.B` | Suporte a `rtlsdr` nos consumidores depende da separação formal entre modalidade de ingestão e origem física (`cf32_le` independe de `002`). | Interoperabilidade | **Bloqueante para `rtlsdr`** *(Não bloqueia `cf32_le`)* | Taxonomia de `ingestion_modality`/`physical_origin` deliberada. |
| `DEC-DS2R-003` | `DEC-DS2R-008`, `DEC-DS2R-010`, `DEC-DS2R-011` | A máquina de estados (3 eixos) e os gates (`G-SCI-1..5`, `G-F6`) definem regras de domínio do `ds2r-core` e critérios de aceitação DSP/físicos. | Arquitetural / Científica | **Bloqueante** | Especificação formal dos 3 eixos e critérios de `G-SCI-1..3` / `is_scientifically_valid`. |
| `DEC-DS2R-005` | `DEC-DS2R-006`, `DEC-DS2R-007.A`, `DEC-DS2R-008` | Define onde serão persistidos `AstrophysicalCorrection`, campos separados de frequência e perfis espectrais (sidecars em DAG vs. `analysis/2`). | Contratual / Arquitetural | **Bloqueante para implementação** *(Não bloqueia pesquisa científica de `006`)* | Decisão formal sidecars vs. `analysis/2` + modelo de DAG de hashes. |
| `DEC-DS2R-007.A` | `DEC-DS2R-006` | Transformações Doppler exigem distinção inequívoca entre frequência RF absoluta, LO e banda base (`null` vs. `> 0`). | Metrológica / Contratual | **Recomendável** *(Bloqueante em F4)* | Semântica de `rf_center_frequency_hz`, `baseband_center_frequency_hz` e `null`. |
| `DEC-DS2R-006` | `DEC-DS2R-009` | Orçamento de incertezas em velocidade radial inclui propagação de erro de época UTC e apontamento na correção Doppler. | Metrológica | **Bidirecional / Recomendável** | Relatório numérico de `AUD-004` + teste offline Astropy/IERS. |
| `DEC-DS2R-008` | `DEC-DS2R-010`, `DEC-DS2R-011` | Define onde residem coordenação de perfis DSP multi-canal e validação de `AcquisitionCapability`. | Arquitetural | **Bloqueante para F2/F3** *(Não bloqueia estudo científico/RF de `010`/`011`)* | Fronteira `impossibles-observatory → ds2r-core` deliberada. |
| `DEC-DS2R-006`, `DEC-DS2R-007.B`, `DEC-DS2R-009`, `DEC-DS2R-010` | `DEC-DS2R-011` | Demonstrar H I fisicamente exige formatos/modalidades (`rtlsdr`/`cf32_le`), perfis DSP galácticos validados, correção Doppler verificada e orçamento de incertezas. | Científica / Instrumental | **Bloqueante para F6 (observação física)** | Revalidação DSP galáctica + `AUD-004` validado + orçamento de enlace RF. |

---

## E. Protocolo Formal de Deliberação Humana (Fase 6)

As deliberações serão conduzidas em **4 sessões temáticas** (Grupos A, B, C e D), podendo o responsável humano deliberar uma decisão por vez ou ajustar a ordem conforme conveniência.

### Rito Obrigatório de Cada Sessão / Decisão
1. Apresentar a decisão (`DEC-DS2R-XXX`) e seus findings relacionados.
2. Explicar o problema técnico/científico em aberto.
3. Expor todas as alternativas documentadas (e eventuais propostas rotuladas do Antigravity).
4. Apresentar a recomendação técnica consultiva (`RECOMMENDED` / `CONDITIONAL` / `INSUFFICIENT_EVIDENCE`).
5. Identificar riscos, impactos nos projetos Hydra21 e dependências técnicas reais.
6. Permitir questionamentos, pedidos de evidência adicional e ajustes humanos.
7. Registrar explicitamente a escolha humana no bloco reservado da decisão.
8. Registrar justificativa, condições, restrições e impactos aceitos.
9. Listar exatamente quais documentos/ADRs precisarão ser atualizados em etapa posterior autorizada.

### Estados Permitidos de Deliberação
- `PENDENTE_DE_DELIBERACAO` *(estado inicial obrigatório de todas as 12 entradas)*
- `DELIBERADA_APROVADA`
- `DELIBERADA_REJEITADA`
- `DELIBERADA_COM_CONDICOES`
- `ADIADA_POR_EVIDENCIA_INSUFICIENTE`

> **Regra de Transição:** Nenhuma transição de estado pode ocorrer sem instrução humana explícita. O Antigravity poderá preparar propostas de atualização documental somente quando solicitado e jamais executar modificações em ADRs ou código sem autorização expressa.

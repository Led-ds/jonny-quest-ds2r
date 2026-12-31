# Pacote de Rodada Complementar para o Gemini — `ADR-DS2R-008.md` (Etapa 3)

| Controle | Informação |
| :--- | :--- |
| **Identificador** | `GEMINI-COMPLEMENTARY-ROUND-ADR008-PACKAGE` |
| **Decisão de Origem** | `DEC-DS2R-001` (`DELIBERADA_COM_CONDICOES`, Alt. A, Condições 3, 4 e 5) |
| **Status do Pacote** | `DRAFT — Pronto para Envio Mediante Autorização de Alex Soares` |
| **Data** | `2026-12-31` |
| **Conselheiro Destinatário** | Gemini (avaliação estritamente consultiva) |
| **Documento Único Submetido** | [docs/adr/proposed/ADR-DS2R-008.md](../../adr/proposed/ADR-DS2R-008.md) |
| **Versão / Data do Documento** | `v0.1.0` (`2026-12-30`, Status `PROPOSED`) |
| **Tamanho / SHA-256 Verificado** | `2.156 B` — `81e5efc121604113fc6735738bd4bb0128c04afbd8a380f7d74b2b8a29e3be8e` |

> **Ressalva Obrigatória de Governança (`DEC-DS2R-001`, Condições 3, 4 e 5):**
> 1. Esta rodada complementar cobre **exclusivamente** `ADR-DS2R-008.md` para ampliar a dimensão **`REVIEW_COVERAGE`**.
> 2. Esta rodada **NÃO** comprova retroativamente **`SUBMISSION_PARITY`** da submissão original `COUNCIL-PREP-003 v0.1.2`, que permanece formalmente em **`EVIDÊNCIA INSUFICIENTE`**.
> 3. O parecer resultante é **estritamente consultivo**: não aprova, não rejeita e não altera automaticamente `ADR-DS2R-008.md`, que permanece em **`PROPOSED`** até deliberação humana própria.
> 4. Ao ser recebido, o parecer do Gemini deverá ser arquivado *verbatim* (sem edição ou paráfrase), com cálculo de SHA-256 individual e registro de data/modelo.

---

## 1. Escopo da Solicitação ao Gemini

Avaliar tecnicamente o [ADR-DS2R-008.md](../../adr/proposed/ADR-DS2R-008.md) (*Integração de Hardware SDR*, Fase Alvo F6), diferenciando explicitamente **fatos estabelecidos**, **hipóteses**, **recomendações** e **riscos que exigem experimento**, sobre os 5 pontos abaixo:

1. **Fronteira arquitetural (`herculoids-capture` C++20/23):** adequação de confinar drivers SDR (`librtlsdr`, futuros SDRs 12–16 bits, avaliação futura de `SoapySDR`) na camada `infrastructure` do `herculoids-capture`, sem drivers em Python ou Java.
2. **Contrato `AcquisitionCapability`:** suficiência dos campos propostos (faixa de frequência, largura de banda, `cu8`/`cf32_le`, canais físicos, referência de relógio/PPM, suporte comprovado a simultaneidade) e o que falta para distinguir **resolução nominal do ADC**, **ENOB**, **faixa dinâmica**, **ruído de quantização** e **clipping** (sem presumir que `cf32_le` aumenta ENOB).
3. **Política de parâmetros efetivos e *overflow*:** rigor de registrar parâmetros *efetivamente aplicados pelo driver* e da política conservadora de nunca promover sessões com perda de amostras (*overflow*).
4. **Interoperabilidade com consumidores (`DEC-DS2R-007.B` / `DEC-DS2R-002`):** riscos de harmonizar `source_kind="rtlsdr"` e `datatype="cf32_le"` em `spaceGhost-spectrum` e `impossibles-observatory` sem misturar modalidade de ingestão com origem física.
5. **Vinculação ao Gate `G-F6` (`PENDENTE_DE_PROTOCOLO_EXPERIMENTAL`):** quais medições mínimas de bancada (taxa sem *drops*, estabilidade LO/PPM, linearidade, $T_{\text{sys}}$, RFI) devem permanecer bloqueantes antes de qualquer operação física em F6.

---

## 2. Formato Esperado do Parecer Complementar (para Arquivamento *Verbatim*)

- **Identificação:** modelo declarado, data, referência explícita a `ADR-DS2R-008.md` (`SHA-256: 81e5efc121604113fc6735738bd4bb0128c04afbd8a380f7d74b2b8a29e3be8e`).
- **Confirmação explícita de cobertura:** declaração de leitura integral de `ADR-DS2R-008.md`.
- **Achados classificados:** com separação explícita entre `[FATO]`, `[HIPÓTESE]`, `[RECOMENDAÇÃO]` e `[EXPERIMENTO PENDENTE]`.
- **Veredito consultivo exclusivo sobre `ADR-DS2R-008.md`:** `APROVADO`, `APROVADO COM RESSALVAS` ou `REVISÃO NECESSÁRIA` (sem efeito de aprovação automática).

---

## 3. Bloco de Registro Pós-Recebimento *(A Preencher Após Envio Autorizado)*

- **Arquivo *verbatim* arquivado em:** `docs/governance/council-deliberation-001/gemini_adr008_complementary_verbatim.md` *(ainda não criado)*
- **SHA-256 do parecer recebido:** `PENDENTE`
- **Data do recebimento:** `PENDENTE`
- **Atualização da dimensão `REVIEW_COVERAGE`:** `PENDENTE`
- **`SUBMISSION_PARITY` (inalterada):** `EVIDÊNCIA INSUFICIENTE`
- **Status de `ADR-DS2R-008.md` (inalterado):** `PROPOSED`

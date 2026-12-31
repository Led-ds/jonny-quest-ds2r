# Pesquisa de Hardware SDR e Front-End RF — Jonny Quest DS²R

> **Estado:** `Draft — Hardware Research (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§19)  
> **Documento relacionado:** [HARDWARE_INTEGRATION.md](../architecture/HARDWARE_INTEGRATION.md)  
> **ADR relacionado:** [ADR-DS2R-008](../adr/proposed/ADR-DS2R-008.md) (`PROPOSED`)

> **Restrição Explícita:** Este documento **não** seleciona fornecedor, **não** recomenda compra imediata e **não** presume hardware disponível. Seu papel é mapear parâmetros técnicos críticos que governam a viabilidade física das observações de H I (1420.4 MHz) e OH (1612–1720 MHz) e da operação multi-canal.

## 1. Parâmetros Críticos de Caracterização de Hardware

Qualquer dispositivo SDR avaliado no futuro para integração ao DS²R (via adaptadores isolados no `herculoids-capture`) deverá ser caracterizado objetivamente por `AcquisitionCapability`:

| Parâmetro | Impacto Científico |
| :--- | :--- |
| **Faixa de sintonia (MHz)** | Cobertura das bandas alvo (`1400–1427 MHz` para H I; `1610–1725 MHz` para OH). |
| **Largura de banda instantânea (MHz)** | Define se múltiplos canais lógicos podem ser extraídos da mesma captura ou se exigem sintonia alternada/múltiplos receptores. |
| **Resolução do ADC (bits)** | `8 bits` (`cu8`, ex.: RTL-SDR) possui faixa dinâmica limitada (~48 dB teóricos), tornando-o sensível a RFI forte e clipping; `12–16 bits` (SDRs de maior faixa dinâmica) reduzem risco de saturação. |
| **Estabilidade do oscilador (PPM / TCXO / GPSDO)** | Em `1420 MHz`, `1 ppm` equivale a `1,42 kHz` ($\approx 0{,}30\text{ km/s}$). Osciladores sem TCXO podem derivar dezenas de kHz, comprometendo a acurácia em frequência e velocidade radial. |
| **Número de canais RF físicos independentes** | Determina se a operação **simultânea** em bandas separadas é fisicamente possível sem hardware adicional. |
| **Taxa sustentada USB / perda de amostras** | Perda silenciosa de blocos invalida fase/continuidade; o driver deve reportar *overflows* e jamais promover sessões corrompidas. |

## 2. Classes de Hardware a Investigar (Fases F6/F7)

- **Classe A — Receptores 8-bit de entrada (ex.: família RTL-SDR com TCXO):**
  - **Estado no Hydra21:** `herculoids-capture` (`v0.7.0`, `ADR-0009`) já possui adaptador opcional `librtlsdr` com fila limitada e testes offline (sem homologação física concluída).
  - **Limitações conhecidas:** apenas 1 canal físico, 8 bits (`cu8`), largura de banda prática limitada (~2–2,4 MHz), exigência de LNA externo + filtro passa-banda dedicado para H I 21 cm.
- **Classe B — Receptores 12–16 bits de canal único ou duplo (ex.: família Airspy, SDRplay, HackRF, USRP, BladeRF):**
  - **[Item que exige validação experimental]** Avaliar futuramente custo-benefício, suporte a drivers abertos em Linux, suporte nativo a `cf32_le` / `ci16_le`, entrada de referência externa de 10 MHz e estabilidade térmica.
- **Cadeia Front-End RF (Antena + LNA + Filtro Passa-Banda):**
  - **[Restrição conhecida]** Em banda L (`1,4–1,7 GHz`), um SDR nu conectado diretamente a uma antena raramente possui figura de ruído ou seletividade suficientes; o front-end RF (ganho, figura de ruído, rejeição fora de banda) é determinante para evitar saturação por telefonia móvel, radar e GNSS.

## 3. Critérios de Homologação Física Futura

Nenhuma classe de hardware será declarada homologada no DS²R sem cumprir o plano de homologação física (derivado de `herculoids-capture/docs/PHYSICAL_HOMOLOGATION_PLAN.md`): teste de estabilidade de taxa sem *drop*, medição de erro de frequência contra referência conhecida, verificação de clipping/dinâmica e integridade ponta a ponta `capture/1 → analysis/1`.

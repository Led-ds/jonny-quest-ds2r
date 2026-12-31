# Integração com Hardware SDR — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§19)  
> **Pesquisa associada:** [HARDWARE_RESEARCH.md](../research/HARDWARE_RESEARCH.md)  
> **ADR relacionado:** [ADR-DS2R-008](../adr/proposed/ADR-DS2R-008.md) (`PROPOSED`)

## 1. Fronteira de Responsabilidade

**[Decisão consolidada]** O acesso direto a drivers USB/SDR pertence **exclusivamente** à camada de infraestrutura do `herculoids-capture` (C++20/23), isolado atrás de portas de domínio (`ISampleSource`) e compilado opcionalmente, garantindo que nenhum núcleo de domínio ou teste offline dependa de hardware conectado.

## 2. Contrato de Capacidades (`AcquisitionCapability`)

**[Proposta arquitetural]** Antes de iniciar qualquer aquisição física orquestrada pelo DS²R, a fonte de aquisição deve declarar suas capacidades verificáveis:

- `supported_frequency_range_hz`: faixa real de sintonia suportada pelo hardware.
- `supported_sample_rates_hz`: taxas discretas ou faixas validadas sem perda de blocos.
- `supported_formats`: `cu8`, `cf32_le` (ou futuros formatos versionados).
- `physical_channel_count`: quantidade real de receptores/canais RF independentes (padrão conservador = `1`).
- `supports_true_simultaneous_channels`: booleano verdadeiro **somente** quando comprovado por arquitetura de hardware e testes de bancada.
- `clock_reference_kind`: `internal_xtal`, `internal_tcxo`, `external_10mhz`, `gpsdo` (com estimativa de erro em PPM quando conhecida, ou `null`).
- `gain_mode`: manual (dB exato aplicado) vs. automático (registrado explicitamente).

## 3. Garantias Operacionais Obrigatórias

1. **[Decisão consolidada]** **Sem promoção silenciosa de dados perdidos:** conforme `ADR-0009` do `herculoids-capture`, pressão de fila ou erro USB dispara parada segura conservadora; sessões com *overflow* ou *drop* não são promovidas como `completed` íntegras.
2. **[Restrição conhecida]** **Metadados reais aplicados:** sempre registrar a frequência central, taxa de amostragem e ganho **efetivamente aplicados pelo driver**, não apenas os valores solicitados pelo usuário.
3. **[Item que exige validação experimental]** A homologação de qualquer dispositivo físico (incluindo RTL-SDR já adaptado em código no `herculoids-capture`) exige execução integral do plano de homologação física (Fase F6).

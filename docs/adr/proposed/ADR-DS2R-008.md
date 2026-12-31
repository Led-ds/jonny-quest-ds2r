# ADR-DS2R-008 — Integração de Hardware SDR

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F6
- **Documentos relacionados:** [HARDWARE_INTEGRATION.md](../../architecture/HARDWARE_INTEGRATION.md), [HARDWARE_RESEARCH.md](../../research/HARDWARE_RESEARCH.md)

## Contexto

O `herculoids-capture` (`v0.7.0`, `ADR-0009`) já dispõe de um adaptador opcional para `librtlsdr` com fila limitada e testes offline, mas ainda sem homologação física. O DS²R pretende suportar tanto RTL-SDR quanto futuros receptores de maior resolução (12–16 bits) e eventual captura multi-canal, sem jamais acoplar o núcleo de software a um fabricante ou presumir hardware indisponível.

## Proposta

1. Manter todo acesso a drivers SDR estritamente confinado a adaptadores opcionais na camada `infrastructure` do `herculoids-capture` (C++20/23).
2. Introduzir o contrato declarativo `AcquisitionCapability` para descrever capacidades reais do dispositivo (faixa de frequência, largura de banda, formato `cu8`/`cf32_le`, número de canais físicos, referência de relógio/PPM e suporte comprovado a simultaneidade).
3. Exigir registro dos parâmetros **efetivamente aplicados pelo driver** e manter a política conservadora de nunca promover sessões com *overflow* ou perda de amostras.
4. Condicionar a entrada em operação de qualquer dispositivo físico à aprovação do plano de homologação física (Gate G-F6).

## Alternativas Consideradas

- **Alternativa A:** Integrar drivers SDR diretamente em Python (`pyrtlsdr`/`SoapySDR` no `spaceGhost-spectrum`) ou em Java. *Desvantagem:* duplica responsabilidades do `herculoids-capture` e compromete o controle determinístico de memória/buffer em tempo real.
- **Alternativa B (Proposta):** Centralizar adaptadores de hardware no `herculoids-capture`, expondo capacidades e sessões `capture/1` ao DS²R.

## Consequências e Pendências

- **Pendências para aprovação:** harmonizar `source_kind="rtlsdr"` e `datatype="cf32_le"` nos consumidores (`spaceGhost-spectrum` e `impossibles-observatory`) antes do Gate F6; avaliar SoapySDR vs. drivers nativos específicos em pesquisa futura.

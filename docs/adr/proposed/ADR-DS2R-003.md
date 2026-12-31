# ADR-DS2R-003 — Fronteiras de Responsabilidade Multi-Canal

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F2
- **Documentos relacionados:** [MULTI_CHANNEL_ARCHITECTURE.md](../../architecture/MULTI_CHANNEL_ARCHITECTURE.md), [DOMAIN_MODEL.md](../../architecture/DOMAIN_MODEL.md)

## Contexto

O DS²R visa investigar múltiplas linhas espectrais (como H I em 1420.4 MHz e o quarteto OH em 1612–1720 MHz). Entretanto, a maioria das estações amadoras iniciais possui apenas um único receptor SDR de banda estreita. Sem fronteiras claras, um sistema pode confundir múltiplos canais lógicos configurados com aquisição física simultânea.

## Proposta

1. Separar formalmente `ObservationChannel` (lógico) de `AcquisitionSource` + `AcquisitionCapability` (físico/operacional).
2. Exigir os seis estados explícitos de canal: `CONFIGURED`, `AVAILABLE`, `SELECTED`, `ACQUIRING`, `ACQUIRED` e `SIMULTANEOUS`.
3. Permitir os quatro modos operacionais (individual, alternado, simultâneo e replay), condicionando o modo **simultâneo** estritamente à comprovação verificável de `AcquisitionCapability` (múltiplos receptores físicos ou sub-bandas contidas na mesma banda instantânea validada).
4. Manter a execução de aquisição sob responsabilidade exclusiva do `herculoids-capture`, cabendo ao DS²R apenas a coordenação, validação prévia de capacidades e registro de sessões.

## Alternativas Consideradas

- **Alternativa A:** Permitir agendamento concorrente irrestrito no coordenador sem checar `AcquisitionCapability`. *Risco:* conflito de dispositivo USB, perda silenciosa de amostras e alegação falsa de simultaneidade.
- **Alternativa B (Proposta):** Coordenação guiada por capacidades explícitas e bloqueio preventivo quando simultaneidade não for comprovada.

## Consequências e Pendências

- **Pendências para aprovação:** definir estratégia de evolução do bloqueio de 1 job por vez do `JobCoordinator` (`impossibles-observatory` v0.6.0) para a Fase F2/F3.

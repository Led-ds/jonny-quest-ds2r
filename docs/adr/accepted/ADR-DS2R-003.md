# ADR-DS2R-003 — Fronteiras de Responsabilidade Multi-Canal

- **Status:** `ACCEPTED` *(promovido por autorização humana de Alex Soares em `2026-12-31`; proposta F0 congelada preservada em [../proposed/ADR-DS2R-003.md](../proposed/ADR-DS2R-003.md))*
- **Deliberação Base:** `DEC-DS2R-008` (`Alt. A`)
- **Data:** `2026-12-31`
- **Fase Alvo:** F1 / F2
- **Documentos relacionados:** [MULTI_CHANNEL_ARCHITECTURE.md](../../architecture/MULTI_CHANNEL_ARCHITECTURE.md), [DOMAIN_MODEL.md](../../architecture/DOMAIN_MODEL.md)

## Contexto

O DS²R coordena múltiplos perfis espectrais (como H I 21 cm e estudo futuro de OH), enquanto estações amadoras iniciais operam frequentemente com um único receptor SDR de banda estreita.

## Decisão Aprovada

1. Separar formalmente `ObservationChannel` (lógico) de `AcquisitionSource` + `AcquisitionCapability` (físico/operacional).
2. Exigir os seis estados explícitos de canal: `CONFIGURED`, `AVAILABLE`, `SELECTED`, `ACQUIRING`, `ACQUIRED` e `SIMULTANEOUS`.
3. Permitir os quatro modos operacionais (individual, alternado, simultâneo e replay), condicionando o modo **simultâneo** estritamente à comprovação verificável de `AcquisitionCapability` (sem presumir simultaneidade física).
4. Manter a aquisição sob responsabilidade exclusiva do `herculoids-capture` e manter `ds2r-core` livre de inversão de dependência contra `JobCoordinator` do `impossibles-observatory` (`DEC-DS2R-008` Alt. A).

## Condições e Restrições

- Nenhuma alteração no `JobCoordinator` do `impossibles-observatory` nesta fase; evolução de concorrência será tratada somente em fase F2/F3 autorizada.

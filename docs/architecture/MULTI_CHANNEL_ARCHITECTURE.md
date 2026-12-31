# Arquitetura Multi-Canal — Jonny Quest DS²R

> **Estado:** `Draft — Architectural Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§17)  
> **ADR relacionado:** [ADR-DS2R-003](../adr/proposed/ADR-DS2R-003.md) (`PROPOSED`)

## 1. Regra Fundamental: Canal Lógico vs. Receptor Físico

**[Decisão consolidada]** Um **canal lógico** (`ObservationChannel`, associado a um `SpectralProfile` e a uma banda/transição alvo) **não** equivale automaticamente a um receptor físico independente. Presumir simultaneidade sem comprovação de hardware é proibido na arquitetura do DS²R.

## 2. Modos de Operação Multi-Canal

**[Proposta arquitetural]** O DS²R define quatro modos operacionais explícitos:

| Modo | Descrição | Pré-requisito de Hardware / Evidência |
| :--- | :--- | :--- |
| **1. Operação Individual** | Um único canal lógico ativo vinculado a uma única fonte de aquisição (equivalente ao fluxo atual do Hydra21). | 1 fonte (`file_iq` ou 1 SDR). |
| **2. Operação Alternada (*Time-Multiplexed*)** | Múltiplos canais lógicos (ex.: H I `1420.4 MHz` e OH `1667.4 MHz`) compartilhando um único receptor físico em janelas temporais sequenciais e mutuamente exclusivas. | 1 SDR capaz de ressintonia controlada com registro de época UTC e estabilização entre trocas (`[Item que exige validação experimental]`). |
| **3. Operação Simultânea** | Aquisição concorrente real de dois ou mais canais no mesmo intervalo temporal. | **Exige evidência de `AcquisitionCapability`:** (a) múltiplos canais lógicos contidos na mesma largura de banda instantânea de um único receptor, **ou** (b) múltiplos receptores físicos independentes com sincronização temporal documentada. |
| **4. Replay de Sessões Anteriores** | Reprocessamento ou reprodução coordenada de uma ou mais sessões `capture/1` previamente arquivadas, preservando integralmente a origem e a modalidade de replay. | Nenhum hardware SDR requerido. |

## 3. Máquina de Estados de Canal

**[Decisão consolidada]** Todo `ObservationChannel` deve distinguir explicitamente os seis estados abaixo:

| Estado | Significado Preciso |
| :--- | :--- |
| **Configurado (`CONFIGURED`)** | Canal definido em um plano/perfil observacional, ainda sem verificação de disponibilidade de fonte. |
| **Disponível (`AVAILABLE`)** | Existe uma `AcquisitionSource` compatível com `AcquisitionCapability` validada para atender o perfil do canal. |
| **Selecionado (`SELECTED`)** | Canal escolhido pelo operador/coordenador para participar da próxima execução ou sessão. |
| **Em aquisição (`ACQUIRING`)** | Fluxo I/Q ativo em captura ou replay, em estado não terminal (staging/lock ativo). |
| **Efetivamente adquirido (`ACQUIRED`)** | Sessão `capture/1` publicada atomicamente com `status = "completed"` e integridade SHA-256/SHA-512 verificada. |
| **Simultâneo a outros canais (`SIMULTANEOUS`)** | Qualificador comprovado de que o intervalo temporal efetivo de aquisição sobrepõe-se fisicamente ao de outro(s) canal(is) sob `AcquisitionCapability` validada (nunca inferido por agendamento alternado). |

## 4. Limitações Conhecidas

- **[Restrição conhecida]** O `JobCoordinator` atual do `impossibles-observatory` (`v0.6.0`) limita a execução orquestrada a **1 job por vez** (`activeExecutionGuard`). A evolução para múltiplos canais simultâneos na Fase F2/F3 exigirá revisão formal de concorrência, isolamento de diretórios e recursos de I/O/USB.

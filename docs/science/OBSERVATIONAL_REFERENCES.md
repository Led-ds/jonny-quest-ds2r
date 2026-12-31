# Referenciais Observacionais e Correção Doppler — Jonny Quest DS²R

> **Estado:** `Draft — Scientific Specification (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§13–§14, §24)  
> **ADR relacionado:** [ADR-DS2R-006](../adr/proposed/ADR-DS2R-006.md) (`PROPOSED`)

## 1. Efeitos Cinemáticos do Observatório

**[Decisão consolidada]** Uma antena na superfície terrestre move-se continuamente em relação às fontes astronômicas. A frequência registrada no receptor (referencial topocêntrico) inclui variações temporais provenientes de:

| Componente Física | Ordem de Grandeza (Velocidade) | Efeito Máximo em H I (`1420.4 MHz`) | Escala Temporal |
| :--- | :--- | :--- | :--- |
| **Rotação da Terra** (velocidade tangencial no equador) | até $\approx \pm 0{,}465\text{ km/s}$ | $\approx \pm 2{,}2\text{ kHz}$ | Diurna (~23h 56m) |
| **Movimento orbital da Terra** (baricentro do Sistema Solar) | até $\approx \pm 29{,}78\text{ km/s}$ | $\approx \pm 141\text{ kHz}$ | Anual (~365,25 dias) |
| **Movimento Terra em torno do baricentro Terra–Lua** | até $\approx \pm 0{,}012\text{ km/s}$ | $\approx \pm 57\text{ Hz}$ | Sinódica (~27,3 dias) |
| **Movimento solar em direção ao ápice (LSRK)** | $\approx 20{,}0\text{ km/s}$ (definição cinemática padrão) | $\approx 95\text{ kHz}$ | Secular (fixa por direção) |

**[Item que exige validação experimental]** Em observações físicas reais de uma linha astronômica genuína, a frequência topocêntrica deve deslocar-se ao longo das horas e meses exatamente conforme previsto pela projeção da velocidade do observatório na linha de visada — constituindo um teste físico poderoso para distinguir emissão celeste de RFI terrestre estacionária.

## 2. Referenciais Padrão Adotados no DS²R

**[Proposta arquitetural]** O DS²R reconhece e exige identificação explícita entre os seguintes referenciais:

1. **Topocêntrico (`TOPO`)**: fixo ao sítio do observador (`ObservingSite`: latitude, longitude, altitude). Referencial primário de toda captura I/Q bruta.
2. **Geocêntrico (`GEO`)**: origem no centro de massa da Terra; remove a rotação diurna.
3. **Heliocêntrico (`HELIO`)**: origem no centro de massa do Sol; mantido apenas para compatibilidade histórica com catálogos legados (difere de `BARY` por $\sim 12\text{ m/s}$ devido aos planetas gigantes).
4. **Baricêntrico (`BARY` / ICRS)**: origem no baricentro do Sistema Solar; **referencial preferencial moderno** para arquivamento e reprodutibilidade.
5. **Local Standard of Rest (`LSRK` / `LSRD`)**:
   - **`LSRK` (Cinemático)**: definido convencionalmente pelo movimento solar de $20{,}0\text{ km/s}$ em direção a $\alpha_{1900} = 18^{\text{h}}$, $\delta_{1900} = +30^\circ$ (padrão amplamente usado em radioastronomia galáctica H I/OH).
   - **`LSRD` (Dinâmico)**: baseado no movimento local médio de estrelas da vizinhança solar (definição dependente de catálogo; exige declaração explícita dos parâmetros adotados).

## 3. Entradas Obrigatórias para Correção Doppler

**[Requisito pendente]** Nenhuma correção `TOPO → BARY` ou `TOPO → LSRK` pode ser executada se qualquer um dos metadados abaixo for desconhecido (`null`):

1. **Coordenadas celestes do alvo** (ex.: `RA`, `Dec` em `ICRS` ou coordenadas galácticas `l, b` convertíveis com época explícita).
2. **Época UTC efetiva da observação** (RFC 3339 / escala `UTC`, com ponto médio ou intervalo de integração declarado).
3. **Coordenadas geodésicas do sítio** (`ObservingSite`: latitude, longitude, altura elipsoidal WGS84).

Na ausência de qualquer um desses campos (como na sessão `hydra21-e2e-002`, onde `utc_start`, `center_frequency_hz` e `pointing` são `null`), o sistema **deve** permanecer no eixo relativo/topocêntrico e recusar transformações astrofísicas sem inventar valores.

## 4. Investigação Técnica do Astropy

**[Proposta arquitetural]** Para a Fase F4, propõe-se avaliar o uso da biblioteca científica **Astropy** (`astropy.coordinates` e `astropy.time`), especificamente:

- `EarthLocation`: representação geodésica do `ObservingSite`.
- `Time`: representação rigorosa de épocas (`UTC` → `TDB`/`TT`) sem aritmética manual de segundos bissextos.
- `SkyCoord`: coordenadas do alvo em `ICRS`, `Galactic` ou `AltAz` (com `obstime` e `location`).
- `SkyCoord.radial_velocity_correction(kind='barycentric' | 'heliocentric', obstime=..., location=...)`: cálculo da correção de velocidade radial do observatório utilizando efemérides padronizadas.
- `SpectralCoord`: objeto de coordenada espectral com rastreamento nativo de observador (`observer`), alvo (`target`), convenção Doppler (`doppler_convention`) e frequência de repouso (`doppler_rest`), permitindo mudanças de referencial com preservação de unidades físicas.

**[Item que exige validação experimental]** A precisão numérica (efemérides integradas *builtin* vs. JPL DE) e o comportamento offline (sem acesso à rede para download de tabelas IERS) deverão ser verificados em testes automatizados antes da aprovação de [ADR-DS2R-006](../adr/proposed/ADR-DS2R-006.md).

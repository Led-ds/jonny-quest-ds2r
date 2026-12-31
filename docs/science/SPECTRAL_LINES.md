# Catálogo de Linhas Espectrais — Jonny Quest DS²R

> **Estado:** `Draft — Scientific Proposal (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§7–§10)

## 1. Princípio de Catalogação

**[Proposta arquitetural]** Toda linha espectral no DS²R é modelada como uma entidade `SpectralTransition` com frequência nominal de repouso ($\nu_0$), espécie, transição quântica, precisão/incerteza declarada e fonte bibliográfica rastreável. Frequências nominais **não** são hardcoded silenciosamente em algoritmos; deverão residir em catálogos versionados na Fase F1.

## 2. Linhas Prioritárias em Banda L

| Espécie | Transição | $\nu_0$ Nominal (MHz) | Precisão / Nota | Fonte de Referência | Status no DS²R |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **H I** (Hidrogênio neutro) | $1{}^2S_{1/2},\ F = 1 \to 0$ (hiperfina 21 cm) | `1420.405751` | Valor nominal de referência (~kHz; no `RA21-DM-001` arredondado para `1420.4058 MHz`). Valor laboratorial conhecido até fração de Hz. | NRAO *Essential Radio Astronomy* / literatura padrão de espectroscopia atômica | **[Decisão consolidada]** Linha base do Hydra21 |
| **OH** (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=1 \to 2$ (satélite) | `1612.231` | Nominal (~kHz); comum em estrelas OH/IR e envelopes circunstelares. | NRAO / tabelas padrão de espectroscopia molecular (Splatalogue/Lovas) | **[Proposta arquitetural]** / **[Item que exige validação experimental]** |
| **OH** (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=1 \to 1$ (principal) | `1665.402` | Nominal (~kHz); regiões de formação estelar (H II) e masers OH. | NRAO / tabelas padrão de espectroscopia molecular | **[Proposta arquitetural]** / **[Item que exige validação experimental]** |
| **OH** (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=2 \to 2$ (principal) | `1667.359` | Nominal (~kHz); frequentemente a componente mais intensa em emissão térmica/maser. | NRAO / tabelas padrão de espectroscopia molecular | **[Proposta arquitetural]** / **[Item que exige validação experimental]** |
| **OH** (Hidroxila) | ${}^2\Pi_{3/2},\ J=3/2,\ F=2 \to 1$ (satélite) | `1720.530` | Nominal (~kHz); traçador de choques em remanescentes de supernovas. | NRAO / tabelas padrão de espectroscopia molecular | **[Proposta arquitetural]** / **[Item que exige validação experimental]** |

## 3. Considerações Observacionais por Família

- **H I (21 cm):**
  - **[Hipótese científica]** Alvo mais acessível para radioastronomia amadora em banda L devido à abundância de hidrogênio neutro no disco da Via Láctea e à proteção relativa da banda de radioastronomia em `1400–1427 MHz`.
  - Largura típica de linha galáctica: dezenas a ~250 km/s ($\approx 100\text{ kHz}$ a $1{,}2\text{ MHz}$), exigindo largura de banda instantânea $\ge 2\text{ MHz}$ para estimativa confiável de linha de base (*baseline*).
- **Quarteto OH (1612–1720 MHz):**
  - **[Restrição conhecida]** Emissão térmica de OH é substancialmente mais fraca que H I; detecções amadoras tendem a concentrar-se em masers OH intensos (largura de linha muito estreita, exigindo resolução espectral mais fina, sub-kHz) ou longas integrações com antenas de maior ganho.
  - **[Restrição conhecida]** Maior exposição a interferência de sistemas satelitais móveis e GNSS próximos à banda L superior (exige monitoramento rigoroso de RFI).

## 4. Expansões Futuras (Fora do Escopo Imediato)

**[Requisito pendente]** O modelo `SpectralTransition` deve acomodar futuras inclusões sem alteração de schema, como:

- Linhas de Recombinação de Rádio (RRLs, ex.: $\text{H}n\alpha$ em banda L/S/C).
- Formaldeído ($\text{H}_2\text{CO}$, transição $1_{10}\text{–}1_{11}$, $\approx 4829.66\text{ MHz}$).
- Metanol ($\text{CH}_3\text{OH}$, maser classe II a $\approx 6668.52\text{ MHz}$).

Qualquer inclusão futura exige validação prévia de front-end RF, taxa de amostragem e orçamento de enlace (Fase F6/F7).

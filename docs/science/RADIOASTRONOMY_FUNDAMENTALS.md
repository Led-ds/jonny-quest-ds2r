# Fundamentos de Radioastronomia Aplicados ao DS²R

> **Estado:** `Draft — Scientific Reference (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§6, §21, §23)

## 1. Natureza do Sinal Recebido

**[Decisão consolidada]** Um radiotelescópio espectral passivo recebe radiação eletromagnética incoerente descrita estatisticamente como ruído gaussiano de banda limitada. A potência recebida por unidade de largura de banda é caracterizada pela temperatura de sistema equivalente:

$$T_{\text{sys}} = T_{\text{rx}} + T_{\text{ant}} = T_{\text{rx}} + T_{\text{sky}} + T_{\text{atm}} + T_{\text{spill}} + T_{\text{loss}}$$

onde $T_{\text{rx}}$ é a temperatura de ruído do receptor/LNA, $T_{\text{sky}}$ inclui a radiação cósmica de fundo ($T_{\text{cmb}} \approx 2{,}725\text{ K}$) e emissão galáctica/celeste, $T_{\text{atm}}$ a contribuição atmosférica, $T_{\text{spill}}$ o *spillover* do solo e $T_{\text{loss}}$ perdas ôhmicas antes do primeiro estágio de amplificação.

## 2. Equação do Radiômetro e Sensibilidade

**[Decisão consolidada]** Para uma integração de duração efetiva $\tau$ em um canal de largura de banda equivalente $\Delta \nu$, a flutuação rms mínima ideal (ruído branco, ganho perfeitamente estável) é dada pela equação do radiômetro:

$$\Delta T_{\text{rms}} = \frac{T_{\text{sys}}}{\sqrt{\Delta \nu \cdot \tau}}$$

**[Restrição conhecida]** Em sistemas reais, instabilidades de ganho ($\Delta G / G$), variações térmicas do LNA, artefatos de quantização (ex.: 8 bits em `cu8`) e RFI limitam o ganho efetivo de integração para tempos longos, exigindo técnicas de calibração (como *position switching* ON/OFF ou *frequency switching*).

## 3. Banda Base Complexa (I/Q) e Espectro Bilateral

**[Decisão consolidada]** A demodulação em quadratura desloca a frequência central de sintonia $f_c$ para $0\text{ Hz}$ em banda base, produzindo amostras complexas $z[n] = I[n] + jQ[n]$ à taxa de amostragem $f_s$. Diferentemente de sinais reais, o espectro de $z[n]$ é **bilateral e assimétrico**, cobrindo:

$$f_{\text{offset}} \in \left[-\frac{f_s}{2},\ +\frac{f_s}{2}\right) \quad \Longrightarrow \quad f_{\text{topo}} = f_c + f_{\text{offset}}$$

- O eixo de frequências relativas `offset_hz` nunca deve ser confundido com frequência absoluta de RF.
- O bin $0\text{ Hz}$ em banda base está frequentemente sujeito a vazamento de oscilador local / offset DC (*DC spike*), motivo pelo qual o `spaceGhost-spectrum` aplica máscara DC explícita em `analysis/1`.

## 4. Espaçamento de Bins vs. Resolução Espectral

**[Decisão consolidada]** Para uma FFT de tamanho $N_{\text{FFT}}$ e taxa de amostragem $f_s$:

- **Espaçamento nominal de bins:** $\Delta f_{\text{bin}} = f_s / N_{\text{FFT}}$.
- **Resolução espectral efetiva:** depende da largura de banda equivalente de ruído (ENBW) e da largura do lóbulo principal da função de janela aplicada (ex.: janela de Hann periódica possui ENBW $= 1{,}5 \cdot \Delta f_{\text{bin}}$; cf. Harris, 1978).
- **Média de espectros (Welch, 1967):** a média entre blocos deve ocorrer **sempre em potência/PSD linear** antes de qualquer conversão para decibéis, preservando a estatística do estimador.

## 5. Unidades e Calibração

**[Restrição conhecida]** O pipeline atual (`capture/1` → `spectrum/v1` / `analysis/1`) produz grandezas digitais:

- `spectrum/v1`: `power_db_relative` ($\text{dB}$ relativos à mediana espectral linear; **não é** $\text{dBm}$).
- `analysis/1`: `normalized_iq_power_per_hz` (PSD linear digital normalizada por $\text{Hz}$).

**[Requisito pendente]** A conversão para unidades físicas ($\text{K}$ de temperatura de antena $T_A$ ou temperatura de brilho $T_B$, ou $\text{Jy}$ de densidade de fluxo) é **proibida** até que exista cadeia de calibração documentada e validada na Fase F5.

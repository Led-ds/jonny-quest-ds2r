# Conselho de Inteligência Artificial — Jonny Quest DS²R

> **Estado:** `Draft — Governance Policy (v0.1.0)`

## 1. Propósito

O Conselho de Inteligência Artificial estabelece um mecanismo estruturado de revisão técnica e científica independente sobre documentos, contratos, ADRs e protocolos do **Jonny Quest DS²R**, combinando pareceres independentes de **Claude** e **Gemini** sob supervisão e decisão final humana.

Modelos de IA atuam como revisores críticos e auditores técnicos — **nunca** como autoridade final de aprovação científica ou arquitetural.

## 2. Dimensões Obrigatórias de Revisão

Todo parecer emitido no Conselho de IAs deve avaliar explicitamente as 9 dimensões abaixo:

| # | Dimensão | Foco da Auditoria |
| :--- | :--- | :--- |
| 1 | **Correção científica** | Fidelidade à física de radioastronomia, linhas espectrais, limites de validade e separação entre evidência e hipótese. |
| 2 | **Correção matemática** | Consistência de equações (redshift, composição multiplicativa, convenções de velocidade, PSD, unidades e escalas). |
| 3 | **Arquitetura** | Clareza de fronteiras, baixo acoplamento, compatibilidade com Hydra21 e ausência de duplicação de responsabilidades. |
| 4 | **Engenharia de RF** | Realismo de largura de banda, ganho, ruído, saturação, sintonia, front-end e capacidades físicas de SDR. |
| 5 | **DSP** | Janelamento, normalização, média linear antes de dB, resolução espectral vs. espaçamento de bins, máscaras e artefatos. |
| 6 | **Interoperabilidade** | Aderência a padrões abertos (SigMF, Astropy, Specutils) e aos contratos versionados `capture/1`, `spectrum/v1`, `analysis/1`. |
| 7 | **Testabilidade** | Existência de critérios objetivos, controles positivos/negativos, testes determinísticos e reprodutibilidade. |
| 8 | **Proveniência** | Imutabilidade de brutos, SHA-256, rastreabilidade de versões, configurações, referenciais e transformações. |
| 9 | **Viabilidade observacional** | Exequibilidade prática em radioastronomia amadora sem premissas irreais de equipamento ou sensibilidade. |

## 3. Fluxo de Revisão Independente

1. **Submissão:** o autor humano submete o artefato versionado (ex.: `MASTER_DOCUMENT.md` v0.1.0 ou `ADR-DS2R-00X`) com identificação explícita de versão e escopo.
2. **Avaliação independente em paralelo:** Claude e Gemini avaliam o mesmo artefato de forma isolada, sem acesso prévio ao parecer do outro modelo, evitando viés de ancoragem.
3. **Consolidação e confronto de divergências:** apontamentos convergentes e divergentes são tabulados com referência exata a seção, fórmula, diagrama ou requisito.
4. **Resolução humana:** o responsável humano decide quais apontamentos são acatados, rejeitados (com justificativa) ou convertidos em pendências/ADRs.

## 4. Classificação dos Pareceres

Cada parecer deve concluir com exatamente um dos três resultados:

- **`APROVADO`**: artefato tecnicamente consistente nas 9 dimensões, pronto para avaliação de aprovação humana.
- **`APROVADO COM RESSALVAS`**: artefato estruturalmente sólido, mas possui pendências documentais, alertas ou restrições que devem ser registradas antes da próxima fase.
- **`REVISÃO NECESSÁRIA`**: encontrados erros científicos, matemáticos, contratuais ou arquiteturais que bloqueiam o avanço do gate.

## 5. Rastreabilidade Obrigatória

Todo apontamento do Conselho de IAs deve registrar:

- Identificador único do apontamento (ex.: `AIC-2026-001`).
- Revisor (`Claude` ou `Gemini`) e versão do documento avaliado.
- Dimensão afetada e referência exata (arquivo e seção).
- Severidade (`Crítica`, `Alta`, `Média`, `Baixa`).
- Disposição humana (`Acatado`, `Adiado`, `Rejeitado com justificativa`) e referência ao documento ou ADR atualizado.

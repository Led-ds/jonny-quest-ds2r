# ADR-DS2R-004 — Gates de Validação Científica

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F0 / F3–F5
- **Documentos relacionados:** [SCIENTIFIC_VALIDATION.md](../../science/SCIENTIFIC_VALIDATION.md), [VALIDATION_GATES.md](../../planning/VALIDATION_GATES.md)

## Contexto

Em radioastronomia amadora, picos espectrais produzidos por RFI, osciladores locais, clipping digital (como comprovado em `hydra21-e2e-002` com `SEVERE_DIGITAL_CLIPPING`) ou dados sintéticos podem ser facilmente mal interpretados como detecções astronômicas caso não existam barreiras epistêmicas formais.

## Proposta

1. Adotar cinco estados científicos progressivos e auditáveis: `Signal Detected` → `Spectral Candidate` → `Spectral Line Identified` → `Scientific Interpretation` → `Validated Result`.
2. Exigir cumprimento explícito dos gates `G-SCI-1` a `G-SCI-5` para cada promoção de estado, bloqueando automaticamente promoções quando `is_scientifically_valid = false`, quando metadados obrigatórios forem `null` ou quando a origem for `synthetic`.
3. Preservar resultados `NO_CANDIDATE` e `INCONCLUSIVE` no catálogo como evidências científicas permanentes, proibindo o ajuste retroativo de limiares para forçar aprovação.

## Alternativas Consideradas

- **Alternativa A:** Classificação binária simples (`Detectado` / `Não detectado`). *Risco:* mistura detecção estatística bruta com confirmação astrofísica real.
- **Alternativa B (Proposta):** Escada progressiva de 5 estágios com requisitos verificáveis de qualidade, controle e repetição.

## Consequências e Pendências

- **Pendências para aprovação:** revisão científica pelo Conselho de IAs sobre os critérios mínimos de exclusão de RFI e repetição Doppler exigidos em `G-SCI-4` e `G-SCI-5`.

# ADR-DS2R-001 — Composição de Redshift e Convenções de Velocidade

- **Status:** `PROPOSED`
- **Data:** `2026-12-30`
- **Fase Alvo:** F0 (fechamento conceitual) / F4 (implementação)
- **Documentos relacionados:** [REDSHIFT_AND_DOPPLER.md](../../science/REDSHIFT_AND_DOPPLER.md), [MASTER_DOCUMENT.md](../../master/MASTER_DOCUMENT.md) (§11–§15)

## Contexto

Ao expandir o ecossistema Hydra21 para análises astrofísicas multi-linha, torna-se necessário converter frequências medidas em deslocamentos de redshift e velocidades radiais. Em implementações informais, erros clássicos incluem somar redshifts diretamente ($z_1 + z_2$), misturar convenções rádio e óptica sem rotulagem ou equiparar $cz$ à velocidade de recessão cosmológica.

## Proposta

1. Adotar exclusivamente a composição multiplicativa de fatores de redshift entre referenciais sucessivos compatíveis:
   $$1 + z_{\text{total}} = \prod_i (1 + z_i)$$
2. Suportar explicitamente as três convenções padrão de velocidade radial (`radio`, `optical`, `relativistic`), exigindo que toda saída declare a convenção adotada, $\nu_0$ e o referencial astronômico.
3. Proibir a apresentação automática de velocidades convencionais como velocidade de recessão cosmológica.
4. Preservar sempre a frequência medida original como fonte primária imutável.

## Alternativas Consideradas

- **Alternativa A (Rejeitada na proposta):** Permitir soma linear $v_1 + v_2$ para regimes galácticos ($|z| \ll 1$). *Risco:* introduz erro sistemático silencioso caso o sistema seja aplicado a fontes de maior redshift e viola consistência matemática.
- **Alternativa B (Proposta):** Composição multiplicativa exata para todos os regimes, com conversão final explícita para a convenção de velocidade solicitada.

## Consequências e Pendências

- **Positivas:** rigor físico em qualquer regime de $z$; compatibilidade direta com NRAO/CASA/Astropy.
- **Pendências para aprovação:** revisão matemática pelo Conselho de IAs e definição de suíte de casos de teste no regime relativístico ($z = 0{,}001$ a $z = 1{,}0$).

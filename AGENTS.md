# AGENTS.md — Jonny Quest DS²R (`jonny-quest-ds2r`)

Diretrizes operacionais, científicas e arquiteturais para agentes de engenharia atuando no repositório `jonny-quest-ds2r`.

## 1. Escopo e Fronteiras

1. **Diretório exclusivo:** alterar somente arquivos dentro de `jonny-quest-ds2r/`. Nunca modificar os repositórios irmãos do Hydra21 (`herculoids-capture`, `spaceGhost-spectrum`, `impossibles-observatory`) sem autorização explícita e missão dedicada.
2. **Fase atual (F0 — Discovery Documental):** este repositório encontra-se em estágio exclusivamente documental (`v0.1.0`, `Draft — Scientific and Architectural Proposal`). Não criar código executável, não instalar dependências, não criar builds e não publicar releases sem aprovação humana de transição de fase.
3. **Não duplicar responsabilidades:** o DS²R coordena perfis espectrais, multi-canal, proveniência e transformações astrofísicas sem absorver ou reescrever aquisição SDR (`herculoids-capture`), DSP base (`spaceGhost-spectrum`) ou interface desktop (`impossibles-observatory`).

## 2. Rigor Científico e Epistêmico

- Distinguir explicitamente em todo documento:
  - `[LINHA DE BASE HYDRA21]`
  - `[FATO CIENTÍFICO ESTABELECIDO]`
  - `[DECISÃO APROVADA DS²R]` *(usar somente após deliberação humana formal)*
  - `[PROPOSTA ARQUITETURAL]`
  - `[HIPÓTESE CIENTÍFICA]`
  - `[REQUISITO PENDENTE]`
  - `[RESTRIÇÃO CONHECIDA]`
  - `[EXIGE VALIDAÇÃO EXPERIMENTAL]`
- Nunca promover uma proposta (`PROPOSED`) a decisão aprovada (`ACCEPTED`) sem registro formal na política de decisões ([DECISION_POLICY.md](docs/governance/DECISION_POLICY.md)).
- Nunca inventar citações, artigos, DOIs, URLs, resultados de bancada ou medições astronômicas.
- Nunca somar redshifts ou velocidades de forma ingênua; respeitar a composição multiplicativa $(1 + z_{\text{total}}) = \prod_i (1 + z_i)$ em referenciais sucessivos compatíveis.
- Nunca apresentar sinais sintéticos ou replay de fixtures como detecção astronômica real.
- Nunca assumir simultaneidade física de canais sem evidência de capacidade de hardware (`AcquisitionCapability`).

## 3. Padrões Documentais

- Todos os documentos devem ser mantidos em **Markdown** (`.md`) com referências cruzadas relativas verificáveis.
- Diagramas de arquitetura e UML devem utilizar **Mermaid** compatível com renderizadores padrão.
- Evitar duplicação entre `MASTER_DOCUMENT.md` e os documentos temáticos: o Documento Mestre consolida a visão sistêmica e referencia os documentos detalhados.
- Todo ADR novo nasce em `docs/adr/proposed/` com status `PROPOSED`.

## 4. Referências Superiores e Irmãs

- `RA21-DM-001` (`herculoids-capture/docs/Radioastronomia_21cm_Documento_Mestre_v0.1.0.md`)
- `RA21-CT-001` (`herculoids-capture/docs/Herculoids-Capture_Caderno_Tecnico_v0.1.0.md`)
- `RA21-CT-002` (`spaceGhost-spectrum/docs/SpaceGhost-Spectrum_Caderno_Tecnico_v0.1.0.md`)
- `RA21-CT-003` (`impossibles-observatory/docs/Impossibles-Observatory_Caderno_Tecnico_v0.1.0.md`)

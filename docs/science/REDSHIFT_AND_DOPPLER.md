# Redshift, Movimento Peculiar e Convenções de Velocidade — Jonny Quest DS²R

> **Estado:** `Draft — Scientific Specification (v0.1.0)`  
> **Documento superior:** [MASTER_DOCUMENT.md](../master/MASTER_DOCUMENT.md) (§11–§15)  
> **ADR relacionado:** [ADR-DS2R-001](../adr/proposed/ADR-DS2R-001.md) (`PROPOSED`)

## 1. Definição Fundamental de Redshift

**[Decisão consolidada]** Dada uma transição com frequência de repouso $\nu_0$ e frequência observada $\nu_{\text{obs}}$, o parâmetro adimensional de redshift $z$ é definido exatamente por:

$$\nu_{\text{obs}} = \frac{\nu_0}{1 + z} \quad \Longleftrightarrow \quad z = \frac{\nu_0 - \nu_{\text{obs}}}{\nu_{\text{obs}}} = \frac{\nu_0}{\nu_{\text{obs}}} - 1$$

- $z > 0$: deslocamento para o vermelho (*redshift*, $\nu_{\text{obs}} < \nu_0$).
- $z < 0$: deslocamento para o azul (*blueshift*, $\nu_{\text{obs}} > \nu_0$).

## 2. Composição Multiplicativa de Fatores de Redshift

**[Decisão consolidada]** Quando a radiação atravessa referenciais sucessivos compatíveis (por exemplo, expansão cosmológica $z_{\text{cosmo}}$, movimento peculiar da fonte $z_{\text{pec}}$ no referencial comóvel e movimento do observatório $z_{\text{obs}}$), o fator total obedece à composição multiplicativa:

$$1 + z_{\text{total}} = \prod_{i} (1 + z_i) = (1 + z_{\text{cosmo}})(1 + z_{\text{pec}})(1 + z_{\text{obs}})$$

### Por que nunca somar redshifts ou velocidades indiscriminadamente

- Para $|z_i| \ll 1$, expandir o produto gera $z_{\text{total}} \approx \sum z_i + \sum_{i<j} z_i z_j + \dots$.
- Mesmo em regimes moderados ($z \ge 0{,}01$), o termo cruzado $z_1 z_2$ introduz erro sistemático mensurável.
- **Regra normativa proposta ([ADR-DS2R-001](../adr/proposed/ADR-DS2R-001.md)):** o DS²R **proíbe** a soma direta de redshifts ou de velocidades convencionais como método de composição; toda composição deve operar sobre fatores $(1 + z_i)$ ou razões de frequência $\nu_a / \nu_b$.

## 3. Convenções de Velocidade Radial

**[Decisão consolidada]** Em espectroscopia astronômica, três convenções distintas mapeiam a razão entre $\nu_0$ e $\nu$ para uma coordenada com dimensão de velocidade ($c = 299\,792\,458\text{ m/s}$ exato no SI):

| Convenção | Fórmula Exata | Relação com $z$ | Domínio / Uso Típico |
| :--- | :--- | :--- | :--- |
| **Rádio** | $v_{\text{radio}} = c \cdot \dfrac{\nu_0 - \nu}{\nu_0}$ | $v_{\text{radio}} = c \cdot \dfrac{z}{1 + z}$ | Espectroscopia rádio galáctica (H I, OH) em $|z| \ll 1$; linear em frequência ($\Delta v_{\text{radio}} = -c \cdot \Delta\nu / \nu_0$). |
| **Óptica** | $v_{\text{optical}} = c \cdot \dfrac{\nu_0 - \nu}{\nu}$ | $v_{\text{optical}} = c \cdot z$ | Espectroscopia óptica e catálogos extragalácticos; linear em comprimento de onda ($\lambda$). |
| **Relativística** | $v_{\text{rel}} = c \cdot \dfrac{\nu_0^2 - \nu^2}{\nu_0^2 + \nu^2}$ | $v_{\text{rel}} = c \cdot \dfrac{(1+z)^2 - 1}{(1+z)^2 + 1}$ | Doppler especial longitudinal exato em espaço-tempo plano (Minkowski); sempre satisfaz $|v_{\text{rel}}| < c$. |

### Restrições Críticas de Interpretação

1. **[Restrição conhecida]** As três convenções coincidem apenas no limite não relativístico ($|z| \ll 1$, onde $v_{\text{radio}} \approx v_{\text{optical}} \approx v_{\text{rel}} \approx cz$). Para $z = 0{,}1$: $v_{\text{radio}} \approx 27\,254\text{ km/s}$, $v_{\text{optical}} \approx 29\,979\text{ km/s}$ e $v_{\text{rel}} \approx 28\,581\text{ km/s}$.
2. **[Restrição conhecida]** Nenhuma dessas velocidades convencionais equivale automaticamente à **velocidade de recessão cosmológica** $v_{\text{rec}} = H(t) D_p(t)$ em um universo FLRW (cf. Hogg, 1999). Para $z$ elevados, $v_{\text{optical}} = cz$ pode superar $c$ sem violar a relatividade especial, pois $cz$ não é uma velocidade local em espaço-tempo de Minkowski.
3. **[Decisão consolidada]** Toda grandeza em $\text{km/s}$ ou $\text{m/s}$ exibida ou exportada pelo DS²R deve declarar explicitamente: (a) a convenção (`radio`, `optical` ou `relativistic`), (b) $\nu_0$ adotada e (c) o referencial (`TOPO`, `BARY`, `LSRK`, etc.).

## 4. Movimento Peculiar da Fonte

**[Hipótese científica]** Em fontes galácticas, o desvio observado em `LSRK` reflete principalmente a rotação diferencial da Via Láctea e movimentos peculiares locais das nuvens de gás. Em fontes extragalácticas, $1 + z_{\text{obs}} = (1 + z_{\text{cosmo}})(1 + z_{\text{pec}})$ no referencial apropriado; decompor $z_{\text{cosmo}}$ e $z_{\text{pec}}$ exige modelo externo de distância/fluxo de Hubble e não é realizado automaticamente pelo pipeline de detecção.

## 5. Imutabilidade da Frequência Medida

**[Decisão consolidada]** A frequência topocêntrica medida $\nu_{\text{topo}}$ jamais é sobrescrita. Transformações de referencial e convenções de velocidade geram sempre produtos derivados associados ao registro `AstrophysicalCorrection`.

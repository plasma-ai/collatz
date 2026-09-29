où

$$a_I^S = \prod_{j=1}^{m} p_j^{\beta_{Ij}S}.$$

Donc cela revient à prouver que pour tout $j$,

$$C_j n + \sum_{i=1}^{k} \beta_{ij}(\alpha_i n-l_i) + \beta_{Ij}\left(\sum_{i=1}^{k}l_i-\alpha_0 n\right) \geq 0.$$

Si $\sum_{i=1}^{k} l_i-\alpha_0 n \geq 0$ c’est évident, sinon

$$\left(\alpha_0 n-\sum_{i=1}^{k} l_i\right)(B_j-\beta_{Ij})\geq 0$$

où $B_j = \max_{1\leq i\leq k}(\beta_{ij})$. On a

$$\alpha_0 n(B_j-\beta_{Ij})\geq\sum_{i=1}^{k}l_i(B_j-\beta_{Ij})\geq\sum_{i=1}^{k}l_i(\beta_{ij}-\beta_{Ij})$$

donc

$$n\left(\alpha_0B_j-\sum_{i=1}^{k}\alpha_i\beta_{ij}+\sum_{i=1}^{k}\alpha_i\beta_{ij}-\beta_{Ij}\alpha_0\right)\geq\sum_{i=1}^{k}l_i(\beta_{ij}-\beta_{Ij})$$

$$n\left(C_j+\sum_{i=1}^{k}\alpha_i\beta_{ij}-\beta_{Ij}\alpha_0\right)\geq\sum_{i=1}^{k}l_i(\beta_{ij}-\beta_{Ij}).$$

Donc

$$nC_j+n\sum_{i=1}^{k}\alpha_i\beta_{ij}-n\beta_{Ij}\alpha_0-\sum_{i=1}^{k}l_i\beta_{ij}+\beta_{Ij}\sum_{i=1}^{k}l_i\geq 0$$
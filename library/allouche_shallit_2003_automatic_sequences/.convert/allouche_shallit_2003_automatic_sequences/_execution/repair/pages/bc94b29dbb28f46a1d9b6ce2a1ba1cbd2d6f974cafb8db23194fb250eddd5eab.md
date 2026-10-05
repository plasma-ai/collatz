we can find such a relation (12.8) with $C_0(0) \ne 0$, and $H(0) = 0$. (The notation $H(0)$ stands for the constant term of $H$.) Suppose that we have such a relation with $r$ the largest integer for which $X^r$ divides $C_0$ and $X^{r+1}$ does not divide $C_0$, and $r$ minimal among all such relations. Then let $H(X) = \sum_{j \geq 0} \lambda_j X^j = \lambda_0 + XK(X)$. We have

$$
C_0XK + C_1X^qK^q + \cdots + C_tX^{q^t}K^{q^t} + \widetilde{E} = 0, \tag{12.9}
$$

with $\widetilde{E} = E + \lambda_0C_0 + \lambda_0^qC_1 + \cdots + \lambda_0^{q^t}C_t$ and $F(X) = R(X) + \lambda_0X^h + X^{h+1}K$. Now, defining $s = \min(r + 1, q)$, we see that $X^s$ divides all terms other than $\widetilde{E}$ of the equality (12.9); hence it also divides $\widetilde{E}$. If $r \ne 0$, then $0 \leq r-s+1 < r$. Dividing (12.9) by $X^s$ we obtain an equality of type (12.8) such that $X^{r-s+1}$ divides the coefficient analogous to $C_0$, and $X^{r-s+2}$ does not divide this coefficient, a contradiction. The claim follows if $H(0) = 0$. If $H(0) \ne 0$, putting $\widetilde{H} = H - H(0)$, we obtain a relation of type (12.8), with $H$ replaced by $\widetilde{H}$, $E$ replaced by $E + H(0)C_0 + \cdots + C_tH(0)^{q^t}$ and the $C_i$'s (in particular $C_0$) unchanged. Furthermore, $\widetilde{F} = (R + H(0)X^h) + X^h\widetilde{H}$, and we are done.

Now, define

$$
P(X,Y) = C_0(X)Y + C_1(X)Y^q + \cdots + C_t(X)Y^{q^t} + E(X), \tag{12.10}
$$

so that $P(X,H(X)) = 0$. Noticing that $P(X,Y)$ can be considered as a polynomial in $GF(q)((X))[Y]$, and using factorization of polynomials over the field $GF(q)((X))$, we can write

$$
P(X,Y) = (Y - H(X))Q(X,Y), \tag{12.11}
$$

where $Q(X,Y)$ is a polynomial in $Y$ with coefficients in $GF(q)((X))$. Now notice from Eq. (12.10) that $\frac{\partial P}{\partial Y}(0,0) = C_0(0) \ne 0$. But from Eq. (12.11) we have $\frac{\partial P}{\partial Y}(0,0) = Q(0,0) - H(0)\frac{\partial Q}{\partial Y}(0,0) = Q(0,0)$. Hence $Q(0,0) \ne 0$. Now, taking the partial logarithmic derivative with respect to $Y$ of Eq. (12.11), we get

$$
\frac{1}{P}\frac{\partial P}{\partial Y}(X,Y) = \frac{1}{Y - H(X)} + \frac{1}{Q}\frac{\partial Q}{\partial Y}(X,Y).
$$

Now, since $Q(0,0) \ne 0$, the term $\frac{1}{Q}\frac{\partial Q}{\partial Y}(X,Y)$ can be expanded as a formal Laurent series in two variables. Multiplying by $Y^2$, replacing $X$ by $XY$, and taking diagonals, we have

$$
\mathcal{D}\left(\frac{Y^2}{P(XY,Y)}\frac{\partial P}{\partial Y}(XY,Y)\right) = \mathcal{D}\left(\frac{Y^2}{Y-H(XY)}\right)
+ \mathcal{D}\left(\frac{Y^2}{Q(XY,Y)}\frac{\partial Q}{\partial Y}(XY,Y)\right).
$$

The term $\mathcal{D}\left(\frac{Y^2}{Q(XY,Y)}\frac{\partial Q}{\partial Y}(XY,Y)\right)$ is the diagonal of a series in $XY$ and $Y$ multiplied
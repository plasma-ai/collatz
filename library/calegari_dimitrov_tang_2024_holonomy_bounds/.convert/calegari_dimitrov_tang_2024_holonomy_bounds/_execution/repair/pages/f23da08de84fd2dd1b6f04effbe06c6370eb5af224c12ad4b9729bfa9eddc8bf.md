These formulas make it plain[^38] that $\lim_{q\to1} B=\frac{1}{2}L(2,\chi_{-3})$ and $\lim_{q\to1} C=\frac{1}{4}\zeta(2)$. Moreover, by canceling modularity factors in the opposite weights $1$ and $-1$ (the latter coming from basic properties [Wei77] of Eichler integrals), the forms $A(B-\frac{1}{2}L(2,\chi_{-3}))$ and $A(C-\frac{1}{4}\zeta(2))$ have a weight zero symmetry around the $\Gamma_0(6)$ cusp $\tau=0$. Expressing these two products in the Hauptmodul coordinate $x$ leads to holonomic functions on $Y_0(6)\cong\mathbf{P}^1\smallsetminus\{0,1/9,1,\infty\}$ (see, for example, [KZ01, § 2.3]) which are overconvergent at $x=1/9$, and such that the coefficients of the factors $AB$ and $AC$ in $\mathbf{Q}\llbracket x\rrbracket$ give rise to simultaneous Apéry limits $\frac{1}{2}L(2,\chi_{-3})$ and $\frac{1}{4}\zeta(2)$ when compared to the coefficients of $A$ (also considered as a function of $x$). This is Beukers’s framework [Beu87] for irrationality proofs. Our next lemma collects these remarks with indications on how to read them off from [Zag09].

**Lemma 11.1.4.** *Define power series $H_A(x)$, $H_B(x)$, and $H_C(x)$ in terms of the following formulas:*

$$
H_A(x)=A(q),\qquad \frac{H_B(x)}{H_A(x)}=B(q),\qquad \frac{H_C(x)}{H_A(x)}=C(q),
$$

*where $x=x(q)$ is as in Equation 11.1.2, so*

$$
\begin{aligned}
H_A(x)&=1+3x+15x^2+93x^3+\ldots=\sum a_nx^n,\\
H_B(x)&=x+\frac{23x^2}{4}+\frac{145x^3}{4}+\frac{3993x^4}{16}+\ldots=\sum b_nx^n,\\
H_C(x)&=x+6x^2+\frac{343x^3}{9}+\frac{788x^4}{3}+\ldots=\sum c_nx^n.
\end{aligned}
$$

*Then:*

*(1) The functions $H_A(x)$, $H_B(x)$, $H_C(x)$ are multivalued holonomic functions on $\mathbf{P}^1\smallsetminus\{0,1/9,1,\infty\}$; that is, they extend to holomorphic functions on the universal cover.*

*(2) We have $a_n\in\mathbf{Z}$ and $[1,2,\ldots,n]^2b_n,[1,2,\ldots,n]^2c_n\in\mathbf{Z}$.*

*(3) The radius of convergence of $H_A(x)$, $H_B(x)$, and $H_C(x)$ is $R=1/9$. However, any linear combination of the following two functions:*

$$
H_B(x)-\frac{L(2,\chi_{-3})}{2}H_A(x),\qquad H_C(x)-\frac{\zeta(2)}{4}H_A(x)
$$

*has radius of convergence $R=1$, where*

$$
L(2,\chi_{-3})=\sum_{n=1}^{\infty}\frac{\chi_{-3}(n)}{n^2},\qquad \zeta(2)=\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{\pi^2}{6}.
$$

*Proof.* This result follows from [Zag09, Table 3] and [Zag09, Table 5] (using an argument previously used by Beukers [Beu87]). To orient the reader, note that the sequence $a_n$ is none other than Zagier’s sequence $\mathbf{C}$ from [Zag09]. Namely, there is an equality

$$
a_n=\sum_{k=0}^{n}\binom{n}{k}^{2}\binom{2k}{k},
$$

[^38]: We have $\operatorname{Li}_2(1)=\zeta(2)$, and the Cesàro regularization $\sum_{n=1}^{\infty}\chi_{-3}(n):=1/3$ out of the average of the partial sums $1,0,0,1,0,0,1,0,0,\ldots$ is the relevant interpretation in this context. This calculation and heuristic are readily made rigorous after an Abel summation.
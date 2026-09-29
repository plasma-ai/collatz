and

$$
5\cdot 3^x\equiv -1\pmod{2^{40}}\Rightarrow x\equiv 69427774197\pmod{2^{38}},
$$

again contradicting $u<2.3\times 10^{10}$.

It follows, then, that $\gamma\geq 9$ and so we have

$$
\nu_2(3^u\gamma_1-\gamma_2)<\frac{72.2\log 3}{27(\log 2)^4}\left(\max\{\log b'+\log(3\log 2)+0.4,18\log 2\}\right)^2\log\gamma,
$$

where now

$$
b'=\frac{u}{\log\gamma}+\frac{1}{\log 3}.
$$

If we have

$$
\max\{\log b'+\log(3\log 2)+0.4,18\log 2\}=18\log 2,
$$

then

$$
\nu_2(3^u\gamma_1-\gamma_2)<\frac{72.2\times 12\log 3}{(\log 2)^2}\log\gamma<17\log^2u\log\gamma,
$$

since $u>10^5$. If, on the other hand,

$$
\max\{\log b'+\log(3\log 2)+0.4,18\log 2\}=\log b'+\log(3\log 2)+0.4,
$$

we have

$$
17\log^2u\log\gamma<13(\log(u)+0.3)^2\log\gamma,
$$

again contradicting $u>10^5$.

$\square$

**Proposition 4.5.** *If $\gamma_1$ and $\gamma_2$ are integers with $\gcd(\gamma_1\gamma_2,3)=1$, $u>10^5$ is an integer, and we*

*set*

$$
\gamma=\max\{|\gamma_1|,|\gamma_2|,2\},
$$

*then either $2^u\gamma_1=\gamma_2$ or we have*

$$
\nu_3(2^u\gamma_1-\gamma_2)<10\log^2u\log\gamma.
$$

*Proof.* Suppose that $u>10^5$,

$$
\nu_3(2^u\gamma_1-\gamma_2)\geq 10\log^2u\log\gamma \tag{18}
$$

and $2^u\gamma_1\ne\gamma_2$. If $\gamma\leq 4$, then

$$
2^u\gamma_1-\gamma_2=2^{u+\delta_1}\pm 2^{\delta_2},\qquad \delta_i\in\{0,1,2\}.
$$

If

$$
2^x\equiv 1\pmod{3^y},
$$

for $y\geq 1$, then $x\equiv 0\pmod{2\cdot 3^{y-1}}$ and hence, if $x>0$,

$$
\nu_3(2^x-1)\leq 1+\frac{\log(x/2)}{\log 3}. \tag{19}
$$

This immediately contradicts (18) if $\gamma\leq 4$. We may thus suppose that $\gamma\geq 5$. We apply Proposition 4.2 with $p=3$,

$$
x_1=-8,\ y_1=1,\ x_2=-\gamma_2,\ y_2=\gamma_1,\ g=1,\ E=2,\ b_1=u,\ b_2=3,
$$

We thus have

$$
\log A_1=2\log 3\quad\text{and}\quad\log A_2=\max\{\log\gamma,2\log 3\},
$$

whence

$$
b'=\frac{u}{\max\{\log\gamma,2\log 3\}}+\frac{3}{2\log 3}.
$$
$$
= \frac{1}{1-2^{-2s}}\left[\sum_{n\geq 1}\frac{\alpha^n}{n^{s+1}}+2^{-s}\sum_{n\geq 1}\frac{\alpha^{2n}}{n^{s+1}}\right].
$$

Le terme entre crochets devient en introduisant les fonctions d’Hurwitz

$$
\begin{aligned}
&\frac{1}{3^{s+1}}\left(\alpha\zeta(s+1,1/3)+\alpha^2\zeta(s+1,2/3)+\zeta(s+1)\right)\\
&+\frac{2}{6^{s+1}}\left(\alpha^2\zeta(s+1,1/3)+\alpha\zeta(s+1,2/3)+\zeta(s+1)\right)
\end{aligned}
$$

et les deux fonctions entre parenthèses sont entières. Ce sont $L_\alpha(s+1)$ et $L_{\alpha^2}(s+1)$. De l’égalité asymptotique

$$
\zeta(s+1,h)\underset{s\to0}{=}\frac{1}{s}-\psi(h)+\gamma_1(h)s+o(s),
$$

il résulte que

$$
L_\alpha(s+1)=-[\alpha\psi(1/3)+\alpha^2\psi(2/3)+\psi(1)]+[\alpha\gamma_1(1/3)+\alpha^2\gamma_1(2/3)+\gamma_1(1)]s+o(s).
$$

Nous en tirons

$$
L_\alpha(s+1)+\frac{1}{2^s}L_{\alpha^2}(s+1)\underset{s\to0}{=}-3\ln 3+\left[-3\ln 3\left(\gamma+\frac{\ln 3}{2}\right)+\frac{3}{2}\ln 2\ln 3+i\frac{\pi}{2}\ln 2\right]s+o(s).
$$

Pour le terme constant, ceci provient de l’égalité

$$
\psi(1/3)+\psi(2/3)-2\psi(1)=-3\ln 3
$$

obtenue grâce à $\psi(1/3)+\psi(2/3)+\psi(1)=-3(\ln 3+\gamma)$. Cette dernière est un cas particulier de

$$
\sum_{j=1}^{N}\psi\left(\frac{j}{N}\right)=-N(\ln N+\gamma),
$$

qui est conséquence du théorème de multiplication de Gauss Legendre [71, §12.15 p. 240]. Pour le coefficient de $s$, nous obtenons d’abord l’expression

$$
2\gamma_1(1)-\gamma_1(1/3)-\gamma_1(2/3)+\frac{3}{2}\ln 2\ln 3+i\frac{\pi}{2}\ln 2,
$$

ce qui nous amène à introduire

$$
\tau(s)=2\zeta(s)-\zeta(s,1/3)-\zeta(s,2/3)
$$

car celle-ci a pour développement

$$
\tau(s+1)\underset{s\to0}{=}-[2\psi(1)-\psi(1/3)-\psi(2/3)]+[2\gamma_1(1)-\gamma_1(1/3)-\gamma_1(2/3)]s+o(s).
$$

Cependant

$$
\tau(s)=2\zeta(s)-\zeta(s,1/3)-\zeta(s,2/3)
$$

et

$$
3^s\zeta(s)=\zeta(s)+\zeta(s,1/3)+\zeta(s,2/3),
$$

d’où en additionnant

$$
\tau(s)=3(1-3^{s-1})\zeta(s)
$$

puis

$$
\tau(s+1)\underset{s\to0}{=}-3\ln 3-3\ln 3\left[\gamma+\frac{\ln 3}{2}\right]s+o(s)
$$
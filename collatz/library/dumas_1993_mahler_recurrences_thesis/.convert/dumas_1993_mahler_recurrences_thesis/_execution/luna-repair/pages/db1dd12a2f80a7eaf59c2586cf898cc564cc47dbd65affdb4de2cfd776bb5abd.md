vaut, d’après la formule de Cauchy,

$$
\frac{1}{2i\pi}\int_C \frac{f(z)}{z^{n+1}}\,dz,
$$

où $C$ est un lacet entourant l’origine. Les développements obtenus vont guider le choix du contour d’intégration $C$.

Nous privilégions les racines primitives $a$-ièmes de l’unité, $\Omega$, qui vont donner la contribution la plus importante dans l’intégrale. Le développement local de la proposition 58 page 180,

$$
F_\Omega(t)=\frac{\ln^2 t}{2\ln B}+\left(\kappa-\frac{\lambda_\Omega}{\ln B}\right)\ln t+A_\Omega+P_\Omega\left(\frac{\ln t}{\varphi(a)\ln B}\right)+Q_\Omega(t),
$$

permet d’approcher l’intégrande

$$
\frac{f(z)}{z^n}=\Omega^{-n}\exp(F_\Omega(t)+nt)\qquad(z=\Omega e^{-t})
$$

par l’expression

$$
\Omega^{-n}\exp\left[\frac{\ln^2 t}{2\ln B}+\kappa\ln t+nt\right].
$$

L’équation de col [24, chap. 5]

$$
\frac{\ln\rho}{\ln B}+n\rho+\kappa=0
$$

s’obtient en écrivant que la dérivée de

$$
\frac{\ln^2 t}{2\ln B}+\kappa\ln t+nt
$$

est nulle en $t=\rho$, avec le nombre $\kappa$ toujours donné par

$$
\kappa=-\frac{1}{2}+\frac{\ln a}{\ln B}.
$$

Nous choisissons alors comme lacet $C$ un cercle de rayon $e^{-\rho}$. Ce cercle passe approximativement par les cols qui font face aux racines primitives $a$-ièmes, mais ces cols ne sont pas exactement sur les rayons quand les $\lambda_\Omega$ ne sont pas réels. Cependant la différence sur les arguments est un $O(1/n)$ et ceci ne perturbera pas trop les calculs. Précisons en effet les ordres de grandeur de $\rho$ et $\ln\rho$. En utilisant la fonction $W$, réciproque de $xe^x$, le nombre $\rho$ s’exprime par

$$
n\rho\ln B=W(n\ln B e^{-\kappa\ln B}).
$$

La fonction $W$ admet le développement asymptotique [24, p. 25]

$$
W(x)\underset{x\to+\infty}{=}\ln x-\ln\ln x+o(1)
$$

d’où les approximations

$$
n\rho\ln B\underset{n\to+\infty}{=}\ln n-\ln\ln n+\kappa+\ln\ln 2+o(1)
$$

et

$$
\ln\rho\underset{n\to+\infty}{=}-\ln n+\ln\ln n-\ln\ln 2+o(1).
$$

Pour faciliter l’expression, nous introduisons la définition suivante.
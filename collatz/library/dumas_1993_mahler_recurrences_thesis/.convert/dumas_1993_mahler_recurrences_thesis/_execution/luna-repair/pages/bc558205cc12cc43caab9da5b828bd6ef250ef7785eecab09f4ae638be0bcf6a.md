ainsi que le résultat annoncé. En prime l’intégrale tend uniformément vers 0 si l’on impose

$$
|\operatorname{Arg} t| \leq \frac{\pi}{2}-\delta.
$$

Ensuite l’intégrale sur la droite $\Re(s)=-1/2$ est remplacée par l’intégrale sur la droite $\Re(s)=-N-1/2$ en collectant au passage les résidus. De plus l’intégrale sur cette dernière droite tend vers 0 quand $N$ tend vers l’infini si

$$
|B^\ell mt|<2\pi.
$$

En effet la fonction $\Lambda_\omega^*(s)$ est essentiellement une combinaison linéaire de fonctions $\Gamma(s)\zeta(s+1,h)$. Or

$$
\frac{2}{(2\pi)^s}\Gamma(s)\zeta(s,h)
=\frac{1}{\cos \pi s/2}\sum_{n\geq 1}\frac{\cos 2n\pi h}{n^{1-s}}
+\frac{1}{\sin \pi s/2}\sum_{n\geq 1}\frac{\sin 2n\pi h}{n^{1-s}}
$$

en supposant $\Re(s)<0$ et $s\notin\mathbb Z$ [69, pp. 36–37]. Il en résulte qu’avec $s=-N-1/2+iy$ et en utilisant

$$
\Gamma(s)\zeta(s+1,h)=\frac{1}{s}\Gamma(s+1)\zeta(s+1,h)
$$

nous obtenons la majoration

$$
|\Gamma(s)\zeta(s+1,h)|
<
\frac{1}{\sqrt{(N+1/2)^2+y^2}}
\frac{(2\pi)^{-N+1/2}}{2}
e^{-\frac{\pi}{2}|y|}\zeta(N+1/2).
$$

Il suffit de savoir que

$$
|\Gamma(s)\zeta(s+1,h)|
<
\frac{C}{\sqrt{N^2+y^2}}
\frac{e^{-\frac{\pi}{2}|y|}}{(2\pi)^N},
\tag{8.6}
$$

où $C$ est une constante absolue. Nous trouvons ainsi

$$
\left|
\frac{\Gamma(s)\sigma_\omega(s+1)t^{-s}}{B^{\ell s}m^{s+1}}
\right|
\leq
C_1\left(\frac{|t|B^\ell m}{2\pi}\right)^{N+1/2}
\frac{e^{-\frac{\pi}{2}|y|}}{\sqrt{N^2+y^2}}
$$

et

$$
\left|
\frac{\Gamma(s)t^{-s}}{B^{\ell s}m^{s+1}}
\frac{1}{1-B^{-s\varphi(m)}}
\sum_{0\leq r<\varphi(m)}B^{-rs}L_{\alpha B^r}(s+1)
\right|
\leq
\frac{C_2}{B^{N+1/2}-1}
\left(\frac{|t|B^\ell m}{2\pi}\right)^{N+1/2}
\frac{e^{-\frac{\pi}{2}|y|}}{\sqrt{N^2+y^2}}
$$

avec $C_1$ et $C_2$ ne dépendant que de $B$, $m$ et $\ell$. Précisons un peu d’où vient la dernière majoration. L’inégalité (8.6) permet de majorer les

$$
\Gamma(s)L_{\alpha B^r}(s+1)
$$

et et ceci fait apparaître

$$
\frac{1}{|1-B^{-s\varphi(m)}|}
\sum_{0\leq r<\varphi(m)}B^{(N+1/2)r}.
$$

Il suffit alors d’écrire

$$
\frac{1}{1-B^{-s\varphi(m)}}
=
-\frac{B^{s\varphi(m)}}{1-B^{s\varphi(m)}}
=
-\sum_{n\geq 1}B^{ns\varphi(m)}
$$

et de majorer la série des modules. À nouveau l’intégrale sur la droite verticale est convergente grâce à une décroissance exponentielle qui vient du

$$
\frac{e^{-\frac{\pi}{2}|y|}}{\sqrt{N^2+y^2}}.
$$

De plus le terme

$$
\left(\frac{|t|B^\ell m}{2\pi}\right)^{N+1/2}
$$
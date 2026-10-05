Il semble que l’espace $\mathcal{S}$ des solutions de l’équation minimale de $f(z)$, disons $E(z,M)h(z)=0$, soit exactement $\mathcal{K}$, mais nous n’avons pas trouvé de démonstration de ce fait.

**EXEMPLE 64 :** La série 2-régulière de rang 3,

$$f(z)=z+z^2+2z^3+z^4+5z^5+2z^6+7z^7+z^8+9z^9+5z^{10}+\cdots,$$

définie par la représentation linéaire réduite

$$
A_0=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix},
\qquad
A_1=\begin{pmatrix}0&1&2\\1&0&2\\1&2&0\end{pmatrix},
$$

$$
\lambda=\begin{pmatrix}0&0&1\end{pmatrix},
\qquad
\gamma=\begin{pmatrix}1\\0\\0\end{pmatrix},
$$

a pour équation minimale

$$
\begin{aligned}
&z^3h(z)+z^2(2z^4-2z^2-z-2)h(z^2)
-(4z^8+5z^6+z^4-2z^2-1)h(z^4)\\
&\qquad +(4z^8+2z^4-1-6z^{12})h(z^8)=0.
\end{aligned}
$$

L’espace des solutions de celle-ci est de dimension 1, ce qui est bien la dimension du sous-espace $\mathcal{K}$ des séries $(\mathbb{Q},2)$-régulières obtenues en faisant varier ${}^t\lambda$ dans la droite propre de ${}^t A_0$ relative à la valeur propre triple 1.

**EXEMPLE 65 :** Le nombre de facteurs de longueur donnée de la suite de Thue-Morse [16, 25] a une série génératrice,

$$f(z)=2z+4z^2+6z^3+6z^4+8z^5+10z^6+12z^7+12z^8+\cdots,$$

qui est $(\mathbb{Z},2)$-régulière de rang 5 et admet la représentation linéaire

$$
A_0=\begin{pmatrix}
0&0&0&0&0\\
1&0&-1&-2&-2\\
0&0&1&0&0\\
0&1&1&3&2\\
0&0&0&0&1
\end{pmatrix},
\qquad
A_1=\begin{pmatrix}
0&0&0&0&-2\\
0&0&1&1&7\\
1&0&-1&-1&-2\\
0&0&-1&-1&-5\\
0&1&2&3&5
\end{pmatrix},
$$

$$
\lambda=\begin{pmatrix}1&1&2&1&4\end{pmatrix},
\qquad
\gamma=\begin{pmatrix}1\\0\\0\\0\\0\end{pmatrix}.
$$

La matrice ${}^t A_0$ admet les valeurs propres 0, 1 et 2 de multiplicités respectives 1, 3 et 1. Le sous-espace propre relatif à 1 est de dimension 3, engendré par

$$
e_1=\begin{pmatrix}1\\1\\0\\1\\0\end{pmatrix},
\qquad
e_2=\begin{pmatrix}0\\0\\1\\0\\0\end{pmatrix},
\qquad
e_3=\begin{pmatrix}0\\0\\0\\0\\1\end{pmatrix}
$$

et ${}^t\lambda=e_1+2e_2+4e_3$. L’espace $\mathcal{K}$ est donc engendré par $f(z)$ et

$$g(z)=1-z^2-2z^3-z^4-2z^5-3z^6-4z^7-3z^8+\cdots$$
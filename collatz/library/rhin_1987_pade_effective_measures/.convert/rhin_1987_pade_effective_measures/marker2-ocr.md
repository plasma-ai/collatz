Approximants de Padé et mesures effectives d'irrationalité

Georges RHIN

1 - Introduction.

Les approximants de Padé des fonctions hypergéométriques ont été utilisés pour l'étude en des points rationnels  $z=p/q$  des approximations diophantiennes des valeurs de ces fonctions. Cette méthode puissante a donné des résultats rappelés au paragraphe 3. Nous montrerons au paragraphe 4 comment les approximants de Padé peuvent être remplacés par d'autres polynômes qui fournissent de meilleures mesures d'irrationalité, améliorant certains résultats de G.V. Chudnovsky. Les définitions nécessaires sont rappelées au paragraphe 2.

2 - Définitions.

Soit  $\alpha$  un réel non rationnel. On dit que  $\mu=\mu(\alpha)$  est une mesure effective d'irrationalité de  $\alpha$  si pour tout  $\epsilon > 0$  il existe  $q_0(\epsilon) > 0$  effectivement calculable tel que

$$\forall (p,q) \in \mathbb{Z}^2 \quad q > q_0(\epsilon) \implies |\alpha - p/q| > q^{-\mu-\epsilon}.$$

Les approximants de Padé sont de deux types.

Soient  $f_1, \dots, f_n$  des fonctions analytiques en 0 (ou des séries formelles).

Approximants de Padé de type I.

Un système d'approximants de Padé de type I de  $(f_1, \dots, f_n)$  d'ordre  $N$  est un  $n$ -uplet  $(A_1, \dots, A_n)$  de polynômes non tous nuls vérifiant

$$(1) \quad \deg A_i \leq N$$

$$(2) \quad 1 + \text{ord}_0(\Sigma A_i f_i) \geq n(N+1).$$

La fonction  $R = \Sigma A_i f_i$  s'appelle le reste de l'approximation.

Approximants de Padé de type II.Un système d'approximants de Padé de type II de  $(f_1, \dots, f_n)$  d'ordre  $N$  est un  $n$ -uplet  $(B_1, \dots, B_n)$  de polynômes non tous nuls vérifiant

$$(3) \quad \deg B_i \leq (n-1)N$$

$$(4) \quad \forall k, \ell \text{ ord}_0 (B_\ell f_k - B_k f_\ell) \geq n N + 1$$

C'est le calcul explicite d'un système d'approximants de Padé de fonctions exponentielles qui a permis à Hermite de démontrer en 1873 la transcendance de  $e$ .

3 - Approximants de Padé et fonctions hypergéométriques.Euler et Gauss ont donné des développements en fraction continue de quotients de deux fonctions hypergéométriques et en 1909 Padé construisit les approximants de Padé de la fonction hypergéométrique :

$${}_2F_1(1, b; c; x) = \sum_{n \geq 0} \frac{(b)_n}{(c)_n} x^n$$

où  $c > 0$  et  $(b)_n = b(b+1) \dots (b+n-1)$ .

Nous considérons les cas particuliers suivants :

$$\log(1-z) = z {}_2F_1(1, 1; 2; z)$$

$$\log(\frac{1+z}{1-z}) = 2z {}_2F_1(1, \frac{1}{2}; \frac{1}{2}; z^2)$$

$$\text{Arc tg}(z) = z {}_2F_1(1, \frac{1}{2}; \frac{1}{2}; -z^2)$$

$$\text{et } (1-z)^\omega = {}_2F_1(1, -\omega; 1; z).$$

En 1953 [14] Mahler reprenait les calculs d'Hermite qui par un changement de variable donnent un système d'approximants de Padé des fonctions  $1, \log(1+z), \dots, \log(1+z)^{m-1}$ . Ceci lui permit de donner des mesures d'irrationnalité de logarithmes de nombres rationnels ou de nombres d'un corps quadratique imaginaire. Il obtint alors  $\mu(\pi) = 42$ . En 1973, améliorant l'estimation du reste, Mignotte [15] démontra que  $\mu(\pi) = 20$ . Par la suite le reste sera exprimé sous forme d'intégrale de Laplace par Chudnovsky et E. Reyssat qui démontra [16] :

Théorème 1. Soient  $\alpha = p/q$  un rationnel  $> 1$ ,  $\epsilon$  un réel  $> 0$  et  $d, H, m \geq 2$  trois entiers. Alors pour tout nombre algébrique  $\xi$  de degré  $d$  et de hauteur  $\leq H$  on a  $|\log(\alpha) - \xi| > H^{-c-\epsilon}$  où

$$c = \frac{m(m-1)(\log(\alpha^{1/m-1}) - \log(\alpha^{1/m+1}))}{d(m-1) + \log b) + (d-1)m \log(\alpha^{1/m+1}) + \log(\alpha^{1/m-1})}$$

pourvu que  $c$  soit positif (ce qui est le cas si  $m$  est assez grand) et que  $H$  soit assez grand en fonction de  $r, m, \epsilon$  et  $d$  (ces conditions peuvent être explicitées).

Ce résultat permet par exemple d'obtenir  $\mu(\log 3) = 14,7$ . En 1964 Baker démontre [4]  $\mu(\log 2) = 12,5$ . Ce résultat est amélioré en 1978 par Apéry [2,11] qui donne  $\mu(\log 2) = 4,622\dots$  et indépendamment par Danilov [12]. On trouve les calculs effectifs correspondants dans un article d'Alladi et Robinson de 1980 [1]. Ils considèrent l'intégrale

$$I_n = z^{2n+1} \int_0^1 \frac{t^n (1-t)^n}{(1-zt)^{n+1}} dt = P_n(z) \log(1-z) - Q_n(z)$$

qui fournit les approximants de Padé de  $\log(1-z)$ .  $P_n$  et  $Q_n$  sont des polynômes à coefficients rationnels dont le dénominateur commun divise  $ppcm(1,2,\dots,n)$ . Lorsque  $z$  est rationnel  $Q_n(z)/P_n(z)$  fournit une approximation rationnelle de  $\log(1-z)$ . On obtient alors :

Théorème 2. Soit  $K$  le corps des rationnels ou un corps quadratique imaginaire et  $R$  l'anneau des entiers de  $K$ . Soient  $t$  et  $s$  deux éléments non nuls de  $R$ .

$$\begin{aligned} \text{On pose} \quad \gamma_1 &= \min \left\{ \left| \frac{(1+\sqrt{1-t/s})^2}{t/s} \right| \right\} \\ \text{et} \quad \gamma_2 &= \max \left\{ \left| \frac{(1+\sqrt{1-t/s})^2}{t/s} \right| \right\}. \end{aligned}$$

Alors si  $t$  et  $s$  vérifient les deux conditions suivantes :

$$(5) \quad \frac{t}{s} \in [1, \infty)$$

$$(6) \quad \gamma_1 |t| \in (0, 1)$$

le nombre  $\log(1-t/s)$  n'appartient pas à  $K$  et

$$\mu = 1 + \frac{\log(\gamma_2 |t|) + 1}{\log(\gamma_2 / |t|) - 1}$$

est une mesure effective d'irrationalité de  $\log(1-t/s)$ .

On obtient comme corollaire  $\mu(\pi/\sqrt{3}) = 8,309\ 986\dots$  En 1980

G.V. Chudnovsky donne une théorie générale utilisant les groupes de monodromie des équations différentielles satisfaites par les fonctions hypergéométriques [7] et démontre qu'il est possible d'obtenir les approximants de Padé de type I de systèmes plus généraux de fonctions hypergéométriques. En 1982, Chudnovsky donne  $\mu(\log 2) = 4,269\ 6549$  [8] et  $\mu(\pi/\sqrt{3}) = 5,817\dots$  [9] et annonce  $\mu(\log 2) = 4,134\ 400\ 029$  et  $\mu(\pi/\sqrt{3}) = 5,792\dots$ . Il explique que ces résultats s'obtiennent aussi par des considérations de monodromie mais que les polynômes obtenus ne sont plus des approximants de Padé des fonctions ypergéométriques considérées. D'autre part les calculs explicites ne sont pas aisés car les approximations utilisées vérifient des relations de récurrence linéaires compliquées.

Dans le cas de plusieurs logarithmes G. Rhin et P. Toffin ont donné [17] les approximants de Padé de type II de  $l$ ,  $\log(l+\alpha_1 z), \dots, \log(l+\alpha_r z)$ . On obtient alors le résultat d'approximation suivant :

Théorème 3. Soient  $\alpha_1, \dots, \alpha_r$   $r$  nombres rationnels non nuls,  $Q$  un entier positif tel que pour  $l \leq i \leq r$ ,  $Q\alpha_i \in \mathbb{Z}$  et  $\alpha = \max_{l \leq i \leq r} |\alpha_i| \leq l/(r+2)$ . Il existe deux constantes positives  $\theta, \gamma$  ne dépendant que de  $r$  et de  $\alpha$  telles que pour tout  $\epsilon > 0$ 

$$\text{si } \omega = \theta \alpha^{r+1} Q^r e^{r(l+\epsilon)} < 1$$

on ait  $|u_0 + u_1 \log(l+\alpha_1) + \dots + u_r \log(l+\alpha_r)| \geq c H^{-\mu}$  où  $u_0, u_1, \dots, u_r$  sont entiers,  $H = \max_{l \leq i \leq r} |u_i| > 0$ ,

$$\mu = - \frac{n(l+\epsilon + \log Q) + \log \gamma}{\log \omega} \text{ et } c = c(\alpha, r, \epsilon).$$

On obtient par exemple que

$$|u_0 + u_1 \log(3/4) + u_2 \log(5/4)| \geq H^{-88} e^{-196}$$

alors que la méthode de Baker qui donne des minorations des formes linéaires de logarithmes de nombres algébriques [5] donne dans ce cas particulier une moins bonne estimation (on trouve  $3.10^{21}$  au lieu de 88 [19]).

Dans le cas des racines cubiques d'entiers Baker a obtenu en 1964 [3]  $\mu(\sqrt[3]{Z}) = 2,947\dots$  en utilisant des approximations de Padé de  $(1-z)^{1/3}$ . En 1979 Chudnovsky [10] a démontré en étudiant les facteurs premiers communs aux numérateurs des approximations rationnelles de  $\sqrt[3]{Z}$  donnés par les approximants de Padé que  $\mu(\sqrt[3]{Z}) = 2,429\dots$ . Rappelons que le théorème de Roth donne une mesure d'irrationalité de tous les nombres algébriques égale à 2 si l'on n'exisge pas que  $q_0(\epsilon)$  soit effectivement calculable.

#### 4 - Généralisation de la méthode d'Alladi-Robinson.

Nous allons, dans l'étude de l'irrationalité de  $\log(1-z)(z \in \mathbb{Q}^*, z \in [1, \infty))$ , remplacer, dans l'intégrale  $I_n$  donnée au paragraphe 3, le polynôme  $t^n(1-t)^n$  par un polynôme plus général satisfaisant certaines conditions arithmétiques.

Soient  $d$  un entier positif tel que  $dz$  soit entier et  $\Delta = \text{ppcm}(d, d-dz)$ . Soit  $H_n$  un polynôme de  $\mathbf{z}[x]$ , de degré inférieur ou égal à  $2n$ , appartenant à l'idéal

$$((x, \Delta)\mathbf{z}[x])^n$$

et donc de la forme

$$H_n(x) = \sum_{j=0}^n b_j \Delta^{n-j} x^j + \sum_{j=n+1}^{2n} b_j x^j$$

où les  $b_j$  sont des entiers pour  $0 \leq j \leq 2n$ .

On étudie l'intégrale

$$I_n = \int_0^1 \frac{H_n(d-dzt)}{d^n(1-zt)^{n+1}} dt$$

et

$$-z I_n = b_n \log(1-z) + \sum_{j=n+1}^{2n} \frac{b_j}{j-n} ((d-dz)^{j-n} - d^{j-n}) - \sum_{j=0}^{n-1} \frac{b_j}{n-j} (\frac{\Delta}{d-dz}^{n-j} - \frac{\Delta}{d}^{n-j}).$$

Alors si  $d_n = \text{ppcm}(1, 2, \dots, n)$ ,  $-z d_n I_n \mathbf{z}[\log(1-z)]$ . Sachant que

$$b_n = -\frac{z}{2\pi i} \int_{|u+\frac{1}{z}|=p} \left| \frac{H_n(d-dzu)}{d^n(1-zu)^{n+1}} \right| du, \text{ si le polynôme } H_n \text{ est assez simple}$$

on obtient des majorations du type

$$0 < |I_n| \leq e^{\text{an}}, \quad |b_n| \leq e^{\text{bn}}.$$

Il suffit alors d'utiliser des versions explicites du théorème des nombres premiers pour majorer  $d_n$  et l'on obtient si  $\text{a} < -1$ .

$$\mu(\log(1-z)) = -\frac{b+1}{a+1} + 1.$$

Pour  $\log 2$ ,  $z = -1$ ,  $d-dz t = 1+t$  et  $\Delta = 2$ . Si  $H_n(t+1) = t^n(1-t)^n$  on obtient le résultat  $\mu(\log 2) = 4,622\dots$  donné par Apéry etc.... Si  $H_n(t+1) = [t(1-t)]^{[0,88n]} (t^2 + 2t - 1)^{2[0,06n]}$  on obtient le premier résultat de Chudnovsky  $\mu(\log 2) = 4,265\ 174\ 29\dots$  et si

$$H_n(t+1) = [t(1-t)]^{[0,9n]} (6t^2 - 5t + 1)^{2[0,05n]}$$

on obtient  $\mu(\log 2) = 4,134\ 400\ 029\dots$  qui est probablement le deuxième résultat de Chudnovsky. En utilisant un polynôme  $H_n$  plus compliqué (donné en appendice) on peut démontrer que  $\mu(\log 2) = 4,0765$ . Il semble raisonnable d'espérer que cette méthode permettra de montrer que  $\mu(\log 2) < 4$ .

La méthode ci-dessus se généralise à l'étude de l'indépendance linéaire de plusieurs logarithmes. Soient  $\alpha_1, \alpha_2, \dots, \alpha_r$  rationnels non nuls tels que  $1, \log(1-\alpha_1), \dots, \log(1-\alpha_r)$  soient q-linéairement indépendants. Soit  $d$  un entier positif tel que  $d\alpha_1$  soit entier pour tout  $i$  et  $d = \text{ppcm}(d\alpha_1, d-d\alpha_1)$ .  
 $1 \leq i \leq r$ 

Soit  $H_n$  un polynôme qui vérifie les conditions du début du paragraphe. Alors les intégrales

$$I_n(\alpha_1) = \int_0^1 \frac{H_n(d-d\alpha_1 t)}{d^n(1-\alpha_1 t)^{n+1}} dt$$

sont telles que  $d\alpha_1 I_n(\alpha_1) = P_{n,i} - d b_n \log(1-\alpha_1)$  où  $p_{n,i}$  est entier. On remarque que dans le cas des approximants de Padé le polynôme du numérateur est de degré  $(r+1)n$  et que le dénominateur des  $I_n(\alpha_1)$  divise  $d_{rn}$  (au lieu de  $d_n$ ). En étudiant  $\log(2/3)$  et  $\log(4/3)$  on obtient :

Proposition. Soient  $u_0, u_1, u_2$  trois entiers tels que  $H = \max(|u_1|, |u_2|) \geq 2$ . Alors la forme  $d = u_0 + u_1 \log 2 + u_2 \log 3$  vérifie

$$(7) \quad |d| \geq H^{-13,3}.$$

De plus pour  $H \geq H_0$  ( $H_0$  effectivement calculable)

$$(8) \quad |d| \geq H^{-7,616}.$$

La démonstration de (7) utilise les meilleures approximations simultanées  $\log 2 - p_1$  et  $\log 3 - p_2$  de  $\log 2$  et  $\log 3$  pour  $q \leq 7,32 \cdot 10^{-12}$ . Ces calculs ont été effectués par E. Dubois et P. Toffin avec Macsyma en utilisant un algorithme de E. Dubois. La méthode de Baker donne ici  $2^{50}$  au lieu de 13,3. Le résultat (8) améliore en particulier la mesure d'irrationalité de  $\log 3$  donnée par E. Reyssat.

La méthode s'applique aussi aux nombres

$$\int_0^1 \frac{t^{-1/2}}{1-zt} dt, \quad z \in \mathbb{Q}^*, \quad z \in [1, \infty).$$

On étudie alors l'intégrale

$$I_n = \int_0^1 \frac{t^{-1/2} H_n(d-dzt)}{d^n(1-zt)^{n+1}} dt$$

où  $H_n$  est à coefficients entiers de degré inférieur ou égal à 1,5n et dans l'idéal  $((x, 4) \mathbf{z}[x])^n$  avec  $4 = \text{ppcm}(4d, d-dz)$ .

Pour  $z=-1/3$ ,  $4=12$ . Si l'on prend

$$H_n(3+t) = (t(1-t))^{[0,75n]} \cdot 12^{[0,25]+2}$$

on obtient le résultat de Chudnovsky  $\mu(\pi/\sqrt{3}) = 5,817$ . Si l'on ne fait intervenir dans les facteurs de  $H_n$  que des polynômes qui ont toutes leurs racines dans l'intervalle  $[0,1]$  on peut utiliser une méthode d'optimisation introduite par C.H. Smyth [18] qui permet une recherche quasi-automatique des "bons facteurs" de  $H_n$ . On obtient alors

 $\mu(\pi/\sqrt{3}) = 4,97$ . On peut aussi obtenir avec la même méthode  $\mu(\pi) = 23,918$  (avec  $z=-1$  et  $4=4$ ) ce qui est moins bon que le résultat de Mignotte.

Pour  $z=1/3$ ,  $4=2$  le polynôme

$$H_n(3-t) = 144(2t(1-t))^{[0,5n]} \cdot (5t-3)^{[0,5n]}$$

donne  $\mu(\sqrt{3} \log(2+\sqrt{3})) = 17,207\dots$ , alors que la méthode des approximants de Padé utilisée par M. Huttner dans ces cas [13] ne permet pas de donner de mesure d'irrationalité de  $\sqrt{3} \log(2+\sqrt{3})$ .

Appendice :

1. Le polynôme  $H_n$  utilisé pour montrer que  $\mu(\log 2) = 4,0765$  est donné par la formule

$$H_n(1+t) = \frac{6}{n} \sum_{i=1}^n P_i(t)^{[a_i, n]}$$

| où | $P_1 = t(1-t)$                      | $a_1 = 0,84943$ |
|----|-------------------------------------|-----------------|
|    | $P_2 = t^2 + 2t - 1$                | $a_2 = 0,02401$ |
|    | $P_3 = 6t^2 - 5t + 1$               | $a_3 = 0,091$   |
|    | $P_4 = 7t^2 - 6t + 1$               | $a_4 = 0,02068$ |
|    | $P_5 = 13t^2 - 11t + 2$             | $a_5 = 0,0113$  |
|    | $P_6 = 2t^4 + 3t^3 + 3t^2 - 5t + 1$ | $a_6 = 0,00179$ |

2. Pour démontrer (8) on étudie les deux intégrales

$$\int_2^3 \frac{H_n(x)}{x^{n+1}} dx \quad \text{et} \quad \int_3^4 \frac{H_n(x)}{x^{n+1}} dx$$

où  $H_n(x) = 12^7 \frac{6}{\pi} Q_1(x)^{[b_1 n]}$  avec

| $Q_1 = x^{-3}$             | $b_1 = 0,704324$ |
|----------------------------|------------------|
| $Q_2 = x^{-2}$             | $b_2 = 0,552418$ |
| $Q_3 = x^{-4}$             | $b_3 = 0,447582$ |
| $Q_4 = 5x^{-12}$           | $b_4 = 0,109072$ |
| $Q_5 = 17x^2 - 102x + 144$ | $b_5 = 0,038934$ |
| $Q_6 = 19x^2 - 108x + 144$ | $b_6 = 0,054368$ |

N.B. : Les calculs peuvent être vérifiés facilement sur un micro ordinateur.

BIBLIOGRAPHIE

- [1] K. Alladi et M.L. Robinson.- Legendre polynomials and irrationality. *J. Reine Angew. Math.* 318 (1980), 137-155.
- [2] R. Apéry.- Irrationalité de  $\varsigma(2)$  et  $\varsigma(3)$ . *Journées arithmétiques de Luminy, Astérisque* 61 1979, 11-13.
- [3] A. Baker.- Rational approximation to certain algebraic numbers. *Proc. Lond. Math. Soc.* 14 (1964), 385-393. et  
  A. Baker.- Rational approximations to  $\sqrt[3]{Z}$  and other algebraic numbers. *Quart. J. Math.* 15 (1964), 376-383.
- [4] A. Baker.- Approximation to the logarithm of certain rational numbers. *Acta Arith.* 10 (1964), 315-323.
- [5] A. Baker.- Transcendental Number Theory. 2ème éd. Cambridge Univ. Press. 1979, voir aussi [19].
- [6] F. Beukers.- Legendre polynomials in irrationality proofs. *Bull. Austral. Math. Soc.* 22 (1980), 431-438.
- [7] G.V. Chudnovsky.- Padé approximation and the Riemann monodromy problem in Bifurcation Phenomena in Mathematical Physics and Related Topics. (1980) Reidel, 449-510
- [8] D.V. Chudnovsky et G.V. Chudnovsky.- Padé and Rational Approximation to systems of Functions and their Arithmetic Applications. *Lect. Notes in Math.* (1982),  $n^\circ$  1052, 37-84.
- [9] G.V. Chudnovsky.- Number Theoretic Applications of Polynomials with Rational Coefficients Defined by Extremaly Conditions. *Arithmetic and Geometry. Birkhäuser* (1983), 61-105.
- [10] G.V. Chudnovsky.- On the method of Thue Siegel. *Annals of Math.* 117 (1983), 325-382.
- [11] H. Cohen.- Démonstration de l'irrationalité de  $\varsigma(3)$  (d'après R. Apéry). *Séminaire de Théorie des Nombres. Grenoble* 1978, 9 pages.
- [12] V. Danilov.- Rational approximations of some functions at rational points. *Math. Zametki* 24 (1978)  $N^\circ$  4 et Math. Notes USSR 24 (1979), 741-744.
- [13] M. Huttner.- Problème de Riemann et irrationalité d'un quotient de deux fonctions hypergéométriques de Gauss. *C.R. Acad. Sci. Paris* 302 I, 603-606.
- [14] K. Mahler.- On the approximation of logarithms of algebraic numbers. *Phil. Trans. Roy. Soc. London A* 245 (1953), 371-398.

[15] M. Mignotte.- Approximations rationnelles de  $\pi$  et quelques autres nombres. Journées arithmétiques de Grenoble (1973), Bull. Soc. Math. France Mémoire 37 (1974), 121-132.

[16] E. Reyssat.- Mesures de transcendance pour les logarithmes de nombres rationnels in Approximations Diophantiennes et Nombres Transcendants. Progress in Math. Birkhäuser (1983), 235-245.

[17] G. Rhin et P. Toffin.- Approximants de Padé simultanés de logarithmes. Journal of Number Theory 24, (1986), 284-297.

[18] C.J. Smyth.- On the Measure of Totally Real Algebraic Integers II. Math. of Comp. 37 (1981), 205-208.

[19] M. Waldschmidt.- A lower bound for linear forms in logarithms. Acta Arithmetica 37 (1980), 257-283.

Georges RHIN  
Département de Mathématiques  
Université de Metz  
Faculté des Sciences  
Ile du Saulcy  
57045 METZ 1
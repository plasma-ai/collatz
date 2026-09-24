Journal of Number Theory

# MINORATION EFFECTIVE DE LA DISTANCE P-ADIQUE ENTRE PUISSANCES DE NOMBRES ALGÉBRIQUES.

par Y. Bugeaud (\*) et M. Laurent (\*\*).

Abstract — We use the new tool of interpolation determinants to get precise lower bounds for the p-adic distance between two integral powers of algebraic numbers. This work is the p-adic analogue of the two papers [4] and [5] on which it is based, although several new specific p-adic ideas are introduced here.

### 1. Introduction.

On se propose d'adapter au cadre p-adique les résultats de [4] et de [5]. Rappelons qu'il s'agissait alors de minorer la valeur absolue usuelle d'une combinaison linéaire à coefficients entiers de deux logarithmes de nombres algébriques. A cet effet, on réexaminait la construction de Schneider dans le contexte des déterminants d'interpolation. Une première traduction p-adique de cette étude a été entreprise par Y. Bugeaud, cf. [2]. Nous introduisons dans cet article de nouveaux ingrédients plus spécifiquement p-adiques et améliorons ainsi les minorations obtenues dans [2]. Par exemple, pour ce qui concerne la dépendance en p des résultats, nous substituons le terme  $p^f - 1$  à son carré; voir le Corollaire 1 ci-dessous pour un énoncé précis. D'autre part, nous divisons essentiellement les constantes numériques par un facteur 20. De plus, grâce à l'introduction d'un paramètre g, nous pouvons regrouper dans un même énoncé les résultats du cas général avec ceux obtenus par Dong Ping Ping pour des unités principales, cf. [3].

La difficulté principale du cas p-adique réside dans le fait que les points considérés naturellement dans la construction ne sont plus nécessairement situés dans le domaine de convergence p-adique de la série exponentielle. On est donc amené à se placer dans ce domaine par un artifice. Pour ce faire, l'argument le plus simple consiste à élever les deux nombres algébriques considérés  $\alpha_1$  et  $\alpha_2$  à des puissances "suffisantes". Nous utilisons ici une construction plus sophistiquée. Comme l'on considère des produits de puissances  $\alpha_1^r \alpha_2^s$ , il suffit d'imposer une seule relation de congruence à une certaine forme linéaire en r et s,

<sup>(\*)</sup> Université Louis Pasteur, Strasbourg.

<sup>(\*\*)</sup> Laboratoire de Mathématiques discrètes, CNRS, Marseille.

au lieu de deux congruences portant respectivement sur chacun des exposants r et s; d'où provient le gain du carré. Il devient alors nécessaire de reprendre le lemme de zéros ainsi que les résultats combinatoires de [5]. On notera que la construction utilisée est l'exacte duale (au sens de M. Waldschmidt, cf. [7] ou le paragraphe XII.2 de [8]) de celle considérée par Yu Kun Rui. Il n'est donc pas étonnant de trouver la même dépendance en p que dans les travaux de Yu Kun Rui, cf. [9], [10], [11].

Nous introduirons également un autre ingrédient tout à fait spécifique aux déterminants d'interpolation. Pour majorer de tels déterminants, on peut soit utiliser le principe du maximum, soit étudier leurs développements en série de Taylor qui font intervenir des valeurs particulières de polynômes de Schur. Cette démarche vaut aussi bien dans le cadre archimédien que p-adique. Dans le cas archimédien, une évaluation précise semble assez délicate à obtenir, et il est plus simple d'utiliser le principe du maximum comme dans [4] et [5]. Comme les coefficients des polynômes de Schur sont des entiers rationnels, donc contenus dans la boule unité de  $\mathbb{Z}_p$ , les évaluations p-adiques sont par contre très simples à effectuer, de même que celles de discriminants (voir le Lemme 2 ci-dessous). Nous obtenons ainsi de bien meilleures majorations analytiques que celles déduites du principe du maximum. En fait, bien que le rayon de convergence de la série exponentielle p-adique soit égal à  $p^{-1/(p-1)}$ , on notera que lors de la majoration de déterminants d'interpolation de fonctions exponentielles-polynômes p-adiques, tout se passe au niveau des estimations comme si ce rayon de convergence se trouvait être égal à 1.

Les auteurs remercient Dong Ping Ping pour ses remarques et suggestions lors de la vérification de cet article.

## 2. Énoncé des résultats.

Soit p un nombre premier. On désignera par  $\overline{\mathbf{Q}}_p$  une clôture algébrique du corps  $\mathbf{Q}_p$  des nombres p-adiques. Le corps  $\overline{\mathbf{Q}}_p$  est muni de la valeur absolue ultramétrique  $|x|_p = p^{-v(x)}$ , où v désigne l'unique prolongement à  $\overline{\mathbf{Q}}_p$  de la valuation p-adique standard sur  $\mathbf{Q}_p$  normalisée par v(p) = 1. Soient  $\alpha_1, \alpha_2$  deux nombres algébriques sur  $\mathbf{Q}$ , vus comme éléments du corps  $\overline{\mathbf{Q}}_p$ . On se propose de minorer la valeur absolue de l'écart

$$\Lambda = \alpha_1^{b_1} - \alpha_2^{b_2},$$

où  $b_1$  et  $b_2$  désignent des entiers rationnels positifs. Comme dans le cas complexe, cf. [4] et [5], on notera par  $h(\alpha)$  la hauteur logarithmique absolue d'un nombre algébrique  $\alpha$ .

Nos résultats dépendent, entre autres choses, de certaines quantités attachées au corps  $\mathbf{K}_v = \mathbf{Q}_p(\alpha_1, \alpha_2)$ . On désignera notamment par e l'indice de ramification du groupe de valuation dans l'extension de  $\mathbf{Q}_p$  à  $\mathbf{K}_v$ , par f le degré résiduel de cette extension, par  $U_v$  le groupe multiplicatif des unités de  $\mathbf{K}_v^*$  (formé des  $x \in \mathbf{K}_v$  avec v(x) = 0), par  $U_v^1$  le sous-groupe des unités principales (celles pour lesquelles v(x-1) > 0), et enfin par t l'entier  $\geq 0$  déterminé par l'encadrement

$$p^{t-1} \le \frac{e}{p-1} < p^t.$$

Posons

$$D = \frac{[\mathbf{Q}(\alpha_1, \alpha_2) : \mathbf{Q}]}{f}.$$

Nous supposerons dans toute la suite que  $\alpha_1$  et  $\alpha_2$  appartiennent à  $U_v$ . Soit g le plus petit entier positif tel que

$$\alpha_i^g \in U_v^1, \ (i = 1, 2).$$

Fixons dans  $\overline{\mathbf{Q}}_p$  une racine de l'unité  $\zeta$  d'ordre exactement g. Le Lemme 4 ci-dessous montre que  $\zeta$  appartient en fait au sous-corps  $\mathbf{K}_v$ , que g divise  $p^f - 1$ , et que les nombres  $\alpha_1$  et  $\alpha_2$  se décomposent uniquement sous la forme

$$\alpha_i = \zeta^{m_i} \theta_i, \, \theta_i \in U_v^1, \, (i = 1, 2),$$

avec des entiers  $m_1, m_2$  déterminés modulo g. Notre résultat principal s'énonce ainsi.

**Théorème 1.** Soient K un entier  $\geq 3$ , L un entier  $\geq 2$ ,  $R_1$ ,  $R_2$ ,  $S_1$ ,  $S_2$  des entiers > 0. Notons

$$R = R_1 + R_2 - 1, S = S_1 + S_2 - 1, N = KL,$$

$$\gamma_1 = \frac{R + g - 1}{2R} - \frac{gN}{6R(S + g - 1)}, \quad \gamma_2 = \frac{S + g - 1}{2S} - \frac{gN}{6S(R + g - 1)}.$$

Pour tout couple d'entiers positifs  $(b_1, b_2)$ , désignons par  $p^u$  la plus grande puissance de p divisant simultanément  $b_1$  et  $b_2$ . On notera

$$b = \frac{(R-1)b_2 + (S-1)b_1}{2} \left( \prod_{k=1}^{K-1} k! \right)^{-2/(K^2 - K)}.$$

Supposons qu'il existe deux classes  $c_1$  et  $c_2$  d'entiers modulo g, telles que :

(1) Card 
$$\left\{\alpha_1^{p^t r} \alpha_2^{p^t s}; 0 \le r < R_1, 0 \le s < S_1, m_1 r + m_2 s \equiv c_1 \operatorname{modulo} g\right\} \ge L,$$

$$\operatorname{Card} \left\{rb_2 + sb_1; 0 \le r < R_2, 0 \le s < S_2, m_1 r + m_2 s \equiv c_2 \operatorname{modulo} g\right\} > (K - 1)L.$$

On supposera aussi que

(2) 
$$K(L-1)p^{t} \log p - (D+2e) \log N - D(K-1) \log b - \gamma_{1}p^{t}DLRh(\alpha_{1}) - \gamma_{2}p^{t}DLSh(\alpha_{2}) > 0.$$

Alors

$$|\Lambda|_p \ge p^{-\frac{p^t}{e}} (KL - \frac{1}{2}) - u \ge p^{-\frac{p}{p-1}} (KL - \frac{1}{2}) - u$$

Voici quelques corollaires simples du Theoreme 1. Soient A1 <sup>&</sup>gt; 1; A2 <sup>&</sup>gt; 1 deux nombres reels, tels que

$$\log A_i \ge \max \left\{ h(\alpha_i), \frac{\log p}{D} \right\}, \ (i = 1, 2).$$

$$b' = \frac{b_1}{D\log A_2} + \frac{b_2}{D\log A_1}$$

Commencons par un resultat asymptotique (c'est a dire valable lorsque b1 ou b2 est susamment grand) qui, bien que sans utilite pratique, nous indique le meilleur resultat numerique qui puisse ^etre deduit du Theoreme 1.

Theoreme 2. Supposons que 1; 2 soient multiplicativement independants. Pour tout reel c > <sup>64</sup> , il existe alors un reel eectivement calculable b(c; p), tel que

$$v(\Lambda) \le \frac{cpg}{(p-1)(\log p)^4} D^4 \left(\log b'\right)^2 \log A_1 \log A_2,$$

des que b b(c; p).

ma joration

La fonction b(c; p) est bien s^ur eectivement calculable comme dans le cas archimedien. Voici quelques exemples de resultats totalement explicites.

Theoreme 3. Supposons que 1; 2 soient multiplicativement independants. On a la

$$v(\Lambda) \le \frac{24pg}{(p-1)(\log p)^4} D^4 \left( \max \left\{ \log b' + \log \log p + 0.4, \frac{10\log p}{D}, 10 \right\} \right)^2 \log A_1 \log A_2.$$

Ma jorant g pf 1, il vient immediatement le

Corollaire 1. Avec les hypotheses et notations du Theoreme 3, on a

$$v(\Lambda) \le \frac{24p(p^f - 1)}{(p - 1)(\log p)^4} D^4 \left( \max \left\{ \log b' + \log \log p + 0.4, \frac{10 \log p}{D}, 10 \right\} \right)^2 \log A_1 \log A_2.$$

Considerons maintenant dans le cas particulier ou g = 1, specialement etudie par Dong Ping Ping, cf. [3]. On obtient immediatement le

Corollaire 2. Avec les hypotheses et notations du Theoreme 3, supposons de plus que <sup>1</sup> et <sup>2</sup> appartiennent a <sup>U</sup><sup>1</sup> <sup>v</sup> . Alors

$$v(\Lambda) \le \frac{24p}{(p-1)(\log p)^4} D^4 \left( \max \left\{ \log b' + \log \log p + 0.4, \frac{10\log p}{D}, 10 \right\} \right)^2 \log A_1 \log A_2$$
$$\le 208 D^4 \left( \max \left\{ \log b' + \log \log p + 0.4, \frac{10\log p}{D}, 10 \right\} \right)^2 \log A_1 \log A_2.$$

Le nombre 10 apparait deux fois dans les formules ci-dessus comme coecient des termes log p=D et 1 respectivement. Si nous designons plus generalement ces deux coecients par et , il est possible de choisir arbitrairement leurs deux valeurs, en remplacant le facteur numerique 24 par une fonction c(; ) adequate. Le Theoreme 4 cidessous fournit une table de valeurs de cette fonction c. Le lecteur interesse par d'autres valeurs des parametres et , trouvera dans le paragraphe 5.4 une description de la methode de calcul employee.

Theoreme 4. Pour tout couple (; ) appartenant au produit f4; 6; 8; 10; 15g f5; 10g, denissons c(; ) par le tableau

$$\mu = 4$$
  $\mu = 6$   $\mu = 8$   $\mu = 10$   $\mu = 15$   
 $\nu = 5$  53.8 36.1 28.1 24 18.6  
 $\nu = 10$  51.7 34.8 27.3 23.2 18

Supposons que 1; 2 soient multiplicativement independants. On a alors la ma joration

$$v(\Lambda) \le c(\mu, \nu) \frac{pg}{(p-1)(\log p)^4} D^4 \left( \max \left\{ \log b' + \log \log p + 0.4, \frac{\mu \log p}{D}, \nu \right\} \right)^2 \log A_1 \log A_2$$

pour tout (; ) 2 f4; 6; 8; 10; 15g f5; 10g.

Remarque. Dans certaines applications, on ne dispose pas de la valeur exacte de D ; toutefois les resultats ci-dessus subsistent generalement en remplacant D par un ma jorant.

### 3. Preliminaires d'analyse p-adique.

Les lemmes techniques contenus dans ce paragraphe nous serviront a ma jorer nement la valeur absolue p-adique de determinants d'interpolation de fonctions exponentiellespolyn^omes.

Lemme 1. Pour tout entier n positif, on a l'estimation

$$\frac{n}{p-1} - \frac{\log(1+n)}{\log p} \le v(n!) \le \frac{n}{p-1}$$

Preuve | On sait (cf. [1] Lemme 3.5.6) que si

$$n = c_0 + \dots + c_k p^k, 0 \le c_j \le p - 1, 0 \le j \le k,$$

designe l'ecriture de l'entier n dans la base p, on a l'egalite

$$v(n!) = \frac{n - c_0 - \dots - c_k}{p - 1}.$$

Il s'agit donc de montrer que

$$c_0 + \dots + c_k \le \frac{p-1}{\log p} \log (1 + c_0 + \dots + c_k p^k)$$

Si l'on xe c0 <sup>+</sup> : : : <sup>+</sup> ck, on constate immediatement que le minimum de c0 <sup>+</sup> <sup>+</sup> ckpk est atteint pour un (k + 1)-uplet d'entiers (cj ) de la forme

$$(c_0,\ldots,c_k)=(p-1,\ldots,p-1,c,0,\ldots,0).$$

Il sut donc de verier que pour tout j 0; 0 c p 1, on a

log(1 + c)

$$j(p-1) + c \le \frac{p-1}{\log p} \log (1 + p^j - 1 + cp^j) = \frac{p-1}{\log p} \log ((c+1)p^j)$$

autrement dit que

$$\frac{c}{\log(1+c)} \le \frac{p-1}{\log p}, \ 0 \le c \le p-1;$$

cette derniere inegalite exprimant simplement la croissance de la fonction x 7! <sup>x</sup> log(1+x) pour x 0.

Corollaire. Pour tout entier positif n, on a la minoration

$$v\left(\prod_{\nu=1}^{n-1}\nu!\right) \ge \frac{n^2 - n}{2(p-1)} - \frac{n\log n}{\log p}$$

Lemme 2. Soient z1; : : : ; zn des elements de Zp, on a la minoration

1i<jn

$$v\left(\prod_{1 \le i < j \le n} (z_i - z_j)\right) \ge v\left(\prod_{\nu=1}^{n-1} \nu!\right)$$

Preuve | D'apres la formule de Vandermonde

$$\prod_{1 \le i \le j \le n} (z_j - z_i) = \det \left( z_i^{j-1} \right)$$

on a

$$\frac{\prod_{1 \le i < j \le n} (z_j - z_i)}{\prod_{\nu=1}^{n-1} \nu!} = \det\left(\frac{z_i^{j-1}}{(j-1)!}\right) = \det\left(\binom{z_i}{j-1}\right),$$

par multilinéarité du déterminant. Or, pour tout élément  $z \in \mathbf{Z}_p$ , le coefficient binomial  $\binom{z}{k} = \frac{z(z-1)\cdots(z-k+1)}{k!}$  appartient à  $\mathbf{Z}_p$ , puisqu'il en est ainsi sur le sous-ensemble dense des entiers rationnels.  $\prod$ 

Lemme 3. Soit  $\theta$  un élément de  $\overline{\mathbf{Q}}_p$  tel que  $v(\theta-1)>0$ . Alors

$$v(\theta^{p} - 1) = pv(\theta - 1) \quad \text{si} \quad v(\theta - 1) < \frac{1}{p - 1},$$

$$v(\theta^{p} - 1) = v(\theta - 1) + 1 \quad \text{si} \quad v(\theta - 1) > \frac{1}{p - 1},$$

$$v(\theta^{p} - 1) \ge \frac{p}{p - 1} = \frac{1}{p - 1} + 1 \quad \text{si} \quad v(\theta - 1) = \frac{1}{p - 1}.$$

Preuve — La formule du binôme écrite sous la forme

$$x^{p} - 1 = (x - 1)^{p} + \sum_{i=1}^{p-1} \frac{p}{j} {p-1 \choose j-1} (x-1)^{j}$$

montre que

$$v(\theta^{p}-1) \ge \min \{pv(\theta-1), 1 + v(\theta-1)\}.$$

Les deux termes du minimum deviennent égaux pour la valeur critique  $v(\theta-1)=\frac{1}{p-1}$ . La transformation  $x\mapsto x^p$  multiplie donc par p la valuation v(x-1) en deçà de cette valeur critique, et ajoute 1 au delà, d'où le résultat.  $\square$ 

La série exponentielle p-adique est convergente dans le disque ouvert centré à l'origine de rayon  $p^{-1/(p-1)}$ . Le corollaire suivant, dans lequel on utilise les notations du paragraphe 2, nous permettra de nous amener dans cette boule par élévation à la puissance  $p^t$ .

Corollaire. Soit  $\theta$  une unité principale dans  $\mathbf{K}_v$ . Alors

$$v\left(\theta^{p^t}-1\right) \geq \frac{p^t}{e} > \frac{1}{p-1}.$$

Preuve — On rappelle que t désigne le plus grand entier h tel que  $\frac{p^{h-1}}{e} \leq \frac{1}{p-1}$ . On montre par récurrence sur  $h = 0, \ldots, t$  que  $v\left(\theta^{p^h} - 1\right) \geq \frac{p^h}{e}$ . L'assertion est triviale pour h = 0 et le Lemme 3 permet de passer de h à h + 1.  $\square$ 

**Remarque.** L'argument ci-dessus est dû à Yu Kun Rui. On notera qu'il doit utiliser des puissances  $p^h$ -ièmes avec h=t+1 ou h=t, selon que l'écart  $\frac{p^t}{e}-\frac{1}{p-1}$ , à priori compris entre 0 et 1, se trouve être proche de l'origine ou non. Grâce à une analyse p-adique plus précise, spécifique à la considération de déterminants d'interpolation, nous pourrons nous restreindre à l'exposant minimal h=t; c'est essentiellement de là que provient le gain d'un facteur  $\left(2+\frac{1}{p-1}\right)^4$  dans les constantes.

Nous devrons utiliser quelques propriétés classiques des corps cyclotomiques pour lesquelles le lecteur pourra consulter les ouvrages [1] et [6].

**Lemme 4.** Le groupe quotient  $U_v/U_v^1$  est cyclique de cardinal  $p^f-1$ , canoniquement isomorphe au groupe multiplicatif des éléments non nuls du corps résiduel de  $\mathbf{K}_v$ . De plus, chaque classe contient une unique racine  $(p^f-1)$ -ième de l'unité.

Preuve — Proposition 8 du chapitre 2 de [6].

**Lemme 5.** Soit  $\xi$  une racine de l'unité dans  $\overline{\mathbf{Q}}_p$  d'ordre exact  $p^u$ . L'extension de corps  $\mathbf{Q}_p(\xi)/\mathbf{Q}_p$  est totalement ramifiée de degré  $p^{u-1}(p-1)$ . Pour tout entier naturel m de la forme  $m=m'p^u$ , avec m' premier à p, on a la formule

$$\sum_{\substack{\zeta^m=1\\\zeta\neq 1}} v(\zeta-1) = u.$$

Preuve — Proposition 17 du chapitre 4 de [6].

Pour achever ces préliminaires, signalons aussi la version suivante du

Lemme de Krasner. Soient  $\xi$  et  $\sigma$  deux éléments de  $\overline{\mathbf{Q}}_p$ . Soient  $\xi_1 = \xi, \xi_2, \dots, \xi_d$  les conjugués de  $\xi$  sur  $\mathbf{Q}_p$ . On suppose que

$$v(\sigma - \xi) > v(\sigma - \xi_i), \quad (2 \le i \le d).$$

Alors  $\xi$  appartient au corps  $\mathbf{Q}_p(\sigma)$ .

Preuve — Voir le Théorème 2.7.1 de [1].

# 4. Un lemme de zéros.

Nous aurons également besoin de généraliser le lemme de zéros utilisé dans le cas complexe, cf. [5]. En fait, les arguments développés au cours de la démonstration de la proposition 1 de [5] contiennent implicitement l'énoncé suivant.

**Lemme 6.** Soient  $a_1, a_2, b_1, b_2$ , des éléments d'un corps commutatif  $\mathbf{K}$ , avec  $a_1 \neq 0, a_2 \neq 0$ . Soient K et L des entiers positifs, et soient  $\mathcal{E}_1, \mathcal{E}_2$  deux sous-ensembles finis de  $\mathbf{Z}^2$ . Soit enfin  $P \in \mathbf{K}[X,Y]$  un polynôme non nul, de degré partiel  $\leq K-1$  en X et  $\leq L-1$  en Y. Supposons que

Card 
$$\{a_1^r a_2^s ; (r,s) \in \mathcal{E}_1\} \ge L$$
,

et que

Card 
$$\{b_2r + b_1s; (r,s) \in \mathcal{E}_2\} > (K-1)L$$
.

Alors, l'un au moins des nombres

$$P(b_2r + b_1s, a_1^r a_2^s), \quad (r, s) \in \mathcal{E}_1 + \mathcal{E}_2$$

est non nul.

Preuve — Supposons que tous les nombres  $P(b_2r + b_1s, a_1^r a_2^s), (r, s) \in \mathcal{E}_1 + \mathcal{E}_2$ , sont nuls et éliminons la variable Y entre les polynômes translatés  $P_{r,s}(X,Y) := P(X+b_2r+b_1s, a_1^r a_2^s Y)$  lorsque (r,s) décrit  $\mathcal{E}_1$ . Pour cela, on écrit P comme un polynôme en Y à coefficients dans  $\mathbf{K}[X]$ :

$$P(X,Y) = \sum_{\ell \in \mathcal{L}} Q_{\ell}(X)Y^{\ell} , Q_{\ell} \neq 0 , \ell \in \mathcal{L}.$$

Par hypothèse, chacun des polynômes

$$P_{r',s'}(X,Y) = \sum_{\ell \in \mathcal{L}} Q_{\ell}(X + b_2 r' + b_1 s') (a_1^{r'} a_2^{s'})^{\ell} Y^{\ell}, \ (r',s') \in \mathcal{E}_1,$$

s'annule au point  $(b_2r'' + b_1s'', a_1^{r''}a_2^{s''})$  lorsque  $(r'', s'') \in \mathcal{E}_2$ . Grâce au Lemme 1 de [5], fixons un sous-ensemble  $\mathcal{E}'_1 \subseteq \mathcal{E}_1$ , de même cardinal que  $\mathcal{L}$ , tel que

$$\delta = \det \left( \left( a_1^{r'} a_2^{s'} \right)^{\ell} \right)_{\substack{\ell \in \mathcal{L} \\ (r',s') \in \mathcal{E}_1'}} \neq 0,$$

et posons

$$\Delta(X) = \det \left( Q_{\ell}(X + b_2 r' + b_1 s') . \left( a_1^{r'} a_2^{s'} \right)^{\ell} \right)_{\substack{\ell \in \mathcal{L} \\ (r', s') \in \mathcal{E}'_1}}.$$

Fixons maintenant un point (u, v) de la forme  $(b_2r'' + b_1s'', a_1^{r''}a_2^{s''})$  avec  $(r'', s'') \in \mathcal{E}_2$ . Regardant les égalités  $P_{r',s'}(u,v) = 0$ ,  $(r',s') \in \mathcal{E}'_1$ , comme un système de n =: Card  $\mathcal{L} =$  Card  $\mathcal{E}'_1$  équations linéaires en les n variables  $v^{\ell}$ ,  $(\ell \in \mathcal{L})$ , il est clair que le déterminant  $\Delta(u)$  de ce système linéaire s'annule. D'autre part, si  $Q_{\ell}(X) = q_{\ell}X^{k_{\ell}} + \cdots$ , alors  $\Delta(X) = q_1 \cdots q_n \delta X^{k_1 + \cdots + k_n} + \cdots$  est un polynôme de degré  $k_1 + \cdots + k_n \leq n(K-1) \leq L(K-1)$ . D'où la contradiction lorsque (r'', s'') décrit  $\mathcal{E}_2$ .  $\square$ 

### 4. Preuve du Théorème 1.

Soient  $K, L, R_1, R_2, S_1, S_2$  des paramètres entiers satisfaisant les conditions (1) et (2) du théorème. On raisonne par l'absurde et on suppose donc que

$$|\Lambda|_p < p^{-\frac{p^t}{e}\left(N - \frac{1}{2}\right) - u}.$$

Rappelons que  $\alpha_1$  et  $\alpha_2$  se décomposent uniquement sous la forme

$$\alpha_i = \zeta^{m_i} \theta_i , (i = 1, 2),$$

avec des entiers  $m_1, m_2$  déterminés modulo g. On notera que, par définition de g, les nombres  $m_1, m_2, g$  sont premiers entre eux.

Les étapes de la démonstration sont alors parallèles à celles du cas complexe, cf. [4] et [5].

## 4.1. Construction d'une matrice $\mathcal{M}$ .

Nous allons extraire une matrice  $\mathcal{M}$  de la matrice  $\mathbf{M}$  de format  $N \times RS$  dont les coefficients sont les nombres

$$\binom{rb_2 + sb_1}{k} \alpha_1^{p^t \ell r} \alpha_2^{p^t \ell s},$$

où  $(k,\ell)$   $(0 \le k < K, 0 \le \ell < L)$  désigne l'indice de ligne et (r,s)  $(0 \le r < R, 0 \le s < S)$  désigne celui de colonnes. La numérotation choisie des lignes et des colonnes est ici sans importance.

**Lemme 7.** Fixons des entiers  $c_1$  et  $c_2$  vérifiant la condition (1) du Théorème 1 et notons  $c = c_1 + c_2$ . Alors la matrice extraite  $\mathcal{M}$ , formée des colonnes de  $\mathbf{M}$  d'indice (r, s) vérifiant  $m_1 r + m_2 s \equiv c$  modulo g, est de rang maximal, égal au nombre N de ses lignes.

Preuve— L'hypothèse (1) signifient que les sous-ensembles de  $\mathbb{Z}^2$ 

$$\mathcal{E}_1 = \{(r, s); 0 \le r < R_1, 0 \le s < S_1, m_1 r + m_2 s \equiv c_1 \mod g\}$$
  
$$\mathcal{E}_2 = \{(r, s); 0 \le r < R_2, 0 \le s < S_2, m_1 r + m_2 s \equiv c_2 \mod g\}$$

vérifient les deux conditions

$$\operatorname{Card}\left\{\alpha_1^{p^t r} \alpha_2^{p^t s}; (r, s) \in \mathcal{E}_1\right\} \ge L$$

$$\operatorname{Card}\left\{b_2 r + b_1 s; (r, s) \in \mathcal{E}_2\right\} > (K - 1)L$$

requises par le Lemme 6. Remarquons que

$$\mathcal{E}_1 + \mathcal{E}_2 \subseteq \{(r, s); 0 \le r < R, 0 \le s < S, m_1 r + m_2 s \equiv c \mod g\}.$$

Une relation linéaire non triviale entre les lignes de la matrice  $\mathcal{M}$  se traduit alors par l'existence d'un polynôme P(X,Y), non nul, de degrés partiels en X et Y respectivement majorés par K-1 et L-1, et s'annulant aux points

$$(b_2r + b_1s, \alpha_1^{p^t r}\alpha_2^{p^t s}), (r, s) \in \mathcal{E}_1 + \mathcal{E}_2,$$

contrairement à la conclusion du Lemme 6.

### 4.2. Majoration analytique des mineurs de $\mathcal{M}.$

Soit  $\Delta$  un mineur d'ordre  $N \times N$  extrait de la matrice  $\mathcal{M}$ . Nous nous proposons d'établir la majoration suivante de  $|\Delta|_p$ , lorsque  $|\Lambda|_p$  est petit.

Lemme 8. Supposons que

$$v(\Lambda) \ge \frac{p^t}{e} \left( N - \frac{1}{2} \right) + u$$

$$v(\Delta) \ge \frac{p^t N K(L-1)}{2e} - \frac{N \log N}{\log p}$$

Preuve| Apres avoir numerote les lignes et les colonnes de la matrice extraite, ecrivons

$$\Delta = \det \left( \binom{r_j b_2 + s_j b_1}{k_i} \alpha_1^{p^t \ell_i r_j} \alpha_2^{p^t \ell_i s_j}, \right)_{1 \le i, j \le N}$$

$$m_1 r_i + m_2 s_i \equiv c \mod g, \ (j = 1, \dots, N),$$

en substituant <sup>1</sup> <sup>=</sup> m1 1; 2 <sup>=</sup> m2 2, il vient la formule

$$\Delta = \zeta^{cp^t}(\sum_{i} \ell_i) \Delta'$$

$$\Delta' = \det \left( \binom{r_j b_2 + s_j b_1}{k_i} \theta_1^{p^t \ell_i r_j} \theta_2^{p^t \ell_i s_j} \right)_{1 < i, j < N}.$$

Il s'ensuit en particulier que v() = v(<sup>0</sup> ). D'autre part, d'apres (3), puisque

$$\Lambda = \alpha_1^{b_1} - \alpha_2^{b_2} = \zeta^{m_1 b_1} \theta_1^{b_1} - \zeta^{m_2 b_2} \theta_2^{b_2}$$

est de valuation positive, m1b1 et m2b2 sont necessairement dans la m^eme classe modulo g. Si l'on pose

$$\tilde{\Lambda} = \theta_1^{b_1} - \theta_2^{b_2}$$

il est alors clair que v() = v(). En d'autres termes, il sut de demontrer le lemme <sup>~</sup> lorsque 1 <sup>=</sup> 1 et 2 <sup>=</sup> 2 sont des unites principales.

Rappelons que u designe l'entier tel que pu divise exactement pgcd(b1; b2). Une diculte supplementaire appara^t si u > 0 ; posons alors

$$b_1' = \frac{b_1}{p^u}, b_2' = \frac{b_2}{p^u}, \sigma = \frac{\theta_1^{b_1'}}{\theta_2^{b_2'}}$$

et montrons l'existence d'une racine pt -ieme de l'unite 1 dans Kv, telle que

$$v(\theta_1^{b_1'} - \xi_1 \theta_2^{b_2'}) \ge \frac{p^t}{e} \left(N - \frac{1}{2}\right)$$

A cet eet, remarquons que

$$v\left(\sigma^{p^u}-1\right)=v\left(\frac{\tilde{\Lambda}}{\theta_2^{b_2}}\right)=v(\Lambda)\geq \frac{p^t}{e}\left(N-\frac{1}{2}\right)+u>\frac{1}{p-1}+u,$$

par hypothese ; autrement dit

$$\sum_{\xi} v(\sigma - \xi) = v(\Lambda) \ge \frac{p^t}{e} \left( N - \frac{1}{2} \right) + u > \frac{1}{p-1} + u,$$

ou l'indice de sommation decrit l'ensemble des racines pu -iemes de l'unite dans Qp. On utilise alors un argument standard pour montrer que est proche d'une, et d'une seule, de ces racines de l'unite. De facon precise, classons les racines pu -iemes de l'unite de telle sorte que

$$v(\sigma - \xi_1) \ge \cdots \ge v(\sigma - \xi_{p^u}).$$

Par l'inegalite ultrametrique, on a

$$v\left(\frac{\xi_{\nu}}{\xi_{1}}-1\right)=v\left(\xi_{\nu}-\xi_{1}\right)\geq v\left(\sigma-\xi_{\nu}\right),\quad (\nu=2,\ldots,p^{u}).$$

$$v(\sigma - \xi_1) + \sum_{\substack{\xi p^u = 1 \\ \xi \neq 1}} v(\xi - 1) \ge \frac{p^t}{e} \left( N - \frac{1}{2} \right) + u > \frac{1}{p - 1} + u.$$

D'apres le Lemme 5, la somme ci-dessus est egale a u. Il s'ensuit tout d'abord que v(1) > <sup>1</sup> p1 , puis que v(1) > v(2). En eet, en cas d'egalite v(1) = v(2), et toujours gr^ace a l'inegalite ultrametrique, on aurait

$$\frac{1}{p^{w-1}(p-1)} = v\left(\frac{\xi_2}{\xi_1} - 1\right) = v(\xi_2 - \xi_1) > \frac{1}{p-1}$$

ou pw designe l'ordre exact de la racine de l'unite 2 1 6= 1 ; d'ou la contradiction. Le Lemme de Krasner montre alors que 1 appartient au corps Qp() Kv. Il s'ensuit que pt <sup>1</sup> = 1. En eet, designant maintenant par pw l'ordre de la racine de l'unite 1, on a

$$p^{w-1}(p-1) \le e < p^t(p-1),$$

puisque l'indice de ramication de l'extension Qp(1)=Qp est egal a pw1 (p 1). Il vient

$$\Lambda' = \theta_1^{b_1'} - \xi_1 \theta_2^{b_2'}.$$

Comme  $\xi_1^{p^u} = 1$ , le Lemme 3 montre alors que

$$v(\Lambda) = v(\tilde{\Lambda}) = v\left(\sigma^{p^u} - 1\right) = v\left(\left(\frac{\sigma}{\xi_1}\right)^{p^u} - 1\right) = v(\sigma - \xi_1) + u = v(\Lambda') + u.$$

De manière alternative, on notera que l'égalité  $v(\Lambda) = v(\Lambda') + u$  résulte aussi directement des inégalités ultramétriques ci-dessus. Grâce à (3), on a donc bien la minoration annoncée:

$$v(\Lambda') = v(\Lambda) - u \ge \frac{p^t}{e} \left( N - \frac{1}{2} \right).$$

On peut supposer sans restriction que p ne divise pas  $b_2'$ . Notons alors  $\beta = \frac{b_1}{b_2} = \frac{b_1'}{b_2'}$  A partir de la relation

$$\theta_2^{b_2'} = \frac{\theta_1^{b_1'} - \Lambda'}{\xi_1} = \frac{\theta_1^{b_1'} (1 - \theta_1^{-b_1'} \Lambda')}{\xi_1},$$

en remarquant que  $\xi_1^{p^t} = 1$ , on obtient la formule

$$\theta_2^{b_2' p^t \ell_i s_j} = \theta_1^{b_1' p^t \ell_i s_j} \left( 1 - \theta_1^{-b_1'} \Lambda' \right)^{p^t \ell_i s_j}, \quad (1 \le i, j \le N).$$

Notons que, pour tout  $b \in \mathbf{Z}_p$ , l'application  $a \mapsto a^b := \exp_p(b\log_p a)$  réalise un homomorphisme de groupe injectif du disque  $\left\{a \in \overline{\mathbf{Q}}_p; v(a-1) > \frac{1}{p-1}\right\}$  dans lui-même. D'après le corollaire du Lemme 3, on a

$$v\left(\theta_i^{p^t} - 1\right) \ge \frac{p^t}{e} > \frac{1}{p-1}, \quad (i = 1, 2),$$

et d'autre part.

$$v(\Lambda') \ge \frac{p^t}{e}(N - \frac{1}{2}) > \frac{1}{p-1}$$

comme on vient de le voir. Elevant alors les deux membres de l'égalité ci-dessus à la puissance  $1/b_2'$ , il vient

$$\theta_{2}^{p^{t}\ell_{i}s_{j}} = (\theta_{1}^{p^{t}})^{\beta\ell_{i}s_{j}} \left(1 - \theta_{1}^{-b'_{1}}\Lambda'\right)^{p^{t}\ell_{i}s_{j}/b'_{2}}$$
$$= (\theta_{1}^{p^{t}})^{\beta\ell_{i}s_{j}} (1 + \sigma_{i,j}\Lambda'), \quad (1 \leq i, j \leq N).$$

avec  $\sigma_{i,j} \in \overline{\mathbf{Q}}_p$ . De plus, comme  $\ell_i s_j/b_2' \in \mathbf{Z}_p$ , on déduit du Lemme 3 que  $|\sigma_{i,j}|_p \leq p^{-t} \leq 1$ . Substituons maintenant les expressions ci-dessus dans le déterminant  $\Delta'$ . Par multilinéarité du déterminant, il vient

$$\Delta' = \det\left(\frac{(r_j b_2 + s_j b_1)^{k_i}}{k_i!} \theta_1^{p^t \ell_i (r_j + s_j \beta)} (1 + \sigma_{i,j} \Lambda')\right)_{1 \leq i,j \leq N}$$

$$= b_2^{\sum k_i} \times \det\left(\frac{(r_j + s_j \beta)^{k_i}}{k_i!} \theta_1^{p^t \ell_i (r_j + s_j \beta)} (1 + \sigma_{i,j} \Lambda')\right)_{1 \leq i,j \leq N}$$

$$= b_2^{\sum k_i} \times \sum_{I \subseteq \{1,\dots,N\}} (\Lambda')^{N - |I|} \Delta_I'$$

ou, pour tout sous-ensemble de lignes I , on a note

(5) 
$$\Delta_{I}' = \det \begin{pmatrix} \varphi_{i}(z_{1}) & , \dots, & \varphi_{i}(z_{N}) \\ \sigma_{i,1}\varphi_{i}(z_{1}) & , \dots, & \sigma_{i,N}\varphi_{i}(z_{N}) \end{pmatrix} \quad \begin{cases} i \in I \\ \\ i \notin I \end{cases}$$

$$\varphi_i(z) = \frac{z^{k_i}}{k_i!} \theta_1^{p^t \ell_i z}, z_j = r_j + \beta s_j, \quad (1 \le i, j \le N).$$

Developpons ensuite le determinant 0 <sup>I</sup> gr^ace a la formule de Laplace:

(6) 
$$\Delta_{I}' = \sum_{\substack{J \subseteq \{1, \dots, N\} \\ \operatorname{Card}(J) = \operatorname{Card}(I)}} \epsilon_{J} \Delta_{I,J}' \Delta_{\overline{I},\overline{J}}'$$

ou J <sup>=</sup> 1, et

$$\Delta'_{I,J} = \det \left( \varphi_i(z_j) \right)_{\substack{i \in I \\ j \in J}}, \ \Delta'_{\overline{I},\overline{J}} = \det \left( \sigma_{i,j} \varphi_i(z_j) \right)_{\substack{i \notin I \\ j \notin J}}$$

Puisque les zj appartiennent a Zp, on minore trivialement

(7) 
$$v\left(\Delta_{\overline{I},\overline{J}}'\right) \ge -v\left(\prod_{i \notin I} k_i!\right) \ge -\frac{1}{p-1}(\sum_{i \notin I} k_i),$$

gr^ace au Lemme 2. Notons

$$\omega := \log_p \left( \theta_1^{p^t} \right) = \sum_{k=1}^{+\infty} (-1)^{k-1} \frac{(\theta_1^{p^t} - 1)^k}{k}.$$

Or, par inegalite ultrametrique,

$$v(\omega) = v\left(\log_p \theta_1^{p^t}\right) = v\left(\theta_1^{p^t} - 1\right) \ge \frac{p^t}{e} > \frac{1}{p-1}.$$

Les fonctions 'i sont donc analytiques dans une boule ouverte centree a l'origine de rayon > 1, et s'y developpent en serie de Taylor:

$$\varphi_i(z) = \sum_{\nu > k_i} \frac{\nu(\nu - 1) \cdots (\nu - k_i + 1)}{\nu! k_i!} (\ell_i \omega)^{\nu - k_i} z^{\nu} = \sum_{\nu \in \mathbf{N}} \binom{\nu}{k_i} (\ell_i \omega)^{\nu - k_i} \frac{z^{\nu}}{\nu!}$$

Reportons maintenant cette formule dans le determinant d'interpolation 0 I ;J . Pour simplier l'ecriture, posons n = Card I = Card J , et supposons que J = f1; : : : ; ng.

(8)
$$\Delta'_{I,J} = \sum_{\substack{(\nu_1, \dots, \nu_n) \in \mathbf{N}^n \\ 1 \le j \le n}} \left( \prod_{j=1}^n \frac{z_j^{\nu_j}}{\nu_j!} \right) \det \left( \binom{\nu_j}{k_i} (\ell_i \omega)^{\nu_j - k_i} \right)_{\substack{i \in I \\ 1 \le j \le n}} \\
= \sum_{\substack{0 \le \nu_1 < \dots < \nu_n \\ \sum \nu_j \ge \sum k_i}} \frac{\det \left( z_i^{\nu_j} \right) \times \det \left( \binom{\nu_j}{k_i} \ell_i^{\nu_j - k_i} \right)}{\nu_1! \times \dots \times \nu_n!} \omega^{(\sum \nu_j - \sum k_i)}$$

cette dernière égalité provenant du fait que les déterminants dans le membre de droite de la première ligne changent de signe, lorsque l'on permute deux indices de sommation  $\nu_{j_1}$  et  $\nu_{j_2}$ . Remarquons maintenant que le quotient

$$\frac{\det (z_i^{\nu_j})}{\prod\limits_{1 \le i < j \le n} (z_i - z_j)}$$

n'est autre que la valeur d'un polynôme de Schur évalué en des points  $z_j \in \mathbf{Z}_p$ . D'après les Lemmes 1 et 2, on a donc

$$v\left(\det\left(z_{i}^{\nu_{j}}\right)\right) \geq v\left(\prod_{1\leq i< j\leq n}(z_{i}-z_{j})\right) \geq v\left(\prod_{\nu=1}^{n-1}\nu!\right) \geq \frac{n^{2}-n}{2(p-1)} - \frac{n\log n}{\log p},$$

et d'autre part

$$v\left(\nu_1! \times \dots \times \nu_n!\right) \le \frac{\nu_1 + \dots + \nu_n}{p-1}$$

Il vient donc

$$v(\Delta'_{I,J}) \ge \min\left\{\left(v(\omega) - \frac{1}{p-1}\right)(\nu_1 + \dots + \nu_n)\right\} - v(\omega)\left(\sum_{i \in I} k_i\right) + \frac{n^2 - n}{2(p-1)} - \frac{n\log n}{\log p},$$

où le minimum est pris sur les *n*-uplets d'entiers  $(\nu_1, \ldots, \nu_n)$  vérifiant  $0 \le \nu_1 < \cdots < \nu_n$  et  $\sum_{j=1}^n \nu_j \ge \sum_{i \in I} k_i$ . Comme

$$v(\omega) \ge \frac{p^t}{e} > \frac{1}{p-1},$$

il s'ensuit que

$$v(\Delta'_{I,J}) \ge \left(v(\omega) - \frac{1}{p-1}\right) \max\left\{\frac{n^2 - n}{2}, \sum_{i \in I} k_i\right\} - v(\omega) \left(\sum_{i \in I} k_i\right) + \frac{n^2 - n}{2(p-1)} - \frac{n\log n}{\log p} = \max\left\{v(\omega) \left(\frac{n^2 - n}{2} - \sum_{i \in I} k_i\right), \frac{1}{p-1} \left(\frac{n^2 - n}{2} - \sum_{i \in I} k_i\right)\right\} - \frac{n\log n}{\log p}$$
$$\ge \frac{p^t}{e} \left(\frac{n^2 - n}{2} - \sum_{i \in I} k_i\right) - \frac{n\log n}{\log p}.$$

Reportant dans (6), il vient grâce à (7) et à la minoration  $\frac{p^t}{e} > \frac{1}{p-1}$ 

$$\begin{split} v(\Delta_I') \geq & \frac{p^t}{e} \left( \frac{n^2 - n}{2} - \sum_{i=1}^N k_i \right) - \frac{n \log n}{\log p} \\ \geq & \frac{p^t}{e} \left( \frac{n^2 - n}{2} - \frac{N(K - 1)}{2} \right) - \frac{N \log N}{\log p}. \end{split}$$

La formule (4) montre alors que

$$v(\Delta) = v(\Delta') \ge \min_{0 \le n \le N} \left\{ (N - n)v(\Lambda') + \frac{p^t(n^2 - n)}{2e} \right\} - \frac{p^tN(K - 1)}{2e} - \frac{N\log N}{\log p}$$

$$\ge \frac{p^t}{e} \min_{0 \le n \le N} \left\{ (N - n)(N - \frac{1}{2}) + \frac{n^2 - n}{2} \right\} - \frac{p^tN(K - 1)}{2e} - \frac{N\log N}{\log p}$$

$$= \frac{p^t(N^2 - N)}{2e} - \frac{p^tN(K - 1)}{2e} - \frac{N\log N}{\log p},$$

d'ou s'ensuit le lemme.

# 4.3. Minoration arithmetique de jjp.

Nous commencons par un resultat combinatoire qui joue le r^ole du Lemme 4 de [5] dont nous rappelons ici l'enonce.

Lemme 9. Soient K, L, <sup>R</sup> et <sup>S</sup> des entiers 1. Posons <sup>N</sup> <sup>=</sup> KL et ` = [( 1)=K], (1 N). Pour chaque suite d'entiers (r1; : : : ; rN ) compris entre <sup>0</sup> et <sup>R</sup> 1, et telle qu'aucun entier ne soit repete plus de S fois dans la suite, on a l'encadrement

$$M - G \le \sum_{\nu=1}^{N} \ell_{\nu} r_{\nu} \le M + G,$$

$$M = \frac{(L-1)(r_1 + \dots + r_N)}{2}, \quad G = \frac{NLR}{2} \left(\frac{1}{4} - \frac{N}{12RS}\right)$$

Le resultat suivant coincide avec le Lemme 9 lorsque g = 1.

Lemme 10. Soit K; L; R; S; g des entiers 1, m1; m2; c, des entiers rationnels. On suppose que les entiers m1; m2; g sont premiers entre eux. Notons <sup>N</sup> <sup>=</sup> KL et ` = [( 1)=K] (1 N). Soit (r1; s1); : : : ; (rN ; sN ) une suite de <sup>N</sup> couples d'entiers, deux a deux distincts,

(\*) 
$$0 \le r_{\nu} \le R - 1, \ 0 \le s_{\nu} \le S - 1, \ m_1 r_{\nu} + m_2 s_{\nu} \equiv c \mod g,$$

pour tout = 1; : : : ; N. On a alors les encadrements

$$M_1 - G_1 \le \sum_{\nu=1}^{N} \ell_{\nu} r_{\nu} \le M_1 + G_1,$$
  
 $M_2 - G_2 \le \sum_{\nu=1}^{N} \ell_{\nu} s_{\nu} \le M_2 + G_2.$ 

avec

$$M_1 = \frac{(L-1)(r_1 + \dots + r_N)}{2}, \quad G_1 = \frac{NL(R+g-1)}{8} - \frac{gN^2L}{24(S+g-1)},$$

$$M_2 = \frac{(L-1)(s_1 + \dots + s_N)}{2}, \quad G_2 = \frac{NL(S+g-1)}{8} - \frac{gN^2L}{24(R+g-1)}.$$

Preuve — Montrons le premier encadrement ; le deuxième s'en déduisant par permutation de R et S. Notons

$$g' = \operatorname{pgcd}(m_2, g), \ g'' = g/g'.$$

En particulier  $m_1$  et g' sont premiers entre eux. Soit c' l'entier compris entre 0 et g'-1 tel que  $m_1c'\equiv c \bmod g'$ . Les relations  $m_1r_{\nu}+m_2s_{\nu}\equiv c \bmod g$  pour  $\nu=1,\ldots,N,$  montrent alors que les  $r_{\nu}$  sont congrus à c' modulo g'. Ecrivons donc

$$r_{\nu} = c' + g'r'_{\nu}, 0 \le r'_{\nu} \le R' := \left[\frac{R-1}{g'}\right], (\nu = 1, \dots, N).$$

D'autre part, la même congruence  $m_1r + m_2s \equiv c \mod g$  montre que pour r fixé , la classe de s modulo g'' est uniquement déterminée. Il y a donc au plus  $S' = \left[\frac{S-1}{g''}\right] + 1$  couples d'entiers (r,s) vérifiant (\*) pour lesquels la première coordonnée r est fixée. Le Lemme 9 ci-dessus appliqué à la suite d'entiers  $(r'_1, \ldots, r'_N)$  nous fournit alors l'encadrement

$$M_1' - G_1' \le \sum_{\nu=1}^N \ell_{\nu} r_{\nu}' \le M_1' + G_1',$$

avec

$$M_1' = \frac{(L-1)(r_1' + \dots + r_N')}{2}, \quad G_1' = \frac{NL(R'+1)}{8} - \frac{N^2L}{24S'}.$$

Notant que  $\sum_{\nu=1}^{N} \ell_{\nu} = \frac{(L-1)N}{2}$ , il s'ensuit que

$$M_1 - g'G_1' \le \sum_{\nu=1}^N \ell_{\nu} r_{\nu} \le M_1 + g'G_1'.$$

Majorant alors trivialement

$$R' + 1 \le \frac{R + g' - 1}{g'}, S' \le \frac{S + g'' - 1}{g''}$$

il vient

$$g'G_1' \le \frac{NL(R+g'-1)}{8} - \frac{N^2Lg}{24(S+g''-1)} \le G_1.$$

Rappelons que nous avons défini

$$b = \frac{(R-1)b_2 + (S-1)b_1}{2} \left( \prod_{k=1}^{K-1} k! \right)^{-2/(K^2 - K)},$$

$$\gamma_1 = \frac{R+g-1}{2R} - \frac{gN}{6R(S+g-1)} = \frac{4G_1}{NLR}, \quad \gamma_2 = \frac{S+g-1}{2S} - \frac{gN}{6S(R+g-1)} = \frac{4G_2N}{NLS}.$$

**Lemme 11.** Soit  $\Delta$  un mineur non nul d'ordre maximal  $N \times N$  extrait de  $\mathcal{M}$ . On a alors la minoration:

$$\log |\Delta|_p \ge -\frac{DN}{2e} \Big(\log N + (K-1)\log b + \gamma_1 p^t LRh(\alpha_1) + \gamma_2 p^t LSh(\alpha_2)\Big).$$

Preuve— Ce lemme correspond à la Proposition 3 de [2] : il s'agit de l'analogue p-adique du Lemme 6 de [5]. On utilise ici la version suivante de l'inégalité de Liouville: pour tout polynôme P(X,Y), à coefficients entiers, et pour tous nombres algébriques  $\xi$  et  $\zeta$  contenus dans  $\overline{\mathbf{Q}}_p$ , tels que  $P(\xi,\zeta) \neq 0$ , on a la minoration

$$\log |P(\xi,\zeta)|_p \ge -\frac{[\mathbf{Q}(\xi,\zeta):\mathbf{Q}]}{ef} \Big\{ \log |P| + (\deg_X P)h(\xi) + (\deg_Y P)h(\zeta) \Big\},\,$$

où e et f désignent comme précédemment l'indice de ramification et le degré résiduel de l'extension de corps  $\mathbf{Q}_p(\xi,\zeta)/\mathbf{Q}_p$ , et où

$$|P| = \max\{|P(x,y)|; x \in \mathbb{C}, y \in \mathbb{C}, |x| = |y| = 1\}$$

désigne la "norme sup" du polynôme P. Cette version de l'inégalité de Liouville résulte par exemple du Lemme 3.5 et de l'exercice 2 du chapitre 3 de [8].

Considérons le polynôme

$$P(X,Y) = \sum_{\sigma} sg(\sigma) \prod_{i=1}^{N} \binom{r_{\sigma(i)}b_2 + s_{\sigma(i)}b_1}{k_i} X^{\sum_{i=1}^{N} \ell_i r_{\sigma(i)}} Y^{\sum_{i=1}^{N} \ell_i s_{\sigma(i)}},$$

où  $\sigma$  décrit le groupe symétrique  $S_N$ , et où  $sg(\sigma)$  désigne la signature de la substitution  $\sigma$ . Il est clair que  $\Delta = P(\alpha_1^{p^t}, \alpha_2^{p^t})$ . D'autre part, la majoration

$$|P| \le N^{N/2} \left( \frac{(R-1)b_2 + (S-1)b_1}{2} \right)^{(K-1)N/2} \left( \prod_{i=1}^N k_i! \right)^{-1} = N^{N/2} b^{(K-1)N/2},$$

a été établie dans le Lemme 6 de [5]. La preuvese pousuit alors comme dans le cas archimédien. Le Lemme 10 nous fournit maintenant les estimations

$$M_1 - G_1 \leq \sum \ell_i r_{\sigma(i)} \leq M_1 + G_1$$

Formes lineaires de logarithmes p-adiques

$$M_2 - G_2 \le \sum \ell_i s_{\sigma(i)} \le M_2 + G_2,$$

$$G_1 = \frac{NL(R+g-1)}{8} - \frac{gN^2L}{24(S+g-1)} = \frac{\gamma_1 LRN}{4}$$

$$G_2 = \frac{NL(S+g-1)}{8} - \frac{gN^2L}{24(R+g-1)} = \frac{\gamma_2 LSN}{4}.$$

Designons par V1 (resp. V2) la partie entiere de M1 <sup>+</sup> G1 (resp. M2 <sup>+</sup> G2), et par U1 (resp. U2) le plus petit entier M1 G1 (resp. M2 G2). On a alors la formule

$$\Delta = P(\alpha_1^{p^t}, \alpha_2^{p^t}) = \alpha_1^{p^t V_1} \alpha_2^{p^t V_2} \tilde{P}\left(\frac{1}{\alpha_1^{p^t}}, \frac{1}{\alpha_2^{p^t}}\right).$$

ou P~ (X; Y ) est un polyn^ome a coecients entiers, dont la norme jP~ <sup>j</sup> est egale a jP j, et dont les degres en <sup>X</sup> et en <sup>Y</sup> sont respectivement ma jores par V1U1 et par V2U2. Appliquant l'inegalite de Liouville ci-dessus au polyn^ome P~ et sachant que h( pt <sup>i</sup> ) = pt h(i), on obtient

$$\log |\tilde{P}\left(\alpha_1^{p^t}, \alpha_2^{p^t}\right)|_p \ge -\frac{D}{e} \left\{ \log |\tilde{P}| + p^t(V_1 - U_1)h(\alpha_1) + p^t(V_2 - U_2)h(\alpha_2) \right\}.$$

Puisque j1jp <sup>=</sup> j2jp = 1 et que Ui Vi 2Gi pour <sup>i</sup> = 1; 2, il vient

$$\log |\Delta|_{p} \ge -\frac{D}{e} \left\{ \log |P| + 2G_{1}p^{t}h(\alpha_{1}) + 2G_{2}p^{t}h(\alpha_{2}) \right\}$$

On obtient alors le lemme en utilisant la ma joration ci-dessus de jP <sup>j</sup> et en substituant aux Gi leurs valeurs.

Sous reserve de la ma joration (3), les Lemmes 8 et 11 fournissent l'encadrement suivant de log jjp:

$$-\frac{p^t \log p}{2e} NK(L-1) + N \log N \ge \log |\Delta|_p \ge -\frac{DN}{2e} \Big(\log N + (K-1)\log b + \gamma_1 p^t LRh(\alpha_1) + \gamma_2 p^t LSh(\alpha_2)\Big)$$

Apres multiplication par 2e=N, on aboutit a l'oppose de (2).

# 5. Mode d'emploi du Theoreme 1.

Simplions tout d'abord l'hypothese (2) en la remplacant par une inegalite plus forte. Placons nous maintenant dans le contexte du Theoreme 2 et posons:

$$D' = \frac{D}{\log p}, \quad a_i = \frac{D \log A_i}{\log p} \geq \max \left\{ \frac{Dh(\alpha_i)}{\log p}, 1 \right\}, \, (i = 1, 2).$$

Soit d'autre part

$$B \ge D' \log b = \frac{D \log b}{\log p}$$

un nombre reel 0 que l'on xera ulterieurement. Comme t 0 et que e D, la condition

(2)' 
$$K(L-1) > 3D' \log N + (K-1)B + \gamma_1 LRa_1 + \gamma_2 LSa_2.$$

implique alors (2).

## 5.1. Choix des parametres et estimations.

Soient k et ` deux constantes > 0. On xe alors

$$L = [\ell B] + 2, \quad K = [kgLa_1a_2] + 1$$

$$R_1 = \left[\sqrt{gLa_2/a_1}\right] + 1, \quad S_1 = \left[\sqrt{gLa_1/a_2}\right] + 1$$

$$R_2 = \left[\sqrt{g(K-1)La_2/a_1}\right] + 1, \quad S_2 = \left[\sqrt{g(K-1)La_1/a_2}\right] + 1.$$

Par denition m^eme des quantites R1; S1; R2; S2, on a les minorations

(1)' 
$$R_1 S_1 \ge gL \\ R_2 S_2 > g(K-1)L.$$

Nous allons maintenant ma jorer les termes 1LRa1; 
2LSa2 et (K 1)B, qui interviennent dans le membre de droite de (2)0 . On notera que les estimations obtenues sont tout a fait analogues a celles des Lemmes 7 et 8 de [5], qui coincident essentiellement avec les deux lemmes suivants lorsque g = 1.

### Lemme 12. On a la ma joration

$$\gamma_1 R a_1 \le \frac{1}{3} \sqrt{g(K-1)La_1 a_2} + \frac{2}{3} \sqrt{gLa_1 a_2} + \frac{ga_1}{2} + \frac{ga_2}{6}$$

$$\gamma_2 S a_2 \le \frac{1}{3} \sqrt{g(K-1)La_1 a_2} + \frac{2}{3} \sqrt{gLa_1 a_2} + \frac{ga_2}{2} + \frac{ga_1}{6}$$

Preuve | Montrons la premiere ma joration ; la deuxieme s'en deduisant en permutant a1 et a2. On part de la formule

$$\gamma_1 R a_1 = \frac{(R+g-1)a_1}{2} - \frac{gKLa_1}{6(S+g-1)}.$$

Comme dans le Lemme 9 de [5], utilisons les estimations

$$R+g-1=R_1+g-1+R_2-1 \leq R_1+g-1+\sqrt{g(K-1)La_2/a_1} \\ S+g-1=S_1+g-1+S_2-1 \leq S_1+g-1+\sqrt{g(K-1)La_1/a_2} \\ \sqrt{gLa_2/a_1} \leq R_1 < 1+\sqrt{gLa_2/a_1}, \quad \sqrt{gLa_1/a_2} \leq S_1 < 1+\sqrt{gLa_1/a_2}, \\ \frac{1}{S+g-1} \geq \frac{1}{S_1+g-1+\sqrt{g(K-1)La_1/a_2}} \geq \frac{1}{\sqrt{g(K-1)La_1/a_2}} - \frac{S_1+g-1}{g(K-1)La_1/a_2}$$

Cette derniere minoration montre que

$$\frac{gKLa_1}{6(S+g-1)} \ge \frac{g(K-1)La_1}{6(S+g-1)} \ge \frac{\sqrt{g(K-1)La_1a_2}}{6} - \frac{(S_1+g-1)a_2}{6}$$

$$\ge \frac{\sqrt{g(K-1)La_1a_2}}{6} - \frac{\sqrt{gLa_1a_2}}{6} - \frac{ga_2}{6}$$

D'autre part, on ma jore

$$\frac{(R+g-1)a_1}{2} \le \frac{ga_1 + \sqrt{gLa_1a_2} + \sqrt{g(K-1)La_1a_2}}{2}$$

Regroupant les diverses estimations, on trouve la ma joration annoncee.

Nous pouvons maintenant reformuler la condition (2)0 en une relation numerique simple entre les parametres k; `; B; a1; a2. Posons = ` + <sup>2</sup> <sup>B</sup> , de telle sorte que

$$\ell B < L - 1 < L \le \ell B + 2 = \lambda B.$$

$$K(L-1) > kgLa_1a_2 \times \ell B > k\ell^2 gB^2a_1a_2,$$

tandis que l'on ma jore

$$(K-1)B \le kgLa_1a_2 \times B \le kgBa_1a_2(\ell B + 2) = k\ell gB^2a_1a_2 + 2kgBa_1a_2.$$

D'autre part, le Lemme 12 nous fournit la ma joration

$$\begin{split} \gamma_1 L R a_1 &\leq \frac{1}{3} \sqrt{k} g L^2 a_1 a_2 + \frac{2}{3} L^{3/2} \sqrt{g a_1 a_2} + \frac{g L a_1}{2} + \frac{g L a_2}{6} \\ &\leq \frac{1}{3} \sqrt{k} \lambda^2 g B^2 a_1 a_2 + \frac{2}{3} \lambda^{3/2} B^{3/2} \sqrt{g a_1 a_2} + \frac{g \lambda B a_1}{2} + \frac{g \lambda B a_2}{6} \\ &\leq g B^2 a_1 a_2 \left( \frac{\sqrt{k} \lambda^2}{3} + \frac{2}{3} \frac{\lambda^{3/2}}{\sqrt{B}} + \frac{2}{3} \frac{\lambda}{B} \right), \end{split}$$

en tenant compte des minorations <sup>g</sup> 1; a1 1; a2 1. Par symetrie, la m^eme ma joration vaut pour 2LSa2. On ma jore enn

$$N = KL \le kgL^2a_1a_2 + L \le k\lambda^2gB^2a_1a_2 + \lambda B.$$

Remplaçant les termes intervenant dans (2)' par les diverses estimations ci-dessus et divisant par  $gB^2a_1a_2$ , il s'ensuit que la relation

$$(2)'' \qquad k\ell^2 - k\ell - \frac{2}{3}\sqrt{k}\lambda^2 \ge \frac{2k}{B} + \frac{4}{3}\frac{\lambda^{3/2}}{\sqrt{B}} + \frac{4}{3}\frac{\lambda}{B} + \frac{3D'\log\left(k\lambda^2gB^2a_1a_2 + \lambda B\right)}{gB^2a_1a_2},$$

où le membre de droite tend vers 0 quand B tend vers l'infini, implique l'inégalité (2)'.

Il nous reste maintenant à comparer  $B \ge D' \log b$  avec b', comme dans le Lemme 8 de [5]. Rappelons que nous avons posé

$$b' = \frac{b_1}{D \log A_2} + \frac{b_2}{D \log A_1} = \frac{1}{\log p} \left( \frac{b_1}{a_2} + \frac{b_2}{a_1} \right)$$
$$b = \frac{(R-1)b_2 + (S-1)b_1}{2} \left( \prod_{k=1}^{K-1} k! \right)^{-2/(K^2 - K)}.$$

# Lemme 13. On a la majoration

$$\log b \le \log b' + \log \log p - \frac{1}{2} \log k - \log 2 + \frac{3}{2} + \epsilon(K),$$

où  $\epsilon$  désigne la fonction décroissante de la variable réelle x > 1:

$$\epsilon(x) = \log \frac{\left(1 + \sqrt{x - 1}\right)\sqrt{x}}{(x - 1)}.$$

Preuve — Il a été établi dans le Lemme 8 de [5] que

$$\left(\prod_{k=1}^{K-1} k!\right)^{-2/(K^2-K)} \le \exp\left\{-\log(K-1) + \frac{3}{2} - \frac{\log\left(2\pi(K-1)/\sqrt{e}\right)}{K-1} + \frac{\log K}{6K(K-1)}\right\}.$$

Négligeant le terme négatif  $-\frac{\log\left(2\pi(K-1)/\sqrt{e}\right)}{K-1} + \frac{\log K}{6K(K-1)}$ , il vient

$$b \leq \frac{(R-1)b_2 + (S-1)b_1}{2(K-1)} e^{3/2}$$

$$\leq \frac{(1+\sqrt{K-1})\sqrt{gLa_1a_2}}{2(K-1)} \left(\frac{b_1}{a_2} + \frac{b_2}{a_1}\right) e^{3/2}$$

$$\leq \frac{(1+\sqrt{K-1})\sqrt{K}}{2(K-1)\sqrt{k}} \left(\frac{b_1}{a_2} + \frac{b_2}{a_1}\right) e^{3/2}.$$

On obtient ainsi

$$\log b \le \log b' + \log \log p - \log \sqrt{k} - \log 2 + \frac{3}{2} + \log \frac{(1 + \sqrt{K - 1})\sqrt{K}}{(K - 1)}$$
.

On s'interesse a la valeur asymptotique de la constante c, de telle sorte que seuls les termes de plus haut degre en B sont a considerer. Soit un reel > 1. Fixons B = D<sup>0</sup> log b Comme le terme reste du Lemme 13 tend vers 0 quand K tend vers l'inni, il est clair d'apres ce m^eme lemme que D<sup>0</sup> log b B lorsque b est susamment grand. La demonstration se scinde en deux alternatives analogues a celles rencontrees dans le cadre

Supposons tout d'abord que pour toute classe c modulo g, on ait

Card 
$$\{b_2r + b_1s ; 0 \le r < R_2, 0 \le s < S_2, m_1r + m_2s \equiv c \text{ modulo } g\} =$$
  
Card  $\{(r,s); 0 \le r < R_2, 0 \le s < S_2, m_1r + m_2s \equiv c \text{ modulo } g\}$ 

Puisque 1; 2 sont multiplicativement independants, on a de m^eme

Card 
$$\left\{ \alpha_1^{p^t r} \alpha_2^{p^t s} ; 0 \le r < R_1, 0 \le s < S_1, m_1 r + m_2 s \equiv c \mod g \right\} =$$

$$\operatorname{Card} \left\{ (r, s) ; 0 \le r < R_1, 0 \le s < S_1, m_1 r + m_2 s \equiv c \mod g \right\}$$

D'apres (1)0

$$\sum_{c=1}^{g} \operatorname{Card} \left\{ \alpha_{1}^{p^{t}r} \alpha_{2}^{p^{t}s} ; 0 \leq r < R_{1}, 0 \leq s < S_{1}, m_{1}r + m_{2}s \equiv c \text{ modulo } g \right\} = R_{1}S_{1} \geq gL$$

$$\sum_{c=1}^{g} \operatorname{Card} \left\{ b_{2}r + b_{1}s ; 0 \leq r < R_{2}, 0 \leq s < S_{2}, m_{1}r + m_{2}s \equiv c \text{ modulo } g \right\} = R_{2}S_{2} > g(K-1)L.$$

Le principe des tiroirs nous fournit alors des entiers c1; c2 tels que la condition (1) du Theoreme 1 soit veriee. D'autre part, la condition (2)00 se reduit asymptotiquement a l'inegalite

$$k\ell^2 - k\ell - \frac{2}{3}\sqrt{k}\ell^2 > 0$$

lorsque B est grand. On choisit alors les parametres k et ` tres proches par valeurs superieures des valeurs limites k = <sup>16</sup> ; ` = 2, pour lesquelles la quantite k`<sup>2</sup> et vaut <sup>64</sup> . Ma jorant trivialement u log minfb1; b2g= log p, le Theoreme 1 nous fournit la ma joration

$$v(\Lambda) \le \frac{p}{p-1}KL + u \le \frac{c'pg}{(p-1)(\log p)^4}D^4(\log b')^2\log A_1\log A_2$$

pour b susamment grand, des lors que la constante c est > 64=9.

p 1

Supposons maintenant qu'il existe une classe c modulo g telle que

Card 
$$\left\{b_2r + b_1s; 0 \le r < R_2, 0 \le s < S_2, \ m_1r + m_2s \equiv c \text{ modulo } g\right\} <$$
Card  $\left\{(r,s); 0 \le r < R_2, 0 \le s < S_2, \ m_1r + m_2s \equiv c \text{ modulo } g\right\}$ 

Dans cette situation, nous allons établir la majoration plus fine

$$v(\Lambda) \le gD'\log 2 + 2\sqrt{k}\lambda gBa_1a_2 + u \le \frac{c''g}{(\log p)^3}D^3\log b'\log A_1\log A_2$$

pour b' suffisamment grand, lorsque la constante c'' est > 19/3.

Le principe des tiroirs montre alors qu'il existe un couple d'entiers  $(r,s) \neq (0,0)$  vérifiant

$$|r| < R_2, |s| < S_2, b_2r + b_1s = 0, m_1r + m_2s \equiv 0 \text{ modulo } g.$$

Posons

$$r' = \frac{r}{\operatorname{pgcd}(r,s)}, \quad s' = \frac{s}{\operatorname{pgcd}(r,s)},$$

de telle sorte que

$$b_1 = nr', \quad b_2 = -ns'.$$

On écrit alors

$$\Lambda = \alpha_1^{b_1} - \alpha_2^{b_2} = \alpha_1^{nr'} - \alpha_2^{-ns'} = \prod_{\epsilon^n = 1} \left( \alpha_1^{r'} - \xi \alpha_2^{-s'} \right).$$

Comme  $n = \operatorname{pgcd}(b_1, b_2) = n'p^u$  avec n' premier à p, le Lemme 5 montre que

$$\sum_{\substack{\xi n = 1 \\ \xi \neq 1}} v(\xi - 1) = u.$$

Procédant comme dans la preuve du Lemme 8, il existe une unique racine n-ième de l'unité  $\mu$  telle que

$$v(\alpha_1^{r'} - \mu \alpha_2^{-s'}) \ge v(\Lambda) - u,$$
  
$$v(\alpha_1^{r'} - \mu \alpha_2^{-s'}) > v(\alpha_1^{r'} - \xi \alpha_2^{-s'}), \quad (\xi^n = 1, \xi \ne \mu).$$

dès lors que  $v(\Lambda) > \frac{1}{p-1} + u$ . Le Lemme de Krasner nous montre maintenant que  $\mu$  appartient au corps  $\mathbf{Q}_p(\alpha_1^{r'}\alpha_2^{s'}) \subseteq \mathbf{K}_v$ . On peut donc écrire  $\mu$  sous la forme  $\mu = \zeta^m \xi$  avec  $\xi^{p^t} = 1$ , puisque la classe dans  $U_v/U_v^1$  de la composante de  $\mu$  d'ordre premier à p est engendrée par les classes de  $\alpha_1$  et  $\alpha_2$ , et que l'ordre de la composante p-primaire de  $\mu$  divise  $p^t$  par l'argument de ramification déjà utilisé dans la preuve du Lemme 8. Comme  $\xi \in U_v^1$  et que  $\alpha_1^{r'} - \mu \alpha_2^{-s'}$  est de valuation positive, la réduction modulo  $U_v^1$  entraı̂ne de plus la congruence d'entiers

$$m_1 r' \equiv -m_2 s' + m \mod g$$
.

Il s'ensuit que

$$m \times \operatorname{pgcd}(r,s) \equiv m_1 r + m_2 s \equiv 0 \mod g$$

Posons alors  $g' = g/\operatorname{pgcd}(m, g)$ . La congruence ci-dessus montre que  $\operatorname{pgcd}(r, s)$  est divisible par g'. On obtient ainsi les majorations

$$|r'| \le \frac{R_2 - 1}{q'}, |s'| \le \frac{S_2 - 1}{q'}.$$

Appliquons maintenant l'inégalité de Liouville au polynôme X-Y. Il vient

$$\log \left| \alpha_1^{r'} - \mu \alpha_2^{-s'} \right|_p \ge -\frac{\left[ \mathbf{Q}(\alpha_1, \alpha_2, \mu) : \mathbf{Q} \right]}{\left[ \mathbf{Q}_p(\alpha_1, \alpha_2, \mu) : \mathbf{Q}_p \right]} \left( \log 2 + \frac{R_2 - 1}{g'} h(\alpha_1) + \frac{S_2 - 1}{g'} h(\alpha_2) \right)$$

$$\ge -\frac{\left[ \mathbf{Q}(\alpha_1, \alpha_2, \mu) : \mathbf{Q} \right]}{ef} \left( \log 2 + \frac{R_2 - 1}{g'} h(\alpha_1) + \frac{S_2 - 1}{g'} h(\alpha_2) \right).$$

D'autre part,  $\zeta^m$  est une racine de l'unité d'ordre exactement g'. On majore alors

$$\begin{split} \frac{\left[\mathbf{Q}(\alpha_1, \alpha_2, \mu) : \mathbf{Q}\right]}{ef} \leq & \frac{\left[\mathbf{Q}(\alpha_1, \alpha_2) : \mathbf{Q}\right] \times \left[\mathbf{Q}(\zeta^m) : \mathbf{Q}\right] \times \left[\mathbf{Q}(\xi) : \mathbf{Q}\right]}{ef} \\ \leq & \frac{Dg'p^{t-1}(p-1)}{e} \leq Dg'. \end{split}$$

La majoration annoncée se déduit alors immédiatement des estimations

$$D'(R_2 - 1)h(\alpha_1) \le \sqrt{k}gLa_1a_2 \le \sqrt{k}\lambda gBa_1a_2$$
  
$$D'(S_2 - 1)h(\alpha_2) \le \sqrt{k}gLa_1a_2 \le \sqrt{k}\lambda gBa_1a_2.$$

## 5.3. Preuve du Théorème 3.

Elle consiste à rendre effectives les estimations asymptotiques précédentes. On choisit maintenant

$$k = 3$$
,  $\ell = 2.6$ ,  $B = D' \max \left\{ \log b' + \log \log p + 0.4, \frac{10}{D'}, 10 \right\}$ .

Vérifions tout d'abord que l'on a bien

$$B \ge D' \log b$$
.

Puisque  $B \ge 10$ , on a  $L \ge 28$ , et  $K \ge 85$ . Le Lemme 13 nous fournit la minoration requise en majorant trivialement

$$-\frac{1}{2}\log k - \log 2 + \frac{3}{2} + \epsilon(85) \le 0.4.$$

Majorant alors  $\lambda \leq 2.8$ , et minorant  $B \geq \max\{10D', 10\}, a_1 \geq 1, a_2 \geq 1$ , on constate que le membre de droite de (2)'' est

$$\leq 0.6 + \frac{4 \times (2.8)^{3/2}}{3 \times \sqrt{10}} + \frac{4 \times 2.8}{3 \times 10} + \frac{3 \log \left(3 \times (2.8)^2 \times 100 + 2.8 \times 10\right)}{10 \times 10} \leq 3.2;$$

tandis que le membre de gauche est 3:4. La relation (2)00 est donc satisfaite pour notre choix de parametres. Dans ces conditions, il a ete etabli dans le paragraphe 5:2 que l'on a la ma joration

$$v(\Lambda) \le \max \left\{ \frac{p}{p-1} KL, gD' \log 2 + 2\sqrt{k}\lambda gBa_1a_2 \right\} + u,$$

le maximum correspondant aux deux alternatives evoquees ci-dessus. Montrons maintenant que

$$u \le \frac{a_2}{\log p} \max \left\{ \log b' + \log \log p, 1 \right\} \le Ba_1 a_2.$$

A cet eet, remarquons que

$$\log b' + \log \log p = \log \left( \frac{b_1}{a_2} + \frac{b_2}{a_1} \right) \ge \log \left( \frac{b_1}{a_2} \right)$$

D'autre part, on a u log b1= log p puisque pu divise b1. Il sut donc de verier que l'inegalite

$$\log b_1 \le a_2 \max \left\{ \log \frac{b_1}{a_2}, 1 \right\}$$

vaut pour tout reel b1 1 et a2 1 : lorsque b1 ea2, on a bien log b1 1 + log a2 a2, et lorsque b1 ea2, on a encore log b1 a2 log(b1=a2), puisque

$$(\log b_1)(a_2-1) \ge (1+\log a_2)(a_2-1) \ge a_2 \log a_2.$$

Ici, e designe bien s^ur la base du logarithme neperien et non plus l'indice de ramication ! On ma jore alors

$$N = KL \le gB^2 a_1 a_2 \left(k\lambda^2 + \frac{\lambda}{B}\right) \le 23.8gB^2 a_1 a_2,$$
$$D' \le \frac{B}{10}.$$

$$v(\Lambda) \le \frac{24pg}{p-1}B^2a_1a_2$$
.  $\square$ 

$$B = D' \max \left\{ \log b' + \log \log p + 0.4, \frac{\mu}{D'}, \nu \right\}$$

de telle sorte que B maxf; D<sup>0</sup> g. Notant alors

$$\tilde{\lambda} := \ell + \frac{2}{\mu} \ge \ell + \frac{2}{B} = \lambda$$

il sut de satisfaire l'inequation

$$(2)''' k\ell^2 - k\ell - \frac{2}{3}\sqrt{k}\tilde{\lambda}^2 \ge \frac{2k}{\mu} + \frac{4}{3}\frac{\tilde{\lambda}^{3/2}}{\sqrt{\mu}} + \frac{4}{3}\frac{\tilde{\lambda}}{\mu} + \frac{3\log\left(k\tilde{\lambda}^2\mu^2 + \tilde{\lambda}\mu\right)}{\mu\nu}$$

liant les parametres k; `; ; pour que la relation (2)00 soit veriee ; pourvu que

$$\log(k\ell^2\mu^2 + 4k\ell\mu + \ell\mu + 4k + 2) \ge 2,$$

auquel cas le dernier terme du membre de droite de (2)000 est une fonction decroissante de la variable au point considere. On notera que ces conditions sont satisfaites par les quadruplets k(; ); `(; ); ; avec (; ) 2 f4; 6; 8; 10; 15g f5; 10g, ou k(; ) et `(; ) sont determines respectivement par les deux tableaux suivants:

$$\mu = 4 \quad \mu = 6 \quad \mu = 8 \quad \mu = 10 \quad \mu = 15$$

$$\nu = 5 \quad 4.3 \quad 3.6 \quad 3.4 \quad 3.0 \quad 3.1$$

$$\nu = 10 \quad 3.9 \quad 3.7 \quad 3.3 \quad 2.9 \quad 3.0$$

$$\mu = 4 \quad \mu = 6 \quad \mu = 8 \quad \mu = 10 \quad \mu = 15$$

$$\nu = 5 \quad 3.0 \quad 2.8 \quad 2.6 \quad 2.6 \quad 2.3$$

$$\nu = 10 \quad 3.1 \quad 2.7 \quad 2.6 \quad 2.6 \quad 2.3$$

Comme <sup>K</sup> K0 := [k[` + 2] + 1], le tableau des minorants K0 <sup>s</sup>'ecrit alors:

$$\mu = 4$$
  $\mu = 6$   $\mu = 8$   $\mu = 10$   $\mu = 15$   
 $\nu = 5$   $61$   $65$   $75$   $85$   $114$   
 $\nu = 10$   $55$   $67$   $73$   $82$   $109$ 

Il s'ensuit que la quantite

$$-\frac{1}{2}\log k(\mu,\nu) - \log 2 + \frac{3}{2} + \epsilon(K_0)$$

est toujours 0:4. On peut bien s^ur raner l'enonce du theoreme 4 en remplacant la constante 0:4 par la quantite ci-dessus dont voici la liste des valeurs numeriques

$$\mu = 4$$
  $\mu = 6$   $\mu = 8$   $\mu = 10$   $\mu = 15$   
 $\nu = 5$  0.21 0.30 0.32 0.37 0.34  
 $\nu = 10$  0.27 0.28 0.33 0.39 0.36

Le Lemme 13 montre alors que la condition requise B D<sup>0</sup> log b est bien satisfaite par le choix de B eectue. Il nous sut de reprendre les estimations du paragraphe 5.3. Ma jorons

$$D' \le \frac{B}{\nu}, \quad u \le Ba_1 a_2 \le \frac{B^2 a_1 a_2}{\mu}.$$

$$\begin{split} v(\Lambda) &\leq \max\left\{\frac{p}{p-1}KL, gD'\log 2 + 2\sqrt{k}\tilde{\lambda}gBa_1a_2\right\} + u \\ &\leq \max\left\{\frac{p}{p-1}\left(k\tilde{\lambda}^2 + \frac{\tilde{\lambda}}{\mu}\right)gB^2a_1a_2, \frac{\log 2}{\nu}gB + 2\sqrt{k}\tilde{\lambda}gBa_1a_2\right\} + \frac{B^2a_1a_2}{\mu} \\ &\leq c(\mu, \nu)\frac{p}{p-1}gB^2a_1a_2, \end{split}$$

$$c(\mu, \nu) = \max \left\{ k\tilde{\lambda}^2 + \frac{\tilde{\lambda}}{\mu}, \frac{\log 2}{\mu \nu} + \frac{2\sqrt{k}\tilde{\lambda}}{\mu} \right\} + \frac{1}{\mu}$$

Substituant alors les valeurs numeriques des parametres k et l, indiquees ci-dessus pour chacun des couples (; ) consideres, on obtient immediatement le tableau du Theoreme

- [1] Y. Amice : Les nombres p-adiques, Presses Universitaires de France (1975).
- [2] Y. Bugeaud : Minoration eective de formes lineaires en deux logarithmes p-adiques, a para^tre dans les publications de l'IRMA (Strasbourg).
- [3] Dong Ping Ping : Minoration de combinaisons lineaires de deux logarithmes p-adiques, Annales de la Faculte des Sciences de Toulouse 12 (1991), 177-236 .
- [4] M. Laurent : Linear forms in two logarithms and interpolation determinants, Acta Arithmetica LXVI.2 (1994), 181-199.
- [5] M. Laurent, M. Mignotte, Y. Nesterenko : Formes lineaires en deux logarithmes et determinants d'interpolation, Journal of Number theory (a para^tre).
- [6] J.-P. Serre : Corps locaux, Hermann (1968).
- [7] M. Waldschmidt : Fonctions auxiliaires et fonctionnelles analytiques, J. Analyse Math. 56 (1991), 231-279.
- [8] M. Waldschmidt : Linear independence of logarithms of algebraic numbers, The Institute of Mathematical Sciences, IMSc. Report 116 (1992).
- [9] Yu Kun Rui : Linear forms in p-adic logarithms, Acta Arithmetica 53 (1989), 107-189.
- [10] Yu Kun Rui : Linear forms in p-adic logarithms II, Compositio Math. 74 (1990),
- [11] Yu Kun Rui : Linear forms in p-adic logarithms III, Compositio Math. 91 (1994),

Institut de mathematiques

Laboratoire de Mathematiques discretes,
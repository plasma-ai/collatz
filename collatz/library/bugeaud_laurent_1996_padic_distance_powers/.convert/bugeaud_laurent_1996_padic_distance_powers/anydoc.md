Journal of Number Theory

MINORATION EFFECTIVE DE LA DISTANCE P-ADIQUE ENTRE PUISSANCES DE NOMBRES ALGEBRIQUES.

par Y. Bugeaud (*) et M. Laurent (**).

Abstract | We use the new tool of interpolation determinants to get precise lower bounds for the p-adic distance between two integral powers of algebraic numbers. This work is the p-adic analogue of the two papers [4] and [5] on which it is based, although several new specic p-adic ideas are introduced here.

1. Introduction. On se propose d'adapter au cadre p-adique les resultats de [4] et de [5]. Rappelons qu'il s'agissait alors de minorer la valeur absolue usuelle d'une combinaison lineaire a coecients entiers de deux logarithmes de
nombres algebriques. A cet eet, on reexaminait la construction de Schneider dans le contexte des determinants d'interpolation. Une premiere traduction p-adique de cette etude a ete entreprise par Y. Bugeaud, cf. [2]. Nous introduisons dans cet article de nouveaux ingredients plus speciquement p-adiques et ameliorons ainsi les minorations obtenues dans [2]. Par exemple, pour ce qui concerne la dependance en p des resultats, nous substituons le terme pf 1 a son carre; voir le Corollaire 1 ci-dessous pour un enonce precis. D'autre part, nous divisons essentiellement les constantes numeriques par un facteur 20. De plus, gr^ace a l'introduction d'un parametre g, nous pouvons regrouper dans un m^eme enonce les resultats du cas general avec ceux obtenus par Dong Ping Ping pour des unites principales, cf. [3]. La diculte principale du cas p-adique reside dans le fait que les points consideres naturellement dans la construction ne sont plus necessairement situes dans le domaine de convergence p-adique de la serie exponentielle. On est donc amene a se placer dans ce domaine par un artice. Pour ce faire, l'argument le plus simple consiste a elever les deux nombres algebriques consideres 1 et 2 a des puissances \susantes". Nous utilisons ici une construction plus sophistiquee. Comme l'on considere des produits de puissances r 1 s 2, il sut d'imposer une seule relation de congruence a une certaine forme lineaire en r et s,

(*) Universite Louis Pasteur, Strasbourg. (**) Laboratoire de Mathematiques discretes, CNRS, Marseille.
1

Y. Bugeaud, M. Laurent
au lieu de deux congruences portant respectivement sur chacun des exposants r et s; d'ou provient le gain du carre. Il devient alors necessaire de reprendre le lemme de zeros ainsi que les resultats combinatoires de [5]. On notera que la construction utilisee est l'exacte duale (au sens de M. Waldschmidt, cf. [7] ou le paragraphe XII.2 de [8]) de celle consideree par Yu Kun Rui. Il n'est donc pas etonnant de trouver la m^eme dependance en p que dans les travaux de Yu Kun Rui, cf. [9],[10],[11]. Nous introduirons egalement un autre ingredient tout a fait specique aux determi- nants d'interpolation. Pour majorer de tels determinants, on peut soit utiliser le principe du maximum, soit etudier leurs developpements en serie de Taylor qui font intervenir des valeurs particulieres de polyn^omes de Schur. Cette demarche vaut aussi bien dans le cadre archimedien que p-adique. Dans le cas archimedien, une evaluation precise semble assez delicate a obtenir, et il est plus simple d'utiliser le principe du maximum comme dans [4] et [5]. Comme les coecients des polyn^omes de Schur sont des entiers rationnels, donc contenus dans la boule unite de Zp, les evaluations p-adiques sont par contre tres sim- ples a eectuer, de m^eme que celles de discriminants (voir le Lemme 2 ci-dessous). Nous obtenons ainsi de bien meilleures majorations analytiques que celles deduites du principe du maximum. En fait, bien que le rayon de convergence de la serie exponentielle p-adique soit egal a p 1=(p 1), on notera que lors de la majoration de determinants d'interpolation de fonctions exponentielles-polyn^omes p-adiques, tout se passe au niveau des estimations comme si ce rayon de convergence se trouvait ^etre egal a 1. Les auteurs remercient Dong Ping Ping pour ses remarques et suggestions lors de la verication de cet article.

2. Enonce des resultats. Soit p un nombre premier. On designera par Qp une cl^oture algebrique du corps Qp des nombres p-adiques. Le corps Qp est muni de la valeur absolue ultrametrique jxjp = p v (x)
, ou v designe l'unique prolongement a Qp de la valuation p-adique standard sur Qp normalisee par v (p) = 1. Soient 1; 2 deux nombres algebriques sur Q, vus comme elements du corps Qp. On se propose de minorer la valeur absolue de l'ecart

b 1 b2 = 1 2;

ou b1 et b2 designent des entiers rationnels positifs. Comme dans le cas complexe, cf. [4] et [5], on notera par h() la hauteur logarithmique absolue d'un nombre algebrique. Nos resultats dependent, entre autres choses, de certaines quantites attachees au corps Kv = Qp ( 1; 2). On designera notamment par e l'indice de ramication du groupe de valuation dans l'extension de Qp a Kv, par f le degre residuel de cette extension, par Uv le groupe multiplicatif des unites de Kv (forme des x 2 Kv avec v (x) = 0), par Uv 1

le sous-groupe des unites principales (celles pour lesquelles v (x 1) > 0), et enn par t l'entier 0 determine par l'encadrement

t 1 e t p < p : p 1

Formes lineaires de logarithmes p-adiques

Posons [Q(; ) : Q] D = : f

Nous supposerons dans toute la suite que 1 et 2 appartiennent a Uv. Soit g le plus petit entier positif tel que g 1 i 2 Uv; (i = 1; 2):

Fixons dans Qp une racine de l'unite d'ordre exactement g. Le Lemme 4 ci-dessous montre que appartient en fait au sous-corps Kv, que g divise pf 1, et que les nombres 1 et 2 se decomposent uniquement sous la forme

mi 1 i = i; i 2 Uv; (i = 1; 2);

avec des entiers m1; m 2 determines modulo g. Notre resultat principal s'enonce ainsi.

Theoreme 1. Soient K un entier 3, L un entier 2, R1, R2, S1, S2 des entiers > 0. Notons

R = R1 + R2 1; S = S1 + S2 1; N = K L; R + g 1 gN S + g 1 gN 1 =; 2 = : 2R 6R(S + g 1) 2S 6S (R + g 1)

Pour tout couple d'entiers positifs (b1; b 2), designons par pu la plus grande puissance de p divisant simultanement b1 et b2. On notera

! 2=(K 2 K) K Y 1 (R 1)b2 + ( S 1)b1 b = k! : 2 k =1

Supposons qu'il existe deux classes c1 et c2 d'entiers modulo g, telles que :

n t t o p r p s Card 1 2; 0 r < R1; 0 s < S1; m1 r + m2 s c1 modulo g L;

(1) n o Card rb2 + sb1; 0 r < R2; 0 s < S2; m1 r + m2 s c2 modulo g > (K 1)L: On supposera aussi que K (L 1)pt log p (D + 2 e) log N D (K 1) log b
(2)
t t 1 p DLRh( 1) 2 p DLS h ( 2) > 0:

Alors pt 1 p 1 (K L) u (K L) u j jp p e 2 p p 1 2 :

Voici quelques corollaires simples du Theoreme 1. Soient A1 > 1; A > 1 deux nombres reels, tels que log p log Ai max h( i);; (i = 1; 2): D

Comme dans le cas archimedien, notons alors

0 b1 b2 b = + : D log A2 D log A1

Commencons par un resultat asymptotique (c'est a dire valable lorsque b1 ou b2 est susamment grand) qui, bien que sans utilite pratique, nous indique le meilleur resultat numerique qui puisse ^etre deduit du Theoreme 1.

Theoreme 2. Supposons que 1; 2 soient multiplicativement independants. Pour tout reel c > 64 9, il existe alors un reel eectivement calculable b(c; p), tel que

cpg 4 0 2 v () 4 D (log b) log A1 log A2; (p 1)(log p)

des que b0 b(c; p).

La fonction b(c; p) est bien s^ur eectivement calculable comme dans le cas archimedien. Voici quelques exemples de resultats totalement explicites.

Theoreme 3. Supposons que 1; 2 soient multiplicativement independants. On a la ma joration

2 24pg 4 0 10 log p v () 4 D max log b + log log p + 0 :4;; 10 log A1 log A2 : (p 1)(log p) D

Majorant g pf 1, il vient immediatement le

Corollaire 1. Avec les hypotheses et notations du Theoreme 3, on a

2 24p(pf 1) 4 10 log p v () 4 D max log b0 + log log p + 0 :4;; 10 log A1 log A2 : (p 1)(log p) D

Considerons maintenant dans le cas particulier ou g = 1, specialement etudie par Dong Ping Ping, cf. [3]. On obtient immediatement le

Corollaire 2. Avec les hypotheses et notations du Theoreme 3, supposons de plus que et appartiennent a Uv. Alors

2 24p 4 10 log p v () 4 D max log b0 + log log p + 0 :4;; 10 log A1 log A2 (p 1)(log p) D 2 4 0 10 log p 208D max log b + log log p + 0 :4;; 10 log A1 log A2 : D

Le nombre 10 apparait deux fois dans les formules ci-dessus comme coecient des termes log p=D et 1 respectivement. Si nous designons plus generalement ces deux coecients par et, il est possible de choisir arbitrairement leurs deux valeurs, en remplacant le facteur numerique 24 par une fonction c(; ) adequate. Le Theoreme 4 ci- dessous fournit une table de valeurs de cette fonction c. Le lecteur interesse par d'autres valeurs des parametres et, trouvera dans le paragraphe 5.4 une description de la methode de calcul employee.

Theoreme 4. Pour tout couple (; ) appartenant au produit f4; 6; 8; 10; 15g f5; 10g, denissons c(; ) par le tableau

= 4 = 6 = 8 = 10 = 15 = 5 53:8 36:1 28:1 24 18:6 = 10 51:7 34:8 27:3 23:2 18

Supposons que 1; 2 soient multiplicativement independants. On a alors la ma joration

2 pg 4 0 log p v () c(; ) 4 D max log b + log log p + 0 :4;; log A1 log A2 (p 1)(log p) D

pour tout (; ) 2 f4; 6; 8; 10; 15g f5; 10g.

Remarque. Dans certaines applications, on ne dispose pas de la valeur exacte de D; toutefois les resultats ci-dessus subsistent generalement en remplacant D par un majorant.

3. Preliminaires d'analyse p-adique. Les lemmes techniques contenus dans ce
paragraphe nous serviront a majorer nement la valeur absolue p-adique de determinants d'interpolation de fonctions exponentielles- polyn^omes.

Lemme 1. Pour tout entier n positif, on a l'estimation

n log(1 + n) n v (n!) : p 1 log p p 1

Preuve | On sait (cf. [1] Lemme 3.5.6) que si

k n = c0 + + ck p; cj p 1; j k;

designe l'ecriture de l'entier n dans la base p, on a l'egalite

n c0 ck v (n!) = : p 1

Il s'agit donc de montrer que

p 1 k c0 + + ck log 1 + c0 + + ck p : log p

Si l'on xe c0 + : : : + ck, on constate immediatement que le minimum de c0 + + ck pk est atteint pour un (k + 1)-uplet d'entiers (cj) de la forme

(c0; : : :; c k) = (p 1; : : :; p 1; c; 0; : : :; 0):

Il sut donc de verier que pour tout j 0; 0 c p 1, on a

p 1 p 1 j (p 1) + c log 1 + pj 1 + cpj = log (c + 1) pj; log p log p

autrement dit que c p 1; 0 c p 1; log(1 + c) log p

cette derniere inegalite exprimant simplement la croissance de la fonction x 7! log(1+ x

x)
pour x 0.

On deduit immediatement du Lemme 1 le

Corollaire. Pour tout entier positif n, on a la minoration ! n Y 1 2 n n n log n v! : 2(p 1) log p =1

Lemme 2. Soient z1; : : :; z n des elements de Zp, on a la minoration 0 1 ! Y n Y 1 v @ (zi zj)A v! : 1 i<j n =1

Preuve | D'apres la formule de Vandermonde Y j 1 (zj zi) = det zi; 1 i<j n

on a Y (zj zi)! j i<j n zi zi = det = det; n Y 1 (j 1)! j 1 ! =1 par multilinearite du determinant. Or, pour tout element z 2 Zp, le coecient binomial z z (z 1) (z k +1) k = k! appartient a Zp, puisqu'il en est ainsi sur le sous-ensemble dense des entiers rationnels.

Lemme 3. Soit un element de Qp tel que v ( 1) > 0. Alors

p 1 v ( 1) = pv ( 1) si v ( 1) <; p 1 p 1 v ( 1) = v ( 1) + 1 si v ( 1) >; p 1

p p 1 1 v ( 1) = + 1 si v ( 1) = : p 1 p 1 p 1

Preuve | La formule du bin^ome ecrite sous la forme

X p 1 p p 1 p p j x 1 = (x 1) + (x 1) j j 1 j =1

montre que p v ( 1) min fpv ( 1); 1 + v ( 1)g :

Les deux termes du minimum deviennent egaux pour la valeur critique v ( 1) = p 1 1. La transformation x 7! xp multiplie donc par p la valuation v (x 1) en deca de cette valeur critique, et ajoute 1 au dela, d'ou le resultat.

La serie exponentielle p-adique est convergente dans le disque ouvert centre a l'origine de rayon p 1=(p 1). Le corollaire suivant, dans lequel on utilise les notations du paragraphe 2, nous permettra de nous amener dans cette boule par elevation a la puissance pt.

Corollaire. Soit une unite principale dans Kv. Alors

p t pt 1 v 1 > : e p 1

ph 1 1 Preuve | On rappelle que t designe le plus grand entier h tel que e p 1. On montre p h ph par recurrence sur h = 0; : : :; t que v 1 e. L'assertion est triviale pour h = 0

et le Lemme 3 permet de passer de h a h + 1.

Remarque. L'argument ci-dessus est d^u a Yu Kun Rui. On notera qu'il doit utiliser des pt puissances ph-iemes avec h = t + 1 ou h = t, selon que l'ecart e p, a priori compris entre et 1, se trouve ^etre proche de l'origine ou non. Gr^ace a une analyse p-adique plus precise, specique a la consideration de determinants d'interpolation, nous pourrons nous restreindre a l'exposant minimal h = t; c'est essentiellement de la que provient le gain 4 1 d'un facteur 2 + dans les constantes. p 1

Nous devrons utiliser quelques proprietes classiques des corps cyclotomiques pour lesquelles le lecteur pourra consulter les ouvrages [1] et [6].

Lemme 4. Le groupe quotient Uv =Uv 1 est cyclique de cardinal pf 1, canoniquement isomorphe au groupe multiplicatif des elements non nuls du corps residuel de Kv. De plus, chaque classe contient une unique racine (pf 1)-ieme de l'unite.

Preuve | Proposition 8 du chapitre 2 de [6].

Lemme 5. Soit une racine de l'unite dans Qp d'ordre exact pu. L'extension de corps Qp ()=Qp est totalement ramiee de degre pu 1 (p 1). Pour tout entier naturel m de la forme m = m0 pu, avec m0 premier a p, on a la formule X v ( 1) = u: m =1 6=1

Preuve | Proposition 17 du chapitre 4 de [6].

Pour achever ces preliminaires, signalons aussi la version suivante du

Lemme de Krasner. Soient et deux elements de Qp. Soient 1 =; 2; : : :; d les conjugues de sur Qp. On suppose que

v () > v ( i); (2 i d):

Alors appartient au corps Qp ().

Preuve | Voir le Theoreme 2.7.1 de [1].

4. Un lemme de zeros. Nous aurons egalement besoin de generaliser le lemme de zeros utilise dans le cas complexe, cf. [5]. En fait, les arguments developpes au cours de la demonstration de la proposition 1 de [5] contiennent implicitement l'enonce suivant. Lemme 6. Soient a1; a 2; b 1; b 2, des elements d'un corps commutatif K, avec a1 6= 0; a 2 6=
0. Soient K et L des entiers positifs, et soient E1; E2 deux sous-ensembles nis de Z2. Soit enn P 2 K[X; Y] un polyn^ome non nul, de degre partiel K 1 en X et L 1 en Y. Supposons que
r s Card a1 a2; (r; s) 2 E1 L;

et que Card b2 r + b1 s; (r; s) E2 > (K 1) L:

Alors, l'un au moins des nombres

r s P (b2 r + b1 s; a 1 a2); (r; s) 2 E1 + E2;

est non nul.

Preuve| Supposons que tous les nombres P (b2 r + b1 s; a r 1 as 2); (r; s) 2 E1 + E2, sont nuls et eliminons la variable Y entre les polyn^omes translates Pr;s (X; Y) := P (X +b2 r +b1 s; a r 1 as 2 Y) lorsque (r; s) decrit E1. Pour cela, on ecrit P comme un polyn^ome en Y a coecients dans K[X]: X P (X; Y) = Q` (X)Y `; Q` 6= 0; ` 2 L: `2L

Par hypothese, chacun des polyn^omes

X 0 0 0 0 0 r s ` ` 0 0 Pr;s0 (X; Y) = Q` (X + b2 r + b1 s)(a1 a2) Y; (r; s) 2 E1; `2L

00 r 00 00 00 00 s'annule au point (b2 r + b1 s00; a 1 as 2 ) lorsque (r; s) 2 E2. Gr^ace au Lemme 1 de [5], xons un sous-ensemble E1 0 E1, de m^eme cardinal que L, tel que

0 0 ` = det ar 1 as 2 `2L 6= 0; (r 0;s0)2E1 0

et posons 0 0 0 `

(X) = det Q` (X + b2 r + b1 s0): ar 1 as 2
`2L : (r 0;s0)2E1 0

00 r 00 00 00 00 Fixons maintenant un point (u; v) de la forme (b2 r + b1 s00; a 1 as 2) avec (r; s) 2 E2. Regardant les egalites Pr 0;s0 (u; v) = 0; (r 0; s 0

) 2 E1 0, comme un systeme de n =: Card L =
Card E1 0 equations lineaires en les n variables v `; (` 2 L), il est clair que le determinant

(u) de ce systeme lineaire s'annule. D'autre part, si Q` (X) = q` X
k` +, alors (X) = q1 qn X k1 + +kn + est un polyn^ome de degre k1 + + kn n(K 1) L(K 1). D'ou la contradiction lorsque (r 00; s 00 ) decrit E2.

4. Preuve du Theoreme 1. Soient K; L; R 1; R 2; S 1; S 2 des parametres entiers satisfaisant les conditions (1) et (2) du theoreme. On raisonne par l'absurde et on suppose donc que
pt N 1 u

(3) j jp < p e
( 2) :

Rappelons que 1 et 2 se decomposent uniquement sous la forme

mi i = i; (i = 1; 2);

avec des entiers m1; m determines modulo g. On notera que, par denition de g, les nombres m1; m 2; g sont premiers entre eux. Les etapes de la demonstration sont alors paralleles a celles du cas complexe, cf. [4] et [5].

4.1. Construction d'une matrice M. Nous allons extraire une matrice M de la matrice M de format N RS dont les coecients sont les nombres
rb2 + sb1 pt `r pt `s 1 2; k

ou (k; `) (0 k < K; 0 ` < L) designe l'indice de ligne et (r; s) (0 r < R; 0 s < S) designe celui de colonnes. La numerotation choisie des lignes et des colonnes est ici sans importance.

Lemme 7. Fixons des entiers c1 et c2 veriant la condition (1) du Theoreme 1 et notons c = c1 + c2. Alors la matrice extraite M, formee des colonnes de M d'indice (r; s) veriant m1 r + m2 s c modulo g, est de rang maximal, egal au nombre N de ses lignes.

Preuve| L'hypothese (1) signient que les sous-ensembles de Z2

E1 = f(r; s); 0 r < R1; 0 s < S1; m 1 r + m2 s c1 mod g g E2 = f(r; s); 0 r < R2; 0 s < S2; m 1 r + m2 s c2 mod g g

verient les deux conditions n t t o p r p s Card 1 2; ( r; s) 2 E1 L

Card fb2 r + b1 s; ( r; s) 2 E2 g > (K 1)L

requises par le Lemme 6. Remarquons que

E1 + E2 f(r; s); 0 r < R; 0 s < S; m 1 r + m2 s c mod g g :

Une relation lineaire non triviale entre les lignes de la matrice M se traduit alors par l'existence d'un polyn^ome P (X; Y), non nul, de degres partiels en X et Y respectivement majores par K 1 et L 1, et s'annulant aux points

pt r pt s b2 r + b1 s; 1 2; (r; s) 2 E1 + E2;

contrairement a la conclusion du Lemme 6.

4.2. Majoration analytique des mineurs de M. Soit un mineur d'ordre N N extrait de la matrice M. Nous nous proposons d'etablir la majoration suivante de j jp, lorsque j jp est petit.
10

Lemme 8. Supposons que pt v () N + u e

alors pt N K (L 1) N log N v () : 2e log p

Preuve| Apres avoir numerote les lignes et les colonnes de la matrice extraite, ecrivons

rj b2 + sj b1 pt `i rj pt `i sj = det 1 2; : ki 1 i;j N

Comme m1 rj + m2 sj c mod g; (j = 1; : : :; N);

m1 m2 en substituant 1 = 1; 2 = 2, il vient la formule

P cpt ( `i) 0 =;

avec rj b2 + sj b1 pt `i rj pt `i sj 0 = det 1 2 : ki 1 i;j N

Il s'ensuit en particulier que v () = v (0). D'autre part, d'apres (3), puisque

b1 b2 m1 b1 b1 m2 b2 b2 = = 1 2 1 2

est de valuation positive, m1 b1 et m2 b2 sont necessairement dans la m^eme classe modulo

g. Si l'on pose
~ b1 b2 = 1 2 ~ il est alors clair que v () = v (). En d'autres termes, il sut de demontrer le lemme lorsque 1 = 1 et 2 = 2 sont des unites principales. Rappelons que u designe l'entier tel que pu divise exactement pgcd(b1; b 2). Une diculte supplementaire appara^t si u > 0; posons alors

b0 1 b1 b2 1 b0 =; b0 =; = 0 1 u 2 u b2 p p 2

et montrons l'existence d'une racine pt-ieme de l'unite 1 dans Kv, telle que

t b0 p 1 1 b0 2 v () N : 1 1 2 e 2

A cet eet, remarquons que

! p u ~ pt v 1 = v b = v () N + u > + u; 2 e 2 p 1 2

par hypothese; autrement dit

X pt 1 1 v () = v () N + u > + u; e 2 p 1

ou l'indice de sommation decrit l'ensemble des racines pu-iemes de l'unite dans Qp. On utilise alors un argument standard pour montrer que est proche d'une, et d'une seule, de ces racines de l'unite. De facon precise, classons les racines pu-iemes de l'unite de telle sorte que v ( 1) v ( pu):

Par l'inegalite ultrametrique, on a

u v 1 = v ( 1) v (); ( = 2; : : :; p): 1

Il vient donc

X pt 1 1 v ( 1) + v ( 1) N + u > + u: pu =1 e 2 p 1 6=1

D'apres le Lemme 5, la somme ci-dessus est egale a u. Il s'ensuit tout d'abord que v ( 1) > p 1 1, puis que v ( 1) > v ( 2). En eet, en cas d'egalite v ( 1) = v ( 2), et toujours gr^ace a l'inegalite ultrametrique, on aurait

1 2 1 1 = v 1 = v ( 2 1) >; pw (p 1) 1 p 1

ou pw designe l'ordre exact de la racine de l'unite 2 6= 1; d'ou la contradiction. Le Lemme 1 pt de Krasner montre alors que 1 appartient au corps Qp () Kv. Il s'ensuit que 1 = 1. En eet, designant maintenant par pw l'ordre de la racine de l'unite 1, on a

w 1 t p (p 1) e < p (p 1);

puisque l'indice de ramication de l'extension Qp ( 1)=Qp est egal a pw 1 (p 1). Il vient ainsi w t. Posons b1 0 b2 0 0 = 1 1 2 :

pu Comme = 1, le Lemme montre alors que ! pu ~ pu v () = v () = v = v = v () + u = v () + u: 1

De maniere alternative, on notera que l'egalite v () = v (0) + u resulte aussi directement des inegalites ultrametriques ci-dessus. Gr^ace a (3), on a donc bien la minoration annoncee:

p t 1 0 v () = v () u N : e 2

b b0 On peut supposer sans restriction que p ne divise pas b0 2. Notons alors = b1 = b1

0.
2 2 A partir de la relation b0 1 0 b0 1 b0 1 0 b0 2 1 1 (1 1 ) 2 = =; 1 1 pt en remarquant que 1 = 1, on obtient la formule p t `i sj b0 2 pt `i sj b0 1 pt `i sj b0 1 0 2 = 1 1 1; (1 i; j N):

Notons que, pour tout b 2 Zp, l'application a 7! ab := exp p (b log p a) realise un n o homomorphisme de groupe injectif du disque a 2 Qp; v (a 1) > p 1 1 dans lui-m^eme. D'apres le corollaire du Lemme 3, on a

p t 1 pt v i 1 >; (i = 1; 2); e p 1

et d'autre part, p t 1 1 0 v () (N) >; e 2 p 1 comme on vient de le voir. Elevant alors les deux membres de l'egalite ci-dessus a la puissance 1=b0 2, il vient p t `i sj =b2 0 pt `i sj pt `i sj b0 1 0 2 =( 1

) 1
1 pt `i sj 0 =( 1

) (1 + i;j); (1 i; j N);
avec i;j 2 Qp. De plus, comme `i sj =b0 2 2 Zp, on deduit du Lemme 3 que j i;j jp p t

1.
Substituons maintenant les expressions ci-dessus dans le determinant 0. Par multil- inearite du determinant, il vient

(rj b2 + sj b1) ki t 0 = det p `i (rj +sj) (1 + 0 ) 1 i;j ki! 1 i;j N P ki ki (rj + sj) pt `i (rj +sj) 0

(4) = b2 det 1 (1 + i;j)
ki! 1 i;j N P X ki jI j 0 = b2 (0)N I I f1;:::;N g

ou, pour tout sous-ensemble de lignes I, on a note

'i (z1); : : : ;'i (zN) i I @ A

(5) I = det
i;1'i (z1); : : :; i;N'i (zN) i 2 = I avec z ki pt `i z 'i (z) = 1; z j = rj + sj; (1 i; j N): ki! Developpons ensuite le determinant 0 I gr^ace a la formule de Laplace: X

(6)
0 I = J 0 I ;J 0 I; J J f1;:::;N g Card(J)=Card(I)

ou J = 1, et

0 0 I ;J = det'i (zj) i2I; I; J = det i;j'i (zj) i2 = I : j 2J j 2 = J Puisque les zj appartiennent a Zp, on minore trivialement ! Y 1 X 0

(7) v v ki! ( ki);
I; J p 1 i = 2I i = 2 I gr^ace au Lemme 2. Notons

X +1 ( pt

1) k
pt 1 1 ! := logp 1 = ( 1)k : k k =1 Or, par inegalite ultrametrique,

p t 1 pt pt v (!) = v logp 1 = v 1 1 > : e p 1

Les fonctions'i sont donc analytiques dans une boule ouverte centree a l'origine de rayon > 1, et s'y developpent en serie de Taylor: X ( 1) ( k + 1) X z i ki ki 'i (z) = (`i!) z = (`i!) : !ki! ki! ki 2N

Reportons maintenant cette formule dans le determinant d'interpolation 0 I ;J. Pour simplier l'ecriture, posons n = Card I = Card J, et supposons que J = f1; : : :; n g. Par multilinearite du determinant sur les colonnes, il vient alors 0 1 X Y n zj j j 0 @ A j ki I ;J = det (`i!) j =1 j! ki i2I ( 1;:::;n)2Nn 1 j n

(8) j j j ki
X det zi det k `i P P i ( j ki) =!; P 0 1 < P <n 1! n! j ki

cette derniere egalite provenant du fait que les determinants dans le membre de droite de la premiere ligne changent de signe, lorsque l'on permute deux indices de sommation j1 et j2. Remarquons maintenant que le quotient

j det zi Y (zi zj) 1 i<j n

n'est autre que la valeur d'un polyn^ome de Schur evalue en des points zj 2 Zp. D'apres les Lemmes 1 et 2, on a donc 0 1 ! Y n Y 1 n 2 n n log n j @ v det ( zi) v (zi zj)A v!; 2(p 1) log p 1 i<j n =1

et d'autre part 1 + + n v 1! n! : p 1

Il vient donc

1 X n 2 n n log n 0 v (I ;J) min v (!) ( 1 + + n) v (!) ki +; p 1 2(p 1) log p i2I

ou le minimum est pris sur les n-uplets d'entiers ( 1; : : :; n) veriant 0 1 < < n Pn P et j =1 j i2I ki. Comme

pt 1 v (!) >; e p 1

il s'ensuit que ()! 1 n2 n X X n2 n n log n v (0 I ;J ) v (!) max; ki v (!) ki + = p 1 2 2(p 1) log p i2I i2I (!!) n2 n X 1 n2 n X n log n max v (!) ki; ki 2 p 1 2 log p i2I i2I ! pt n2 n X n log n ki : e 2 log p i2I

pt 1 Reportant dans (6), il vient gr^ace a (7) et a la minoration e > p 1 ! p t n 2 n X N n log n 0 v (I) ki e 2 log p i=1 pt n2 n N (K 1) N log N : e 2 2 log p

La formule (4) montre alors que

pt (n2 n) pt N (K 1) N log N v () = v (0) min (N n)v (0) + 0 n N 2e 2e log p

pt 1 n2 n pt N (K 1) N log N min (N n)(N) + e 0 n N 2 2 2e log p pt (N 2

N) pt N (K 1) N log N
=; 2e 2e log p

d'ou s'ensuit le lemme.

4.3. Minoration arithmetique de j jp. Nous commencons par un resultat combinatoire qui joue le r^ole du Lemme 4 de [5] dont nous rappelons ici l'enonce. Lemme 9. Soient K, L, R et S des entiers 1. Posons N = K L et ` = [( 1)=K], (1 N). Pour chaque suite d'entiers (r1; : : :; r N) compris entre 0 et R 1, et telle qu'aucun entier ne soit repete plus de S fois dans la suite, on a l'encadrement
X N M G ` r M + G; =1

ou (L 1)(r1 + + rN) N LR 1 N M =; G = : 2 2 4 12RS

Le resultat suivant coincide avec le Lemme 9 lorsque g = 1.

Lemme 10. Soit K; L; R; S; g des entiers 1, m1; m 2; c, des entiers rationnels. On suppose que les entiers m1; m 2; g sont premiers entre eux. Notons N = K L et ` = [( 1)=K] (1

N). Soit (r1; s 1); : : :; (rN; s N) une suite de N couples d'entiers, deux a deux distincts,
et veriant les conditions

() 0 r R 1; 0 s S 1; m1 r + m2 s c modulo g;

pour tout = 1; : : :; N. On a alors les encadrements

X N M1 G1 ` r M1 + G1; =1 X N M2 G2 ` s M2 + G2 : =1

avec

(L 1)(r1 + + rN) N L (R + g 1) gN L M1 =; G1 =; 2 8 24(S + g 1) (L 1)(s1 + + sN) N L (S + g 1) gN 2 L M2 =; G2 = : 2 8 24(R + g 1)

Preuve | Montrons le premier encadrement; le deuxieme s'en deduisant par permutation de R et S. Notons g 0 = pgcd(m2; g); g 00 = g=g 0 :

En particulier m1 et g 0 sont premiers entre eux. Soit c0 l'entier compris entre 0 et g 0 1 tel que m1 c0 c mod g 0. Les relations m1r + m2s c mod g pour = 1; : : :; N, montrent alors que les r sont congrus a c0 modulo g 0. Ecrivons donc

0 0 0 0 0 R 1 r = c + g r; 0 r R := 0; ( = 1; : : :; N): g

D'autre part, la m^eme congruence m1r + m2s c mod g montre que pour h r xe i, la classe de s modulo g 00 est uniquement determinee. Il y a donc au plus S 0 = S g 00 1 + 1 couples d'entiers (r; s) veriant () pour lesquels la premiere coordonnee r est xee. Le Lemme 9 ci-dessus applique a la suite d'entiers (r1 0; : : :; r N 0 ) nous fournit alors l'encadrement

X N 0 0 0 0 0 M1 G1 ` r M1 + G1; =1

avec (L 1)(r1 0 + + r 0 ) N L (R 0 + 1) N 2 L 0 N 0 M1 =; G1 = 0 : 2 8 24S PN (L 1)N Notant que =1 ` = 2, il s'ensuit que

X N M1 g 0 G0 1 ` r M1 + g 0 G0 1 : =1

Majorant alors trivialement

R + g 0 1 S + g 00 1 0 0 R + 1 0; S 00; g g

il vient N L (R + g 0

1) N
2 Lg 0 0 g G1 00 G1: 8 24(S + g 1)

Rappelons que nous avons deni

! 2=(K K) K Y (R 1)b2 + ( S 1)b1 b = k!; 2 k =1 R + g 1 gN 4G1 S + g 1 gN 4G2 N 1 = =; 2 = = : 2R 6R(S + g 1) N LR 2S 6S (R + g 1) N LS

Lemme 11. Soit un mineur non nul d'ordre maximal N N extrait de M. On a alors la minoration:

DN t t log j jp log N + ( K 1) log b + 1 p LRh( 1) + 2 p LS h ( 2) : 2e

Preuve| Ce lemme correspond a la Proposition 3 de [2] : il s'agit de l'analogue p-adique du Lemme 6 de [5]. On utilise ici la version suivante de l'inegalite de Liouville: pour tout polyn^ome P (X; Y), a coecients entiers, et pour tous nombres algebriques et contenus dans Qp, tels que P (; ) 6= 0, on a la minoration

n o [ Q(; ) : Q] log jP (; )jp log jP j + (deg X P)h() + (deg Y P)h(); ef

ou e et f designent comme precedemment l'indice de ramication et le degre residuel de l'extension de corps Qp (; )=Qp, et ou

jP j = maxfjP (x; y)j; x 2 C; y 2 C; jxj = jy j = 1g

designe la \norme sup" du polyn^ome P. Cette version de l'inegalite de Liouville resulte par exemple du Lemme 3.5 et de l'exercice 2 du chapitre 3 de [8]. Considerons le polyn^ome

X Y N r b + s b PN PN

(i) 2 (i) 1
i=1 ` i r (i) i=1 ` i s (i) P (X; Y) = sg() X Y; ki i=1

ou decrit le groupe symetrique SN, et ou sg() designe la signature de la substitution. pt pt Il est clair que = P ( 1; 2 ). D'autre part, la majoration

! 1 (K 1)N=2 Y N N=2 (R 1)b2 + ( S 1)b1 N=2 1)N=2 jP j N ki! = N b(K; 2 i=1

a ete etablie dans le Lemme 6 de [5]. La preuvese pousuit alors comme dans le cas archimedien. Le Lemme 10 nous fournit maintenant les estimations X M1 G1 `i r (i) M1 + G1;

X M2 G2 `i s (i) M2 + G2;

avec

N L (R + g 1) gN 2 L 1 LRN G1 = = 8 24(S + g 1) 4 N L (S + g 1) gN 2 L 2 LS N G2 = = : 8 24(R + g 1) 4

Designons par V1 (resp. V2) la partie entiere de M1 + G1 (resp. M2 + G2), et par U1 (resp. U2) le plus petit entier M1 G1 (resp. M2 G2). On a alors la formule

! pt pt pt V1 pt V2 ~ 1 1 = P ( 1; 2 ) = 1 2 P pt; pt; 1 2

ou P ~ (X; Y) est un polyn^ome a coecients entiers, dont la norme jP ~ j est egale a jP j, et dont les degres en X et en Y sont respectivement majores par V1 U1 et par V2 U2. Appliquant ~ pt l'inegalite de Liouville ci-dessus au polyn^ome P et sachant que h( i ) = pt h( i), on obtient la minoration

n o ~ pt pt D ~ t t log jP 1; 2 jp log jP j + p (V1 U1)h( 1) + p (V2 U2)h( 2) : e

Puisque j 1 jp = j 2 jp = 1 et que Ui Vi 2Gi pour i = 1; 2, il vient

D t t log j jp log jP j + 2 G1 p h( 1) + 2 G2 p h( 2) : e

On obtient alors le lemme en utilisant la majoration ci-dessus de jP j et en substituant aux Gi leurs valeurs.

4.3. Demonstration du Theoreme 1. Sous reserve de la majoration (3), les Lemmes 8 et 11 fournissent l'encadrement suivant de log j jp : pt log p DN N K (L 1) + N log N log j jp log N + ( K 1) log b 2e 2e
t t + 1 p LRh( 1) + 2 p LS h ( 2) :

Apres multiplication par 2e=N, on aboutit a l'oppose de (2).

5. Mode d'emploi du Theoreme 1. Simplions tout d'abord l'hypothese (2) en la remplacant par une inegalite plus forte. Placons nous maintenant dans le contexte du Theoreme et posons:
0 D D log Ai Dh( i) D =; ai = max; 1; (i = 1; 2): log p log p log p

Soit d'autre part 0 D log b B D log b =; log p

un nombre reel 0 que l'on xera ulterieurement. Comme t 0 et que e D, la condition

(2)0 K (L 1) > 3D log N + ( K 1)B + 1 LRa1 + 2 LS a 2 : implique alors (2).
5.1. Choix des parametres et estimations. Soient k et ` deux constantes > 0. On xe alors
L = [`B] + 2; K = [kgLa1 a2] + 1 hp i h p i R1 = gLa2 =a1 + 1; S1 = gLa1 =a2 + 1 hp i hp i R2 = g (K 1)La2 =a1 + 1; S2 = g (K 1)La1 =a2 + 1 :

Par denition m^eme des quantites R1; S 1; R 2; S 2, on a les minorations

R1 S1 gL

(1)0
R2 S2 > g (K 1)L:

Nous allons maintenant majorer les termes 1 LRa1; 2 LS a 2 et (K 1)B, qui interviennent dans le membre de droite de (2)0. On notera que les estimations obtenues sont tout a fait analogues a celles des Lemmes 7 et 8 de [5], qui coincident essentiellement avec les deux lemmes suivants lorsque g = 1.

Lemme 12. On a la ma joration

1 p 2 p ga1 ga2 1 Ra1 g (K 1)La1 a2 + gLa1 a2 + + 3 3 2 6 1 p 2 p ga2 ga1 2 S a 2 g (K 1)La1 a2 + gLa1 a2 + + : 3 3 2 6

Preuve | Montrons la premiere majoration; la deuxieme s'en deduisant en permutant a1 et a2. On part de la formule

(R + g 1)a1 gK La 1 1 Ra1 = : 2 6(S + g 1)

Comme dans le Lemme de [5], utilisons les estimations p R + g = R1 + g 1 + R2 R1 + g 1 + g (K 1)La2 =a1 p S + g 1 = S1 + g 1 + S2 1 S1 + g 1 + g (K 1)La1 =a2 p p p p gLa2 =a1 R1 < 1 + gLa2 =a1; gLa1 =a2 S1 < 1 + gLa1 =a2; 1 1 1 S1 + g 1 p p : S + g 1 S1 + g 1 + g (K 1)La1 =a2 g (K 1)La1 =a2 g (K 1)La1 =a2

Cette derniere minoration montre que p gK La 1 g (K 1)La1 g (K 1)La1 a2 (S1 + g 1)a2 6(S + g 1) 6(S + g 1) 6 6 p p g (K 1)La1 a2 gLa1 a2 ga2 : 6 6 6

D'autre part, on majore p p (R + g 1)a1 ga1 + gLa1 a2 + g (K 1)La1 a2 : 2 2

Regroupant les diverses estimations, on trouve la majoration annoncee.

Nous pouvons maintenant reformuler la condition (2)0 en une relation numerique 2 simple entre les parametres k; `; B; a 1; a 2. Posons = ` +, de telle sorte que B

`B < L 1 < L `B + 2 = B:

On minore 2 2 K (L 1) > kgLa1 a2 `B > k` gB a1 a2;

tandis que l'on majore

2 (K 1)B kgLa1 a2 B kgBa1 a2 (`B + 2) = k`gB a1 a2 + 2 kgBa1 a2 :

D'autre part, le Lemme 12 nous fournit la majoration

1 p 2 p gLa1 gLa2 2 3=2 1 LRa1 kgL a1 a2 + L ga1 a2 + + 3 3 2 6 1 p 2 p gBa1 gBa2 2 2 3=2 3=2 k gB a1 a2 + B ga1 a2 + + 3 3 2 6 p! 3=2 k2 2 2 2 gB a1 a2 + p +; 3 3 B 3 B

en tenant compte des minorations g 1; a 1 1; a 2 1. Par symetrie, la m^eme majoration vaut pour 2 LS a 2. On majore enn

2 2 2 N = K L kgL a1 a2 + L k gB a1 a2 + B:

Remplacant les termes intervenant dans (2)0 par les diverses estimations ci-dessus et divisant par gB a1 a2, il s'ensuit que la relation

p 3=2 3D log k gB a1 a2 + B 2k

(2)00 k`2 k` k2 + p + +
2; 3 B 3 B 3 B gB a1 a2

ou le membre de droite tend vers 0 quand B tend vers l'inni, implique l'inegalite (2)0. Il nous reste maintenant a comparer B D 0 log b avec b0, comme dans le Lemme 8 de [5]. Rappelons que nous avons pose

0 b1 b2 1 b1 b2 b = + = + D log A2 D log A1 log p a2 a1 ! 2=(K 2 K) K Y 1 (R 1)b2 + ( S 1)b1 b = k! : 2 k =1

Lemme 13. On a la ma joration

0 1 3 log b log b + log log p log k log 2 + + (K); 2 2 ou designe la fonction decroissante de la variable reelle x > 1: p p 1 + x 1 x

(x) = log :
(x 1)

Preuve | Il a ete etabli dans le Lemme 8 de [5] que ! 2=(K 2 K) p K Y 1 3 log (2 (K 1)= e) log K k! exp log(K 1) + + : 2 K 1 6K (K 1) k =1 p log(2 (K 1)= e) log K Negligeant le terme negatif K 1 + 6K (K 1), il vient

(R 1)b2 + ( S 1)b1 b e3=2 2(K 1) p p 1 + K 1 gLa1 a2 b1 b2 3=2 + e 2(K 1) a2 a1 p p 1 + K 1 K b1 b2 3=2 p + e : 2(K 1) k a2 a1

On obtient ainsi p p p 3 1 + K 1 K 0 log b log b + log log p log k log 2 + + log : 2 (K 1)

5.2. Preuve du Theoreme 2. On s'interesse a la valeur asymptotique de la constante c, de telle sorte que seuls les termes de plus haut degre en B sont a considerer. Soit un reel > 1. Fixons B = D log b0. Comme le terme reste du Lemme 13 tend vers 0 quand K tend vers l'inni, il est clair d'apres ce m^eme lemme que D
0 log b B lorsque b0 est susamment grand. La demonstration se scinde en deux alternatives analogues a celles rencontrees dans le cadre archimedien. Supposons tout d'abord que pour toute classe c modulo g, on ait n o Card b2 r + b1 s; 0 r < R2; 0 s < S2; m1 r + m2 s c modulo g = n o Card (r; s); 0 r < R2; 0 s < S2; m1 r + m2 s c modulo g :

Puisque 1; 2 sont multiplicativement independants, on a de m^eme n t t o p r p s Card 1 2; 0 r < R1; 0 s < S1; m1 r + m2 s c modulo g = n o Card (r; s); 0 r < R1; 0 s < S1; m1 r + m2 s c modulo g :

D'apres (1)0, on a alors

X g n o pt r pt s Card 1 2; 0 r < R1; 0 s < S1; m1 r + m2 s c modulo g = R1 S1 gL c=1 X g n o Card b2 r +b1 s; 0 r < R2; 0 s < S2; m1 r +m2 s c modulo g = R2 S2 > g (K 1)L: c=1

Le principe des tiroirs nous fournit alors des entiers c1; c 2 tels que la condition (1) du Theoreme 1 soit veriee. D'autre part, la condition (2)00 se reduit asymptotiquement a l'inegalite 2 p k`2 k` k`2 > 0 3 lorsque B est grand. On choisit alors les parametres k et ` tres proches par valeurs superieures des valeurs limites k = 16 9; ` = 2, pour lesquelles la quantite k`2 est minimale et vaut 64 9. Majorant trivialement u log min fb1; b 2 g= log p, le Theoreme 1 nous fournit la majoration

p c0 pg 4 0 2 v () K L + u 4 D (log b) log A1 log A2 p 1 (p 1)(log p)

pour b0 susamment grand, des lors que la constante c0 est > 64=9. Supposons maintenant qu'il existe une classe c modulo g telle que n o Card b2 r + b1 s; 0 r < R2; 0 s < S2; m1 r + m2 s c modulo g < n o Card (r; s); 0 r < R2; 0 s < S2; m1 r + m2 s c modulo g :

Dans cette situation, nous allons etablir la majoration plus ne

p c g v () gD log 2 + 2 kgBa1 a2 + u D log b log A1 log A2 (log p)

pour b0 susamment grand, lorsque la constante c00 est > 19=3. Le principe des tiroirs montre alors qu'il existe un couple d'entiers (r; s) 6= (0; 0) veriant jr j < R2; jsj < S2; b 2 r + b1 s = 0; m1 r + m2 s 0 modulo g:

Posons 0 r 0 s r =; s =; pgcd(r; s) pgcd(r; s)

de telle sorte que b1 = nr 0; b2 = ns0 :

On ecrit alors Y b 1 b2 nr 0 ns0 r 0 s0 = 1 2 = 1 2 = 1 2 : n =1

Comme n = pgcd(b1; b 2) = n0 pu avec n0 premier a p, le Lemme 5 montre que X v ( 1) = u: n =1 6=1

Procedant comme dans la preuve du Lemme 8, il existe une unique racine n-ieme de l'unite telle que

r 0 s0 v ( 1 2 ) v () u; r 0 s0 r 0 s0 n v ( 1 2 ) > v ( 1 2 ); ( = 1; 6=);

des lors que v () > p 1 1 + u. Le Lemme de Krasner nous montre maintenant que r 0 s 0 m appartient au corps Qp ( 1 2 ) Kv. On peut donc ecrire sous la forme = avec pt = 1, puisque la classe dans U =U 1 de la composante de d'ordre premier a p est v v engendree par les classes de 1 et 2, et que l'ordre de la composante p-primaire de divise pt par l'argument de ramication deja utilise dans la preuve du Lemme 8. Comme 1 r 0 s0 1 2 Uv et que 1 2 est de valuation positive, la reduction modulo Uv entra^ne de plus la congruence d'entiers

m1 r 0 m2 s0 + m modulo g:

Il s'ensuit que m pgcd(r; s) m1 r + m2 s 0 modulo g:

Posons alors g 0 = g=pgcd(m; g). La congruence ci-dessus montre que pgcd(r; s) est divisible par g 0. On obtient ainsi les majorations

0 R2 1 0 S2 1 jr j 0; js j 0 : g g

Appliquons maintenant l'inegalite de Liouville au polyn^ome X Y. Il vient

r s0 [Q(;; ) : Q] R2 S2 log 1 2 log 2 + 0 h( 1) + 0 h( 2) p [Qp ( 1; 2; ) : Qp] g g [ Q( 1; 2; ) : Q] R2 1 S2 1 log 2 + 0 h( 1) + 0 h( 2) : ef g g

D'autre part, m est une racine de l'unite d'ordre exactement g 0. On majore alors

[ Q( 1; 2; ) : Q] [Q( 1; 2) : Q] [Q( m ) : Q] [Q() : Q] ef ef Dg 0 pt 1 (p 1) 0 Dg : e

La majoration annoncee se deduit alors immediatement des estimations

p p 0 D (R2 1)h( 1) kgLa1 a2 kgBa1 a2 p p D 0 (S2 1)h( 2) kgLa1 a2 kgBa1 a2 :

5.3. Preuve du Theoreme 3. Elle consiste a rendre eectives les estimations asymptotiques precedentes. On choisit maintenant
0 0 10 k = 3; ` = 2:6; B = D max log b + log log p + 0 :4; 0; 10 : D

Verions tout d'abord que l'on a bien

0 B D log b:

Puisque B 10, on a L 28, et K 85. Le Lemme 13 nous fournit la minoration requise en majorant trivialement

1 3 log k log 2 + + (85) 0:4: 2 2

Majorant alors 2:8, et minorant B maxf10D 0; 10g; a 1 1; a 2 1, on constate que le membre de droite de (2)00 est

3 log 3 (2:8) 2 100 + 2 :8 10 4 (2:8)3=2 4 2:8 0:6 + p + + 3:2; 3 10 3 10 10 10

tandis que le membre de gauche est 3:4. La relation (2)00 est donc satisfaite pour notre choix de parametres. Dans ces conditions, il a ete etabli dans le paragraphe 5:2 que l'on a la majoration

p 0 p v () max K L; gD log 2 + 2 kgBa1 a2 + u; p 1

le maximum correspondant aux deux alternatives evoquees ci-dessus. Montrons maintenant que n o a2 u max log b0 + log log p; 1 Ba1 a2 : log p

A cet eet, remarquons que

0 b1 b2 b1 log b + log log p = log + log : a2 a1 a2

D'autre part, on a u log b1 = log p puisque pu divise b1. Il sut donc de verier que l'inegalite b1 log b1 a2 max log; 1 a2

vaut pour tout reel b1 1 et a2 1 : lorsque b1 ea2, on a bien log b1 1 + log a2 a2, et lorsque b1 ea2, on a encore log b1 a2 log(b1 =a2), puisque

(log b1)(a2 1) (1 + log a2)(a2 1) a2 log a2 :

Ici, e designe bien s^ur la base du logarithme neperien et non plus l'indice de ramication ! On majore alors

N = K L gB 2 a1 a2 k2 + 23:8gB 2 a1 a2; B

0 B D : 10

Substituant les estimations eectuees, il vient imediatement

24pg 2 v () B a1 a2 : p 1

5.4. Preuve du Theoreme 4. On choisit n o
B = D max log b0 + log log p + 0 :4;; D de telle sorte que B maxf; D 0

g. Notant alors
~ := ` + 2 ` + 2 =; B

il sut de satisfaire l'inequation

2 p 2k 4 ~ 3=2 4 ~ 3 log k ~ 2 2 + ~ 2 ~ 2

(2)000 k` k` k + p + +;
3 3 3

liant les parametres k; `;; pour que la relation (2)00 soit veriee; pourvu que

2 2 log(k` + 4 k` + ` + 4 k + 2) 2;

auquel cas le dernier terme du membre de droite de (2)000 est une fonction decroissante de la variable au point considere. On notera que ces conditions sont satisfaites par les quadruplets k (; ); ` (; );; avec (; ) 2 f4; 6; 8; 10; 15g f5; 10g, ou k (; ) et `(; ) sont determines respectivement par les deux tableaux suivants:

= 4 = 6 = 8 = 10 = 15 = 5 4:3 3:6 3:4 3:0 3:1 = 10 3:9 3:7 3:3 2:9 3:0

= 4 = 6 = 8 = 10 = 15 = 5 3:0 2:8 2:6 2:6 2:3 = 10 3:1 2:7 2:6 2:6 2:3

Comme K K0 := [k [` + 2] + 1], le tableau des minorants K0 s'ecrit alors:

= 4 = 6 = 8 = 10 = 15 = 5 61 65 75 85 114 = 10 55 67 73 82 109

Il s'ensuit que la quantite

1 3 log k (; ) log 2 + + (K0) 2 2

est toujours 0:4. On peut bien s^ur raner l'enonce du theoreme 4 en remplacant la constante 0:4 par la quantite ci-dessus dont voici la liste des valeurs numeriques

= 4 = 6 = 8 = 10 = 15 = 5 0:21 0:30 0:32 0:37 0:34 = 10 0:27 0:28 0:33 0:39 0:36

Le Lemme montre alors que la condition requise B D log b est bien satisfaite par le choix de B eectue. Il nous sut de reprendre les estimations du paragraphe 5.3. Majorons maintenant B B a1 a2 0 D; u Ba1 a2 :

Il vient alors

p 0 p v () max K L; gD log 2 + 2 k gBa ~ 1 a2 + u p 1

(!) p
~ 2 ~ 2 log 2 p ~ B 2 a1 a2 max k + gB a1 a2; gB + 2 k gBa1 a2 + p 1 p 2 c(; ) gB a1 a2; p 1

avec (

p)
~ log 2 2 k ~ 1 ~ 2 c(; ) = max k +; + + :

Substituant alors les valeurs numeriques des parametres k et l, indiquees ci-dessus pour chacun des couples (; ) consideres, on obtient immediatement le tableau du Theoreme

4.
28

BIBLIOGRAPHIE

[1] Y. Amice : Les nombres p-adiques, Presses Universitaires de France (1975). [2] Y. Bugeaud : Minoration eective de formes lineaires en deux logarithmes p-adiques, a para^tre dans les publications de l'IRMA (Strasbourg). [3] Dong Ping Ping : Minoration de combinaisons lineaires de deux logarithmes p-adiques, Annales de la Faculte des Sciences de Toulouse 12 (1991), 177-236. [4] M. Laurent : Linear forms in two logarithms and interpolation determinants, Acta Arithmetica LXVI.2 (1994), 181-199. [5] M. Laurent, M. Mignotte, Y. Nesterenko : Formes lineaires en deux logarithmes et determinants d'interpolation, Journal of Number theory (a para^tre). [6] J.-P. Serre : Corps locaux, Hermann (1968). [7] M. Waldschmidt : Fonctions auxiliaires et fonctionnelles analytiques, J. Analyse Math. 56 (1991), 231-279. [8] M. Waldschmidt : Linear independence of logarithms of algebraic numbers, The Institute of Mathematical Sciences, IMSc. Report 116 (1992). [9] Yu Kun Rui : Linear forms in p-adic logarithms, Acta Arithmetica 53 (1989), 107-189. [10] Yu Kun Rui : Linear forms in p-adic logarithms II, Compositio Math. 74 (1990), 15-113. [11] Yu Kun Rui : Linear forms in p-adic logarithms III, Compositio Math. 91 (1994), 241-276.

Yann BUGEAUD Universite Louis Pasteur Institut de mathematiques 7 rue Rene Descartes 67084 STRASBOURG France

Michel LAURENT Laboratoire de Mathematiques discretes, 163 Avenue de Luminy, Case 930. 13288 MARSEILLE Cedex 9 France

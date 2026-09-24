Journal of Number Theory

MINORATION EFFECTIVE DE LA DISTANCE P -ADIQUE

ENTRE PUISSANCES DE NOMBRES ALG

EBRIQUES.

(cid:19)

par Y. Bugeaud (*) et M. Laurent (**) .

Abstract | We use the new tool of interpolation determinants to get precise lower

bounds for the p-adic distance between two integral powers of algebraic numbers. This

work is the p-adic analogue of the two papers [4] and [5] on which it is based, although

several new speci(cid:12)c p-adic ideas are introduced here.

1. Introduction.

On se propose d'adapter au cadre p-adique les r(cid:19)esultats de [4] et de [5]. Rappelons

qu'il s'agissait alors de minorer la valeur absolue usuelle d'une combinaison lin(cid:19)eaire (cid:18)a

coe(cid:14)cients entiers de deux logarithmes de nombres alg(cid:19)ebriques. A cet e(cid:11)et, on r(cid:19)eexaminait

la construction de Schneider dans le contexte des d(cid:19)eterminants d'interpolation. Une

premi(cid:18)ere traduction p-adique de cette (cid:19)etude a (cid:19)et(cid:19)e entreprise par Y. Bugeaud, cf. [2]. Nous

introduisons dans cet article de nouveaux ingr(cid:19)edients plus sp(cid:19)eci(cid:12)quement p-adiques et

am(cid:19)eliorons ainsi les minorations obtenues dans [2]. Par exemple, pour ce qui concerne

la d(cid:19)ependance en p des r(cid:19)esultats, nous substituons le terme p

(cid:0) 1 (cid:18)a son carr(cid:19)e ; voir le

f

Corollaire 1 ci-dessous pour un (cid:19)enonc(cid:19)e pr(cid:19)ecis. D'autre part, nous divisons essentiellement

les constantes num(cid:19)eriques par un facteur 20. De plus, gr^ace (cid:18)a l'introduction d'un param(cid:18)etre

g , nous pouvons regrouper dans un m^eme (cid:19)enonc(cid:19)e les r(cid:19)esultats du cas g(cid:19)en(cid:19)eral avec ceux

obtenus par Dong Ping Ping pour des unit(cid:19)es principales, cf. [3].

La di(cid:14)cult(cid:19)e principale du cas p-adique r(cid:19)eside dans le fait que les points consid(cid:19)er(cid:19)es

naturellement dans la construction ne sont plus n(cid:19)ecessairement situ(cid:19)es dans le domaine de

convergence p-adique de la s(cid:19)erie exponentielle. On est donc amen(cid:19)e (cid:18)a se placer dans ce

domaine par un arti(cid:12)ce. Pour ce faire, l'argument le plus simple consiste (cid:18)a (cid:19)elever les deux

nombres alg(cid:19)ebriques consid(cid:19)er(cid:19)es (cid:11)

et (cid:11)

(cid:18)a des puissances \su(cid:14)santes". Nous utilisons ici

1

2

une construction plus sophistiqu(cid:19)ee. Comme l'on consid(cid:18)ere des produits de puissances (cid:11)

(cid:11)

,

1

2

r

s

il su(cid:14)t d'imposer une seule relation de congruence (cid:18)a une certaine forme lin(cid:19)eaire en r et s,

(*) Universit(cid:19)e Louis Pasteur, Strasbourg.

(**) Laboratoire de Math(cid:19)ematiques discr(cid:18)etes, CNRS, Marseille.

1

Y. Bugeaud, M. Laurent

au lieu de deux congruences portant respectivement sur chacun des exposants r et s ; d'o(cid:18)u

provient le gain du carr(cid:19)e. Il devient alors n(cid:19)ecessaire de reprendre le lemme de z(cid:19)eros ainsi

que les r(cid:19)esultats combinatoires de [5]. On notera que la construction utilis(cid:19)ee est l'exacte

duale (au sens de M. Waldschmidt, cf. [7] ou le paragraphe XII.2 de [8]) de celle consid(cid:19)er(cid:19)ee

par Yu Kun Rui. Il n'est donc pas (cid:19)etonnant de trouver la m^eme d(cid:19)ependance en p que dans

les travaux de Yu Kun Rui, cf. [9],[10],[11].

Nous introduirons (cid:19)egalement un autre ingr(cid:19)edient tout (cid:18)a fait sp(cid:19)eci(cid:12)que aux d(cid:19)etermi-

nants d'interpolation. Pour ma jorer de tels d(cid:19)eterminants, on peut soit utiliser le principe

du maximum, soit (cid:19)etudier leurs d(cid:19)eveloppements en s(cid:19)erie de Taylor qui font intervenir des

valeurs particuli(cid:18)eres de polyn^omes de Schur. Cette d(cid:19)emarche vaut aussi bien dans le cadre

archim(cid:19)edien que p-adique. Dans le cas archim(cid:19)edien, une (cid:19)evaluation pr(cid:19)ecise semble assez

d(cid:19)elicate (cid:18)a obtenir, et il est plus simple d'utiliser le principe du maximum comme dans [4]

et [5]. Comme les coe(cid:14)cients des polyn^omes de Schur sont des entiers rationnels, donc

contenus dans la boule unit(cid:19)e de Z

, les (cid:19)evaluations p-adiques sont par contre tr(cid:18)es sim-

p

ples (cid:18)a e(cid:11)ectuer, de m^eme que celles de discriminants (voir le Lemme 2 ci-dessous). Nous

obtenons ainsi de bien meilleures ma jorations analytiques que celles d(cid:19)eduites du principe

du maximum. En fait, bien que le rayon de convergence de la s(cid:19)erie exponentielle p-adique

soit (cid:19)egal (cid:18)a p

, on notera que lors de la ma joration de d(cid:19)eterminants d'interpolation

(cid:0)1=(p(cid:0)1)

de fonctions exponentielles-polyn^omes p-adiques, tout se passe au niveau des estimations

comme si ce rayon de convergence se trouvait ^etre (cid:19)egal (cid:18)a 1.

Les auteurs remercient Dong Ping Ping pour ses remarques et suggestions lors de la

v(cid:19)eri(cid:12)cation de cet article.

(cid:19)

2.

Enonc(cid:19)e des r(cid:19)esultats.

Soit p un nombre premier. On d(cid:19)esignera par Q

une cl^oture alg(cid:19)ebrique du corps

p

Q

des nombres p-adiques. Le corps Q

est muni de la valeur absolue ultram(cid:19)etrique

p

p

jxj

= p

, o(cid:18)u v d(cid:19)esigne l'unique prolongement (cid:18)a Q

de la valuation p-adique standard

p

p

(cid:0)v(x)

sur Q

normalis(cid:19)ee par v (p) = 1. Soient (cid:11)

; (cid:11)

deux nombres alg(cid:19)ebriques sur Q, vus comme

p

1

2

(cid:19)el(cid:19)ements du corps Q

. On se propose de minorer la valeur absolue de l'(cid:19)ecart

p

b

b

1

2

(cid:3) = (cid:11)

(cid:0) (cid:11)

;

1

2

o(cid:18)u b

et b

d(cid:19)esignent des entiers rationnels positifs. Comme dans le cas complexe, cf. [4]

1

2

et [5], on notera par h((cid:11)) la hauteur logarithmique absolue d'un nombre alg(cid:19)ebrique (cid:11).

Nos r(cid:19)esultats d(cid:19)ependent, entre autres choses, de certaines quantit(cid:19)es attach(cid:19)ees au corps

K

= Q

((cid:11)

; (cid:11)

). On d(cid:19)esignera notamment par e l'indice de rami(cid:12)cation du groupe de

v

p

1

2

valuation dans l'extension de Q

(cid:18)a K

, par f le degr(cid:19)e r(cid:19)esiduel de cette extension, par

p

v

U

le groupe multiplicatif des unit(cid:19)es de K

(form(cid:19)e des x 2 K

avec v (x) = 0), par U

v

v

v

v

(cid:3)

1

le sous-groupe des unit(cid:19)es principales (celles pour lesquelles v (x (cid:0) 1) > 0), et en(cid:12)n par t

l'entier (cid:21) 0 d(cid:19)etermin(cid:19)e par l'encadrement

t(cid:0)1

t

e

p

(cid:20)

< p

:

p (cid:0) 1

2

Formes lin(cid:19)eaires de logarithmes p-adiques

Posons

[Q((cid:11)

; (cid:11)

) : Q]

1

2

D =

:

f

Nous supposerons dans toute la suite que (cid:11)

et (cid:11)

appartiennent (cid:18)a U

. Soit g le plus

1

2

v

petit entier positif tel que

g

1

(cid:11)

2 U

; (i = 1; 2):

i

v

Fixons dans Q

une racine de l'unit(cid:19)e (cid:16) d'ordre exactement g . Le Lemme 4 ci-dessous

p

montre que (cid:16) appartient en fait au sous-corps K

, que g divise p

(cid:0) 1, et que les nombres

v

f

(cid:11)

et (cid:11)

se d(cid:19)ecomposent uniquement sous la forme

1

2

m

1

i

(cid:11)

= (cid:16)

(cid:18)

; (cid:18)

2 U

; (i = 1; 2);

i

i

i

v

avec des entiers m

; m

d(cid:19)etermin(cid:19)es modulo g . Notre r(cid:19)esultat principal s'(cid:19)enonce ainsi.

1

2

Th(cid:19)eor(cid:18)eme 1. Soient K un entier (cid:21) 3, L un entier (cid:21) 2, R

, R

, S

, S

des entiers > 0.

1

2

1

2

Notons

R = R

+ R

(cid:0) 1; S = S

+ S

(cid:0) 1; N = K L;

1

2

1

2

R + g (cid:0) 1

gN

S + g (cid:0) 1

gN

(cid:13)

=

(cid:0)

;

(cid:13)

=

(cid:0)

:

1

2

2R

6R(S + g (cid:0) 1)

2S

6S (R + g (cid:0) 1)

Pour tout couple d'entiers positifs (b

; b

), d(cid:19)esignons par p

la plus grande puissance de p

1

2

u

divisant simultan(cid:19)ement b

et b

. On notera

1

2

(R (cid:0) 1)b

+ (S (cid:0) 1)b

2

1

b =

k !

:

!

2

(cid:0)2=(K

(cid:0)K )

K(cid:0)1

Y

2

k=1

Supposons qu'il existe deux classes c

et c

d'entiers modulo g , telles que :

1

2

n

o

t

t

p

r

p

s

Card

(cid:11)

(cid:11)

; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c

modulo g

(cid:21) L;

1

2

1

1

1

2

1

(1)

n

o

Card

rb

+ sb

; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c

modulo g

> (K (cid:0) 1)L:

2

1

2

2

1

2

2

On supposera aussi que

K (L (cid:0) 1)p

log p (cid:0) (D + 2e) log N (cid:0) D(K (cid:0) 1) log b

t

(2)

Alors

t

t

(cid:0) (cid:13)

p

DLRh((cid:11)

) (cid:0) (cid:13)

p

DLS h((cid:11)

) > 0:

1

1

2

2

t

p

1

p

1

(cid:0)

(K L (cid:0)

) (cid:0) u

(cid:0)

(K L (cid:0)

) (cid:0) u

j(cid:3)j

(cid:21) p

(cid:21) p

:

e

2

p

p (cid:0) 1

2

3

Y. Bugeaud, M. Laurent

Voici quelques corollaires simples du Th(cid:19)eor(cid:18)eme 1. Soient A

> 1; A

> 1 deux nombres

1

2

r(cid:19)eels, tels que

(cid:26)

(cid:27)

log p

log A

(cid:21) max

h((cid:11)

);

; (i = 1; 2):

i

i

D

Comme dans le cas archim(cid:19)edien, notons alors

0

b

b

1

2

b

=

+

:

D log A

D log A

2

1

Commen(cid:24)cons par un r(cid:19)esultat asymptotique (c'est (cid:18)a dire valable lorsque b

ou b

est

1

2

su(cid:14)samment grand) qui, bien que sans utilit(cid:19)e pratique, nous indique le meilleur r(cid:19)esultat

num(cid:19)erique qui puisse ^etre d(cid:19)eduit du Th(cid:19)eor(cid:18)eme 1.

Th(cid:19)eor(cid:18)eme 2. Supposons que (cid:11)

; (cid:11)

soient multiplicativement ind(cid:19)ependants. Pour tout

1

2

r(cid:19)eel c >

, il existe alors un r(cid:19)eel e(cid:11)ectivement calculable b(c; p), tel que

64

9

0

d(cid:18)es que b

(cid:21) b(c; p).

v ((cid:3)) (cid:20)

D

(log b

)

log A

log A

;

1

2

(p (cid:0) 1)(log p)

4

cpg

4

0

2

La fonction b(c; p) est bien s^ur e(cid:11)ectivement calculable comme dans le cas archim(cid:19)edien.

Voici quelques exemples de r(cid:19)esultats totalement explicites.

Th(cid:19)eor(cid:18)eme 3. Supposons que (cid:11)

; (cid:11)

soient multiplicativement ind(cid:19)ependants. On a la

1

2

ma joration

24pg

10 log p

4

0

(cid:18)

(cid:26)

(cid:27)(cid:19)

2

v ((cid:3)) (cid:20)

D

max

log b

+ log log p + 0:4;

; 10

log A

log A

:

1

2

(p (cid:0) 1)(log p)

D

4

Ma jorant g (cid:20) p

(cid:0) 1, il vient imm(cid:19)ediatement le

f

Corollaire 1. Avec les hypoth(cid:18)eses et notations du Th(cid:19)eor(cid:18)eme 3, on a

f

(cid:18)

(cid:26)

(cid:27)(cid:19)

2

24p(p

(cid:0) 1)

10 log p

4

0

v ((cid:3)) (cid:20)

D

max

log b

+ log log p + 0:4;

; 10

log A

log A

:

1

2

(p (cid:0) 1)(log p)

D

4

Consid(cid:19)erons maintenant dans le cas particulier o(cid:18)u g = 1, sp(cid:19)ecialement (cid:19)etudi(cid:19)e par

Dong Ping Ping, cf. [3]. On obtient imm(cid:19)ediatement le

4

Formes lin(cid:19)eaires de logarithmes p-adiques

Corollaire 2. Avec les hypoth(cid:18)eses et notations du Th(cid:19)eor(cid:18)eme 3, supposons de plus que

(cid:11)

et (cid:11)

appartiennent (cid:18)a U

. Alors

1

2

v

1

24p

10 log p

4

0

(cid:18)

(cid:26)

(cid:27)(cid:19)

2

v ((cid:3)) (cid:20)

D

max

log b

+ log log p + 0:4;

; 10

log A

log A

1

2

(p (cid:0) 1)(log p)

D

4

(cid:18)

(cid:26)

(cid:27)(cid:19)

10 log p

2

4

0

(cid:20) 208D

max

log b

+ log log p + 0:4;

; 10

log A

log A

:

1

2

D

Le nombre 10 apparait deux fois dans les formules ci-dessus comme coe(cid:14)cient

des termes log p=D et 1 respectivement. Si nous d(cid:19)esignons plus g(cid:19)en(cid:19)eralement ces deux

coe(cid:14)cients par (cid:22) et (cid:23) , il est possible de choisir arbitrairement leurs deux valeurs, en

rempla(cid:24)cant le facteur num(cid:19)erique 24 par une fonction c((cid:22); (cid:23) ) ad(cid:19)equate. Le Th(cid:19)eor(cid:18)eme 4 ci-

dessous fournit une table de valeurs de cette fonction c. Le lecteur int(cid:19)eress(cid:19)e par d'autres

valeurs des param(cid:18)etres (cid:22) et (cid:23) , trouvera dans le paragraphe 5.4 une description de la

m(cid:19)ethode de calcul employ(cid:19)ee.

Th(cid:19)eor(cid:18)eme 4. Pour tout couple ((cid:22); (cid:23) ) appartenant au produit f4; 6; 8; 10; 15g (cid:2) f5; 10g,

d(cid:19)e(cid:12)nissons c((cid:22); (cid:23) ) par le tableau

(cid:22) = 4 (cid:22) = 6 (cid:22) = 8 (cid:22) = 10 (cid:22) = 15

(cid:23) = 5

53:8

36:1

28:1

24

18:6

(cid:23) = 10

51:7

34:8

27:3

23:2

18

Supposons que (cid:11)

; (cid:11)

soient multiplicativement ind(cid:19)ependants. On a alors la ma joration

1

2

v ((cid:3)) (cid:20) c((cid:22); (cid:23) )

D

max

log b

+ log log p + 0:4;

; (cid:23)

log A

log A

1

2

(p (cid:0) 1)(log p)

D

4

pg

(cid:22) log p

4

0

(cid:18)

(cid:26)

(cid:27)(cid:19)

2

pour tout ((cid:22); (cid:23) ) 2 f4; 6; 8; 10; 15g (cid:2) f5; 10g.

Remarque. Dans certaines applications, on ne dispose pas de la valeur exacte de D ;

toutefois les r(cid:19)esultats ci-dessus subsistent g(cid:19)en(cid:19)eralement en rempla(cid:24)cant D par un ma jorant.

3. Pr(cid:19)eliminaires d'analyse p-adique.

Les lemmes techniques contenus dans ce paragraphe nous serviront (cid:18)a ma jorer (cid:12)nement

la valeur absolue p-adique de d(cid:19)eterminants d'interpolation de fonctions exponentielles-

polyn^omes.

Lemme 1. Pour tout entier n positif, on a l'estimation

n

log(1 + n)

n

(cid:0)

(cid:20) v (n!) (cid:20)

:

p (cid:0) 1

log p

p (cid:0) 1

5

Y. Bugeaud, M. Laurent

Preuve | On sait (cf. [1] Lemme 3.5.6) que si

n = c

+ (cid:1) (cid:1) (cid:1) + c

p

; 0 (cid:20) c

(cid:20) p (cid:0) 1; 0 (cid:20) j (cid:20) k ;

0

k

j

k

d(cid:19)esigne l'(cid:19)ecriture de l'entier n dans la base p, on a l'(cid:19)egalit(cid:19)e

v (n!) =

:

n (cid:0) c

(cid:0) (cid:1) (cid:1) (cid:1) (cid:0) c

0

k

p (cid:0) 1

Il s'agit donc de montrer que

c

+ (cid:1) (cid:1) (cid:1) + c

(cid:20)

log

1 + c

+ (cid:1) (cid:1) (cid:1) + c

p

:

0

k

0

k

log p

p (cid:0) 1

(cid:0)

(cid:1)

k

Si l'on (cid:12)xe c

+ : : : + c

, on constate imm(cid:19)ediatement que le minimum de c

+ (cid:1) (cid:1) (cid:1) + c

p

0

k

0

k

k

est atteint pour un (k + 1)-uplet d'entiers (c

) de la forme

j

(c

; : : : ; c

) = (p (cid:0) 1; : : : ; p (cid:0) 1; c; 0; : : : ; 0):

0

k

Il su(cid:14)t donc de v(cid:19)eri(cid:12)er que pour tout j (cid:21) 0; 0 (cid:20) c (cid:20) p (cid:0) 1, on a

j (p (cid:0) 1) + c (cid:20)

log

1 + p

(cid:0) 1 + cp

=

log

(c + 1)p

;

p (cid:0) 1

p (cid:0) 1

(cid:0)

(cid:1)

(cid:0)

(cid:1)

j

j

j

log p

log p

autrement dit que

c

p (cid:0) 1

(cid:20)

; 0 (cid:20) c (cid:20) p (cid:0) 1;

log(1 + c)

log p

cette derni(cid:18)ere in(cid:19)egalit(cid:19)e exprimant simplement la croissance de la fonction x 7!

x

log(1+x)

pour x (cid:21) 0.

On d(cid:19)eduit imm(cid:19)ediatement du Lemme 1 le

Corollaire. Pour tout entier positif n, on a la minoration

!

n(cid:0)1

Y

2

n

(cid:0) n

n log n

v

(cid:23) !

(cid:21)

(cid:0)

:

(cid:23)=1

2(p (cid:0) 1)

log p

Lemme 2. Soient z

; : : : ; z

des (cid:19)el(cid:19)ements de Z

, on a la minoration

1

n

p

0

1

Y

Y

!

n(cid:0)1

@

A

v

(z

(cid:0) z

)

(cid:21) v

(cid:23) !

:

i

j

1(cid:20)i<j(cid:20)n

(cid:23)=1

Preuve | D'apr(cid:18)es la formule de Vandermonde

Y

(cid:16)

(cid:17)

j(cid:0)1

(z

(cid:0) z

) = det

z

;

j

i

i

1(cid:20)i<j(cid:20)n

6

Formes lin(cid:19)eaires de logarithmes p-adiques

on a

Y

(z

(cid:0) z

)

j

i

!

j(cid:0)1

z

i

(cid:18)(cid:18)

(cid:19)(cid:19)

z

i

= det

= det

;

(j (cid:0) 1)!

j (cid:0) 1

1(cid:20)i<j(cid:20)n

n(cid:0)1

Y

(cid:23) !

(cid:23)=1

par multilin(cid:19)earit(cid:19)e du d(cid:19)eterminant. Or, pour tout (cid:19)el(cid:19)ement z 2 Z

, le coe(cid:14)cient binomial

p

(cid:0)

(cid:1)

z

z(z(cid:0)1)(cid:1)(cid:1)(cid:1)(z(cid:0)k+1)

=

appartient (cid:18)a Z

, puisqu'il en est ainsi sur le sous-ensemble dense des

k

k!

p

entiers rationnels.

Lemme 3. Soit (cid:18) un (cid:19)el(cid:19)ement de Q

tel que v ((cid:18) (cid:0) 1) > 0. Alors

p

p

1

v ((cid:18)

(cid:0) 1) = pv ((cid:18) (cid:0) 1)

si

v ((cid:18) (cid:0) 1) <

;

p

v ((cid:18)

(cid:0) 1) = v ((cid:18) (cid:0) 1) + 1

si

v ((cid:18) (cid:0) 1) >

;

p (cid:0) 1

p (cid:0) 1

1

p

p

1

1

v ((cid:18)

(cid:0) 1) (cid:21)

=

+ 1

si

v ((cid:18) (cid:0) 1) =

:

p (cid:0) 1

p (cid:0) 1

p (cid:0) 1

Preuve | La formule du bin^ome (cid:19)ecrite sous la forme

p

p

j

x

(cid:0) 1 = (x (cid:0) 1)

+

(x (cid:0) 1)

p(cid:0)1

X

(cid:18)

(cid:19)

p

p (cid:0) 1

j

j (cid:0) 1

j=1

montre que

p

v ((cid:18)

(cid:0) 1) (cid:21) min fpv ((cid:18) (cid:0) 1); 1 + v ((cid:18) (cid:0) 1)g :

Les deux termes du minimum deviennent (cid:19)egaux pour la valeur critique v ((cid:18) (cid:0) 1) =

. La

p(cid:0)1

1

transformation x 7! x

multiplie donc par p la valuation v (x (cid:0) 1) en de(cid:24)c(cid:18)a de cette valeur

p

critique, et a joute 1 au del(cid:18)a, d'o(cid:18)u le r(cid:19)esultat.

La s(cid:19)erie exponentielle p-adique est convergente dans le disque ouvert centr(cid:19)e (cid:18)a l'origine

de rayon p

. Le corollaire suivant, dans lequel on utilise les notations du paragraphe

(cid:0)1=(p(cid:0)1)

2, nous permettra de nous amener dans cette boule par (cid:19)el(cid:19)evation (cid:18)a la puissance p

.

t

Corollaire. Soit (cid:18) une unit(cid:19)e principale dans K

. Alors

v

(cid:16)

(cid:17)

t

t

p

p

1

v

(cid:18)

(cid:0) 1

(cid:21)

>

:

e

p (cid:0) 1

Preuve | On rappelle que t d(cid:19)esigne le plus grand entier h tel que

(cid:20)

. On montre

h(cid:0)1

p

1

(cid:16)

(cid:17)

h

p

h

p

e

p(cid:0)1

par r(cid:19)ecurrence sur h = 0; : : : ; t que v

(cid:18)

(cid:0) 1

(cid:21)

. L'assertion est triviale pour h = 0

e

et le Lemme 3 permet de passer de h (cid:18)a h + 1.

7

Y. Bugeaud, M. Laurent

Remarque. L'argument ci-dessus est d^u (cid:18)a Yu Kun Rui. On notera qu'il doit utiliser des

puissances p

-i(cid:18)emes avec h = t + 1 ou h = t, selon que l'(cid:19)ecart

(cid:0)

, (cid:18)a priori compris

e

p(cid:0)1

h

t

p

1

entre 0 et 1, se trouve ^etre proche de l'origine ou non. Gr^ace (cid:18)a une analyse p-adique plus

pr(cid:19)ecise, sp(cid:19)eci(cid:12)que (cid:18)a la consid(cid:19)eration de d(cid:19)eterminants d'interpolation, nous pourrons nous

restreindre (cid:18)a l'exposant minimal h = t ; c'est essentiellement de l(cid:18)a que provient le gain

(cid:18)

(cid:19)

4

1

d'un facteur

2 +

dans les constantes.

p (cid:0) 1

Nous devrons utiliser quelques propri(cid:19)et(cid:19)es classiques des corps cyclotomiques pour

lesquelles le lecteur pourra consulter les ouvrages [1] et [6].

Lemme 4. Le groupe quotient U

=U

est cyclique de cardinal p

(cid:0) 1, canoniquement

v

v

1

f

isomorphe au groupe multiplicatif des (cid:19)el(cid:19)ements non nuls du corps r(cid:19)esiduel de K

. De plus,

v

chaque classe contient une unique racine (p

(cid:0) 1)-i(cid:18)eme de l'unit(cid:19)e.

f

Preuve | Proposition 8 du chapitre 2 de [6].

Lemme 5. Soit (cid:24) une racine de l'unit(cid:19)e dans Q

d'ordre exact p

. L'extension de corps

u

p

u(cid:0)1

Q

((cid:24) )=Q

est totalement rami(cid:12)(cid:19)ee de degr(cid:19)e p

(p (cid:0) 1). Pour tout entier naturel m de la

p

p

forme m = m

p

, avec m

premier (cid:18)a p, on a la formule

0

u

0

X

m

(cid:16)

=1

(cid:16) 6=1

v ((cid:16) (cid:0) 1) = u:

Preuve | Proposition 17 du chapitre 4 de [6].

Pour achever ces pr(cid:19)eliminaires, signalons aussi la version suivante du

Lemme de Krasner. Soient (cid:24) et (cid:27) deux (cid:19)el(cid:19)ements de Q

. Soient (cid:24)

= (cid:24) ; (cid:24)

; : : : ; (cid:24)

les

p

1

2

d

conjugu(cid:19)es de (cid:24) sur Q

. On suppose que

p

v ((cid:27) (cid:0) (cid:24) ) > v ((cid:27) (cid:0) (cid:24)

);

(2 (cid:20) i (cid:20) d):

i

Alors (cid:24) appartient au corps Q

((cid:27) ).

p

Preuve | Voir le Th(cid:19)eor(cid:18)eme 2.7.1 de [1].

4. Un lemme de z(cid:19)eros.

Nous aurons (cid:19)egalement besoin de g(cid:19)en(cid:19)eraliser le lemme de z(cid:19)eros utilis(cid:19)e dans le cas

complexe, cf. [5]. En fait, les arguments d(cid:19)evelopp(cid:19)es au cours de la d(cid:19)emonstration de la

proposition 1 de [5] contiennent implicitement l'(cid:19)enonc(cid:19)e suivant.

Lemme 6. Soient a

; a

; b

; b

, des (cid:19)el(cid:19)ements d'un corps commutatif K, avec a

6= 0; a

6=

1

2

1

2

1

2

0. Soient K et L des entiers positifs, et soient E

; E

deux sous-ensembles (cid:12)nis de Z

. Soit

1

2

2

en(cid:12)n P 2 K[X; Y ] un polyn^ome non nul, de degr(cid:19)e partiel (cid:20) K (cid:0) 1 en X et (cid:20) L (cid:0) 1 en Y .

Supposons que

(cid:8)

(cid:9)

r

s

Card

a

a

; (r; s) 2 E

(cid:21) L;

1

2

1

8

Formes lin(cid:19)eaires de logarithmes p-adiques

et que

(cid:8)

(cid:9)

Card

b

r + b

s ; (r; s) 2 E

> (K (cid:0) 1) L:

2

1

2

Alors, l'un au moins des nombres

P (b

r + b

s; a

a

);

(r; s) 2 E

+ E

;

2

1

1

2

1

2

r

s

est non nul.

Preuve| Supposons que tous les nombres P (b

r + b

s; a

a

); (r; s) 2 E

+ E

, sont nuls et

2

1

1

2

1

2

r

s

(cid:19)eliminons la variable Y entre les polyn^omes translat(cid:19)es P

(X; Y ) := P (X +b

r+b

s; a

a

Y )

r;s

2

1

1

2

r

s

lorsque (r; s) d(cid:19)ecrit E

. Pour cela, on (cid:19)ecrit P comme un polyn^ome en Y (cid:18)a coe(cid:14)cients dans

1

K[X ]:

P (X; Y ) =

Q

(X )Y

; Q

6= 0 ; ` 2 L:

`

`

X

`

`2L

Par hypoth(cid:18)ese, chacun des polyn^omes

P

(X; Y ) =

Q

(X + b

r

+ b

s

)(a

a

)

Y

; (r

; s

) 2 E

;

0

0

r

;s

`

2

1

1

1

2

X

0

0

0

0

r

s

`

`

0

0

`2L

s'annule au point (b

r

+ b

s

; a

a

) lorsque (r

; s

) 2 E

. Gr^ace au Lemme 1 de [5],

2

1

2

1

2

00

00

r

s

00

00

00

00

(cid:12)xons un sous-ensemble E

(cid:18) E

, de m^eme cardinal que L, tel que

1

1

0

(cid:16)

(cid:17)

(cid:0)

(cid:1)

0

0

`

r

s

(cid:14) = det

a

a

6= 0;

1

2

`2L

0

0

0

(r

;s

)2E

1

et posons

(cid:16)

(cid:17)

0

0

r

s

(cid:0)

(cid:1)

0

0

`

(cid:1)(X ) = det

Q

(X + b

r

+ b

s

):

a

a

:

`

2

1

1

2

`2L

0

0

0

(r

;s

)2E

1

00

00

Fixons maintenant un point (u; v ) de la forme (b

r

+ b

s

; a

a

) avec (r

; s

) 2 E

.

2

1

2

1

2

00

00

r

s

00

00

Regardant les (cid:19)egalit(cid:19)es P

(u; v ) = 0 ; (r

; s

) 2 E

, comme un syst(cid:18)eme de n =: Card L =

0

0

r

;s

1

0

0

0

Card E

(cid:19)equations lin(cid:19)eaires en les n variables v

; (` 2 L), il est clair que le d(cid:19)eterminant

1

0

`

(cid:1)(u) de ce syst(cid:18)eme lin(cid:19)eaire s'annule. D'autre part, si Q

(X ) = q

X

+ (cid:1) (cid:1) (cid:1), alors (cid:1)(X ) =

`

`

k

`

q

(cid:1) (cid:1) (cid:1) q

(cid:14)X

+ (cid:1) (cid:1) (cid:1) est un polyn^ome de degr(cid:19)e k

+ (cid:1) (cid:1) (cid:1) + k

(cid:20) n(K (cid:0) 1) (cid:20) L(K (cid:0) 1).

1

n

1

n

k

+(cid:1)(cid:1)(cid:1)+k

1

n

D'o(cid:18)u la contradiction lorsque (r

; s

) d(cid:19)ecrit E

.

2

00

00

4. Preuve du Th(cid:19)eor(cid:18)eme 1.

Soient K; L; R

; R

; S

; S

des param(cid:18)etres entiers satisfaisant les conditions (1) et (2)

1

2

1

2

du th(cid:19)eor(cid:18)eme. On raisonne par l'absurde et on suppose donc que

(3)

j(cid:3)j

< p

:

p

t

p

1

(cid:0)

N (cid:0)

(cid:0)u

(

)

e

2

Rappelons que (cid:11)

et (cid:11)

se d(cid:19)ecomposent uniquement sous la forme

1

2

9

Y. Bugeaud, M. Laurent

(cid:11)

= (cid:16)

(cid:18)

; (i = 1; 2);

i

i

m

i

avec des entiers m

; m

d(cid:19)etermin(cid:19)es modulo g . On notera que, par d(cid:19)e(cid:12)nition de g , les

1

2

nombres m

; m

; g sont premiers entre eux.

1

2

Les (cid:19)etapes de la d(cid:19)emonstration sont alors parall(cid:18)eles (cid:18)a celles du cas complexe, cf. [4]

et [5].

4.1. Construction d'une matrice M.

Nous allons extraire une matrice M de la matrice M de format N (cid:2) RS dont les

coe(cid:14)cients sont les nombres

(cid:18)

(cid:19)

rb

+ sb

t

t

2

1

p

`r

p

`s

(cid:11)

(cid:11)

;

1

2

k

o(cid:18)u (k ; `) (0 (cid:20) k < K; 0 (cid:20) ` < L) d(cid:19)esigne l'indice de ligne et (r; s) (0 (cid:20) r < R; 0 (cid:20) s < S )

d(cid:19)esigne celui de colonnes. La num(cid:19)erotation choisie des lignes et des colonnes est ici sans

importance.

Lemme 7. Fixons des entiers c

et c

v(cid:19)eri(cid:12)ant la condition (1) du Th(cid:19)eor(cid:18)eme 1 et notons

1

2

c = c

+ c

. Alors la matrice extraite M, form(cid:19)ee des colonnes de M d'indice (r; s) v(cid:19)eri(cid:12)ant

1

2

m

r + m

s (cid:17) c modulo g , est de rang maximal, (cid:19)egal au nombre N de ses lignes.

1

2

Preuve| L'hypoth(cid:18)ese (1) signi(cid:12)ent que les sous-ensembles de Z

2

E

= f(r; s); 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c

mod gg

1

1

1

1

2

1

E

= f(r; s); 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c

mod gg

2

2

2

1

2

2

v(cid:19)eri(cid:12)ent les deux conditions

n

o

t

t

p

r

p

s

Card

(cid:11)

(cid:11)

; (r; s) 2 E

(cid:21) L

1

2

1

Card fb

r + b

s; (r; s) 2 E

g > (K (cid:0) 1)L

2

1

2

requises par le Lemme 6. Remarquons que

E

+ E

(cid:18) f(r; s); 0 (cid:20) r < R; 0 (cid:20) s < S; m

r + m

s (cid:17) c mod gg :

1

2

1

2

Une relation lin(cid:19)eaire non triviale entre les lignes de la matrice M se traduit alors par

l'existence d'un polyn^ome P (X; Y ), non nul, de degr(cid:19)es partiels en X et Y respectivement

ma jor(cid:19)es par K (cid:0) 1 et L (cid:0) 1, et s'annulant aux points

(cid:16)

(cid:17)

t

t

p

r

p

s

b

r + b

s; (cid:11)

(cid:11)

; (r; s) 2 E

+ E

;

2

1

1

2

1

2

contrairement (cid:18)a la conclusion du Lemme 6.

4.2. Ma joration analytique des mineurs de M.

Soit (cid:1) un mineur d'ordre N (cid:2) N extrait de la matrice M. Nous nous proposons

d'(cid:19)etablir la ma joration suivante de j(cid:1)j

, lorsque j(cid:3)j

est petit.

p

p

10

Formes lin(cid:19)eaires de logarithmes p-adiques

Lemme 8. Supposons que

(cid:18)

(cid:19)

t

p

1

v ((cid:3)) (cid:21)

N (cid:0)

+ u

e

2

alors

t

p

N K (L (cid:0) 1)

N log N

v ((cid:1)) (cid:21)

(cid:0)

:

2e

log p

Preuve| Apr(cid:18)es avoir num(cid:19)erot(cid:19)e les lignes et les colonnes de la matrice extraite, (cid:19)ecrivons

(cid:18)(cid:18)

(cid:19)

(cid:19)

(cid:1) = det

(cid:11)

(cid:11)

;

:

1

2

r

b

+ s

b

t

t

j

2

j

1

p

`

r

p

`

s

i

j

i

j

k

i

1(cid:20)i;j(cid:20)N

Comme

m

r

+ m

s

(cid:17) c mod g ; (j = 1; : : : ; N );

1

j

2

j

en substituant (cid:11)

= (cid:16)

(cid:18)

; (cid:11)

= (cid:16)

(cid:18)

, il vient la formule

1

1

2

2

m

m

1

2

P

t

cp

(

`

)

0

i

(cid:1) = (cid:16)

(cid:1)

;

avec

(cid:18)(cid:18)

(cid:19)

(cid:19)

0

p

`

r

p

`

s

i

j

i

j

r

b

+ s

b

j

2

j

1

t

t

(cid:1)

= det

(cid:18)

(cid:18)

:

1

2

k

i

0

1(cid:20)i;j(cid:20)N

Il s'ensuit en particulier que v ((cid:1)) = v ((cid:1)

). D'autre part, d'apr(cid:18)es (3), puisque

b

b

m

b

b

m

b

b

1

2

1

1

1

2

2

2

(cid:3) = (cid:11)

(cid:0) (cid:11)

= (cid:16)

(cid:18)

(cid:0) (cid:16)

(cid:18)

1

2

1

2

est de valuation positive, m

b

et m

b

sont n(cid:19)ecessairement dans la m^eme classe modulo

1

1

2

2

g . Si l'on pose

~

b

b

1

2

(cid:3) = (cid:18)

(cid:0) (cid:18)

1

2

il est alors clair que v ((cid:3)) = v (

(cid:3)). En d'autres termes, il su(cid:14)t de d(cid:19)emontrer le lemme

~

lorsque (cid:11)

= (cid:18)

et (cid:11)

= (cid:18)

sont des unit(cid:19)es principales.

1

1

2

2

Rappelons que u d(cid:19)esigne l'entier tel que p

divise exactement pgcd(b

; b

). Une

1

2

u

di(cid:14)cult(cid:19)e suppl(cid:19)ementaire appara^(cid:16)t si u > 0 ; posons alors

0

0

1

b

b

(cid:18)

1

2

b

=

; b

=

; (cid:27) =

1

2

u

u

p

p

0

b

2

(cid:18)

2

0

b

1

et montrons l'existence d'une racine p

-i(cid:18)eme de l'unit(cid:19)e (cid:24)

dans K

, telle que

1

v

t

0

0

b

b

1

2

(cid:18)

(cid:19)

t

p

1

v ((cid:18)

(cid:0) (cid:24)

(cid:18)

) (cid:21)

N (cid:0)

:

1

2

1

e

2

11

A cet e(cid:11)et, remarquons que

Y. Bugeaud, M. Laurent

(cid:16)

(cid:17)

~

t

u

p

(cid:3)

p

1

1

!

(cid:18)

(cid:19)

v

(cid:27)

(cid:0) 1

= v

= v ((cid:3)) (cid:21)

N (cid:0)

+ u >

+ u;

b

2

(cid:18)

2

e

2

p (cid:0) 1

par hypoth(cid:18)ese ; autrement dit

X

t

(cid:18)

(cid:19)

p

1

1

v ((cid:27) (cid:0) (cid:24) ) = v ((cid:3)) (cid:21)

N (cid:0)

+ u >

+ u;

(cid:24)

e

2

p (cid:0) 1

o(cid:18)u l'indice de sommation (cid:24) d(cid:19)ecrit l'ensemble des racines p

-i(cid:18)emes de l'unit(cid:19)e dans Q

. On

p

u

utilise alors un argument standard pour montrer que (cid:27) est proche d'une, et d'une seule,

de ces racines de l'unit(cid:19)e. De fa(cid:24)con pr(cid:19)ecise, classons les racines p

-i(cid:18)emes de l'unit(cid:19)e de telle

u

sorte que

v ((cid:27) (cid:0) (cid:24)

) (cid:21) (cid:1) (cid:1) (cid:1) (cid:21) v ((cid:27) (cid:0) (cid:24)

):

u

1

p

Par l'in(cid:19)egalit(cid:19)e ultram(cid:19)etrique, on a

(cid:18)

(cid:19)

(cid:24)

(cid:23)

v

(cid:0) 1

= v ((cid:24)

(cid:0) (cid:24)

) (cid:21) v ((cid:27) (cid:0) (cid:24)

) ;

((cid:23) = 2; : : : ; p

):

(cid:23)

1

(cid:23)

u

(cid:24)

1

Il vient donc

X

t

(cid:18)

(cid:19)

p

1

1

v ((cid:27) (cid:0) (cid:24)

) +

v ((cid:24) (cid:0) 1) (cid:21)

N (cid:0)

+ u >

+ u:

1

e

2

p (cid:0) 1

u

p

(cid:24)

=1

(cid:24)6=1

D'apr(cid:18)es le Lemme 5, la somme ci-dessus est (cid:19)egale (cid:18)a u. Il s'ensuit tout d'abord que

v ((cid:27)(cid:0)(cid:24)

) >

, puis que v ((cid:27)(cid:0)(cid:24)

) > v ((cid:27)(cid:0)(cid:24)

). En e(cid:11)et, en cas d'(cid:19)egalit(cid:19)e v ((cid:27)(cid:0)(cid:24)

) = v ((cid:27)(cid:0)(cid:24)

),

1

1

2

1

2

p(cid:0)1

1

et toujours gr^ace (cid:18)a l'in(cid:19)egalit(cid:19)e ultram(cid:19)etrique, on aurait

(cid:18)

(cid:19)

1

(cid:24)

1

2

w(cid:0)1

p

(p (cid:0) 1)

(cid:24)

p (cid:0) 1

1

= v

(cid:0) 1

= v ((cid:24)

(cid:0) (cid:24)

) >

;

2

1

w

(cid:24)

2

o(cid:18)u p

d(cid:19)esigne l'ordre exact de la racine de l'unit(cid:19)e

6= 1 ; d'o(cid:18)u la contradiction. Le Lemme

(cid:24)

1

t

p

de Krasner montre alors que (cid:24)

appartient au corps Q

((cid:27) ) (cid:18) K

. Il s'ensuit que (cid:24)

= 1.

1

p

v

1

En e(cid:11)et, d(cid:19)esignant maintenant par p

l'ordre de la racine de l'unit(cid:19)e (cid:24)

, on a

1

w

w(cid:0)1

t

p

(p (cid:0) 1) (cid:20) e < p

(p (cid:0) 1);

puisque l'indice de rami(cid:12)cation de l'extension Q

((cid:24)

)=Q

est (cid:19)egal (cid:18)a p

(p (cid:0) 1). Il vient

p

1

p

w(cid:0)1

ainsi w (cid:20) t. Posons

0

1

2

b

b

0

0

(cid:3)

= (cid:18)

(cid:0) (cid:24)

(cid:18)

:

1

2

1

12

Formes lin(cid:19)eaires de logarithmes p-adiques

u

p

Comme (cid:24)

= 1, le Lemme 3 montre alors que

1

(cid:16)

(cid:17)

~

u

p

(cid:18)

(cid:19)

u

p

(cid:27)

!

0

v ((cid:3)) = v (

(cid:3)) = v

(cid:27)

(cid:0) 1

= v

(cid:0) 1

= v ((cid:27) (cid:0) (cid:24)

) + u = v ((cid:3)

) + u:

1

De mani(cid:18)ere alternative, on notera que l'(cid:19)egalit(cid:19)e v ((cid:3)) = v ((cid:3)

) + u r(cid:19)esulte aussi directement

des in(cid:19)egalit(cid:19)es ultram(cid:19)etriques ci-dessus. Gr^ace (cid:18)a (3), on a donc bien la minoration annonc(cid:19)ee:

(cid:24)

1

0

0

v ((cid:3)

) = v ((cid:3)) (cid:0) u (cid:21)

N (cid:0)

:

e

2

(cid:18)

(cid:19)

t

p

1

On peut supposer sans restriction que p ne divise pas b

. Notons alors (cid:12) =

=

.

2

b

b

2

2

0

0

b

1

1

0

b

A partir de la relation

0

0

0

b

b

(cid:0)b

1

0

1

1

0

0

b

2

(cid:18)

(cid:0) (cid:3)

(cid:18)

(1 (cid:0) (cid:18)

(cid:3)

)

1

1

1

(cid:18)

=

=

;

2

(cid:24)

1

(cid:24)

1

en remarquant que (cid:24)

= 1, on obtient la formule

1

t

p

0

t

0

t

0

(cid:16)

(cid:17)

t

p

`

s

i

j

b

p

`

s

b

p

`

s

(cid:0)b

2

1

i

j

i

j

1

0

(cid:18)

= (cid:18)

1 (cid:0) (cid:18)

(cid:3)

;

(1 (cid:20) i; j (cid:20) N ):

2

1

1

Notons que, pour tout b 2 Z

,

l'application a 7! a

:= exp

(b log

a) r(cid:19)ealise un

p

p

p

n

o

b

homomorphisme de groupe injectif du disque

a 2 Q

; v (a (cid:0) 1) >

dans lui-m^eme.

p

p(cid:0)1

1

D'apr(cid:18)es le corollaire du Lemme 3, on a

(cid:16)

(cid:17)

t

t

p

p

1

v

(cid:18)

(cid:0) 1

(cid:21)

>

;

(i = 1; 2);

i

e

p (cid:0) 1

et d'autre part,

t

0

p

1

1

v ((cid:3)

) (cid:21)

(N (cid:0)

) >

;

e

2

p (cid:0) 1

comme on vient de le voir. Elevant alors les deux membres de l'(cid:19)egalit(cid:19)e ci-dessus (cid:18)a la

puissance 1=b

, il vient

2

0

t

0

t

p

`

s

=b

i

j

2

p

`

s

(cid:0)b

i

j

p

(cid:12) `

s

0

i

j

1

(cid:16)

(cid:17)

t

0

(cid:18)

=((cid:18)

)

1 (cid:0) (cid:18)

(cid:3)

2

1

1

t

p

(cid:12) `

s

0

i

j

=((cid:18)

)

(1 + (cid:27)

(cid:3)

);

(1 (cid:20) i; j (cid:20) N );

1

i;j

avec (cid:27)

2 Q

. De plus, comme `

s

=b

2 Z

, on d(cid:19)eduit du Lemme 3 que j(cid:27)

j

(cid:20) p

(cid:20) 1.

i;j

i

j

p

i;j

p

p

2

0

(cid:0)t

Substituons maintenant les expressions ci-dessus dans le d(cid:19)eterminant (cid:1)

. Par multil-

0

in(cid:19)earit(cid:19)e du d(cid:19)eterminant, il vient

(cid:18)

(cid:19)

0

0

i

j

j

(r

b

+ s

b

)

j

2

j

1

p

`

(r

+s

(cid:12) )

k

i

t

(cid:1)

= det

(cid:18)

(1 + (cid:27)

(cid:3)

)

1

i;j

k

!

i

1(cid:20)i;j(cid:20)N

P

(cid:18)

(cid:19)

k

i

(r

+ s

(cid:12) )

j

j

p

`

(r

+s

(cid:12) )

i

j

j

0

k

i

t

(4)

i;j

2

1

= b

(cid:2) det

(cid:18)

(1 + (cid:27)

(cid:3)

)

k

!

i

1(cid:20)i;j(cid:20)N

P

k

i

X

= b

(cid:2)

((cid:3)

)

(cid:1)

2

I

0

N (cid:0)jI j

0

I(cid:18)f1;:::;N g

13

Y. Bugeaud, M. Laurent

o(cid:18)u, pour tout sous-ensemble de lignes I , on a not(cid:19)e

0

1

(cid:9)

'

(z

)

; : : : ;

'

(z

)

i 2 I

i

1

i

N

(5)

(cid:1)

= det

I

(cid:9)

0

@

A

(cid:27)

'

(z

)

; : : : ; (cid:27)

'

(z

)

i =2 I

i;1

i

1

i;N

i

N

avec

k

i

z

t

p

`

z

i

D(cid:19)eveloppons ensuite le d(cid:19)eterminant (cid:1)

gr^ace (cid:18)a la formule de Laplace:

'

(z ) =

(cid:18)

; z

= r

+ (cid:12) s

;

(1 (cid:20) i; j (cid:20) N ):

i

j

j

j

1

k

!

i

0

I

X

(6)

(cid:1)

=

(cid:15)

(cid:1)

(cid:1)

I

I ;J

J

I ;J

0

0

0

J(cid:18)f1;:::;N g

Card(J )=Card(I )

o(cid:18)u (cid:15)

= (cid:6)1, et

J

(cid:16)

(cid:17)

(cid:16)

(cid:17)

0

0

(cid:1)

= det

'

(z

)

; (cid:1)

= det

(cid:27)

'

(z

)

:

I ;J

i

j

i;j

i

j

i2I

i =2I

I ;J

j2J

j =2J

Puisque les z

appartiennent (cid:18)a Z

, on minore trivialement

j

p

(7)

v

(cid:1)

(cid:21) (cid:0)v

k

!

(cid:21) (cid:0)

(

k

);

i

i

I ;J

p (cid:0) 1

i =2I

i =2I

(cid:16)

(cid:17)

0

Y

X

1

!

gr^ace au Lemme 2. Notons

(cid:16)

(cid:17)

+1

X

t

p

t

p

k

k(cid:0)1

1

((cid:18)

(cid:0) 1)

! := log

(cid:18)

=

((cid:0)1)

:

p

1

k=1

k

Or, par in(cid:19)egalit(cid:19)e ultram(cid:19)etrique,

(cid:16)

(cid:17)

(cid:16)

(cid:17)

t

t

t

p

1

p

p

v (! ) = v

log

(cid:18)

= v

(cid:18)

(cid:0) 1

(cid:21)

>

:

p

1

1

e

p (cid:0) 1

Les fonctions '

sont donc analytiques dans une boule ouverte centr(cid:19)ee (cid:18)a l'origine de rayon

i

> 1, et s'y d(cid:19)eveloppent en s(cid:19)erie de Taylor:

X

X

(cid:23)

(cid:23) ((cid:23) (cid:0) 1) (cid:1) (cid:1) (cid:1) ((cid:23) (cid:0) k

+ 1)

(cid:23)

z

i

(cid:23)(cid:0)k

(cid:23)

(cid:23)(cid:0)k

i

i

(cid:18)

(cid:19)

'

(z ) =

(`

! )

z

=

(`

! )

:

i

i

i

(cid:23)(cid:21)k

i

(cid:23)2N

(cid:23) !k

!

k

(cid:23) !

i

i

Reportons maintenant cette formule dans le d(cid:19)eterminant d'interpolation (cid:1)

. Pour

I ;J

0

simpli(cid:12)er l'(cid:19)ecriture, posons n = Card I = Card J , et supposons que J = f1; : : : ; ng.

Par multilin(cid:19)earit(cid:19)e du d(cid:19)eterminant sur les colonnes, il vient alors

0

(cid:23)

(cid:0)k

j

i

@

A

(cid:1)

=

det

(`

! )

I ;J

i

X

Y

z

j

(cid:23)

j

0

1

n

j

(cid:23)

(cid:18)(cid:18)

(cid:19)

(cid:19)

((cid:23)

;:::;(cid:23)

)2N

1(cid:20)j(cid:20)n

1

n

n

j=1

(cid:23)

!

k

i2I

j

i

(cid:18)(cid:18)

(cid:19)

(cid:19)

(8)

(cid:0)

(cid:1)

(cid:23)

j

(cid:23)

j

(cid:23)

(cid:0)k

j

i

X

i

i

P

P

det

z

(cid:2) det

`

k

i

(

(cid:23)

(cid:0)

k

)

j

i

=

!

;

0(cid:20)(cid:23)

<(cid:1)(cid:1)(cid:1)<(cid:23)

1

n

P

P

(cid:23)

(cid:21)

k

j

i

(cid:23)

! (cid:2) (cid:1) (cid:1) (cid:1) (cid:2) (cid:23)

!

1

n

14

Formes lin(cid:19)eaires de logarithmes p-adiques

cette derni(cid:18)ere (cid:19)egalit(cid:19)e provenant du fait que les d(cid:19)eterminants dans le membre de droite de

la premi(cid:18)ere ligne changent de signe, lorsque l'on permute deux indices de sommation (cid:23)

j

1

et (cid:23)

. Remarquons maintenant que le quotient

j

2

(cid:0)

(cid:1)

(cid:23)

j

det

z

i

Y

(z

(cid:0) z

)

i

j

1(cid:20)i<j(cid:20)n

n'est autre que la valeur d'un polyn^ome de Schur (cid:19)evalu(cid:19)e en des points z

2 Z

. D'apr(cid:18)es les

j

p

Lemmes 1 et 2, on a donc

(cid:16)

(cid:17)

(cid:23)

j

0

1

Y

Y

n

(cid:0) n

n log n

!

n(cid:0)1

2

v

det (z

)

(cid:21) v

(z

(cid:0) z

)

(cid:21) v

(cid:23) !

(cid:21)

(cid:0)

;

@

A

i

i

j

1(cid:20)i<j(cid:20)n

(cid:23)=1

2(p (cid:0) 1)

log p

et d'autre part

Il vient donc

(cid:16)

(cid:17)

(cid:23)

+ (cid:1) (cid:1) (cid:1) + (cid:23)

1

n

v

(cid:23)

! (cid:2) (cid:1) (cid:1) (cid:1) (cid:2) (cid:23)

!

(cid:20)

:

1

n

p (cid:0) 1

0

1

n

(cid:0) n

n log n

(cid:26)

(cid:27)

(cid:16)

(cid:17)

(cid:16)

(cid:17)

X

2

v ((cid:1)

) (cid:21) min

v (! ) (cid:0)

((cid:23)

+ (cid:1) (cid:1) (cid:1) + (cid:23)

)

(cid:0) v (! )

k

+

(cid:0)

;

I ;J

1

n

i

p (cid:0) 1

2(p (cid:0) 1)

log p

i2I

o(cid:18)u le minimum est pris sur les n-uplets d'entiers ((cid:23)

; : : : ; (cid:23)

) v(cid:19)eri(cid:12)ant 0 (cid:20) (cid:23)

< (cid:1) (cid:1) (cid:1) < (cid:23)

1

n

1

n

P

P

n

et

(cid:23)

(cid:21)

k

. Comme

j=1

i2I

j

i

t

p

1

v (! ) (cid:21)

>

;

e

p (cid:0) 1

il s'ensuit que

(cid:18)

(cid:19)

(

)

!

0

1

n

(cid:0) n

n

(cid:0) n

n log n

2

2

X

X

v ((cid:1)

) (cid:21)

v (! ) (cid:0)

max

;

k

(cid:0) v (! )

k

+

(cid:0)

=

I ;J

i

i

p (cid:0) 1

2

2(p (cid:0) 1)

log p

(

!

!)

i2I

i2I

2

2

X

X

n

(cid:0) n

1

n

(cid:0) n

n log n

max

v (! )

(cid:0)

k

;

(cid:0)

k

(cid:0)

i

i

2

p (cid:0) 1

2

log p

i2I

i2I

!

t

2

X

p

n

(cid:0) n

n log n

(cid:21)

(cid:0)

k

(cid:0)

:

i

e

2

log p

i2I

Reportant dans (6), il vient gr^ace (cid:18)a (7) et (cid:18)a la minoration

>

e

p(cid:0)1

t

p

1

t

2

N

X

!

0

p

n

(cid:0) n

n log n

v ((cid:1)

) (cid:21)

(cid:0)

k

(cid:0)

I

i

e

2

log p

i=1

(cid:18)

(cid:19)

t

2

p

n

(cid:0) n

N (K (cid:0) 1)

N log N

(cid:21)

(cid:0)

(cid:0)

:

e

2

2

log p

15

La formule (4) montre alors que

Y. Bugeaud, M. Laurent

v ((cid:1)) = v ((cid:1)

) (cid:21) min

(N (cid:0) n)v ((cid:3)

) +

(cid:0)

(cid:0)

0

0

p

(n

(cid:0) n)

p

N (K (cid:0) 1)

N log N

(cid:26)

(cid:27)

t

2

t

0(cid:20)n(cid:20)N

2e

2e

log p

t

2

t

(cid:26)

(cid:27)

p

1

n

(cid:0) n

p

N (K (cid:0) 1)

N log N

(cid:21)

min

(N (cid:0) n)(N (cid:0)

) +

(cid:0)

(cid:0)

e

0(cid:20)n(cid:20)N

2

2

2e

log p

t

2

t

p

(N

(cid:0) N )

p

N (K (cid:0) 1)

N log N

=

(cid:0)

(cid:0)

;

2e

2e

log p

d'o(cid:18)u s'ensuit le lemme.

4.3. Minoration arithm(cid:19)etique de j(cid:1)j

.

p

Nous commen(cid:24)cons par un r(cid:19)esultat combinatoire qui joue le r^ole du Lemme 4 de [5]

dont nous rappelons ici l'(cid:19)enonc(cid:19)e.

Lemme 9. Soient K , L, R et S des entiers (cid:21) 1. Posons N = K L et `

= [((cid:23) (cid:0) 1)=K ],

(cid:23)

(1 (cid:20) (cid:23) (cid:20) N ). Pour chaque suite d'entiers (r

; : : : ; r

) compris entre 0 et R (cid:0) 1, et telle

1

N

qu'aucun entier ne soit r(cid:19)ep(cid:19)et(cid:19)e plus de S fois dans la suite, on a l'encadrement

N

X

M (cid:0) G (cid:20)

`

r

(cid:20) M + G;

(cid:23)

(cid:23)

(cid:23)=1

o(cid:18)u

(cid:18)

(cid:19)

(L (cid:0) 1)(r

+ (cid:1) (cid:1) (cid:1) + r

)

N LR

1

N

1

N

M =

; G =

(cid:0)

:

2

2

4

12RS

Le r(cid:19)esultat suivant coincide avec le Lemme 9 lorsque g = 1.

Lemme 10. Soit K; L; R; S; g des entiers (cid:21) 1, m

; m

; c, des entiers rationnels. On suppose

1

2

que les entiers m

; m

; g sont premiers entre eux. Notons N = K L et `

= [((cid:23) (cid:0) 1)=K ] (1 (cid:20)

1

2

(cid:23)

(cid:23) (cid:20) N ). Soit (r

; s

); : : : ; (r

; s

) une suite de N couples d'entiers, deux (cid:18)a deux distincts,

1

1

N

N

et v(cid:19)eri(cid:12)ant les conditions

((cid:3))

0 (cid:20) r

(cid:20) R (cid:0) 1 ; 0 (cid:20) s

(cid:20) S (cid:0) 1 ; m

r

+ m

s

(cid:17) c modulo g ;

(cid:23)

(cid:23)

1

(cid:23)

2

(cid:23)

pour tout (cid:23) = 1; : : : ; N . On a alors les encadrements

N

X

M

(cid:0) G

(cid:20)

`

r

(cid:20) M

+ G

;

1

1

(cid:23)

(cid:23)

1

1

(cid:23)=1

N

X

M

(cid:0) G

(cid:20)

`

s

(cid:20) M

+ G

:

2

2

(cid:23)

(cid:23)

2

2

(cid:23)=1

16

Formes lin(cid:19)eaires de logarithmes p-adiques

avec

(L (cid:0) 1)(r

+ (cid:1) (cid:1) (cid:1) + r

)

N L(R + g (cid:0) 1)

gN

L

1

N

2

M

=

; G

=

(cid:0)

;

1

1

2

8

24(S + g (cid:0) 1)

(L (cid:0) 1)(s

+ (cid:1) (cid:1) (cid:1) + s

)

N L(S + g (cid:0) 1)

gN

L

1

N

2

M

=

; G

=

(cid:0)

:

2

2

2

8

24(R + g (cid:0) 1)

Preuve | Montrons le premier encadrement ; le deuxi(cid:18)eme s'en d(cid:19)eduisant par permutation

de R et S . Notons

0

00

0

g

= pgcd(m

; g ); g

= g=g

:

2

En particulier m

et g

sont premiers entre eux. Soit c

l'entier compris entre 0 et g

(cid:0) 1 tel

0

0

0

1

0

0

que m

c

(cid:17) c mod g

. Les relations m

r

+ m

s

(cid:17) c mod g pour (cid:23) = 1; : : : ; N , montrent

1

1

(cid:23)

2

(cid:23)

alors que les r

sont congrus (cid:18)a c

modulo g

. Ecrivons donc

(cid:23)

0

0

0

0

0

0

0

r

= c

+ g

r

; 0 (cid:20) r

(cid:20) R

:=

; ((cid:23) = 1; : : : ; N ):

(cid:23)

(cid:23)

(cid:23)

0

g

(cid:20)

(cid:21)

R (cid:0) 1

D'autre part, la m^eme congruence m

r + m

s (cid:17) c mod g montre que pour r (cid:12)x(cid:19)e , la classe

1

2

h

i

de s modulo g

est uniquement d(cid:19)etermin(cid:19)ee. Il y a donc au plus S

=

+ 1 couples

00

0

S(cid:0)1

00

g

d'entiers (r; s) v(cid:19)eri(cid:12)ant ((cid:3)) pour lesquels la premi(cid:18)ere coordonn(cid:19)ee r est (cid:12)x(cid:19)ee. Le Lemme 9

ci-dessus appliqu(cid:19)e (cid:18)a la suite d'entiers (r

; : : : ; r

) nous fournit alors l'encadrement

0

0

1

N

N

X

0

0

0

0

0

M

(cid:0) G

(cid:20)

`

r

(cid:20) M

+ G

;

1

1

(cid:23)

1

1

(cid:23)

(cid:23)=1

avec

0

1

N

0

(L (cid:0) 1)(r

+ (cid:1) (cid:1) (cid:1) + r

)

N L(R

+ 1)

N

L

0

0

0

2

M

=

; G

=

(cid:0)

:

1

1

0

2

8

24S

Notant que

`

=

, il s'ensuit que

(cid:23)=1

2

(cid:23)

P

N

(L(cid:0)1)N

N

X

0

0

0

0

M

(cid:0) g

G

(cid:20)

`

r

(cid:20) M

+ g

G

:

1

(cid:23)

(cid:23)

1

1

1

(cid:23)=1

Ma jorant alors trivialement

0

0

R + g

(cid:0) 1

S + g

(cid:0) 1

0

00

R

+ 1 (cid:20)

; S

(cid:20)

;

0

00

g

g

il vient

0

0

N L(R + g

(cid:0) 1)

N

Lg

0

2

g

G

(cid:20)

(cid:0)

(cid:20) G

:

1

00

1

8

24(S + g

(cid:0) 1)

17

Y. Bugeaud, M. Laurent

Rappelons que nous avons d(cid:19)e(cid:12)ni

(R (cid:0) 1)b

+ (S (cid:0) 1)b

2

1

b =

k !

;

!

(cid:0)2=(K

(cid:0)K )

2

K(cid:0)1

Y

2

k=1

R + g (cid:0) 1

gN

4G

S + g (cid:0) 1

gN

4G

N

1

2

(cid:13)

=

(cid:0)

=

;

(cid:13)

=

(cid:0)

=

:

1

2

2R

6R(S + g (cid:0) 1)

N LR

2S

6S (R + g (cid:0) 1)

N LS

Lemme 11. Soit (cid:1) un mineur non nul d'ordre maximal N (cid:2) N extrait de M. On a alors

la minoration:

log j(cid:1)j

(cid:21) (cid:0)

log N + (K (cid:0) 1) log b + (cid:13)

p

LRh((cid:11)

) + (cid:13)

p

LS h((cid:11)

)

:

p

1

1

2

2

(cid:16)

(cid:17)

DN

t

t

2e

Preuve| Ce lemme correspond (cid:18)a la Proposition 3 de [2] : il s'agit de l'analogue p-adique

du Lemme 6 de [5]. On utilise ici la version suivante de l'in(cid:19)egalit(cid:19)e de Liouville: pour tout

polyn^ome P (X; Y ), (cid:18)a coe(cid:14)cients entiers, et pour tous nombres alg(cid:19)ebriques (cid:24) et (cid:16) contenus

dans Q

, tels que P ((cid:24) ; (cid:16) ) 6= 0, on a la minoration

p

log jP ((cid:24) ; (cid:16) )j

(cid:21) (cid:0)

log jP j + (deg

P )h((cid:24) ) + (deg

P )h((cid:16) )

;

p

X

Y

ef

[Q((cid:24) ; (cid:16) ) : Q]

n

o

o(cid:18)u e et f d(cid:19)esignent comme pr(cid:19)ec(cid:19)edemment l'indice de rami(cid:12)cation et le degr(cid:19)e r(cid:19)esiduel de

l'extension de corps Q

((cid:24) ; (cid:16) )=Q

, et o(cid:18)u

p

p

jP j = maxfjP (x; y )j; x 2 C; y 2 C; jxj = jy j = 1g

d(cid:19)esigne la \norme sup" du polyn^ome P . Cette version de l'in(cid:19)egalit(cid:19)e de Liouville r(cid:19)esulte

par exemple du Lemme 3.5 et de l'exercice 2 du chapitre 3 de [8].

Consid(cid:19)erons le polyn^ome

P (X; Y ) =

sg((cid:27) )

X

Y

;

r

b

+ s

b

(cid:27)(i)

(cid:27)(i)

2

1

`

r

`

s

i

(cid:27)(i)

i

(cid:27)(i)

i=1

i=1

X

Y

N

N

N

(cid:18)

(cid:19)

P

P

(cid:27)

i=1

k

i

o(cid:18)u (cid:27) d(cid:19)ecrit le groupe sym(cid:19)etrique S

, et o(cid:18)u sg((cid:27) ) d(cid:19)esigne la signature de la substitution (cid:27) .

Il est clair que (cid:1) = P ((cid:11)

; (cid:11)

). D'autre part, la ma joration

1

2

t

t

p

p

N

(cid:18)

(cid:19)

(K(cid:0)1)N=2

N

Y

!

(cid:0)1

jP j (cid:20) N

k

!

= N

b

;

N=2

N=2

(K(cid:0)1)N=2

(R (cid:0) 1)b

+ (S (cid:0) 1)b

2

1

2

i

i=1

a (cid:19)et(cid:19)e (cid:19)etablie dans le Lemme 6 de [5]. La preuvese pousuit alors comme dans le cas

archim(cid:19)edien. Le Lemme 10 nous fournit maintenant les estimations

X

M

(cid:0) G

(cid:20)

`

r

(cid:20) M

+ G

;

1

1

i

1

1

(cid:27)(i)

18

Formes lin(cid:19)eaires de logarithmes p-adiques

X

M

(cid:0) G

(cid:20)

`

s

(cid:20) M

+ G

;

2

2

i

2

2

(cid:27)(i)

avec

N L(R + g (cid:0) 1)

gN

L

(cid:13)

LRN

1

2

G

=

(cid:0)

=

1

8

24(S + g (cid:0) 1)

4

N L(S + g (cid:0) 1)

gN

L

(cid:13)

LSN

2

2

G

=

(cid:0)

=

:

2

8

24(R + g (cid:0) 1)

4

D(cid:19)esignons par V

(resp. V

) la partie enti(cid:18)ere de M

+ G

(resp. M

+ G

), et par U

1

2

1

1

2

2

1

(resp. U

) le plus petit entier (cid:21) M

(cid:0) G

(resp. M

(cid:0) G

). On a alors la formule

2

1

1

2

2

(cid:1) = P ((cid:11)

; (cid:11)

) = (cid:11)

(cid:11)

P

;

;

t

t

t

t

1

1

p

p

p

V

p

V

1

2

~

1

2

1

2

t

t

p

p

(cid:11)

(cid:11)

1

2

!

~

~

o(cid:18)u

P (X; Y ) est un polyn^ome (cid:18)a coe(cid:14)cients entiers, dont la norme j

P j est (cid:19)egale (cid:18)a jP j, et dont

les degr(cid:19)es en X et en Y sont respectivement ma jor(cid:19)es par V

(cid:0) U

et par V

(cid:0) U

. Appliquant

1

1

2

2

l'in(cid:19)egalit(cid:19)e de Liouville ci-dessus au polyn^ome

P et sachant que h((cid:11)

) = p

h((cid:11)

), on obtient

i

i

~

t

p

t

la minoration

(cid:16)

(cid:17)

n

o

~

~

t

t

t

t

p

p

D

log j

P

(cid:11)

; (cid:11)

j

(cid:21) (cid:0)

log j

P j + p

(V

(cid:0) U

)h((cid:11)

) + p

(V

(cid:0) U

)h((cid:11)

)

:

p

1

1

1

2

2

2

1

2

e

Puisque j(cid:11)

j

= j(cid:11)

j

= 1 et que U

(cid:0) V

(cid:20) 2G

pour i = 1; 2, il vient

1

p

2

p

i

i

i

log j(cid:1)j

(cid:21) (cid:0)

log jP j + 2G

p

h((cid:11)

) + 2G

p

h((cid:11)

)

:

p

1

1

2

2

D

(cid:8)

(cid:9)

t

t

e

On obtient alors le lemme en utilisant la ma joration ci-dessus de jP j et en substituant aux

G

leurs valeurs.

i

4.3. D(cid:19)emonstration du Th(cid:19)eor(cid:18)eme 1.

Sous r(cid:19)eserve de la ma joration (3), les Lemmes 8 et 11 fournissent l'encadrement suivant

de log j(cid:1)j

:

p

t

(cid:16)

p

log p

DN

(cid:0)

N K (L (cid:0) 1) + N log N (cid:21) log j(cid:1)j

(cid:21) (cid:0)

log N + (K (cid:0) 1) log b

p

2e

2e

t

t

+(cid:13)

p

LRh((cid:11)

) + (cid:13)

p

LS h((cid:11)

)

:

1

1

2

2

(cid:17)

Apr(cid:18)es multiplication par 2e=N , on aboutit (cid:18)a l'oppos(cid:19)e de (2).

19

Y. Bugeaud, M. Laurent

5. Mode d'emploi du Th(cid:19)eor(cid:18)eme 1.

Simpli(cid:12)ons tout d'abord l'hypoth(cid:18)ese (2) en la rempla(cid:24)cant par une in(cid:19)egalit(cid:19)e plus forte.

Pla(cid:24)cons nous maintenant dans le contexte du Th(cid:19)eor(cid:18)eme 2 et posons:

0

D

D log A

Dh((cid:11)

)

i

i

D

=

;

a

=

(cid:21) max

; 1

; (i = 1; 2):

i

log p

log p

log p

(cid:26)

(cid:27)

Soit d'autre part

0

D log b

B (cid:21) D

log b =

;

log p

un nombre r(cid:19)eel (cid:21) 0 que l'on (cid:12)xera ult(cid:19)erieurement. Comme t (cid:21) 0 et que e (cid:20) D, la condition

0

0

(2)

K (L (cid:0) 1) > 3D

log N + (K (cid:0) 1)B + (cid:13)

LRa

+ (cid:13)

LS a

:

1

1

2

2

implique alors (2).

5.1. Choix des param(cid:18)etres et estimations.

Soient k et ` deux constantes > 0. On (cid:12)xe alors

L = [`B ] + 2; K = [kgLa

a

] + 1

1

2

h

i

h

i

p

p

R

=

gLa

=a

+ 1; S

=

gLa

=a

+ 1

1

2

1

1

1

2

h

i

h

i

p

p

R

=

g (K (cid:0) 1)La

=a

+ 1; S

=

g (K (cid:0) 1)La

=a

+ 1:

2

2

1

2

1

2

Par d(cid:19)e(cid:12)nition m^eme des quantit(cid:19)es R

; S

; R

; S

, on a les minorations

1

1

2

2

0

(1)

R

S

(cid:21) gL

1

1

R

S

> g (K (cid:0) 1)L:

2

2

Nous allons maintenant ma jorer les termes (cid:13)

LRa

; (cid:13)

LS a

et (K (cid:0) 1)B , qui interviennent

1

1

2

2

dans le membre de droite de (2)

. On notera que les estimations obtenues sont tout (cid:18)a fait

0

analogues (cid:18)a celles des Lemmes 7 et 8 de [5], qui coincident essentiellement avec les deux

lemmes suivants lorsque g = 1.

Lemme 12. On a la ma joration

p

p

1

2

ga

ga

1

2

(cid:13)

Ra

(cid:20)

g (K (cid:0) 1)La

a

+

gLa

a

+

+

1

1

1

2

1

2

3

3

2

6

p

p

1

2

ga

ga

2

1

(cid:13)

S a

(cid:20)

g (K (cid:0) 1)La

a

+

gLa

a

+

+

:

2

2

1

2

1

2

3

3

2

6

Preuve | Montrons la premi(cid:18)ere ma joration ; la deuxi(cid:18)eme s'en d(cid:19)eduisant en permutant a

1

et a

. On part de la formule

2

(R + g (cid:0) 1)a

gK La

1

1

(cid:13)

Ra

=

(cid:0)

:

1

1

2

6(S + g (cid:0) 1)

20

Formes lin(cid:19)eaires de logarithmes p-adiques

Comme dans le Lemme 9 de [5], utilisons les estimations

R + g (cid:0) 1 = R

+ g (cid:0) 1 + R

(cid:0) 1 (cid:20) R

+ g (cid:0) 1 +

g (K (cid:0) 1)La

=a

1

2

1

2

1

p

p

S + g (cid:0) 1 = S

+ g (cid:0) 1 + S

(cid:0) 1 (cid:20) S

+ g (cid:0) 1 +

g (K (cid:0) 1)La

=a

1

2

1

1

2

p

p

p

p

gLa

=a

(cid:20) R

< 1 +

gLa

=a

;

gLa

=a

(cid:20) S

< 1 +

gLa

=a

;

2

1

1

2

1

1

2

1

1

2

1

1

1

S

+ g (cid:0) 1

1

(cid:21)

p

(cid:21)

p

(cid:0)

:

S + g (cid:0) 1

g (K (cid:0) 1)La

=a

S

+ g (cid:0) 1 +

g (K (cid:0) 1)La

=a

g (K (cid:0) 1)La

=a

1

2

1

1

2

1

2

Cette derni(cid:18)ere minoration montre que

p

gK La

g (K (cid:0) 1)La

g (K (cid:0) 1)La

a

(S

+ g (cid:0) 1)a

1

1

1

2

1

2

(cid:21)

(cid:21)

(cid:0)

6(S + g (cid:0) 1)

6(S + g (cid:0) 1)

6

6

p

p

g (K (cid:0) 1)La

a

gLa

a

ga

1

2

1

2

2

(cid:21)

(cid:0)

(cid:0)

:

6

6

6

D'autre part, on ma jore

(R + g (cid:0) 1)a

ga

+

gLa

a

+

g (K (cid:0) 1)La

a

1

1

1

2

1

2

(cid:20)

:

2

2

p

p

Regroupant les diverses estimations, on trouve la ma joration annonc(cid:19)ee.

Nous pouvons maintenant reformuler la condition (2)

en une relation num(cid:19)erique

0

simple entre les param(cid:18)etres k ; `; B ; a

; a

. Posons (cid:21) = ` +

, de telle sorte que

1

2

B

2

`B < L (cid:0) 1 < L (cid:20) `B + 2 = (cid:21)B :

On minore

K (L (cid:0) 1) > kgLa

a

(cid:2) `B > k`

gB

a

a

;

1

2

1

2

2

2

tandis que l'on ma jore

(K (cid:0) 1)B (cid:20) kgLa

a

(cid:2) B (cid:20) kgBa

a

(`B + 2) = k`gB

a

a

+ 2kgBa

a

:

1

2

1

2

1

2

1

2

2

D'autre part, le Lemme 12 nous fournit la ma joration

(cid:13)

LRa

(cid:20)

kgL

a

a

+

L

ga

a

+

+

1

1

1

2

1

2

p

1

2

p

gLa

gLa

2

3=2

1

2

3

3

2

6

p

1

2

p

g(cid:21)Ba

g(cid:21)Ba

2

2

3=2

3=2

1

2

(cid:20)

k(cid:21)

gB

a

a

+

(cid:21)

B

ga

a

+

+

1

2

1

2

3

3

2

6

p

!

2

2

3=2

k(cid:21)

2

(cid:21)

2

(cid:21)

(cid:20)gB

a

a

+

+

;

p

1

2

3

3

3

B

B

en tenant compte des minorations g (cid:21) 1; a

(cid:21) 1; a

(cid:21) 1. Par sym(cid:19)etrie, la m^eme ma joration

1

2

vaut pour (cid:13)

LS a

. On ma jore en(cid:12)n

2

2

N = K L (cid:20) kgL

a

a

+ L (cid:20) k(cid:21)

gB

a

a

+ (cid:21)B :

1

2

1

2

2

2

2

21

Y. Bugeaud, M. Laurent

Rempla(cid:24)cant les termes intervenant dans (2)

par les diverses estimations ci-dessus et

0

divisant par gB

a

a

, il s'ensuit que la relation

1

2

2

00

2

2

p

3=2

0

2

2

2

2k

4

(cid:21)

4

(cid:21)

1

2

3D

log

k(cid:21)

gB

a

a

+ (cid:21)B

(2)

k`

(cid:0) k` (cid:0)

k(cid:21)

(cid:21)

+

+

+

;

p

(cid:0)

(cid:1)

3

B

3

3

B

gB

a

a

B

1

2

2

o(cid:18)u le membre de droite tend vers 0 quand B tend vers l'in(cid:12)ni, implique l'in(cid:19)egalit(cid:19)e (2)

.

0

Il nous reste maintenant (cid:18)a comparer B (cid:21) D

log b avec b

, comme dans le Lemme 8 de

0

0

[5]. Rappelons que nous avons pos(cid:19)e

0

b

b

1

b

b

1

2

1

2

b

=

+

=

+

D log A

D log A

log p

a

a

2

1

2

1

(cid:18)

(cid:19)

(R (cid:0) 1)b

+ (S (cid:0) 1)b

2

1

b =

k !

:

!

(cid:0)2=(K

(cid:0)K )

2

K(cid:0)1

Y

2

k=1

Lemme 13. On a la ma joration

log b (cid:20) log b

+ log log p (cid:0)

log k (cid:0) log 2 +

+ (cid:15)(K );

0

1

3

2

2

o(cid:18)u (cid:15) d(cid:19)esigne la fonction d(cid:19)ecroissante de la variable r(cid:19)eelle x > 1:

(cid:0)

(cid:1)

p

p

1 +

x (cid:0) 1

x

(cid:15)(x) = log

:

(x (cid:0) 1)

Preuve | Il a (cid:19)et(cid:19)e (cid:19)etabli dans le Lemme 8 de [5] que

!

2

(cid:0)2=(K

(cid:0)K )

(cid:26)

p

(cid:27)

k !

(cid:20) exp

(cid:0) log(K (cid:0) 1) +

(cid:0)

+

:

2

K (cid:0) 1

6K (K (cid:0) 1)

3

log (2(cid:25) (K (cid:0) 1)=

e)

log K

K(cid:0)1

Y

k=1

N(cid:19)egligeant le terme n(cid:19)egatif (cid:0)

+

, il vient

K(cid:0)1

6K (K(cid:0)1)

log

2(cid:25)(K(cid:0)1)=

e

(

)

log K

p

(R (cid:0) 1)b

+ (S (cid:0) 1)b

2

1

3=2

b (cid:20)

e

2(K (cid:0) 1)

(cid:0)

p

(cid:1)

p

(cid:18)

(cid:19)

1 +

K (cid:0) 1

gLa

a

1

2

1

2

b

b

3=2

(cid:20)

+

e

2(K (cid:0) 1)

a

a

2

1

(cid:0)

p

(cid:1)

p

(cid:18)

(cid:19)

1 +

K (cid:0) 1

K

b

b

1

2

3=2

(cid:20)

+

e

:

p

2(K (cid:0) 1)

k

2

1

a

a

On obtient ainsi

log b (cid:20) log b

+ log log p (cid:0) log

k (cid:0) log 2 +

+ log

:

0

p

3

1 +

K (cid:0) 1

K

(cid:0)

p

(cid:1)

p

2

(K (cid:0) 1)

22

Formes lin(cid:19)eaires de logarithmes p-adiques

5.2. Preuve du Th(cid:19)eor(cid:18)eme 2.

On s'int(cid:19)eresse (cid:18)a la valeur asymptotique de la constante c, de telle sorte que seuls les

termes de plus haut degr(cid:19)e en B sont (cid:18)a consid(cid:19)erer. Soit (cid:17) un r(cid:19)eel > 1. Fixons B = (cid:17)D

log b

.

0

0

Comme le terme reste (cid:15) du Lemme 13 tend vers 0 quand K tend vers l'in(cid:12)ni, il est

clair d'apr(cid:18)es ce m^eme lemme que D

log b (cid:20) B lorsque b

est su(cid:14)samment grand. La

0

0

d(cid:19)emonstration se scinde en deux alternatives analogues (cid:18)a celles rencontr(cid:19)ees dans le cadre

archim(cid:19)edien.

Supposons tout d'abord que pour toute classe c modulo g , on ait

n

o

Card

b

r + b

s ; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c modulo g

=

2

1

2

2

1

2

n

o

Card

(r; s) ; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c modulo g

:

2

2

1

2

Puisque (cid:11)

; (cid:11)

sont multiplicativement ind(cid:19)ependants, on a de m^eme

1

2

n

o

t

t

p

r

p

s

Card

(cid:11)

(cid:11)

; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c modulo g

=

1

2

1

1

1

2

n

o

Card

(r; s) ; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c modulo g

:

1

1

1

2

D'apr(cid:18)es (1)

, on a alors

0

g

X

c=1

g

X

n

o

t

t

p

r

p

s

Card

(cid:11)

(cid:11)

; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c modulo g

= R

S

(cid:21) gL

1

2

1

1

1

2

1

1

n

o

Card

b

r+b

s ; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r+m

s (cid:17) c modulo g

= R

S

> g (K (cid:0)1)L:

2

1

2

2

1

2

2

2

c=1

Le principe des tiroirs nous fournit alors des entiers c

; c

tels que la condition (1) du

1

2

00

Th(cid:19)eor(cid:18)eme 1 soit v(cid:19)eri(cid:12)(cid:19)ee. D'autre part, la condition (2)

se r(cid:19)eduit asymptotiquement (cid:18)a

l'in(cid:19)egalit(cid:19)e

2

2

p

2

k`

(cid:0) k` (cid:0)

k`

> 0

3

lorsque B est grand. On choisit alors les param(cid:18)etres k et ` tr(cid:18)es proches par valeurs

sup(cid:19)erieures des valeurs limites k =

; ` = 2, pour lesquelles la quantit(cid:19)e k`

est minimale

16

2

64

9

et vaut

. Ma jorant trivialement u (cid:20) log minfb

; b

g= log p, le Th(cid:19)eor(cid:18)eme 1 nous fournit

9

1

2

la ma joration

p

c

pg

0

4

0

2

v ((cid:3)) (cid:20)

K L + u (cid:20)

D

(log b

)

log A

log A

4

1

2

p (cid:0) 1

(p (cid:0) 1)(log p)

pour b

su(cid:14)samment grand, d(cid:18)es lors que la constante c

est > 64=9.

0

0

Supposons maintenant qu'il existe une classe c modulo g telle que

n

o

Card

b

r + b

s ; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c modulo g

<

2

1

2

2

1

2

n

o

Card

(r; s) ; 0 (cid:20) r < R

; 0 (cid:20) s < S

; m

r + m

s (cid:17) c modulo g

:

2

2

1

2

23

Y. Bugeaud, M. Laurent

Dans cette situation, nous allons (cid:19)etablir la ma joration plus (cid:12)ne

0

3

0

p

00

c

g

v ((cid:3)) (cid:20) gD

log 2 + 2

k(cid:21)gBa

a

+ u (cid:20)

D

log b

log A

log A

1

2

1

2

(log p)

3

pour b

su(cid:14)samment grand, lorsque la constante c

est > 19=3.

0

00

Le principe des tiroirs montre alors qu'il existe un couple d'entiers (r; s) 6= (0; 0)

v(cid:19)eri(cid:12)ant

Posons

jrj < R

; jsj < S

; b

r + b

s = 0; m

r + m

s (cid:17) 0 modulo g :

2

2

2

1

1

2

0

0

r

s

r

=

;

s

=

;

pgcd(r; s)

pgcd(r; s)

de telle sorte que

b

= nr

;

b

= (cid:0)ns

:

1

2

0

0

On (cid:19)ecrit alors

b

b

1

2

nr

(cid:0)ns

r

(cid:0)s

0

0

0

0

Y

(cid:16)

(cid:17)

(cid:3) = (cid:11)

(cid:0) (cid:11)

= (cid:11)

(cid:0) (cid:11)

=

(cid:11)

(cid:0) (cid:24)(cid:11)

:

1

2

2

1

1

2

n

(cid:24)

=1

Comme n = pgcd(b

; b

) = n

p

avec n

premier (cid:18)a p, le Lemme 5 montre que

1

2

0

u

0

v ((cid:24) (cid:0) 1) = u:

X

n

(cid:24)

=1

(cid:24)6=1

Proc(cid:19)edant comme dans la preuve du Lemme 8, il existe une unique racine n-i(cid:18)eme de l'unit(cid:19)e

(cid:22) telle que

0

0

r

(cid:0)s

v ((cid:11)

(cid:0) (cid:22)(cid:11)

) (cid:21) v ((cid:3)) (cid:0) u;

1

2

0

0

0

0

r

(cid:0)s

r

(cid:0)s

n

v ((cid:11)

(cid:0) (cid:22)(cid:11)

) > v ((cid:11)

(cid:0) (cid:24)(cid:11)

);

((cid:24)

= 1; (cid:24) 6= (cid:22));

1

2

1

2

d(cid:18)es lors que v ((cid:3)) >

+ u. Le Lemme de Krasner nous montre maintenant que (cid:22)

1

appartient au corps Q

((cid:11)

(cid:11)

) (cid:18) K

. On peut donc (cid:19)ecrire (cid:22) sous la forme (cid:22) = (cid:16)

(cid:24) avec

r

s

m

t

p

1

p

v

1

2

(cid:24)

= 1, puisque la classe dans U

=U

de la composante de (cid:22) d'ordre premier (cid:18)a p est

v

v

p(cid:0)1

0

0

engendr(cid:19)ee par les classes de (cid:11)

et (cid:11)

, et que l'ordre de la composante p-primaire de (cid:22)

1

2

divise p

par l'argument de rami(cid:12)cation d(cid:19)ej(cid:18)a utilis(cid:19)e dans la preuve du Lemme 8. Comme

t

1

r

1

0

0

(cid:0)s

(cid:24) 2 U

et que (cid:11)

(cid:0) (cid:22)(cid:11)

est de valuation positive, la r(cid:19)eduction modulo U

entra^(cid:16)ne de

v

1

2

v

plus la congruence d'entiers

0

0

m

r

(cid:17) (cid:0)m

s

+ m modulo g :

1

2

Il s'ensuit que

m (cid:2) pgcd(r; s) (cid:17) m

r + m

s (cid:17) 0 modulo g :

1

2

Posons alors g

= g=pgcd(m; g ). La congruence ci-dessus montre que pgcd(r; s) est divisible

0

par g

. On obtient ainsi les ma jorations

0

0

0

2

2

R

(cid:0) 1

S

(cid:0) 1

jr

j (cid:20)

; js

j (cid:20)

:

0

0

g

g

24

Formes lin(cid:19)eaires de logarithmes p-adiques

Appliquons maintenant l'in(cid:19)egalit(cid:19)e de Liouville au polyn^ome X (cid:0) Y . Il vient

(cid:12)

(cid:12)

0

0

(cid:12)

(cid:12)

r

(cid:0)s

[Q((cid:11)

; (cid:11)

; (cid:22)) : Q]

R

(cid:0) 1

S

(cid:0) 1

1

2

2

2

(cid:18)

(cid:19)

log

(cid:11)

(cid:0) (cid:22)(cid:11)

(cid:21) (cid:0)

log 2 +

h((cid:11)

) +

h((cid:11)

)

(cid:12)

(cid:12)

1

2

0

0

1

2

p

[Q

((cid:11)

; (cid:11)

; (cid:22)) : Q

]

g

g

p

1

2

p

[Q((cid:11)

; (cid:11)

; (cid:22)) : Q]

R

(cid:0) 1

S

(cid:0) 1

1

2

2

2

(cid:21) (cid:0)

log 2 +

h((cid:11)

) +

h((cid:11)

)

:

0

0

1

2

ef

g

g

(cid:18)

(cid:19)

D'autre part, (cid:16)

est une racine de l'unit(cid:19)e d'ordre exactement g

. On ma jore alors

m

0

[Q((cid:11)

; (cid:11)

; (cid:22)) : Q]

[Q((cid:11)

; (cid:11)

) : Q] (cid:2) [Q((cid:16)

) : Q] (cid:2) [Q((cid:24) ) : Q]

1

2

1

2

m

ef

ef

(cid:20)

0

t(cid:0)1

Dg

p

(p (cid:0) 1)

0

(cid:20)

(cid:20) Dg

:

e

La ma joration annonc(cid:19)ee se d(cid:19)eduit alors imm(cid:19)ediatement des estimations

0

p

p

D

(R

(cid:0) 1)h((cid:11)

) (cid:20)

kgLa

a

(cid:20)

k(cid:21)gBa

a

2

1

1

2

1

2

0

p

p

D

(S

(cid:0) 1)h((cid:11)

) (cid:20)

kgLa

a

(cid:20)

k(cid:21)gBa

a

:

2

2

1

2

1

2

5.3. Preuve du Th(cid:19)eor(cid:18)eme 3.

Elle consiste (cid:18)a rendre e(cid:11)ectives les estimations asymptotiques pr(cid:19)ec(cid:19)edentes. On choisit

maintenant

k = 3;

` = 2:6; B = D

max

log b

+ log log p + 0:4 ;

; 10

:

0

D

(cid:26)

(cid:27)

0

0

10

V(cid:19)eri(cid:12)ons tout d'abord que l'on a bien

B (cid:21) D

log b:

0

Puisque B (cid:21) 10, on a L (cid:21) 28, et K (cid:21) 85. Le Lemme 13 nous fournit la minoration requise

en ma jorant trivialement

1

3

(cid:0)

log k (cid:0) log 2 +

+ (cid:15)(85) (cid:20) 0:4:

2

2

Ma jorant alors (cid:21) (cid:20) 2:8, et minorant B (cid:21) maxf10D

; 10g; a

(cid:21) 1; a

(cid:21) 1, on constate que

1

2

0

le membre de droite de (2)

est

00

4 (cid:2) (2:8)

4 (cid:2) 2:8

3=2

3 log

3 (cid:2) (2:8)

(cid:2) 100 + 2:8 (cid:2) 10

2

(cid:16)

(cid:17)

(cid:20) 0:6 +

+

+

(cid:20) 3:2;

p

3 (cid:2)

10

3 (cid:2) 10

10 (cid:2) 10

25

Y. Bugeaud, M. Laurent

tandis que le membre de gauche est (cid:21) 3:4. La relation (2)

est donc satisfaite pour notre

00

choix de param(cid:18)etres. Dans ces conditions, il a (cid:19)et(cid:19)e (cid:19)etabli dans le paragraphe 5:2 que l'on a

la ma joration

(cid:26)

(cid:27)

p

0

p

v ((cid:3)) (cid:20) max

K L ; gD

log 2 + 2

k(cid:21)gBa

a

+ u;

1

2

p (cid:0) 1

le maximum correspondant aux deux alternatives (cid:19)evoqu(cid:19)ees ci-dessus. Montrons maintenant

que

a

2

0

n

o

u (cid:20)

max

log b

+ log log p; 1

(cid:20) Ba

a

:

1

2

log p

A cet e(cid:11)et, remarquons que

0

b

b

b

1

2

1

log b

+ log log p = log

+

(cid:21) log

:

(cid:18)

(cid:19)

(cid:18)

(cid:19)

a

a

a

2

1

2

D'autre part, on a u (cid:20) log b

= log p puisque p

divise b

. Il su(cid:14)t donc de v(cid:19)eri(cid:12)er que

1

1

u

l'in(cid:19)egalit(cid:19)e

(cid:26)

(cid:27)

b

1

log b

(cid:20) a

max

log

; 1

1

2

a

2

vaut pour tout r(cid:19)eel b

(cid:21) 1 et a

(cid:21) 1 : lorsque b

(cid:20) ea

, on a bien log b

(cid:20) 1 + log a

(cid:20) a

,

1

2

1

2

1

2

2

et lorsque b

(cid:21) ea

, on a encore log b

(cid:20) a

log(b

=a

), puisque

1

2

1

2

1

2

(log b

)(a

(cid:0) 1) (cid:21) (1 + log a

)(a

(cid:0) 1) (cid:21) a

log a

:

1

2

2

2

2

2

Ici, e d(cid:19)esigne bien s^ur la base du logarithme n(cid:19)eperien et non plus l'indice de rami(cid:12)cation !

On ma jore alors

(cid:18)

(cid:19)

2

2

2

(cid:21)

N = K L (cid:20) gB

a

a

k(cid:21)

+

(cid:20) 23:8gB

a

a

;

1

2

1

2

B

0

B

D

(cid:20)

:

10

Substituant les estimations e(cid:11)ectu(cid:19)ees, il vient im(cid:19)ediatement

24pg

2

v ((cid:3)) (cid:20)

B

a

a

:

1

2

p (cid:0) 1

26

Formes lin(cid:19)eaires de logarithmes p-adiques

5.4. Preuve du Th(cid:19)eor(cid:18)eme 4.

On choisit

n

o

0

0

(cid:22)

B = D

max

log b

+ log log p + 0:4 ;

; (cid:23)

0

D

de telle sorte que B (cid:21) maxf(cid:22); (cid:23)D

g. Notant alors

0

~

(cid:21) := ` +

(cid:21) ` +

= (cid:21);

2

2

(cid:22)

B

il su(cid:14)t de satisfaire l'in(cid:19)equation

000

2

2

~

(2)

k`

(cid:0) k` (cid:0)

k

(cid:21)

(cid:21)

+

+

+

;

p

p

3=2

~

~

2

2

~

~

2

2k

4

(cid:21)

4

(cid:21)

3 log

k

(cid:21)

(cid:22)

+

(cid:21)(cid:22)

(cid:0)

(cid:1)

3

(cid:22)

3

(cid:22)

3

(cid:22)

(cid:22)(cid:23)

liant les param(cid:18)etres k ; `; (cid:22); (cid:23) pour que la relation (2)

soit v(cid:19)eri(cid:12)(cid:19)ee ; pourvu que

00

log(k`

(cid:22)

+ 4k`(cid:22) + `(cid:22) + 4k + 2) (cid:21) 2;

2

2

auquel cas le dernier terme du membre de droite de (2)

est une fonction d(cid:19)ecroissante

000

de la variable (cid:22) au point consid(cid:19)er(cid:19)e. On notera que ces conditions sont satisfaites par les

(cid:16)

(cid:17)

quadruplets

k ((cid:22); (cid:23) ); `((cid:22); (cid:23) ); (cid:22); (cid:23)

avec ((cid:22); (cid:23) ) 2 f4; 6; 8; 10; 15g (cid:2) f5; 10g, o(cid:18)u k ((cid:22); (cid:23) ) et

`((cid:22); (cid:23) ) sont d(cid:19)etermin(cid:19)es respectivement par les deux tableaux suivants:

(cid:22) = 4 (cid:22) = 6 (cid:22) = 8 (cid:22) = 10 (cid:22) = 15

(cid:23) = 5

4:3

3:6

3:4

3:0

3:1

(cid:23) = 10

3:9

3:7

3:3

2:9

3:0

(cid:22) = 4 (cid:22) = 6 (cid:22) = 8 (cid:22) = 10 (cid:22) = 15

(cid:23) = 5

3:0

2:8

2:6

2:6

2:3

(cid:23) = 10

3:1

2:7

2:6

2:6

2:3

Comme K (cid:21) K

:= [k [`(cid:22) + 2] + 1], le tableau des minorants K

s'(cid:19)ecrit alors:

0

0

(cid:22) = 4 (cid:22) = 6 (cid:22) = 8 (cid:22) = 10 (cid:22) = 15

(cid:23) = 5

61

65

75

85

114

(cid:23) = 10

55

67

73

82

109

Il s'ensuit que la quantit(cid:19)e

1

3

(cid:0)

log k ((cid:22); (cid:23) ) (cid:0) log 2 +

+ (cid:15)(K

)

0

2

2

est toujours (cid:20) 0:4. On peut bien s^ur ra(cid:14)ner l'(cid:19)enonc(cid:19)e du th(cid:19)eor(cid:18)eme 4 en rempla(cid:24)cant la

constante 0:4 par la quantit(cid:19)e ci-dessus dont voici la liste des valeurs num(cid:19)eriques

(cid:22) = 4 (cid:22) = 6 (cid:22) = 8 (cid:22) = 10 (cid:22) = 15

(cid:23) = 5

0:21

0:30

0:32

0:37

0:34

(cid:23) = 10

0:27

0:28

0:33

0:39

0:36

27

Y. Bugeaud, M. Laurent

Le Lemme 13 montre alors que la condition requise B (cid:21) D

log b est bien satisfaite par le

0

choix de B e(cid:11)ectu(cid:19)e. Il nous su(cid:14)t de reprendre les estimations du paragraphe 5.3. Ma jorons

maintenant

Il vient alors

0

B

B

a

a

1

2

2

D

(cid:20)

;

u (cid:20) Ba

a

(cid:20)

:

1

2

(cid:23)

(cid:22)

(cid:26)

(cid:27)

p

p

0

~

v ((cid:3)) (cid:20) max

K L ; gD

log 2 + 2

k

(cid:21)gBa

a

+ u

1

2

p (cid:0) 1

(

!

)

(cid:20) max

k

(cid:21)

+

gB

a

a

;

gB + 2

k

(cid:21)gBa

a

+

1

2

1

2

p

(cid:21)

log 2

B

a

a

1

2

2

2

~

~

~

p

2

p (cid:0) 1

(cid:22)

(cid:23)

(cid:22)

p

2

(cid:20) c((cid:22); (cid:23) )

gB

a

a

;

1

2

p (cid:0) 1

avec

(

)

p

c((cid:22); (cid:23) ) = max

k

(cid:21)

+

;

+

+

:

~

~

(cid:21)

log 2

2

k

(cid:21)

1

2

~

(cid:22)

(cid:22)(cid:23)

(cid:22)

(cid:22)

Substituant alors les valeurs num(cid:19)eriques des param(cid:18)etres k et l, indiqu(cid:19)ees ci-dessus pour

chacun des couples ((cid:22); (cid:23) ) consid(cid:19)er(cid:19)es, on obtient imm(cid:19)ediatement le tableau du Th(cid:19)eor(cid:18)eme

4.

28

Formes lin(cid:19)eaires de logarithmes p-adiques

BIBLIOGRAPHIE

[1] Y. Amice : Les nombres p-adiques, Presses Universitaires de France (1975).

[2] Y. Bugeaud : Minoration e(cid:11)ective de formes lin(cid:19)eaires en deux logarithmes p-adiques, (cid:18)a

para^(cid:16)tre dans les publications de l'IRMA (Strasbourg).

[3] Dong Ping Ping : Minoration de combinaisons lin(cid:19)eaires de deux logarithmes p-adiques,

Annales de la Facult(cid:19)e des Sciences de Toulouse 12 (1991), 177-236 .

[4] M. Laurent : Linear forms in two logarithms and interpolation determinants, Acta

Arithmetica LXVI.2 (1994), 181-199.

[5] M. Laurent, M. Mignotte, Y. Nesterenko : Formes lin(cid:19)eaires en deux logarithmes et

d(cid:19)eterminants d'interpolation, Journal of Number theory ((cid:18)a para^(cid:16)tre).

[6] J.-P. Serre : Corps locaux, Hermann (1968).

[7] M. Waldschmidt : Fonctions auxiliaires et fonctionnelles analytiques, J. Analyse Math.

56 (1991), 231-279.

[8] M. Waldschmidt : Linear independence of logarithms of algebraic numbers, The Institute

of Mathematical Sciences, IMSc. Report 116 (1992).

[9] Yu Kun Rui : Linear forms in p-adic logarithms, Acta Arithmetica 53 (1989), 107-189.

[10] Yu Kun Rui : Linear forms in p-adic logarithms II, Compositio Math. 74 (1990),

15-113.

[11] Yu Kun Rui : Linear forms in p-adic logarithms III, Compositio Math. 91 (1994),

241-276.

Yann BUGEAUD

Universit(cid:19)e Louis Pasteur

Institut de math(cid:19)ematiques

7 rue Ren(cid:19)e Descartes

67084 STRASBOURG France

Michel LAURENT

Laboratoire de Math(cid:19)ematiques discr(cid:18)etes,

163 Avenue de Luminy, Case 930.

13288 MARSEILLE C(cid:19)edex 9 France

29


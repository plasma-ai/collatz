MouradABOUZAID
LesnombresdeLucasetLehmersansdiviseurprimitif
Tome18,no2(2006),p.299-313.
<http://jtnb.cedram.org/item?id=JTNB_2006__18_2_299_0>
©UniversitéBordeaux1,2006,tousdroitsréservés.
L’accèsauxarticlesdelarevue«JournaldeThéoriedesNombres
de Bordeaux » (http://jtnb.cedram.org/), implique l’accord avec
les conditions générales d’utilisation (http://jtnb.cedram.org/
legal/). Toute reproduction en tout ou partie cet article sous
quelque forme que ce soit pour tout usage autre que l’utilisation à
finstrictementpersonnelleducopisteestconstitutived’uneinfrac-
tionpénale.Toutecopieouimpressiondecefichierdoitcontenirla
présentementiondecopyright.
cedram
Articlemisenlignedanslecadredu
Centredediffusiondesrevuesacadémiquesdemathématiques
http://www.cedram.org/

| Journal     | de      | Théorie | des Nombres                                  |          |          |        |
| ----------- | ------- | ------- | -------------------------------------------- | -------- | -------- | ------ |
| de Bordeaux |         | 18      | (2006), 299-313                              |          |          |        |
|             |         | Les     | nombres                                      | de Lucas | et       | Lehmer |
|             |         |         | sans                                         | diviseur | primitif |        |
|             |         |         | parMourad                                    | ABOUZAID |          |        |
|             | Résumé. |         | Y.Bilu,G.HanrotetP.M.Voutierontmontréquepour |          |          |        |
toute paire de Lucas ou de Lehmer (α,β) et pour tout n>30, les
|     | entiers, | dits | nombres | de Lucas (ou | de Lehmer) | u (α,β) admet- |
| --- | -------- | ---- | ------- | ------------ | ---------- | -------------- |
n
taient un diviseur primitif. L’objet de ce papier est de compléter
lalistedesnombresdeLucasetdeLehmerdéfectueuxdonnéepar
|     | P.M. | Voutier, | afin d’en | avoir une liste | exhaustive. |     |
| --- | ---- | -------- | --------- | --------------- | ----------- | --- |
Abstract.
|     |     |     | Y. Bilu, | G. Hanrot et | P.M. Voutier | showed that for |
| --- | --- | --- | -------- | ------------ | ------------ | --------------- |
any Lucas or Lehmer’s pair (α,β) and for all n > 30, rational
integers u (α,β), said Lucas or Lehmer numbers had a primitive
n
divisor. The purpose of this paper is to complete the list of de-
fectiveLucasorLehmer’snumbersgivenbyP.M.Voutier,sothat
|     | we  | have an | exhaustive | list. |     |     |
| --- | --- | ------- | ---------- | ----- | --- | --- |
1. Introduction
ième
A la fin du XIX siècle, Lucas [5], [6] propose une étude poussée des
nombres dits de Lucas définis comme suit : une paire de Lucas est une
paire (α,β) d’entiers algébriques racines d’un polynôme de degré deux à
Z
discriminant positif, tels que α + β et αβ soient dans − {0}, premiers
entre eux et tels que α/β ne soit pas une racine de l’unité. A toute paire
de Lucas (α,β) on associe une suite d’entiers (u n ) n∈N∗ dite de nombres de
| Lucas, | définie | par | :   |     |     |     |
| ------ | ------- | --- | --- | --- | --- | --- |
αn−βn
|     |     |     | ∀n ∈ N∗, | u = u (α,β) | =   | .   |
| --- | --- | --- | -------- | ----------- | --- | --- |
n n
α−β
Lucas en donne de nombreuses propriétés arithmétiques, ainsi que d’im-
portantes applications telles que l’approximation rapides d’entiers quadra-
tiques ou des tests de primalité pour les nombres de Mersenne.
En 1913, Carmichael se penche sur les travaux de Lucas en s’intéressant
en particulier aux diviseurs primitifs des nombres de Lucas ([2]). Etant
donnée une paire de Lucas (α,β) et un entier n, un diviseur premier de u
n
(α−β)2u
sera dit primitif s’il ne divise pas le produit 1 ...u n−1 . En notant
Manuscritreçule5octobre2004.

Abouzaid
| 300 |     | Mourad |     |     |
| --- | --- | ------ | --- | --- |
P l’application qui à un entier associe sont plus grand diviseur premier,
| Carmichael | montre également | que pour | n > 12, on | a   |
| ---------- | ---------------- | -------- | ---------- | --- |
|            |                  | P(u ) >  | n−1.       |     |
n
Il en déduit que pour n assez grand, tout nombre u admet un diviseur
n
primitif.
En 1930 dans [4], Lehmer généralise les résultats de Lucas en définissant
ses propres suites : une paire de Lehmer est une paire (α,β) d’entiers algé-
briques, racines d’un polynôme de degré deux à discriminant strictement
positif, tels que (α+β)2 et αβ soient dans Z−{0}, premiers entre eux et
tels que α/β ne soit pas une racine de l’unité. A toute paire de Lehmer
(α,β) on associe une suite d’entiers (u˜ ) dite de nombres de Lehmer
n n∈N∗
| définie par | :   |                        |     |                  |
| ----------- | --- | ---------------------- | --- | ---------------- |
|             |     | (cid:26) (αn−βn)/(α−β) |     | si n est impair, |
N∗,
| ∀n ∈ | u˜ = u˜ (α,β) | =               |     |                |
| ---- | ------------- | --------------- | --- | -------------- |
|      | n n           | (αn−βn)/(α2−β2) |     | si n est pair. |
Un diviseur premier de u˜ n sera dit primitif s’il ne divise pas le produit
| (α2−β2)2u˜ | ...u˜ . |     |     |     |
| ---------- | ------- | --- | --- | --- |
1 n−1
En 1955, Ward [10] se penche a son tour sur les nombres de Lehmer, et
comme Carmichael l’avait fait pour les nombres de Lucas, il montre que
pour n > 18, tout nombre u˜ admet un diviseur primitif. Ce résultat sera
n
améliorépasDustquimontreen1965dans[3]qu’ilsuffitdeprendren > 12.
En 1962, Schinzel [7] étend la définition des nombres de Lucas et Lehmer
au cas des polynômes de degré deux à discriminant négatifs et montre
là encore que pour tout couple (α,β) et pour tout n assez grand, u et
n
u˜ admettent un diviseur primitif. Y. Bilu, G. Hanrot et P.M. Voutier
n
[1] ont montré que c’etait le cas dés que n > 30. P. M. Voutier donne
également dans [9] une liste exhaustive des paires de Lucas n-défectueuses
6
pour 4 < n 30, n 6= 6 et des paires de Lehmer n-défectueuses pour
6 < n 6 30, n 6∈ {8,10,12}, (on dira qu’une paire (α,β) est n-défectueuse
si le nième terme de la suite associée à (α,β) ne possède pas de diviseur
primitif).
L’objet de ce papier est de reprendre en détails les démonstrations faites
dans [1] afin de combler les trous laissés par Voutier et de donner une
liste complète des paires de Lucas et Lehmer défectueuses. Les corrections
apportées à [1] seront notées en gras, sauf dans le cas n = 12 où l’approche
| est un peu | différente. |     |     |     |
| ---------- | ----------- | --- | --- | --- |
Remarque : toute paire de Lucas (α,β) est également une paire de Leh-
mer et
|     |     | (cid:26) u˜ | si n est impair, |     |
| --- | --- | ----------- | ---------------- | --- |
|     | u = | n           |                  |     |
n
|     |     | (α+β)u˜ n | si n est pair. |     |
| --- | --- | --------- | -------------- | --- |
Ainsi, si (α,β) est une paire de Lucas et n ∈ N\{2}, tout nombre premier
r est un diviseur primitif de u n si et seulement si c’est un diviseur primitif

|     |     | Les | nombres | de Lucas | et Lehmer | sans | diviseur | primitif | 301 |
| --- | --- | --- | ------- | -------- | --------- | ---- | -------- | -------- | --- |
de u˜ et une paire de Lucas (α,β) est n-défectueuse si et seulement si c’est
n
| une paire | de  | Lehmer | n-défectueuse. |     |     |     |     |     |     |
| --------- | --- | ------ | -------------- | --- | --- | --- | --- | --- | --- |
Au vu de la forme des termes u (α,β) et u˜ (α,β), il est naturel de
|            |     |           |         |               |     | n          | n   |     |     |
| ---------- | --- | --------- | ------- | ------------- | --- | ---------- | --- | --- | --- |
| considérer | les | polynômes |         | cyclotomiques |     |            |     |     |     |
|            |     |           |         |               | Y   | −e2ikπ/nY) |     |     |     |
|            |     |           | Φ (X,Y) |               | =   | (X         |     |     |     |
n
16k<n
(k,n)=1
N∗
| et leurs | valeurs | en  | (α,β). | Ainsi, | pour | tout n ∈   | on  | a : |     |
| -------- | ------- | --- | ------ | ------ | ---- | ---------- | --- | --- | --- |
|          |         |     |        | αn−βn  |      | Y          |     |     |     |
| (1.1)    |         |     |        |        | =    | Φ d (α,β), |     |     |     |
d|n
|       |     |       | Y    |      |        |        | Y   |          |     |
| ----- | --- | ----- | ---- | ---- | ------ | ------ | --- | -------- | --- |
| (1.2) |     | u n = |      | Φ d  | (α,β), | u˜ n = | Φ   | d (α,β). |     |
|       |     |       | d|n, | d6=1 |        | d|n,   | d>2 |          |     |
N∗,
| En particulier, |     | pour | tout | n ∈ | Φ   | (α,β) divise | u   | et u˜ . |     |
| --------------- | --- | ---- | ---- | --- | --- | ------------ | --- | ------- | --- |
|                 |     |      |      |     | n   |              | n   | n       |     |
Cela nous permettra, après une étude rapide de l’arithmétique des suites
de Lucas et de Lehmer, d’énoncer un critère cyclotomique donnant des res-
trictions importantes et décisives concernant les paires de Lucas et Lehmer
défectueuses. La deuxième partie sera consacrée à l’étude exhaustive des
| cas laissés   | de  | coté   | par Voutier. |                |              |     |     |     |     |
| ------------- | --- | ------ | ------------ | -------------- | ------------ | --- | --- | --- | --- |
|               |     |        |              | 2. Critère     | cyclotomique |     |     |     |     |
| 2.1. Quelques |     | lemmes |              | préliminaires. |              |     |     |     |     |
Proposition 2.1. Soit (α,β) une paire de Lehmer et (u˜ ) m∈N∗ la suite de
m
| Lehmer | correspondante. |      |        | Alors | :      |        |     |     |     |
| ------ | --------------- | ---- | ------ | ----- | ------ | ------ | --- | --- | --- |
| (1)    | Pour            | tout | m > 0, | on a  | (αβ,u˜ | ) = 1. |     |     |     |
m
(2) Si d divise m, alors u˜ divise u˜ et (u˜ /u˜ ,u˜ ) divise m/d.
|     |      |      |         | d        |     | m         | m d     | d       |     |
| --- | ---- | ---- | ------- | -------- | --- | --------- | ------- | ------- | --- |
| (3) | Pour | tous | entiers | positifs | m   | et n on a | (u˜ ,u˜ | ) = u˜  | .   |
|     |      |      |         |          |     |           | m       | n (m,n) |     |
(4) Si un nombre premier r ne divise pas αβ(α2 −β2)2 alors r divise
|     | u˜  | u˜ . |     |     |     |     |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
r−1 r+1
(5) Si un nombre premier r divise u˜ m alors r divise u˜ mr /u˜ m . De plus,
si r > 2, alors r divise exactement u˜ /u˜ (i.e. r2 ne divise pas
|     |           |        |      |         |        |            | mr m |       |     |
| --- | --------- | ------ | ---- | ------- | ------ | ---------- | ---- | ----- | --- |
|     | u˜ mr /u˜ | m ).   |      |         |        |            |      |       |     |
| (6) | Si 4      | divise | u˜ , | alors 2 | divise | exactement | u˜   | /u˜ . |     |
|     |           |        | m    |         |        |            | 2m   | m     |     |
(α−β)2,
| (7) | Si un | nombre | premier |            | r > 2    | divise     |     | alors r divise | u˜ r . |
| --- | ----- | ------ | ------- | ---------- | -------- | ---------- | --- | -------------- | ------ |
|     | De    | plus,  | si r    | > 3, alors | r divise | exactement |     | u˜ r .         |        |
(8) Si un nombre premier r divise (α+β)2, alors r divise u˜ .
2r
|     | De  | plus, | si r | > 3, alors | r divise | exactement |     | u˜ . |     |
| --- | --- | ----- | ---- | ---------- | -------- | ---------- | --- | ---- | --- |
2r

302 Mourad Abouzaid
Démonstration. Pour cette preuve, on notera N ,N ,...,N des entiers
1 2 7
algébriques dépendant de α, β et des indices des termes des suites (u ),
n
(v ) et (u˜ ) que l’on considère. Soit donc (α,β) une paire de Lehmer et
n n
(u˜ m ) m∈N∗ la suite de Lehmer correspondante. On définit une nouvelle suite
(v m ) m∈N∗ :
(cid:26) (αm+βm)/(α+β) si m est impair,
∀m ∈ N∗, v =
m αm+βm si m est pair.
1 : Pour tout m ∈ N∗ on a :
(α+β)2m = α2m+β2m+αβN = v +αβN
0 2m 0
= (α2m+1+β2m+1)/(α+β)+αβN = v +αβN .
1 2m+1 1
Or par hypothèse, αβ et (α+β)2 sont premiers entre eux donc αβ et v
m
le sont également. De même pour tout m impair,
u˜ = (αm−βm)/(α−β) = v +αβN
m m−1 2
et pour m pair,
u˜ = (αm−βm)/((α−β)(α+β)) = v +αβN .
m m−1 3
Donc pour tout m, (αβ,v ) = 1 impose (αβ,u˜ ) = 1.
m m
2 : Soient m ∈ N et d un diviseur de m. D’après (1.2) il est clair que u˜
d
divise u˜ . D’autre part, comme αm = (βd+(αd−βd))m/d on a :
m
αm−βm = m X /d(cid:18) m/d (cid:19) (αd−βd)k−1βm−kd.
αd−βd k
k=1
En multipliant de chaque coté par αm−d il vient :
u˜ m
(2.1) αm−d m = (αβ)m−d+N u˜ si m−d est pair,
4 d
u˜ d
d
u˜ m
(2.2) αm−d(α+β) m = (αβ)m−d+N u˜ si m−d est impair.
5 d
u˜ d
d
Comme (αβ,u˜ ) = 1, l’assertion 2 est démontrée.
d
3 : Soient m et n deux entiers positifs. Il existe s et t dans N tels que
tm − sn = (m,n) = d (∗). Notons alors m = dm0, n = dn0, k = tm
et l = sn. D’après (∗), tm0 − sn0 = 1 donc t et s, t et n0, s et m0 sont
respectivement premiers entre eux. Ainsi (k,l) = d et k−l = (k,l).
D’autrepart(αk−βk)(αl+βl)−(αk+βk)(αl−βl) = 2(αβ)l(αk−l−βk−l)
donc
(2.3) u˜ v −u˜ v = 2(αβ)lu˜ si k−l est pair,
k l l k k−l
(2.4) (α+β)2u˜ v −u˜ v = 2(αβ)lu˜ si k−l et l sont impairs,
k l l k k−l

|       |      | Les nombres | de Lucas | et         | Lehmer | sans | diviseur primitif |                 | 303 |
| ----- | ---- | ----------- | -------- | ---------- | ------ | ---- | ----------------- | --------------- | --- |
| (2.5) | u˜ v | −(α+β)2u˜   | v        | = 2(αβ)lu˜ |        | si   | k−l et            | k sont impairs. |     |
|       | k    | l           | l        | k          |        | k−l  |                   |                 |     |
Si 2 ne divise pas (u˜ ,u˜ ), d’après l’assertion 1, (u˜ ,u˜ ) divise u˜ . Suppo-
|     |     |     | k l |     |     |     | k l | k−l |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
sons donc que 2 divise (u˜ ,u˜ ). Comme u˜ /u˜ = v , d’après (2.1) et (2.2),
|     |     |     | k   | l   |     | 2k k | k   |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
comme αβ et v sont premiers entre eux, 2 divise v si k est pair et (α+β)2
|     |     | k   |     |     |     |     | k   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
si k est impair. Il en va de même pour l donc dans tous les cas, comme αβ
est premier avec tous les u˜ , (u˜ ,u˜ ) divise u˜ . Par ailleurs, comme k−l
|          |       |           | m   | k           | l          | k−l |     |     |     |
| -------- | ----- | --------- | --- | ----------- | ---------- | --- | --- | --- | --- |
| divise k | et l, | u˜ divise | (u˜ | ,u˜ ), d’où | l’égalité. |     |     |     |     |
|          |       | k−l       | k   | l           |            |     |     |     |     |
4 : Soit r un nombre premier ne divisant pas αβ(α2−β2)2. Si r > 2, on a
|     | (α2−β2)2u˜ |     | u˜      | = (αr−1−βr−1)(αr+1−βr+1) |      |                  |     |     |     |
| --- | ---------- | --- | ------- | ------------------------ | ---- | ---------------- | --- | --- | --- |
|     |            |     | r−1 r+1 |                          |      |                  |     |     |     |
|     |            |     |         | α2r                      | +β2r | −(αβ)r−1(α2+β2). |     |     |     |
=
Orcommer nedivisepasαβ,d’aprèslepetitthéorèmedeFermat,ilvient:
|          |        | (α−β)2(α+β)2u˜ |        |               |     | u˜ ≡ | 0 mod      | r,      |     |
| -------- | ------ | -------------- | ------ | ------------- | --- | ---- | ---------- | ------- | --- |
|          |        |                |        |               | r−1 | r+1  |            |         |     |
| Et comme | r      | est premier    | avec   | (α−β)2(α+β)2, |     |      | r divise   | u˜ u˜ . |     |
|          |        |                |        |               |     |      |            | r−1 r+1 |     |
| Pour     | r = 2, | on a           | :      |               |     |      |            |         |     |
|          |        |                |        | α2+αβ         | +β2 |      | (α+β)2−αβ. |         |     |
|          |        | u˜ u˜          | = u˜ = |               |     | =    |            |         |     |
|          |        | r−1 r+1        | 3      |               |     |      |            |         |     |
β)2,
Donc si 2 ne divise ni u˜ 3 ni αβ, alors 2 divise (α + ce qui prouve
| l’assertion | 4.  |     |     |     |     |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
5 : Soient m ∈ N∗ et r un nombre premier. Comme dans la preuve du 2, on
a :
|       |         |     | r −1(cid:18) | (cid:19)                      |     |     |     |     |     |
| ----- | ------- | --- | ------------ | ----------------------------- | --- | --- | --- | --- | --- |
|       | αrm−βrm |     | X            | r                             |     |     |     |     |     |
| (2.6) |         |     | =            | (αm−βm)k−1βm(r−k)+(αm−βm)r−1. |     |     |     |     |     |
|       | αm−βm   |     | k            |                               |     |     |     |     |     |
k=1
|     |     |     |     |     | (cid:18) | r (cid:19) |     |     |     |
| --- | --- | --- | --- | --- | -------- | ---------- | --- | --- | --- |
αm−βm
Or pour tout k ∈ {1,...,r−1}, r divise . De plus, = N 6 u˜ m .
k
Donc si r divise u˜ alors r divise (αrm−βrm)/(αm−βm) = u˜ /u˜ .
|         |       | m    |         |          |      |           |     | rm  | m   |
| ------- | ----- | ---- | ------- | -------- | ---- | --------- | --- | --- | --- |
| D’autre | part, | si r | > 2, de | (2.6) on | tire | également |     |     |     |
u˜ rm
| (2.7) αm(r−1) |     | −r(αm−βm)N |     |     | −(αm−βm)r−1αm(r−1) |     |     | = r(αβ)m(r−1). |     |
| ------------- | --- | ---------- | --- | --- | ------------------ | --- | --- | -------------- | --- |
7
u˜ m
Donc si r divise u˜ alors r divise αm −βm et comme (αβ,u˜ ) = 1, r2 ne
|              |     | m      |     |     |     |     |     | m   |     |
| ------------ | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
| peut diviser |     | u˜ /u˜ | .   |     |     |     |     |     |     |
rm m
| 6 : soit | m ∈ | N∗ tel que | 4 divise | u˜  | . Alors, |     |     |     |     |
| -------- | --- | ---------- | -------- | --- | -------- | --- | --- | --- | --- |
m
α2m−β2m
= 2βm+(αm−βm).
αm−βm
Or si m est pair, (α2m−β2m)/(αm−βm) = u˜ /u˜ . Donc si 4 divise u˜
|     |     |     |     |     |     |     | 2m m |     | m   |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
alors 4 divise (αm−βm) mais 4 ne divise pas 2βm car (αβ,u˜ ) = 1. Donc
m
| 2 divise | exactement |     | u˜ 2m /u˜ m | .   |     |     |     |     |     |
| -------- | ---------- | --- | ----------- | --- | --- | --- | --- | --- | --- |

Abouzaid
| 304 |     |     |     |     | Mourad |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- |
Par ailleurs, si m est impair, (α2m−β2m)/(αm−βm) = (α+β)u˜ /u˜ .
2m m
(α+β)2,
Si 2 ne divise pas 2 divise donc exactement u˜ 2m /u˜ m . Enfin, si 2
divise (α+β)2, alors 2 divise u˜ = (α+β)2−2αβ et d’après l’assertion 3,
4
| (u˜ ,u˜ | ) = | 1 donc | 2 ne | peut | pas diviser | u˜  | .   |     |
| ------- | --- | ------ | ---- | ---- | ----------- | --- | --- | --- |
| 4       | m   |        |      |      |             | m   |     |     |
7 : soit r > 2 un nombre premier. En posant m = 1 dans l’équation (2.6) il
vient :
|     |     | αr −βr |     | r −1(cid:18) | (cid:19)                 |     |     |     |
| --- | --- | ------ | --- | ------------ | ------------------------ | --- | --- | --- |
|     |     |        |     | X            | r                        |     |     |     |
|     | u˜  | =      | =   |              | (α−β)k−1β(r−k)+(α−β)r−1. |     |     |     |
r
|     |     | α−β |     |     | k   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
k=1
Donc si r divise (α−β)2 alors r divise u˜ . De plus, si r > 3, r2 divise tous
r
les termes du second membre de l’équation précédente sauf pour k = 1.
r2
| Donc | ne  | peut | diviser | u˜ r . |     |     |     |     |
| ---- | --- | ---- | ------- | ------ | --- | --- | --- | --- |
8 : le raisonnement est le même que pour le cas précédent en posant ici
(cid:3)
m = 2.
Corollaire 2.1. Soit (α,β) une paire de Lehmer et (u˜ ) m∈N∗ la suite de
m
Lehmer correspondante. Pour tout nombre premier r qui ne divise pas αβ
| il existe | un  | entier | positif | m   | tel que r | divise | u˜ . |     |
| --------- | --- | ------ | ------- | --- | --------- | ------ | ---- | --- |
m
Démonstration. Soit r un nombre premier qui ne divise pas αβ. Alors
d’après les assertions 4, 7 et 8, r divise u˜ u˜ u˜ u˜ . Il existe donc m > 0
|         |          |     |     |     |     | r−1 | r+1 r 2r |         |
| ------- | -------- | --- | --- | --- | --- | --- | -------- | ------- |
| tel que | r divise | u˜  | .   |     |     |     |          | (cid:3) |
m
| Notons |     | m le plus | petit | entier | positif | ayant | cette propriété. |     |
| ------ | --- | --------- | ----- | ------ | ------- | ----- | ---------------- | --- |
r
Corollaire 2.2. Soit (α,β) une paire de Lehmer et (u˜ ) la suite de
m m∈N∗
Lehmer correspondante. Alors pour tout entier r ne divisant pas αβ, on a
| (2.8) |     |     |     |     | r|u˜ ⇔ | m |m. |     |     |
| ----- | --- | --- | --- | --- | ------ | ----- | --- | --- |
|       |     |     |     |     | m      | r     |     |     |
Démonstration. (⇐) : d’après l’assertion 2, si m divise m alors u˜ divise
|      |        |             |     |          |         |     | r mr        |     |
| ---- | ------ | ----------- | --- | -------- | ------- | --- | ----------- | --- |
| u˜ . | Or par | définition, |     | r divise | u˜ donc | r   | divise u˜ . |     |
| m    |        |             |     |          | mr      |     | m           |     |
(⇒) : d’après l’assertion 3, si r divise u˜ alors r divise (u˜ ,u˜ ) =
|     |     |     |     |     |     |     | m mr | m   |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- |
u˜ . Or m étant minimal, m 6 (m ,m), ce qui n’est possible que si
| (mr,m) |     | r   |     |     | r   | r   |     |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:3)
| m r divise |     | m.  |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
Corollaire 2.3. Soit (α,β) une paire de Lehmer et (u˜ ) m∈N∗ la suite de
m
Lehmer correspondante. Alors pour tout entier r ne divisant pas αβ, on a
r|(α−β)2,
| (2.9)  |     |     | m   | r = | r si r > | 2 et      |     |     |
| ------ | --- | --- | --- | --- | -------- | --------- | --- | --- |
| (2.10) |     |     |     | m   | = 2r si  | r|(α+β)2, |     |     |
r
| (2.11) |     |     | m   | |(r−1) | ou m | |(r+1) | sinon. |     |
| ------ | --- | --- | --- | ------ | ---- | ------ | ------ | --- |
|        |     |     |     | r      |      | r      |        |     |

|     |     | Les | nombres de | Lucas et Lehmer | sans | diviseur | primitif |     | 305 |
| --- | --- | --- | ---------- | --------------- | ---- | -------- | -------- | --- | --- |
Démonstration. Formule (2.9) : si r > 2 et r divise (α−β)2 alors d’après
l’assertion 7, r divise u˜ r . De plus, d’après (2.8), m r divise r donc m r = r.
Formule (2.11) : pour r > 2, si l’on est pas dans les cas (2.9) ou (2.10),
d’aprèsl’assertion4,r diviseu˜ u˜ .D’après(2.8),m divisedonc(r−1)
|     |     |     |     | r−1 r+1 |     |     | r   |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
ou (r+1). D’autre part, pour r = 2, si 2 ne divise pas (α+β)2, alors 2 ne
(α−β)2
divise pas non plus et toujours d’après l’assertion 4, 2 divise u˜ 1 u˜ 3 .
divise(α+β)2,d’aprèsl’assertion8,r
| Formule(2.10):sir |     |     |     |     |     |     | diviseu˜ | .Ainsi, |     |
| ----------------- | --- | --- | --- | --- | --- | --- | -------- | ------- | --- |
2r
d’après (2.8), on a m = r ou m = 2r. Montrons qu’alors r ne peut pas
|     |     |     | r   | r   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
diviser u˜ . Si r = 2, alors u˜ = 1 et il n’y a rien à faire. Si r > 2, on a
|        | r      |       | 2              |        |      |                 |     |        |     |
| ------ | ------ | ----- | -------------- | ------ | ---- | --------------- | --- | ------ | --- |
|        |        |       | αr −βr         | (α−β)r |      |                 |     |        |     |
| (2.12) |        |       |                | ≡      |      | mod r.          |     |        |     |
|        | (α+β)2 |       |                |        |      | ((α+β)2,(α−β)2) |     |        |     |
| Or     |        | et αβ | étant premiers | entre  | eux, |                 |     | divise | 4   |
donc si r divise (α+β)2, il est premier avec (α−β). En divisant l’équation
| (2.12) | il vient |     |     |     |     |     |     |     |     |
| ------ | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
(α−β)r−1
|     |     |     | u˜ ≡ |     | 6≡ 0 | mod | r.  |     |     |
| --- | --- | --- | ---- | --- | ---- | --- | --- | --- | --- |
r
| Donc | r ne | divise | pas u˜ et m | = 2r. |     |     |     |     | (cid:3) |
| ---- | ---- | ------ | ----------- | ----- | --- | --- | --- | --- | ------- |
r r
|     | En particulier, |     | si 2 ne divise | pas αβ | alors |     |     |     |     |
| --- | --------------- | --- | -------------- | ------ | ----- | --- | --- | --- | --- |
(cid:26)
4 si 2|(α2−β2)2,
| (2.13) |     |     | m = |     |     |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
3 sinon.
| et  | si 3 ne | divise pas | αβ alors |     |     |     |     |     |     |
| --- | ------- | ---------- | -------- | --- | --- | --- | --- | --- | --- |
(cid:26)
|        |     |     |     | 3 ou 6 | si 3|(α2−β2)2, |     |     |     |     |
| ------ | --- | --- | --- | ------ | -------------- | --- | --- | --- | --- |
| (2.14) |     |     | m = |        |                |     |     |     |     |
3
|     |     |     |     | 4   | sinon. |     |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
Proposition 2.2. Soit (α,β) une paire de Lehmer et soit r un diviseur
premier de Φ (α,β), n > 2. Alors r ne divise pas αβ et il existe k > 0 tel
n
| que | n = m | rk. |     |     |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
r
Démonstration. Soient n > 2 et r un diviseur premier de Φ = Φ (α,β).
|     |     |     |     |     |     |     | n   | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Comme Φ n divise u˜ n , d’après l’assertion 1 de la proposition 2.1, r ne divise
pas αβ. D’après le corollaire 2.2, m divise n. Il existe donc t > 0 et k > 0
r
trk.Supposonsalorsquet
| telsque(t,r) |     | = 1etn | = m |     |     |     | > 1.Toujoursd’après |     |     |
| ------------ | --- | ------ | --- | --- | --- | --- | ------------------- | --- | --- |
r
le corollaire 2.2, r divise u˜ . De plus, comme n/t < n, l’entier Φ divise
|     |     |     | n/t |     |     |     |     | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
encore u˜ /u˜ et donc r divise également u˜ /u˜ . D’après l’assertion 2 de
|     | n   | n/t |     |     |     | n n/t |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
n
la propostion 2.1, il vient alors que r divise = t, ce qui est exclu. Donc
n/t
| t = | 1 et n | = m rk. |     |     |     |     |     |     | (cid:3) |
| --- | ------ | ------- | --- | --- | --- | --- | --- | --- | ------- |
r
2.2. Le critère cyclotomique. Rappelons que pour un entier n fixés,
nième
une paire de Lehmer (α,β) sera dite n-défectueuse si le terme de la
suite de Lehmer associée à (α,β) n’admet pas de diviseur primitif. D’autre
part, pour n dans N∗ notons P(n) le plus grand diviseur premier de n et
P0(n)
|     | = P(n/(n,3)). |     | On peut | alors énoncer |     | le théorème | suivant. |     |     |
| --- | ------------- | --- | ------- | ------------- | --- | ----------- | -------- | --- | --- |

Abouzaid
| 306 |     |     |     | Mourad |     |     |     |     |     |
| --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
Théorème 2.1. (Critère cyclotomique) Soit n > 4 un entier distinct
de 6 et 12. Une paire de Lehmer (α,β) est n-défectueuse si et seulement
si Φ (α,β) ∈ {±1,±P0(n)}. De plus, une paire de Lehmer (α,β) est 12-
n
| défectueuse | si  | et seulement | si  | Φ (α,β) | ∈ {±1,±2,±3,±6}. |     |     |     |     |
| ----------- | --- | ------------ | --- | ------- | ---------------- | --- | --- | --- | --- |
12
N∗
Démonstration. (⇒) : soit n ∈ tel que n > 4 et n 6= 6 et soit (α,β)
une paire de Lehmer n-défectueuse. Soit r un diviseur premier de Φ n . On
a donc r|u˜ et d’après la proposition précédente, r ne divise pas αβ et il
n
|     | >   |     | rk. |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
existe k 0 tel que n = m Comme u˜ n’admet pas de diviseur primitif,
|                |     |      | r        |     | n   |     |     |     |     |
| -------------- | --- | ---- | -------- | --- | --- | --- | --- | --- | --- |
| par minimalité |     | de m | il vient | :   |     |     |     |     |     |
r
| (2.15) |     |     | n = | m rk | avec k > | 1,  |     |     |     |
| ------ | --- | --- | --- | ---- | -------- | --- | --- | --- | --- |
r
ou
| (2.16) |     |     | n = | m et | r|(α2−β2)2. |     |     |     |     |
| ------ | --- | --- | --- | ---- | ----------- | --- | --- | --- | --- |
r
| D’après | le corollaire | 2.3, | on a | donc : |     |     |     |     |     |
| ------- | ------------- | ---- | ---- | ------ | --- | --- | --- | --- | --- |
(cid:26) P0(n)
|        |     |     |     |        | si n 6= | 12, |     |     |     |
| ------ | --- | --- | --- | ------ | ------- | --- | --- | --- | --- |
| (2.17) |     |     | r = |        |         |     |     |     |     |
|        |     |     |     | 2 ou 3 | si n =  | 12. |     |     |     |
Il nous reste à montrer que r divise exactement Φ . Pour cela, on dis-
n
| tingue | les cas (2.15) | et  | (2.16) | :   |     |     |     |     |     |
| ------ | -------------- | --- | ------ | --- | --- | --- | --- | --- | --- |
• n = m rk, k > 1 : tout d’abord, comme m divise n/r, d’après le corol-
|     | r   |     |     |     |     | r   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
laire 2.2, r divise u˜ . On distingue alors les cas r > 2 et r = 2 :
n/r
– Si r > 2, d’après l’assertion 5 de la proposition 2.1, il vient que r
divise exactement u˜ /u˜ . Comme Φ divise également u˜ /u˜ , r
|        |            |     | n n/r |     | n   |     |     | n   | n/r |
| ------ | ---------- | --- | ----- | --- | --- | --- | --- | --- | --- |
| divise | exactement |     | Φ .   |     |     |     |     |     |     |
n
– Si r = 2 et 2 ne divise pas (α2 −β2)2, d’après le corollaire 2.3, on a
m = 3 et donc n = 3.2k, k > 2 (car n 6= 6). Par ailleurs, Φ = u˜ =
|           | 2   |      |       |      |        |       |        | 3   | 3         |
| --------- | --- | ---- | ----- | ---- | ------ | ----- | ------ | --- | --------- |
| α2+β2−αβ. |     |      |       |      |        |       | α2+β2, |     |           |
|           |     | Donc | comme | 2 ne | divise | ni αβ | ni     | Φ 3 | est pair. |
De plus, Φ −Φ = 2αβ ≡ 2 mod 4. Donc 4 divise Φ ou Φ et donc 4
|     |     | 3 6 |     |     |     |     | 3   | 6   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
divise u˜ ou u˜ . Dans tous les cas, 4 divise u˜ (car 3|6 ⇒ u˜ |u˜ d’après
|     | 3   | 6   |     |     |     | 6   |     | 3 6 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
l’assertion 2 de la proposition 2.1). Enfin, toujours d’après l’assertion
2 de la proposition 2.1, comme 6 divise n/2, 4 divise également u˜
n/2
et d’après la proposition 2.1, 6, 2 divise exactement u˜ n /u˜ . Il en est
n/2
| donc | de même | pour | Φ . |     |     |     |     |     |     |
| ---- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- |
n
– Enfin, si r = 2 et 2|(α2−β2)2, d’après le corollaire 2.3, m = 4 et donc
2
| n   | = 2k, k | > 3.Ondémontreparrécurrencesurk |     |     |     |     | quepourtoutk |     | > 3, |
| --- | ------- | ------------------------------- | --- | --- | --- | --- | ------------ | --- | ---- |
2 divise exactement Φ . En effet, comme 2 divise (α−β)2(α+β)2, 2
2k
| divisel’undesdeuxfacteursetdonc2diviseα2+β2 |     |     |     |     |     |     | (α−β)2+2αβ |     |     |
| ------------------------------------------- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- |
|                                             |     |     |     |     |     |     | =          |     | =   |
(α+β)2 −2αβ. Ainsi, 4 divise (α2 +β2)2 = α4 +β4 +2(αβ)2. Donc
| comme | αβ  | ≡ 2 mod | 4, 2 | divise | exactement | Φ   | = α4+β4. | On  | montre |
| ----- | --- | ------- | ---- | ------ | ---------- | --- | -------- | --- | ------ |
8
α2k−1+β2k−1
| de  | même | que si 2 | divise |     | =   | Φ alors | 2 divise | exactement |     |
| --- | ---- | -------- | ------ | --- | --- | ------- | -------- | ---------- | --- |
2k
| α2k | +β2k |          |     |     |     |     |     |     |     |
| --- | ---- | -------- | --- | --- | --- | --- | --- | --- | --- |
|     |      | = Φ 2k+1 | .   |     |     |     |     |     |     |

Les nombres de Lucas et Lehmer sans diviseur primitif 307
• n = m et r|(α2 −β2)2 : comme n 6∈ {3,4,6}, alors r > 3. D’après les
r
assertions 7 et 8 de la proposition 2.1, r divise donc exactement u˜ = u˜ ,
n mr
ce qui termine la première partie de la démonstration.
Implication (⇐) : soit n ∈ N∗ tel que n > 4 et n 6= 6 et soit (α,β) une paire
de Lehmer telle que
(cid:26) {±1,±P0(n)} si n 6= 12,
(2.18) Φ ∈
n {±1,±2,±3,±6} si n = 12.
Montrons qu’alors, (α,β) est n-défectueuse.
Soitr undiviseurpremierdeu˜ .D’après(1.2),u˜ apparaitcommeétant
n n
un élement du groupe multiplicatif engendré par les {Φ , m > 2, m|n},
m
(α+β)2 et (α−β)2. Donc r divise l’un de ces nombres. Mais alors r divise
(α2−β2)2Q u˜ etçan’estpasundiviseurprimitifdeu˜ .Etsir divise
16k<n k n
Φ alors d’après (2.18), r vérifie (2.17). En particulier, r|n. Si m < n alors
n r
par définition de m , r n’est pas un diviseur primitif de u˜ et si m = n,
r n r
d’après le corollaire 2.3, r divise (α2−β2)2 ce qui prouve encore que r n’est
pas un diviseur primitif de u˜ et qui termine la démonstration du théorème
n
2.1. (cid:3)
3. Les paires de Lucas et Lehmer défectueuses
Danslasuite,lespairesdeLehmer(α,β)défectueusesserontdonnéespar
√ √
un couple (a,b) tel que α,β = a± b. Par ailleurs, on notera p = (α+β)2
2
et q = αβ 6= 0. Ainsi, a = p et b = p−4q. De même, les paires de Lucas
√
(α,β) défectueuses seront données par un couple (a,b) tel que α,β = a± b.
√ 2
Par ailleurs, on notera m = α+β = p et q = αβ 6= 0. Ainsi, a = m et
b = m2−4q.
3.1. Restrictions. Deux paires de Lucas (α ,β ) et (α ,β ) seront dites
1 2 2 2
équivalentes si α /α = β /β = ±1. Deux paires de Lehmer (α ,β ) et
1 2 1 2 1 2
(α ,β )serontditeséquivalentessiα /α = β /β ∈ {±1,±i}.Si(α ,β )et
2 2 1 2 1 2 1 2
(α ,β )sontdeuxpairesdeLucas(resp.Lehmer)équivalentes,u (α ,β ) =
2 2 n 1 1
±u (α ,β ) (resp. u˜ (α ,β ) = ±u˜ (α ,β )). Ainsi, si une paire est n-
n 2 2 n 1 1 n 2 2
défectueusepourunndonné,ilenestdemêmepourtoutepaireéquivalente,
et l’on pourra parfois choisir le signe de u (resp. u˜ ).
n n
D’autre part, α/β n’étant pas une racine de l’unité, on a nécessairement
(3.1) (p,q) 6∈ {±(1,1),±(2,1),±(3,1),±(4,1)}.
En effet, si l’on note γ = α/β, comme α et β sont les racines du polynôme
√
X2 − pX + q, on vérifie rapidement que γ et γ−1 sont les racines du
polynôme qX2−(p−2q)X+q ∈ Z[X]. Donc γ est un nombre algébrique de
degré au plus 2 et p et q étant premiers entre eux, γ est une racine k-ième
de l’unité si et seulement si φ(k) 6 2, i.e. q = ±1 et |p−2q| 6 2, ce qui
correspond exactement aux cas exclus dans (3.1).

308 Mourad Abouzaid
Clairement, si (α,β) est une paire de Lucas, quitte à changer (α,β) en
√
une paire équivalente, on peut supposer m > 0 et comme m = p, il vient :
(3.2) (m,q) 6∈ {(1,1),(2,1)}.
Enfin, d’après l’assertion 1 de la proposition 2.1, si (α,β) est une paire
de Lehmer, on a :
(3.3) (u˜ ,q) = (Φ ,q) = (p,q) = 1.
n n
3.2. Cas n = 2. Toute paire de Lehmer est 2-défectueuse car u˜ = 1.
2
Soit (α,β) une paire de Lucas 2-défectueuse. Comme u = 1, tout
1
nombrepremierrdivisantu divise(α−β)2.Oraveclesnotationsprécéden-
2
tes, il vient :
α2−β2
u = = α+β = m
2
α−β
et
(α−β)2 = (α+β)2−4αβ = m2−4q.
Ainsi, m et q étant premiers entre eux, r ne peut qu’être égal a 2. Quitte
à changer (α,β) en (−α,−β), on peut supposer que u est positif. Il existe
2
donc un entier naturel k tel que u = 2k. Le couple (a,b) associé à la paire
2
(α,β) est donc de la forme (2k,4k −4q).
On distingue alors les cas k = 0 et k > 1 :
– k = 0 : (a,b) = (1,1−4q) et (3.2) impose q 6= 1.
– k > 1 : (a,b) = (2k,4k −4q) et (3.3) impose q ≡ 1 mod 2.
Pour k = 1, (3.2) impose égalment q 6= 1.
3.3. Cas n = 3. Soit (α,β) une paire de Lehmer 3-défectueuse. On a
u˜ = p − q. Comme u˜ = u˜ = 1, tout diviseur premier r de u˜ divise
3 1 2 3
(α2 − β2)2 = (u˜ + q)(u˜ − 3q). D’après (3.3), on a donc nécessairement
3 3
r = 3.Quitteàremplacer(α,β)par(iα,iβ),onpeutsupposerqueu˜ > 0.Il
3
existedonck > 0telqueu˜ = 3k etp = 3k+q.Lecouple(a,b) = (p,p−4q)
3
est donc de la forme (3k +q,3k −3q).
– k = 0 : (a,b) = (1+q,1−3q) et (3.1) impose q 6= 1.
– k > 1 : (a,b) = (3k +q,3k −3q) et (3.3) impose q 6≡ 0 mod 3.
Pour k = 1, (3.1) impose également q 6= 1.
Soit (α,β) une paire de Lucas 3-défectueuse. On a u = u˜ = m2 −q,
3 3
maiscontrairementaucasprécédent,onnepeutpassupposeru > 0.Donc
3
u = ε3k, ε = ±1, k > 0. Ainsi, (a,b) est de la forme (m,4ε3k −3m2).
3
– k = 0 : si ε = −1, (a,b) = (m,−4−3m2).
En particulier, m = 1 est permis.
Si ε = 1, (a,b) = (m,4−3m2) et q 6= 0 impose m > 1.
– k > 1 : (a,b) = (m,4ε3k −3m2) et (3.3) impose m 6≡ 0 mod 3.
Si ε = k = 1, (3.2) impose également m 6= 2.
En particulier, ε = −1 permet (k,m) = (1,2).

|     |     |     | Les nombres | de Lucas | et  | Lehmer | sans diviseur | primitif |     | 309 |
| --- | --- | --- | ----------- | -------- | --- | ------ | ------------- | -------- | --- | --- |
3.4. Cas n = 4. Soit (α,β) un paire de Lehmer 4-défectueuse. Comme
u˜ 3 = p − q et u˜ 4 = p − 2q, il vient (u˜ 3 ,u˜ 4 ) = 1 car (p,q) = 1. Tout
diviseur r de u˜ divise donc (α2 −β2)2 = (u˜ +2q)(u˜ −2q). Donc r = 2
|     |     |     | 4   |     |     |     | 4   | 4   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
et quitte à changer (α,β) en une paire équivalente, on peut supposer que
u˜ = 2k, k > 0. Le couple (a,b) est donc de la forme (2k +2q,2k −2q).
4
|     | – k = | 0 : (a,b) | =      | (1+2q,1−2q)  |      | et (3.1)  | impose       | q 6= | 1.           |     |
| --- | ----- | --------- | ------ | ------------ | ---- | --------- | ------------ | ---- | ------------ | --- |
|     | >     |           |        | (2k +2q,2k   |      |           |              |      |              |     |
|     | – k   | 1 : (a,b) | =      |              | −2q) | et        | (3.3) impose |      | q ≡ 1 mod 2. |     |
|     | Pour  | k ∈       | {1,2}, | (3.1) impose |      | également | q 6=         | 1.   |              |     |
Soit (α,β) un paire de Lucas 4-défectueuse. C’est également une paire
de Lehmer 4-défectueuse donc le seul diviseur premier de u˜ = m2 − 2q
4
ε2k,
est 2. Mais l’on ne peut plus choisir le signe de u˜ , donc u˜ = ε ∈
|     |     |     |     |     |     |     |     | 4   | 4   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
{±1}, k > 0. Le couple (a,b) est donc de la forme (m,ε2k+1−m2).
– k = 0 : (a,b) = (m,2ε−m2) et 2q = m2 −ε impose m ≡ 1 mod 2 et
|     | (3.2) | impose | m   | 6= 1. |     |     |     |     |     |     |
| --- | ----- | ------ | --- | ----- | --- | --- | --- | --- | --- | --- |
– k = 1 : (a,b) = (m,4ε−m2) et 2q = m2−2ε impose m ≡ 0 mod 2.
|     | Si ε | = 1,         | (3.2) | impose également |        | m   | 6= 2.  |     |     |     |
| --- | ---- | ------------ | ----- | ---------------- | ------ | --- | ------ | --- | --- | --- |
|     | En   | particulier, |       | ε = −1           | permet |     | m = 2. |     |     |     |
– Si k > 1, 2q = m2−2kε impose m ≡ q ≡ 0 mod 2, ce qui est exclu.
3.5. Cas n = 5. Soit (α,β) une paire de Lehmer 5-défectueuse. D’après
√
|                         |     |     |     |     |                |     |       |             | 1+  | 5   |
| ----------------------- | --- | --- | --- | --- | -------------- | --- | ----- | ----------- | --- | --- |
| lecritèrecyclotomique,Φ |     |     |     | =   | (p−η2q)(p−η2q) |     | ∈     | {±1,±5},oùη | =   | est |
|                         |     |     |     | 5 √ |                |     |       |             |     | 2   |
|                         |     |     |     | Q(  |                |     | p−η2q |             |     |     |
l’unité fondamentale de 5). Si Φ = ±1, est une unité. Il existe
5
doncε ,ε ∈ {±1}etk > 0telsquep−η2q = ε ηεk.SiΦ = ±5,5seramifie
|     | 0 √ |     |     |     |     | √   | 0   |     | 5   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
dans Q( 5) donc (5) = p2 où p = ( 5). En notant (p−η2q) = Qs aei, il
|     |     |     |     |     |     |     |     |     | i=1 | i   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
vient :
s
Y
|     |     |     |     |     | (a  | a )ei | = p2. |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | ----- | --- | --- | --- |
i i
i=1
Donc s = 1 et a = a = p et il existe ε ,ε ∈ {±1} et k > 0 tels que
|     |     | √   | 1   | 1   |     |     | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
p−η2q = ε 5ηkε. Quitte à changer (α,β) en une paire équivalente, on a
0
donc :
|       |     |     |     | p−η2q |     | −ε(εηε)k |     |     |     |     |
| ----- | --- | --- | --- | ----- | --- | -------- | --- | --- | --- | --- |
| (3.4) |     |     |     |       |     | =        |     |     |     |     |
ou
√
| (3.5) |     |     |     | p−η2q |     | = − | 5(εηε)k. |     |     |     |
| ----- | --- | --- | --- | ----- | --- | --- | -------- | --- | --- | --- |
√
En considérant les équations conjuguées dans Q( 5), il vient :
– (3.4) donne p = φ , q = φ , où (φ ) est la suite de Fibonacci.
|     |        |       |     | k−2ε  |      | k   | k        |        |        |     |
| --- | ------ | ----- | --- | ----- | ---- | --- | -------- | ------ | ------ | --- |
|     | Ainsi, | (a,b) | =   | (φ ,φ | −4φ  | )   | et (3.1) | impose | k > 3. |     |
|     |        |       |     | k−2ε  | k−2ε | k   |          |        |        |     |
– (3.5) donne p = ψ , q = ψ , où (ψ ) est définie par ψ = 2,ψ =
|     |     |     |     | k−2ε |     | k   | k   |     | 0   | 1   |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
1,ψ k+2 = ψ k+1 +ψ k . On a alors (a,b) = (ψ k−2ε ,ψ k−2ε −4ψ k ) et (3.1)
|     | impose | k   | 6= 1. |     |     |     |     |     |     |     |
| --- | ------ | --- | ----- | --- | --- | --- | --- | --- | --- | --- |

Abouzaid
| 310 |     |     |     | Mourad |     |     |     |     |     |
| --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
3.6. Cas n = 6. Soit (α,β) une paire de Lehmer 6-défectueuse. On a
| p2−4pq+3q2. |     |     |          |           |             |        |        | p2−3pq+q2, |      |
| ----------- | --- | --- | -------- | --------- | ----------- | ------ | ------ | ---------- | ---- |
| u˜ 6 =      |     |     | De plus, | (u˜ 5 ,u˜ | 6 ) = 1. En | effet, | u˜ 5 = |            | donc |
tout diviseur r de (u˜ ,u˜ ) divise u˜ −u˜ = q(2q−p). D’après (3.3), r divise
|           |     |        | 5 6     | 6   | 5    |     |            |         |        |
| --------- | --- | ------ | ------- | --- | ---- | --- | ---------- | ------- | ------ |
|           |     |        | (p−2q)2 |     | q2   |     |            |         |        |
| p−2q donc | r   | divise |         | −u˜ | = et | r = | 1 toujours | d’après | (3.3). |
6
De même, u˜ = p−2q, donc (u˜ ,u˜ ) = 1. Ainsi, comme Φ = p−3q divise
|     | 4   |     |     | 4   | 6   |     |     | 6   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
u˜ , tout diviseur r de Φ divise (α2−β2)2u˜ = (Φ +3q)(Φ −q)(Φ +2q).
| 6   |     |     | 6   |     | 3   |     | 6   | 6   | 6   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Toujours d’après (3.3), il vient r ∈ {2,3}. Quitte à changer (α,β) en une
paire équivalente, il existe donc l,k > 0 tels que Φ = 2k3l et (a,b) est de
6
| la forme | (2k3l | +3q,2k3l | −q).         |     |          |        |     |         |     |
| -------- | ----- | -------- | ------------ | --- | -------- | ------ | --- | ------- | --- |
| – l =    | k = 0 | : (a,b)  | = (1+3q,1−q) |     | et (3.1) | impose |     | q 6= 1. |     |
– l = 0, k > 1 : (a,b) = (2k + 3q,2k − q) et p = 2k + 3q impose
| p ≡  | q mod | 2, donc  | (3.3)  | impose | q ≡ 1 mod | 2.  |     |     |     |
| ---- | ----- | -------- | ------ | ------ | --------- | --- | --- | --- | --- |
| Pour | k =   | 1, (3.1) | impose | q      | 6= −1.    |     |     |     |     |
>
– l 1, k = 0 : (a,b) = (3l+3q,3l−q). p = 3l+3q impose q 6≡ 0 mod 3.
| Pour | l = | 1, (3.1) | impose | q   | 6= −1. |     |     |     |     |
| ---- | --- | -------- | ------ | --- | ------ | --- | --- | --- | --- |
– l > 1, k > 1 : (a,b) = (2k3l +3q,2k3l −q) et p = 2k3l +3q impose
| q ≡ | ±1  | mod 6. |     |     |     |     |     |     |     |
| --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
Soit (α,β) une paire de Lucas 6-défectueuse. C’est également une paire
deLehmer6-défectueuse,maiscommeplushaut,onnepeutchoisirlesigne
de Φ . Donc Φ = ε2k3l = m2−3q et (a,b) est de la forme (m, 1(ε2k+23l−
| 6   |     | 6   |     |     |     |     |     |     | 3   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
m2)).
– l = 0, k = 0 : m2 = ε+3q ≡ ε mod 3 et comme −1 n’est pas un carré
modulo 3, il vient ε = 1 et m 6≡ 0 mod 3. De plus, q = 1(m2−1) donc
3
1(4−m2))
| (3.1) | impose | m   | 6= 1 et | m 6= 2. | On a donc | (a,b) | = (m, |     | avec |
| ----- | ------ | --- | ------- | ------- | --------- | ----- | ----- | --- | ---- |
3
| m > | 4, m | 6≡ 0 | mod 3. |     |     |     |     |     |     |
| --- | ---- | ---- | ------ | --- | --- | --- | --- | --- | --- |
– l = 0, k > 1 : m2 − 3q = 2kε, donc m ≡ q mod 2 et (3.3) impose
|       |       |     |          | m2  | (−1)kε |     |      | (−1)k |         |
| ----- | ----- | --- | -------- | --- | ------ | --- | ---- | ----- | ------- |
| m ≡   | 1 mod | 2.  | De plus, | ≡   | mod    | 3   | donc | ε =   | et m 6≡ |
| 0 mod | 3.    |     |          |     |        |     |      |       |         |
1((−2)k+2−m2)),
| On  | a donc | (a,b) | =   | (m, |     | m   | ≡ ±1 | mod | 6 et pour |
| --- | ------ | ----- | --- | --- | --- | --- | ---- | --- | --------- |
3
| k = | 1, (3.2) | impose |     | m 6= 1. |     |     |     |     |     |
| --- | -------- | ------ | --- | ------- | --- | --- | --- | --- | --- |
– l = 1:(a,b) = (m,2k+2ε−m2 )etm2 = ε3.2k+3qimposem ≡ 0 mod 3.
3
Pour k > 1, m ≡ q mod 2 donc (3.3) impose m ≡ 1 mod 2, i.e. m ≡ 3
|     | mod 6. |     |     |     |     |     |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
– l > 1 : m ≡ 0 mod 3 donc 9 divise 3q = m2 −ε2k3l et donc 3 divise
| (m,q) | ce  | qui est | exclu. |     |     |     |     |     |     |
| ----- | --- | ------- | ------ | --- | --- | --- | --- | --- | --- |
3.7. Cas n = 8. Soit (α,β) une paire de Lehmer 8-défectueuse. D’après
|     |     |     |     |     | √   | √   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
le critère cyclotomique, Φ 8 = (p−qη 2)(p−qη 2) ∈ {±1,±2}, où η =
| √                              |     |     |     |     | √                  |     |     |     |         |
| ------------------------------ | --- | --- | --- | --- | ------------------ | --- | --- | --- | ------- |
| 1+ 2estl’unitéfondamentaledeQ( |     |     |     |     | 2).Commedanslecasn |     |     | =   | 5,comme |
√
2 se ramifie dans Q( 2), quitte à changer (α,β) en une paire équivalente,
>
| il existe | ε ∈ {±1} | et  | k   | 0 tel que |     |     |     |     |     |
| --------- | -------- | --- | --- | --------- | --- | --- | --- | --- | --- |
√
−ε(εηε)k
| (3.6) |     |     |     | p−qη | 2 = |     |     |     |     |
| ----- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |

Les nombres de Lucas et Lehmer sans diviseur primitif 311
ou
√ √
(3.7) p−qη 2 = − 2(εηε)k.
√
En considérant les équations conjuguées dans Q( 2), il vient :
– l’équation (3.6) donne p = ρ , q = π , où (ρ ) est définie par
k−ε k k
ρ = ρ = 1etρ = 2ρ +ρ et(π )estdonnéeparπ = 0, π = 1
0 1 k+2 k+1 k k 0 1
et π = 2π +π . Donc (a,b) = (ρ ,ρ −4π ).
k+2 k+1 k k−ε k−ε k
– l’équation (3.7) donne p = 2π , q = ρ et (a,b) = (2π ,
k−ε k k−ε
2π −4ρ ).
k−ε k
Dans les deux cas, (3.1) impose k > 2.
3.8. Cas n = 10. Pour tout couple (α,β), Φ (α,β) = Φ (−α,β). Ainsi,
10 5
si (α,β) est une paire de Lehmer 10-défectueuse, d’après le critère cyclo-
tomique, il vient :
Φ (α,β) = Φ (−α,β) = (p0−η2q0)(p0−η2q0) ∈ {±1,±5}
10 5
où q0 = −αβ = −q et p0 = (−α + β)2 = p + 4q. D’après l’étude du cas
n = 5, on a donc :
– p = p0 +4q0 = φ +4φ , q = −q0 = −φ . Donc (a,b) = (φ +
k−2ε k k k−2ε
4φ ,φ ) et (3.1) impose k > 3.
k k−2ε
– p = p0 +4q0 = ψ +4ψ , q = −q0 = −ψ . Donc (a,b) = (ψ +
k−2ε k k k−2ε
4ψ ,ψ ) et (3.1) impose k 6= 1.
k k−2ε
3.9. Cas n = 12. Soit (α,β) une paire de Lehmer 12-défectueuse.
D’après le critère cyclotomique,
Φ = (p−qη)(p−qη) ∈ {±1,±2,±3,±6}
12
√ √
où η = 2+ 3 est l’unité fondamentale de Q( 3). Si Φ = ±1, p−ηq est
12
une unité. Il existe donc ε ,ε ∈ {±1} et k > 0 tels que p−ηq = ε ηεk. Si
0 √ 0
Φ = ±3, comme 3 se ramifie dans Q( 3), il existe ε ,ε ∈ {±1} et k > 0
12 √ 0 √
tels que p−ηq = ε 3ηεk. Si Φ = ±2, en notant θ = 1+ 3, on a θ = θη.
0 √ 12
Donc2seramifiedansQ( 3)etcommepourlecasn = 5,p−ηq estassocié
a θ. Il existe donc ε ,ε ∈ {±1} et k > 0 tels que p−ηq = ε θηεk. Enfin,
0 0 √
si Φ = ±6, il existe ε ,ε ∈ {±1} et k > 0 tels que p−ηq = ε θ 3ηεk.
12 0 0
Quitte à remplacer (α,β) par une paire équivalent, on a donc :
(3.8) p−ηq = −εηεk
√
(3.9) p−ηq = − 3ηεk

Abouzaid
| 312    |     |     | Mourad |          |     |     |     |     |
| ------ | --- | --- | ------ | -------- | --- | --- | --- | --- |
| (3.10) |     |     | p−ηq   | = −εθηεk |     |     |     |     |
ou
√
| (3.11) |     |     | p−ηq | = − 3θηεk |     |     |     |     |
| ------ | --- | --- | ---- | --------- | --- | --- | --- | --- |
|        |     |     |      |           |     | (i) |     | (i) |
En considérant les équations conjuguées, il vient p = ζ , q = ζ , i ∈
|     |     |     |     |     |     | k−ε |     | k   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | (i) |     | (i) |     | (i) | (i) |
{0,1,2,3} où les suites (ζ ) sont définies par ζ = 4ζ − ζ et les
|                   |           |     | k   |     | k+1 |     | k   | k−1 |
| ----------------- | --------- | --- | --- | --- | --- | --- | --- | --- |
| valeurs initiales | suivantes |     | :   |     |     |     |     |     |
|                   |           | i   | 0 1 | 2   | 3   |     |     |     |
(i)
|     |     | ζ   | 0 1 | ε   | 1   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
0
|     |     | ζ (i) | 1 2 | 2ε+1 3ε+2 |     |     |     |     |
| --- | --- | ----- | --- | --------- | --- | --- | --- | --- |
1
Parailleurs,p−4q = ζ (i) −4ζ (i) = −ζ (i) .Donc(a,b) = (ζ (i) ,−ζ (i) )et
|     |     | k−ε | k   | k+ε |     |     | k−ε | k+ε |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
(3.1) impose (i,k) 6∈ {(0,0),(0,1),(1,0),(2,0)} et si ε = −1, (i,k) 6= (2,1).
|               |     |          | 4. Conclusion |     |     |     |     |     |
| ------------- | --- | -------- | ------------- | --- | --- | --- | --- | --- |
| On a démontré | le  | théorème | suivant       | :   |     |     |     |     |
Théorème 4.1. Toute paire de Lucas est 1-défectueuse et toute paire de
| Lehmer est 1- | et 2-défectueuse. |     |     |     |     |     |     |     |
| ------------- | ----------------- | --- | --- | --- | --- | --- | --- | --- |
Pour n ∈ {2,3,4,6}, à équivalence près, toute paire de Lucas n-défec-
|     |     |     | √   | √   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
tueuse est de la forme ((a+ b)/2,(a− b)/2) où (a,b) est donné dans la
| table ci- dessous. |     |     |     |     |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
n (a,b)
(2k,4k−4q),k
| 2 (1,1−4q),  | q 6=    | 1       |          |                |          | >        | 0,q ≡   | 1 mod 2, |
| ------------ | ------- | ------- | -------- | -------------- | -------- | -------- | ------- | -------- |
|              |         |         |          | (k,q)          | 6= (1,1) |          |         |          |
| (m,−4−3m2),  |         |         |          | (m,4.3kε−3m2), |          |          | m 6≡    | 0 mod 3, |
| 3            |         |         |          | k >            | 0,       |          |         |          |
| (m,4−3m2),   |         | m > 1   |          | (ε,k,m)        | 6=       | (1,1,2)  |         |          |
| (m,2ε−m2),   |         |         |          |                |          | m2),     |         |          |
| 4            | m       | ≡ 1 mod | 2, m     | 6= 1 (m,4ε     | −        |          | m ≡     | 0 mod 2, |
|              |         |         |          | (ε,m)          | 6= (1,2) |          |         |          |
| (m,(4 −      | m2)/3), | m       | 6≡ 0 mod | 3, (m,((−2)k+2 |          | −        | m2)/3), | k > 0,   |
| 6 m > 3      |         |         |          | m ≡            | ±1 mod   | 6,       | (k,m)   | 6= (1,1) |
| (m,4ε−m2/3), |         | m ≡     | 0 mod    | 3 (m,2k+2ε     |          | − m2/3), |         | k > 0,   |
|              |         |         |          | m ≡            | 3 mod    | 6        |         |          |
Pour n ∈ {3,4,5,6,8,10,12}, à équivalence près, toute paire de Lehmer
|     |     |     |     | √ √ | √   | √   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
n-défectueuse est de la forme (( a + b)/2,( a − b)/2) où (a,b) est
| donné dans | la table | ci-après. |     |     |     |     |     |     |
| ---------- | -------- | --------- | --- | --- | --- | --- | --- | --- |

|     |     | Les | nombres | de Lucas | et Lehmer | sans diviseur |     | primitif |     | 313 |
| --- | --- | --- | ------- | -------- | --------- | ------------- | --- | -------- | --- | --- |
n (a,b)
|     | 3 (1+q,1−3q),  |      | q 6= | 1        |     | (3k,3k −3q),   | k     | > 0,             | q 6≡ 0 mod | 3,  |
| --- | -------------- | ---- | ---- | -------- | --- | -------------- | ----- | ---------------- | ---------- | --- |
|     |                |      |      |          |     | (k,q) 6= (1,1) |       |                  |            |     |
|     | 4 (1+2q,1−2q), |      | q 6= | 1        |     | (2k + 2q,2k    | −     | 2q),             | k > 0,     | q ≡ |
|     |                |      |      |          |     | 1 mod 2,       | (k,q) | 6∈ {(1,1),(2,1)} |            |     |
|     | 5 (φ           | , φ  | −4φ  | ), k > 2 |     | (ψ ,ψ          | −4ψ   | ),               | k 6= 1     |     |
|     | k−2ε           | k−2ε | k    |          |     | k−2ε           | k−2ε  | k                |            |     |
|     | (1+3q,1−q),    |      | q 6= | 1        |     | (2k + 3q,2k    | −     | q),              | k > 0,     | q ≡ |
|     |                |      |      |          |     | 1 mod 2,       | (k,q) | 6= (1,−1)        |            |     |
6 (3l + 3q,3l − q), l > 0, q 6≡ (2k3l +3q,2k3l −q), k,l > 0, q ≡
|     | 0 mod | 3, (l,q) | 6= (1,−1) |       |     | ±1 mod 6 |     |      |        |     |
| --- | ----- | -------- | --------- | ----- | --- | -------- | --- | ---- | ------ | --- |
|     | 8 (ρ  | ,ρ       | −4π ), k  | > 1   |     | (2π ,2π  | −4ρ | ),   | k > 1  |     |
|     | k−ε   | k−ε      | k         |       |     | k−ε      | k−ε | k    |        |     |
| 10  | (φ    | +4φ      | ,φ ),     | k > 2 |     | (ψ +4ψ   | ,ψ  | ),   | k 6= 1 |     |
|     | k−2ε  |          | k k−2ε    |       |     | k−2ε     | k   | k−2ε |        |     |
|     | (i)   | (i)      |           |       |     |          |     |      |        |     |
12 (ζ ,−ζ ), (i,k) 6∈ {(0,0),(0,1),(1,0),(2,0)},(i,k,ε) 6= (2,1,−1)
|     | k−ε | k+ε |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Rappelons que les suites (φ ) et (ψ ) sont définies au paragraphe 3.5, les
k k
(i)
suites (ρ ) et (π ) sont définies au paragraphe 3.7 et les suites (ζ ), i =
|         |     | k             | k             |     |      |     |     |     | k   |     |
| ------- | --- | ------------- | ------------- | --- | ---- | --- | --- | --- | --- | --- |
| 0,1,2,3 |     | sont définies | au paragraphe |     | 3.9. |     |     |     |     |     |
Bibliographie
[1] Y.Bilu,G.Hanrot,P.M.Voutier,ExistenceofprimitivedivisorsofLucasandLehmer
numbers.J.reineangew.Math.539(2001),75–122.
P.D.Carmichael,Onthenumericalfactorsofthearithmeticformsαn±βn.Ann.Math.
[2]
(2)15(1913),30–70.
[3] L. K. Durst,Exceptional real Lehmer sequences.PacificJ.Math.9(1959),437–41.
[4] D.H.Lehmer,AnextendedtheoryofLucas’functions.Ann.ofMath.(2)31(1930),419–48.
[5] E.Lucas,Surlesrapportsquiexistententrelathéoriedesnombresetlecalculintergal.C.
R.Acad.Sci.Paris82(1876),1303–5.
E. Lucas,
[6] Théorie des fonctions numériques simplement périodiques. Amer. J. Math. 1
(1878),184–240,289–321.
[7] A. Schinzel,The intrinsic divisors of Lehmer numbers I.ActaArith.8(1963),213–23.
[8] C.Stewart,OndivisorsofFermat,Fibonacci,LucasandLehmernumbers.Proc.London
Math.Soc.(3)35(1997),425–447.
[9] P.M.Voutier,PrimitivedivisorsofLucasansLehmersequences.Math.Comp.64(1995),
869–888.
M.Ward,TheintrinsicdivisorsofLehmernumbers.Ann.ofMath.(2)62(1955),230–36.
[10]
[11] K. Zsigmondy,Zur Theorie der Potenzreste.Moantsh.Math.3(1892),265–284.
MouradAbouzaid
UniversitéBordeaux1
351,coursdelaLibération
33405TalenceCedex,France
E-mail:Mourad.Abouzaid@math.u-bordeaux1.fr
URL:http://www.math.u-bordeaux1.fr/A2X/
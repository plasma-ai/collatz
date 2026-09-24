Mourad ABOUZAID Les nombres de Lucas et Lehmer sans diviseur primitif Tome 18, no 2 (2006), p. 299-313. &lt;http://jtnb.cedram.org/item?id=JTNB_2006__18_2_299_0&gt;

© Université Bordeaux 1, 2006, tous droits réservés.

L’accès aux articles de la revue « Journal de Théorie des Nombres de Bordeaux » (http://jtnb.cedram.org/), implique l’accord avec les conditions générales d’utilisation (http://jtnb.cedram.org/ legal/). Toute reproduction en tout ou partie cet article sous quelque forme que ce soit pour tout usage autre que l’utilisation à ﬁn strictement personnelle du copiste est constitutive d’une infraction pénale. Toute copie ou impression de ce ﬁchier doit contenir la présente mention de copyright.

# cedram

Article mis en ligne dans le cadre du Centre de diffusion des revues académiques de mathématiques http://www.cedram.org/

Journal de Théorie des Nombres de Bordeaux 18 (2006), 299-313

## Les nombres de Lucas et Lehmer sans diviseur primitif

### par Mourad ABOUZAID

Résumé. Y. Bilu, G. Hanrot et P.M. Voutier ont montré que pour toute paire de Lucas ou de Lehmer (α,β) et pour tout n &gt; 30, les entiers, dits nombres de Lucas (ou de Lehmer) un(α,β) admettaient un diviseur primitif. L’objet de ce papier est de compléter la liste des nombres de Lucas et de Lehmer défectueux donnée par P.M. Voutier, aﬁn d’en avoir une liste exhaustive.

Abstract. Y. Bilu, G. Hanrot et P.M. Voutier showed that for any Lucas or Lehmer’s pair (α,β) and for all n &gt; 30, rational integers un(α,β), said Lucas or Lehmer numbers had a primitive divisor. The purpose of this paper is to complete the list of defective Lucas or Lehmer’s numbers given by P.M. Voutier, so that we have an exhaustive list.

#### 1. Introduction

A la ﬁn du XIXième siècle, Lucas [5], [6] propose une étude poussée des nombres dits de Lucas déﬁnis comme suit : une paire de Lucas est une paire (α,β) d’entiers algébriques racines d’un polynôme de degré deux à discriminant positif, tels que α + β et αβ soient dans Z − {0}, premiers entre eux et tels que α/β ne soit pas une racine de l’unité. A toute paire de Lucas (α,β) on associe une suite d’entiers (un)n∈N∗ dite de nombres de Lucas, déﬁnie par :

αn − βn α − β

∀n ∈ N∗, un = un(α,β) =

.

Lucas en donne de nombreuses propriétés arithmétiques, ainsi que d’importantes applications telles que l’approximation rapides d’entiers quadratiques ou des tests de primalité pour les nombres de Mersenne.

En 1913, Carmichael se penche sur les travaux de Lucas en s’intéressant en particulier aux diviseurs primitifs des nombres de Lucas ([2]). Etant donnée une paire de Lucas (α,β) et un entier n, un diviseur premier de un sera dit primitif s’il ne divise pas le produit (α − β)2u1...un−1. En notant

Manuscrit reçu le 5 octobre 2004.

P l’application qui à un entier associe sont plus grand diviseur premier, Carmichael montre également que pour n &gt; 12, on a

##### P(un) n − 1.

Il en déduit que pour n assez grand, tout nombre un admet un diviseur primitif.

En 1930 dans [4], Lehmer généralise les résultats de Lucas en déﬁnissant ses propres suites : une paire de Lehmer est une paire (α,β) d’entiers algébriques, racines d’un polynôme de degré deux à discriminant strictement positif, tels que (α + β)2 et αβ soient dans Z − {0}, premiers entre eux et tels que α/β ne soit pas une racine de l’unité. A toute paire de Lehmer (α,β) on associe une suite d’entiers (˜un)n∈N∗ dite de nombres de Lehmer déﬁnie par :

(αn − βn)/(α − β) (αn − βn)/(α2 − β2)

si n est impair, si n est pair.

∀n ∈ N∗, u˜n = u˜n(α,β) =

Un diviseur premier de u˜n sera dit primitif s’il ne divise pas le produit (α2 − β2)2u˜1 ...u˜n−1.

En 1955, Ward [10] se penche a son tour sur les nombres de Lehmer, et comme Carmichael l’avait fait pour les nombres de Lucas, il montre que pour n &gt; 18, tout nombre u˜n admet un diviseur primitif. Ce résultat sera amélioré pas Dust qui montre en 1965 dans [3] qu’il suﬃt de prendre n &gt; 12.

En 1962, Schinzel [7] étend la déﬁnition des nombres de Lucas et Lehmer au cas des polynômes de degré deux à discriminant négatifs et montre là encore que pour tout couple (α,β) et pour tout n assez grand, un et u˜n admettent un diviseur primitif. Y. Bilu, G. Hanrot et P.M. Voutier [1] ont montré que c’etait le cas dés que n &gt; 30. P. M. Voutier donne également dans [9] une liste exhaustive des paires de Lucas n-défectueuses pour 4 &lt; n 30, n = 6 et des paires de Lehmer n-défectueuses pour 6 &lt; n 30, n  ∈ {8,10,12}, (on dira qu’une paire (α,β) est n-défectueuse si le nième terme de la suite associée à (α,β) ne possède pas de diviseur primitif).

L’objet de ce papier est de reprendre en détails les démonstrations faites dans [1] aﬁn de combler les trous laissés par Voutier et de donner une liste complète des paires de Lucas et Lehmer défectueuses. Les corrections apportées à [1] seront notées en gras, sauf dans le cas n = 12 où l’approche est un peu diﬀérente.

Remarque : toute paire de Lucas (α,β) est également une paire de Lehmer et

u ˜n (α + β)˜un

si n est impair, si n est pair.

un =

Ainsi, si (α,β) est une paire de Lucas et n ∈ N\{2}, tout nombre premier r est un diviseur primitif de un si et seulement si c’est un diviseur primitif

de u˜n et une paire de Lucas (α,β) est n-défectueuse si et seulement si c’est une paire de Lehmer n-défectueuse.

Au vu de la forme des termes un(α,β) et u˜n(α,β), il est naturel de considérer les polynômes cyclotomiques

Φn(X,Y ) =

(X − e2ikπ/nY )

1 k&lt;n (k,n)=1

et leurs valeurs en (α,β). Ainsi, pour tout n ∈ N∗ on a :

- (1.1) αn − βn = d|n

Φd(α,β),

- (1.2) un = d|n, d =1


Φd(α,β), u˜n =

Φd(α,β).

d|n, d&gt;2

En particulier, pour tout n ∈ N∗, Φn(α,β) divise un et u˜n.

Cela nous permettra, après une étude rapide de l’arithmétique des suites de Lucas et de Lehmer, d’énoncer un critère cyclotomique donnant des restrictions importantes et décisives concernant les paires de Lucas et Lehmer défectueuses. La deuxième partie sera consacrée à l’étude exhaustive des cas laissés de coté par Voutier.

2. Critère cyclotomique

- 2.1. Quelques lemmes préliminaires.


- Proposition 2.1. Soit (α,β) une paire de Lehmer et (˜um)m∈N∗ la suite de Lehmer correspondante. Alors :


- (1) Pour tout m &gt; 0, on a (αβ,u˜m) = 1.
- (2) Si d divise m, alors u˜d divise u˜m et (˜um/u˜d,u˜d) divise m/d.
- (3) Pour tous entiers positifs m et n on a (˜um,u˜n) = u˜(m,n).
- (4) Si un nombre premier r ne divise pas αβ(α2 − β2)2 alors r divise u˜r−1u˜r+1.
- (5) Si un nombre premier r divise u˜m alors r divise u˜mr/u˜m. De plus, si r &gt; 2, alors r divise exactement u˜mr/u˜m (i.e. r2 ne divise pas u˜mr/u˜m).
- (6) Si 4 divise u˜m, alors 2 divise exactement u˜2m/u˜m.
- (7) Si un nombre premier r &gt; 2 divise (α − β)2, alors r divise u˜r. De plus, si r &gt; 3, alors r divise exactement u˜r.
- (8) Si un nombre premier r divise (α + β)2, alors r divise u˜2r. De plus, si r &gt; 3, alors r divise exactement u˜2r.


Démonstration. Pour cette preuve, on notera N1,N2,...,N7 des entiers algébriques dépendant de α, β et des indices des termes des suites (un), (vn) et (˜un) que l’on considère. Soit donc (α,β) une paire de Lehmer et (˜um)m∈N∗ la suite de Lehmer correspondante. On déﬁnit une nouvelle suite (vm)m∈N∗ :

(αm + βm)/(α + β) αm + βm

si m est impair, si m est pair.

∀m ∈ N∗, vm =

- 1 : Pour tout m ∈ N∗ on a : (α + β)2m = α2m + β2m + αβN0 = v2m + αβN0

= (α2m+1 + β2m+1)/(α + β) + αβN1 = v2m+1 + αβN1.

Or par hypothèse, αβ et (α + β)2 sont premiers entre eux donc αβ et vm le sont également. De même pour tout m impair,

u˜m = (αm − βm)/(α − β) = vm−1 + αβN2 et pour m pair,

u˜m = (αm − βm)/((α − β)(α + β)) = vm−1 + αβN3. Donc pour tout m, (αβ,vm) = 1 impose (αβ,u˜m) = 1.

- 2 : Soient m ∈ N et d un diviseur de m. D’après (1.2) il est clair que u˜d divise u˜m. D’autre part, comme αm = (βd + (αd − βd))m/d on a :


m/d

αm − βm αd − βd

m/d k

(αd − βd)k−1βm−kd.

=

k=1

En multipliant de chaque coté par αm−d il vient :

- (2.1) αm−d

u˜m u˜d

=

m d

(αβ)m−d + N4u˜d si m − d est pair,

- (2.2) αm−d(α + β)

u˜m u˜d

=

m d

(αβ)m−d + N5u˜d si m − d est impair. Comme (αβ,u˜d) = 1, l’assertion 2 est démontrée.

- 3 : Soient m et n deux entiers positifs. Il existe s et t dans N tels que tm − sn = (m,n) = d (∗). Notons alors m = dm , n = dn , k = tm et l = sn. D’après (∗), tm − sn = 1 donc t et s, t et n , s et m sont respectivement premiers entre eux. Ainsi (k,l) = d et k − l = (k,l).


D’autre part (αk−βk)(αl+βl)−(αk+βk)(αl−βl) = 2(αβ)l(αk−l−βk−l) donc

- (2.3) u˜kvl − u˜lvk = 2(αβ)lu˜k−l si k − l est pair,
- (2.4) (α + β)2u˜kvl − u˜lvk = 2(αβ)lu˜k−l si k − l et l sont impairs,


- (2.5) u˜kvl − (α + β)2u˜lvk = 2(αβ)lu˜k−l si k − l et k sont impairs.

Si 2 ne divise pas (˜uk,u˜l), d’après l’assertion 1, (˜uk,u˜l) divise u˜k−l. Supposons donc que 2 divise (˜uk,u˜l). Comme u˜2k/u˜k = vk, d’après (2.1) et (2.2), comme αβ et vk sont premiers entre eux, 2 divise vk si k est pair et (α+β)2 si k est impair. Il en va de même pour l donc dans tous les cas, comme αβ est premier avec tous les u˜m, (˜uk,u˜l) divise u˜k−l. Par ailleurs, comme k − l divise k et l, u˜k−l divise (˜uk,u˜l), d’où l’égalité.

4 : Soit r un nombre premier ne divisant pas αβ(α2 − β2)2. Si r &gt; 2, on a

(α2 − β2)2u˜r−1u˜r+1 = (αr−1 − βr−1)(αr+1 − βr+1)

= α2r + β2r − (αβ)r−1(α2 + β2).

Or comme r ne divise pas αβ, d’après le petit théorème de Fermat, il vient : (α − β)2(α + β)2u˜r−1u˜r+1 ≡ 0 mod r,

Et comme r est premier avec (α − β)2(α + β)2, r divise u˜r−1u˜r+1. Pour r = 2, on a :

u˜r−1u˜r+1 = u˜3 = α2 + αβ + β2 = (α + β)2 − αβ.

Donc si 2 ne divise ni u˜3 ni αβ, alors 2 divise (α + β)2, ce qui prouve l’assertion 4.

5 : Soient m ∈ N∗ et r un nombre premier. Comme dans la preuve du 2, on a :

- (2.6)

αrm − βrm αm − βm

=

r−1

k=1

r k

(αm − βm)k−1βm(r−k) + (αm − βm)r−1.

Or pour tout k ∈ {1,...,r −1}, r divise

r k

. De plus, αm −βm = N6u˜m. Donc si r divise u˜m alors r divise (αrm − βrm)/(αm − βm) = u˜rm/u˜m.

D’autre part, si r &gt; 2, de (2.6) on tire également

- (2.7) αm(r−1)


u˜rm u˜m −r(αm−βm)N7−(αm−βm)r−1αm(r−1) = r(αβ)m(r−1).

Donc si r divise u˜m alors r divise αm − βm et comme (αβ,u˜m) = 1, r2 ne peut diviser u˜rm/u˜m.

- 6 : soit m ∈ N∗ tel que 4 divise u˜m. Alors, α2m − β2m


= 2βm + (αm − βm).

αm − βm

Or si m est pair, (α2m − β2m)/(αm − βm) = u˜2m/u˜m. Donc si 4 divise u˜m alors 4 divise (αm − βm) mais 4 ne divise pas 2βm car (αβ,u˜m) = 1. Donc 2 divise exactement u˜2m/u˜m.

Par ailleurs, si m est impair, (α2m −β2m)/(αm −βm) = (α+β)˜u2m/u˜m. Si 2 ne divise pas (α + β)2, 2 divise donc exactement u˜2m/u˜m. Enﬁn, si 2 divise (α + β)2, alors 2 divise u˜4 = (α + β)2 − 2αβ et d’après l’assertion 3, (˜u4,u˜m) = 1 donc 2 ne peut pas diviser u˜m.

- 7 : soit r &gt; 2 un nombre premier. En posant m = 1 dans l’équation (2.6) il vient :

u˜r =

αr − βr α − β

=

r−1

k=1

r k

(α − β)k−1β(r−k) + (α − β)r−1.

Donc si r divise (α − β)2 alors r divise u˜r. De plus, si r &gt; 3, r2 divise tous les termes du second membre de l’équation précédente sauf pour k = 1. Donc r2 ne peut diviser u˜r.

- 8 : le raisonnement est le même que pour le cas précédent en posant ici


##### m = 2.

- Corollaire 2.1. Soit (α,β) une paire de Lehmer et (˜um)m∈N∗ la suite de Lehmer correspondante. Pour tout nombre premier r qui ne divise pas αβ il existe un entier positif m tel que r divise u˜m.

Démonstration. Soit r un nombre premier qui ne divise pas αβ. Alors d’après les assertions 4, 7 et 8, r divise u˜r−1u˜r+1u˜ru˜2r. Il existe donc m &gt; 0 tel que r divise u˜m.

Notons mr le plus petit entier positif ayant cette propriété.

- Corollaire 2.2. Soit (α,β) une paire de Lehmer et (˜um)m∈N∗ la suite de Lehmer correspondante. Alors pour tout entier r ne divisant pas αβ, on a

(2.8) r|u˜m ⇔ mr|m. Démonstration. (⇐) : d’après l’assertion 2, si mr divise m alors u˜mr divise u˜m. Or par déﬁnition, r divise u˜mr donc r divise u˜m.

(⇒) : d’après l’assertion 3, si r divise u˜m alors r divise (˜umr,u˜m) = u˜(mr,m). Or mr étant minimal, mr (mr,m), ce qui n’est possible que si mr divise m.

- Corollaire 2.3. Soit (α,β) une paire de Lehmer et (˜um)m∈N∗ la suite de Lehmer correspondante. Alors pour tout entier r ne divisant pas αβ, on a


- (2.9) mr = r si r &gt; 2 et r|(α − β)2,
- (2.10) mr = 2r si r|(α + β)2,
- (2.11) mr|(r − 1) ou mr|(r + 1) sinon.


Démonstration. Formule (2.9) : si r &gt; 2 et r divise (α − β)2 alors d’après l’assertion 7, r divise u˜r. De plus, d’après (2.8), mr divise r donc mr = r. Formule (2.11) : pour r &gt; 2, si l’on est pas dans les cas (2.9) ou (2.10), d’après l’assertion 4, r divise u˜r−1u˜r+1. D’après (2.8), mr divise donc (r−1) ou (r + 1). D’autre part, pour r = 2, si 2 ne divise pas (α + β)2, alors 2 ne divise pas non plus (α − β)2 et toujours d’après l’assertion 4, 2 divise u˜1u˜3. Formule (2.10) : si r divise (α+β)2, d’après l’assertion 8, r divise u˜2r. Ainsi, d’après (2.8), on a mr = r ou mr = 2r. Montrons qu’alors r ne peut pas diviser u˜r. Si r = 2, alors u˜2 = 1 et il n’y a rien à faire. Si r &gt; 2, on a

##### (2.12) αr − βr ≡ (α − β)r mod r.

Or (α + β)2 et αβ étant premiers entre eux, ((α + β)2,(α − β)2) divise 4 donc si r divise (α+β)2, il est premier avec (α−β). En divisant l’équation

##### (2.12) il vient u˜r ≡ (α − β)r−1  ≡ 0 mod r.

- Donc r ne divise pas u˜r et mr = 2r. En particulier, si 2 ne divise pas αβ alors


4 3

si 2|(α2 − β2)2, sinon.

###### (2.13) m2 =

et si 3 ne divise pas αβ alors

- 3 ou 6
- 4


si 3|(α2 − β2)2, sinon.

###### (2.14) m3 =

- Proposition 2.2. Soit (α,β) une paire de Lehmer et soit r un diviseur premier de Φn(α,β), n &gt; 2. Alors r ne divise pas αβ et il existe k 0 tel que n = mrrk.


Démonstration. Soient n &gt; 2 et r un diviseur premier de Φn = Φn(α,β). Comme Φn divise u˜n, d’après l’assertion 1 de la proposition 2.1, r ne divise pas αβ. D’après le corollaire 2.2, mr divise n. Il existe donc t &gt; 0 et k 0 tels que (t,r) = 1 et n = mrtrk. Supposons alors que t &gt; 1. Toujours d’après le corollaire 2.2, r divise u˜n/t. De plus, comme n/t &lt; n, l’entier Φn divise encore u˜n/u˜n/t et donc r divise également u˜n/u˜n/t. D’après l’assertion 2 de la propostion 2.1, il vient alors que r divise n/tn = t, ce qui est exclu. Donc

##### t = 1 et n = mrrk.

- 2.2. Le critère cyclotomique. Rappelons que pour un entier n ﬁxés, une paire de Lehmer (α,β) sera dite n-défectueuse si le nième terme de la suite de Lehmer associée à (α,β) n’admet pas de diviseur primitif. D’autre part, pour n dans N∗ notons P(n) le plus grand diviseur premier de n et P (n) = P(n/(n,3)). On peut alors énoncer le théorème suivant.


Théorème 2.1. (Critère cyclotomique) Soit n &gt; 4 un entier distinct de 6 et 12. Une paire de Lehmer (α,β) est n-défectueuse si et seulement si Φn(α,β) ∈ {±1,±P (n)}. De plus, une paire de Lehmer (α,β) est 12défectueuse si et seulement si Φ12(α,β) ∈ {±1,±2,±3,±6}.

Démonstration. (⇒) : soit n ∈ N∗ tel que n &gt; 4 et n = 6 et soit (α,β) une paire de Lehmer n-défectueuse. Soit r un diviseur premier de Φn. On

- a donc r|u˜n et d’après la proposition précédente, r ne divise pas αβ et il existe k 0 tel que n = mrrk. Comme u˜n n’admet pas de diviseur primitif, par minimalité de mr il vient :


- (2.15) n = mrrk avec k 1, ou
- (2.16) n = mr et r|(α2 − β2)2. D’après le corollaire 2.3, on a donc :
- (2.17) r = P (n) 2 ou 3


si n = 12, si n = 12.

Il nous reste à montrer que r divise exactement Φn. Pour cela, on distingue les cas (2.15) et (2.16) :

- n = mrrk, k 1 : tout d’abord, comme mr divise n/r, d’après le corollaire 2.2, r divise u˜n/r. On distingue alors les cas r &gt; 2 et r = 2 :


- Si r &gt; 2, d’après l’assertion 5 de la proposition 2.1, il vient que r

divise exactement u˜n/u˜n/r. Comme Φn divise également u˜n/u˜n/r, r divise exactement Φn.

- Si r = 2 et 2 ne divise pas (α2 − β2)2, d’après le corollaire 2.3, on a m2 = 3 et donc n = 3.2k, k 2 (car n = 6). Par ailleurs, Φ3 = u˜3 = α2 + β2 − αβ. Donc comme 2 ne divise ni αβ ni α2 + β2, Φ3 est pair. De plus, Φ3 − Φ6 = 2αβ ≡ 2 mod 4. Donc 4 divise Φ3 ou Φ6 et donc 4 divise u˜3 ou u˜6. Dans tous les cas, 4 divise u˜6 (car 3|6 ⇒ u˜3|u˜6 d’après l’assertion 2 de la proposition 2.1). Enﬁn, toujours d’après l’assertion 2 de la proposition 2.1, comme 6 divise n/2, 4 divise également u˜n/2 et d’après la proposition 2.1, 6, 2 divise exactement u˜n/u˜n/2. Il en est donc de même pour Φn.
- Enﬁn, si r = 2 et 2|(α2−β2)2, d’après le corollaire 2.3, m2 = 4 et donc n = 2k, k 3. On démontre par récurrence sur k que pour tout k 3,


2 divise exactement Φ2k. En eﬀet, comme 2 divise (α − β)2(α + β)2, 2 divise l’un des deux facteurs et donc 2 divise α2+β2 = (α−β)2+2αβ = (α + β)2 − 2αβ. Ainsi, 4 divise (α2 + β2)2 = α4 + β4 + 2(αβ)2. Donc comme αβ ≡ 2 mod 4, 2 divise exactement Φ8 = α4 + β4. On montre de même que si 2 divise α2k−1 +β2k−1 = Φ2k alors 2 divise exactement α2k + β2k = Φ2k+1.

##### • n = mr et r|(α2 − β2)2 : comme n  ∈ {3,4,6}, alors r &gt; 3. D’après les

assertions 7 et 8 de la proposition 2.1, r divise donc exactement u˜n = u˜mr, ce qui termine la première partie de la démonstration.

Implication (⇐) : soit n ∈ N∗ tel que n &gt; 4 et n = 6 et soit (α,β) une paire de Lehmer telle que

{±1,±P (n)} {±1,±2,±3,±6}

si n = 12, si n = 12.

- (2.18) Φn ∈


Montrons qu’alors, (α,β) est n-défectueuse.

Soit r un diviseur premier de u˜n. D’après (1.2), u˜n apparait comme étant un élement du groupe multiplicatif engendré par les {Φm, m &gt; 2, m|n}, (α +β)2 et (α −β)2. Donc r divise l’un de ces nombres. Mais alors r divise

(α2−β2)2 1 k&lt;n u˜k et ça n’est pas un diviseur primitif de u˜n. Et si r divise Φn alors d’après (2.18), r vériﬁe (2.17). En particulier, r|n. Si mr &lt; n alors

- par déﬁnition de mr, r n’est pas un diviseur primitif de u˜n et si mr = n, d’après le corollaire 2.3, r divise (α2 −β2)2 ce qui prouve encore que r n’est
- pas un diviseur primitif de u˜n et qui termine la démonstration du théorème


- 2.1.

3. Les paires de Lucas et Lehmer défectueuses

Dans la suite, les paires de Lehmer (α,β) défectueuses seront données par un couple (a,b) tel que α,β =

√a±

√

b

2 . Par ailleurs, on notera p = (α + β)2 et q = αβ = 0. Ainsi, a = p et b = p − 4q. De même, les paires de Lucas (α,β) défectueuses seront données par un couple (a,b) tel que α,β = a±

√

b

2 . Par ailleurs, on notera m = α + β = √p et q = αβ = 0. Ainsi, a = m et b = m2 − 4q.

- 3.1. Restrictions. Deux paires de Lucas (α1,β2) et (α2,β2) seront dites équivalentes si α1/α2 = β1/β2 = ±1. Deux paires de Lehmer (α1,β2) et (α2,β2) seront dites équivalentes si α1/α2 = β1/β2 ∈ {±1,±i}. Si (α1,β2) et (α2,β2) sont deux paires de Lucas (resp. Lehmer) équivalentes, un(α1,β1) = ±un(α2,β2) (resp. u˜n(α1,β1) = ±u˜n(α2,β2)). Ainsi, si une paire est ndéfectueuse pour un n donné, il en est de même pour toute paire équivalente,


et l’on pourra parfois choisir le signe de un (resp. u˜n). D’autre part, α/β n’étant pas une racine de l’unité, on a nécessairement

##### (3.1) (p,q)  ∈ {±(1,1),±(2,1),±(3,1),±(4,1)}.

En eﬀet, si l’on note γ = α/β, comme α et β sont les racines du polynôme X2 −

√pX + q, on vériﬁe rapidement que γ et γ−1 sont les racines du polynôme qX2−(p−2q)X +q ∈ Z[X]. Donc γ est un nombre algébrique de degré au plus 2 et p et q étant premiers entre eux, γ est une racine k-ième de l’unité si et seulement si φ(k) 2, i.e. q = ±1 et |p − 2q| 2, ce qui correspond exactement aux cas exclus dans (3.1).

Clairement, si (α,β) est une paire de Lucas, quitte à changer (α,β) en une paire équivalente, on peut supposer m &gt; 0 et comme m = √p, il vient :

##### (3.2) (m,q)  ∈ {(1,1),(2,1)}.

Enﬁn, d’après l’assertion 1 de la proposition 2.1, si (α,β) est une paire de Lehmer, on a :

##### (3.3) (˜un,q) = (Φn,q) = (p,q) = 1.

- 3.2. Cas n = 2. Toute paire de Lehmer est 2-défectueuse car u˜2 = 1. Soit (α,β) une paire de Lucas 2-défectueuse. Comme u1 = 1, tout


nombre premier r divisant u2 divise (α−β)2. Or avec les notations précédentes, il vient :

α2 − β2 α − β

= α + β = m et

u2 =

(α − β)2 = (α + β)2 − 4αβ = m2 − 4q. Ainsi, m et q étant premiers entre eux, r ne peut qu’être égal a 2. Quitte à changer (α,β) en (−α,−β), on peut supposer que u2 est positif. Il existe donc un entier naturel k tel que u2 = 2k. Le couple (a,b) associé à la paire (α,β) est donc de la forme (2k,4k − 4q).

On distingue alors les cas k = 0 et k 1 :

- k = 0 : (a,b) = (1,1 − 4q) et (3.2) impose q = 1.
- k 1 : (a,b) = (2k,4k − 4q) et (3.3) impose q ≡ 1 mod 2. Pour k = 1, (3.2) impose égalment q = 1.


- 3.3. Cas n = 3. Soit (α,β) une paire de Lehmer 3-défectueuse. On a u˜3 = p − q. Comme u˜1 = u˜2 = 1, tout diviseur premier r de u˜3 divise (α2 − β2)2 = (˜u3 + q)(˜u3 − 3q). D’après (3.3), on a donc nécessairement r = 3. Quitte à remplacer (α,β) par (iα,iβ), on peut supposer que u˜3 &gt; 0. Il existe donc k 0 tel que u˜3 = 3k et p = 3k+q. Le couple (a,b) = (p,p−4q) est donc de la forme (3k + q,3k − 3q).


- k = 0 : (a,b) = (1 + q,1 − 3q) et (3.1) impose q = 1.
- k 1 : (a,b) = (3k + q,3k − 3q) et (3.3) impose q  ≡ 0 mod 3. Pour k = 1, (3.1) impose également q = 1.


Soit (α,β) une paire de Lucas 3-défectueuse. On a u3 = u˜3 = m2 − q, mais contrairement au cas précédent, on ne peut pas supposer u3 &gt; 0. Donc

- u3 = ε3k, ε = ±1, k 0. Ainsi, (a,b) est de la forme (m,4ε3k − 3m2).


- k = 0 : si ε = −1, (a,b) = (m,−4 − 3m2). En particulier, m = 1 est permis. Si ε = 1, (a,b) = (m,4 − 3m2) et q = 0 impose m &gt; 1.
- k 1 : (a,b) = (m,4ε3k − 3m2) et (3.3) impose m  ≡ 0 mod 3. Si ε = k = 1, (3.2) impose également m = 2. En particulier, ε = −1 permet (k,m) = (1,2).


- 3.4. Cas n = 4. Soit (α,β) un paire de Lehmer 4-défectueuse. Comme

- u˜3 = p − q et u˜4 = p − 2q, il vient (˜u3,u˜4) = 1 car (p,q) = 1. Tout diviseur r de u˜4 divise donc (α2 − β2)2 = (˜u4 + 2q)(˜u4 − 2q). Donc r = 2 et quitte à changer (α,β) en une paire équivalente, on peut supposer que
- u˜4 = 2k, k 0. Le couple (a,b) est donc de la forme (2k + 2q,2k − 2q).


- k = 0 : (a,b) = (1 + 2q,1 − 2q) et (3.1) impose q = 1.
- k 1 : (a,b) = (2k + 2q,2k − 2q) et (3.3) impose q ≡ 1 mod 2. Pour k ∈ {1,2}, (3.1) impose également q = 1.


Soit (α,β) un paire de Lucas 4-défectueuse. C’est également une paire de Lehmer 4-défectueuse donc le seul diviseur premier de u˜4 = m2 − 2q est 2. Mais l’on ne peut plus choisir le signe de u˜4, donc u˜4 = ε2k, ε ∈ {±1}, k 0. Le couple (a,b) est donc de la forme (m,ε2k+1 − m2).

- k = 0 : (a,b) = (m,2ε − m2) et 2q = m2 − ε impose m ≡ 1 mod 2 et (3.2) impose m = 1.
- k = 1 : (a,b) = (m,4ε − m2) et 2q = m2 − 2ε impose m ≡ 0 mod 2. Si ε = 1, (3.2) impose également m = 2. En particulier, ε = −1 permet m = 2.
- Si k &gt; 1, 2q = m2 − 2kε impose m ≡ q ≡ 0 mod 2, ce qui est exclu.


- 3.5. Cas n = 5. Soit (α,β) une paire de Lehmer 5-défectueuse. D’après


√5

le critère cyclotomique, Φ5 = (p−η2q)(p−η2q) ∈ {±1,±5}, où η = 1+

2 est l’unité fondamentale de Q(√5). Si Φ5 = ±1, p−η2q est une unité. Il existe donc ε0,ε ∈ {±1} et k 0 tels que p−η2q = ε0ηεk. Si Φ5 = ±5, 5 se ramiﬁe dans Q(√5) donc (5) = p2 où p = (√5). En notant (p − η2q) = si=1 aiei, il vient :

s

(aiai)ei = p2.

i=1

- Donc s = 1 et a1 = a1 = p et il existe ε0,ε ∈ {±1} et k 0 tels que


p − η2q = ε0√5ηkε. Quitte à changer (α,β) en une paire équivalente, on a donc :

- (3.4) p − η2q = −ε(εηε)k ou
- (3.5) p − η2q = −


√5(εηε)k.

En considérant les équations conjuguées dans Q(√5), il vient :

- (3.4) donne p = φk−2ε, q = φk, où (φk) est la suite de Fibonacci. Ainsi, (a,b) = (φk−2ε,φk−2ε − 4φk) et (3.1) impose k 3.
- (3.5) donne p = ψk−2ε, q = ψk, où (ψk) est déﬁnie par ψ0 = 2,ψ1 = 1,ψk+2 = ψk+1 + ψk. On a alors (a,b) = (ψk−2ε,ψk−2ε − 4ψk) et (3.1) impose k = 1.


- 3.6. Cas n = 6. Soit (α,β) une paire de Lehmer 6-défectueuse. On a u˜6 = p2−4pq+3q2. De plus, (˜u5,u˜6) = 1. En eﬀet, u˜5 = p2−3pq+q2, donc tout diviseur r de (˜u5,u˜6) divise u˜6 −u˜5 = q(2q −p). D’après (3.3), r divise p − 2q donc r divise (p − 2q)2 − u˜6 = q2 et r = 1 toujours d’après (3.3). De même, u˜4 = p − 2q, donc (˜u4,u˜6) = 1. Ainsi, comme Φ6 = p − 3q divise u˜6, tout diviseur r de Φ6 divise (α2 −β2)2u˜3 = (Φ6 +3q)(Φ6 −q)(Φ6 +2q). Toujours d’après (3.3), il vient r ∈ {2,3}. Quitte à changer (α,β) en une

paire équivalente, il existe donc l,k 0 tels que Φ6 = 2k3l et (a,b) est de la forme (2k3l + 3q,2k3l − q).

- l = k = 0 : (a,b) = (1 + 3q,1 − q) et (3.1) impose q = 1.
- l = 0, k 1 : (a,b) = (2k + 3q,2k − q) et p = 2k + 3q impose p ≡ q mod 2, donc (3.3) impose q ≡ 1 mod 2.

- Pour k = 1, (3.1) impose q = −1.

– l 1, k = 0 : (a,b) = (3l+3q,3l−q). p = 3l+3q impose q  ≡ 0 mod 3.

- Pour l = 1, (3.1) impose q = −1.


- l 1, k 1 : (a,b) = (2k3l + 3q,2k3l − q) et p = 2k3l + 3q impose q ≡ ±1 mod 6.


Soit (α,β) une paire de Lucas 6-défectueuse. C’est également une paire de Lehmer 6-défectueuse, mais comme plus haut, on ne peut choisir le signe de Φ6. Donc Φ6 = ε2k3l = m2 −3q et (a,b) est de la forme (m, 13(ε2k+23l − m2)).

- l = 0, k = 0 : m2 = ε+3q ≡ ε mod 3 et comme −1 n’est pas un carré modulo 3, il vient ε = 1 et m  ≡ 0 mod 3. De plus, q = 13(m2 −1) donc (3.1) impose m = 1 et m = 2. On a donc (a,b) = (m, 13(4 − m2)) avec m 4, m  ≡ 0 mod 3.

- l = 0, k 1 : m2 − 3q = 2kε, donc m ≡ q mod 2 et (3.3) impose m ≡ 1 mod 2. De plus, m2 ≡ (−1)kε mod 3 donc ε = (−1)k et m  ≡ 0 mod 3. On a donc (a,b) = (m, 13((−2)k+2 − m2)), m ≡ ±1 mod 6 et pour k = 1, (3.2) impose m = 1.

- l = 1 : (a,b) = (m,2k+2ε−m32) et m2 = ε3.2k+3q impose m ≡ 0 mod 3. Pour k 1, m ≡ q mod 2 donc (3.3) impose m ≡ 1 mod 2, i.e. m ≡ 3

mod 6.

- l &gt; 1 : m ≡ 0 mod 3 donc 9 divise 3q = m2 − ε2k3l et donc 3 divise (m,q) ce qui est exclu.


- 3.7. Cas n = 8. Soit (α,β) une paire de Lehmer 8-défectueuse. D’après


le critère cyclotomique, Φ8 = (p − qη√2)(p − qη√2) ∈ {±1,±2}, où η = 1+√2 est l’unité fondamentale de Q(√2). Comme dans le cas n = 5, comme 2 se ramiﬁe dans Q(√2), quitte à changer (α,β) en une paire équivalente, il existe ε ∈ {±1} et k 0 tel que

√2 = −ε(εηε)k

- (3.6) p − qη


ou

- (3.7) p − qη

√2 = −

√2(εηε)k.

En considérant les équations conjuguées dans Q(√2), il vient :

- l’équation (3.6) donne p = ρk−ε, q = πk, où (ρk) est déﬁnie par ρ0 = ρ1 = 1 et ρk+2 = 2ρk+1+ρk et (πk) est donnée par π0 = 0, π1 = 1 et πk+2 = 2πk+1 + πk. Donc (a,b) = (ρk−ε,ρk−ε − 4πk).
- l’équation (3.7) donne p = 2πk−ε, q = ρk et (a,b) = (2πk−ε, 2πk−ε − 4ρk).


Dans les deux cas, (3.1) impose k 2.

3.8. Cas n = 10. Pour tout couple (α,β), Φ10(α,β) = Φ5(−α,β). Ainsi, si (α,β) est une paire de Lehmer 10-défectueuse, d’après le critère cyclotomique, il vient :

Φ10(α,β) = Φ5(−α,β) = (p − η2q )(p − η2q ) ∈ {±1,±5}

où q = −αβ = −q et p = (−α + β)2 = p + 4q. D’après l’étude du cas n = 5, on a donc :

- p = p + 4q = φk−2ε + 4φk, q = −q = −φk. Donc (a,b) = (φk−2ε + 4φk,φk−2ε) et (3.1) impose k 3.
- p = p + 4q = ψk−2ε + 4ψk, q = −q = −ψk. Donc (a,b) = (ψk−2ε + 4ψk,ψk−2ε) et (3.1) impose k = 1.


3.9. Cas n = 12. Soit (α,β) une paire de Lehmer 12-défectueuse. D’après le critère cyclotomique,

Φ12 = (p − qη)(p − qη) ∈ {±1,±2,±3,±6}

où η = 2 + √3 est l’unité fondamentale de Q(√3). Si Φ12 = ±1, p − ηq est une unité. Il existe donc ε0,ε ∈ {±1} et k 0 tels que p − ηq = ε0ηεk. Si Φ12 = ±3, comme 3 se ramiﬁe dans Q(√3), il existe ε0,ε ∈ {±1} et k 0 tels que p−ηq = ε0√3ηεk. Si Φ12 = ±2, en notant θ = 1+√3, on a θ = θη. Donc 2 se ramiﬁe dans Q(√3) et comme pour le cas n = 5, p−ηq est associé a θ. Il existe donc ε0,ε ∈ {±1} et k 0 tels que p − ηq = ε0θηεk. Enﬁn, si Φ12 = ±6, il existe ε0,ε ∈ {±1} et k 0 tels que p − ηq = ε0θ√3ηεk. Quitte à remplacer (α,β) par une paire équivalent, on a donc :

- (3.8) p − ηq = −εηεk p − ηq = −
- (3.9) √3ηεk


- (3.10) p − ηq = −εθηεk ou


(3.11) √3θηεk

p − ηq = −

En considérant les équations conjuguées, il vient p = ζk(i−)ε, q = ζk(i), i ∈ {0,1,2,3} où les suites (ζk(i)) sont déﬁnies par ζk(i+1) = 4ζk(i) − ζk(i−)1 et les valeurs initiales suivantes :

|i<br><br>|0<br><br>|1<br><br>|2|3|
|---|---|---|---|---|
|ζ0(i)|0|1|ε<br><br>|1|
|ζ1(i)|1|2<br><br>|2ε + 1|3ε + 2|


Par ailleurs, p−4q = ζk(i−)ε−4ζk(i) = −ζk(i+)ε. Donc (a,b) = (ζk(i−)ε,−ζk(i+)ε) et (3.1) impose (i,k)  ∈ {(0,0),(0,1),(1,0),(2,0)} et si ε = −1, (i,k) = (2,1).

4. Conclusion On a démontré le théorème suivant :

Théorème 4.1. Toute paire de Lucas est 1-défectueuse et toute paire de Lehmer est 1- et 2-défectueuse.

Pour n ∈ {2,3,4,6}, à équivalence près, toute paire de Lucas n-défectueuse est de la forme ((a + √

√

b)/2) où (a,b) est donné dans la table ci- dessous.

b)/2,(a −

|n<br><br>|(a,b)| |
|---|---|---|
|2|(1,1 − 4q), q = 1|(2k,4k−4q), k &gt; 0, q ≡ 1 mod 2, (k,q) = (1,1)|
|3<br><br>|(m,−4 − 3m2), ( 4 3 ) 1|(m,4.3kε − 3m2), m  ≡ 0 mod 3, k &gt; 0,<br><br>(ε,k,m) = (1,1,2)|
| |m, − m2 , m &gt;| |
|4<br><br>|(m,2ε−m2), m ≡ 1 mod 2, m = 1|(m,4ε − m2), m ≡ 0 mod 2, (ε,m) = (1,2)|
|6<br><br>|(m,(4 − m2)/3), m  ≡ 0 mod 3, m &gt; 3 ( 4 3) 0 mod 3|(m,((−2)k+2 − m2)/3), k &gt; 0, m ≡ ±1 mod 6, (k,m) = (1,1) ( 2 3) 0,|
| |m, ε − m2/ , m ≡<br><br>|m, k+2ε − m2/ , k &gt; m ≡ 3 mod 6|


Pour n ∈ {3,4,5,6,8,10,12}, à équivalence près, toute paire de Lehmer n-défectueuse est de la forme ((√a + √

√

b)/2,(√a −

b)/2) où (a,b) est donné dans la table ci-après.

|n<br><br>|(a,b)| |
|---|---|---|
|3<br><br>|(1 + q,1 − 3q), q = 1|(3k,3k − 3q), k &gt; 0, q  ≡ 0 mod 3, (k,q) = (1,1)|
|4<br><br>|(1 + 2q,1 − 2q), q = 1|(2k + 2q,2k − 2q), k &gt; 0, q ≡ 1 mod 2, (k,q)  ∈ {(1,1),(2,1)}|
|5|(φk−2ε, φk−2ε − 4φk), k &gt; 2<br><br>|(ψk−2ε,ψk−2ε − 4ψk), k = 1|
|6<br><br>|(1 + 3q,1 − q), q = 1 (3 + 3 3 ) 0<br><br>|(2k + 3q,2k − q), k &gt; 0, q ≡ 1 mod 2, (k,q) = (1,−1) (2 3 + 3 2 3 ) 0|
| |l q, l − q , l &gt; , q  ≡ 0 mod 3, (l,q) = (1,−1)|k l q, k l − q , k,l &gt; , q ≡ ±1 mod 6|
|8<br><br>|(ρk−ε,ρk−ε − 4πk), k &gt; 1<br><br>|(2πk−ε,2πk−ε − 4ρk), k &gt; 1|
|10|(φk−2ε + 4φk,φk−2ε), k &gt; 2|(ψk−2ε + 4ψk,ψk−2ε), k = 1|
|12|(ζk(i)ε,−ζk(i+)ε), (i,k)  ∈ {(0,0),(0,1),(1,0),(2,0)},(i,k,ε) = (2,1,−1)| |


−

Rappelons que les suites (φk) et (ψk) sont déﬁnies au paragraphe 3.5, les

suites (ρk) et (πk) sont déﬁnies au paragraphe 3.7 et les suites (ζk(i)), i = 0,1,2,3 sont déﬁnies au paragraphe 3.9.

#### Bibliographie

- [1] Y. Bilu, G. Hanrot, P.M. Voutier, Existence of primitive divisors of Lucas and Lehmer numbers. J. reine angew. Math. 539 (2001), 75–122.
- [2] P.D. Carmichael, On the numerical factors of the arithmetic forms αn ± βn. Ann. Math.

(2) 15 (1913), 30–70.

- [3] L. K. Durst, Exceptional real Lehmer sequences. Paciﬁc J. Math. 9 (1959), 437–41.
- [4] D. H. Lehmer, An extended theory of Lucas’ functions. Ann. of Math. (2) 31 (1930), 419–48.
- [5] E. Lucas, Sur les rapports qui existent entre la théorie des nombres et le calcul intergal. C. R. Acad. Sci. Paris 82 (1876), 1303–5.
- [6] E. Lucas, Théorie des fonctions numériques simplement périodiques. Amer. J. Math. 1

(1878), 184–240, 289–321.

- [7] A. Schinzel, The intrinsic divisors of Lehmer numbers I. Acta Arith. 8 (1963), 213–23.
- [8] C. Stewart, On divisors of Fermat, Fibonacci, Lucas and Lehmer numbers. Proc. London Math. Soc. (3) 35 (1997), 425–447.
- [9] P.M. Voutier, Primitive divisors of Lucas ans Lehmer sequences. Math. Comp. 64 (1995), 869–888.
- [10] M. Ward, The intrinsic divisors of Lehmer numbers. Ann. of Math. (2) 62 (1955), 230–36.
- [11] K. Zsigmondy, Zur Theorie der Potenzreste. Moantsh. Math. 3 (1892), 265–284.


Mourad Abouzaid Université Bordeaux 1 351, cours de la Libération 33405 Talence Cedex, France E-mail: Mourad.Abouzaid@math.u-bordeaux1.fr URL: http://www.math.u-bordeaux1.fr/A2X/


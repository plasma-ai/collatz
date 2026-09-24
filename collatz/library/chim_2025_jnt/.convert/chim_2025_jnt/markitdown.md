Journal of Number Theory 266 (2025) 295–349

Contents lists available at ScienceDirect

Journal  of  Number  Theory

journal homepage:  www.elsevier.com/locate/jnt

General Section

Lower  bounds  for  linear  forms  in  two  p-adic
logarithms

Kwok Chi Chim

Institute of Analysis and Number Theory, Graz University of Technology,
Steyrergasse 30/II, 8010 Graz, Austria

a  r  t  i  c  l  e

i  n  f  o

a  b  s  t  r  a  c  t

Article history:
Received 18 September 2019
Received in revised form 30 June
2024
Accepted 30 July 2024
Available online 21 August 2024
Communicated by L. Smajlovic

MSC:
11J86
11J61

Keywords:
p-adic logarithmic form
Linear forms in logarithms
Baker’s method
Approximation in non-Archimedean
valuations

We  prove  explicit  lower  bounds  for  linear  forms  in  two  p-
adic logarithms. More speciﬁcally, we establish explicit lower
bounds  for  the  p-adic  distance  between  two  integral  powers
of  algebraic  numbers,  that  is,  |Λ|p = |αb1
|p (and
1
corresponding explicit upper bounds for vp(Λ)), where α1, α2
are numbers that are algebraic over Q and b1, b2 are positive
rational integers.
This  work  is  a  p-adic  analogue  of  Gouillon’s  explicit  lower
bounds in the complex case. Our upper bound for vp(Λ) has
an explicit constant of reasonable size and the dependence of
the bound on B (a quantity depending on b1 and b2) is log B,
instead of (log B)2 as in the work of Bugeaud and Laurent in
1996.

− αb2
2

© 2024 The Author. Published by Elsevier Inc. This is an
open access article under the CC BY-NC-ND license
(http://creativecommons .org /licenses /by -nc -nd /4 .0/).

Contents

Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 296
1.
Statements of the results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 297
2.
3. Background on the p-adic setting, multiplicity estimates and the Δ-functions . . . . . . . . . 302
4. Construction of matrices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 307
5. Arithmetic lower bound for |γ|p . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 312

E-mail addresses: chim@math.tugraz.at, chim@alumni.tugraz.at.

https://doi.org/10.1016/j.jnt.2024.07.012
0022-314X/© 2024 The Author.  Published by Elsevier Inc.  This is an open access article under the CC
BY-NC-ND license (http://creativecommons .org /licenses /by -nc -nd /4 .0/).

296

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

6. Analytic upper bound for |γ|p . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 318
Proof of the Main Proposition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 332
7.
Preparation for the proof of Theorem 2.1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 333
8.
Proof of Theorem 2.1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 341
9.
10. Variants of Theorem 2.1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 345
Data availability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 348
Acknowledgments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 348
References . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 348

1.  Introduction

In the 1960s, Baker [1–4] published a series of papers on linear forms in logarithms.

He obtained in [2, Theorem 3] that

|Λ| = |β1 log α1 + . . . + βn log αn| > Ce−(log h)κ

,

where α1, . . . , αn are non-zero algebraic numbers such that log α1, . . . , log αn are linearly
independent over the rationals, β1, . . . , βn are algebraic numbers not all 0 with degrees at
most d, h denotes the maximum of the classical (naive) heights of β1, . . . , βn, κ > 2n + 1
(n ≥ 2) and C = C(n, α1, . . . , αn, κ, d) > 0 is an eﬀectively computable number.

Further  investigations  were  performed  subsequently  by  other  mathematicians.  In
particular,  Baker  and  Wüstholz  [5] reﬁned  the  lower  bound  for  log |Λ|,  where  |Λ|  =
|b1 log α1 + · · · + bn log αn|,  with  an  explicit  constant  C(n, d) and  a  dependence  on
log B,  where  d is  the  degree  of  the  ﬁeld  generated  by  α1, . . . , αn over  Q,  B ≥
max{|b1|, . . . , |bn|, e} and  b1, . . . , bn are  rational  integers  (not  all  0).  This  was  a  vast
improvement  to  lower  bounds  which  had  a  worse  dependence  on  B than  log B or  had
an  additional  factor  of  log Ω(cid:2) (where  Ω(cid:2) = log A1 · · · log An−1 with  Ai being  an  upper
bound for the height of αi) in preceding publications by other mathematicians especially
Baker’s original results [1–4]. The ﬁnal structure for the lower bound for linear forms in
logarithms without an explicit determination of the constant C(n, d) involved has been
established by Wüstholz [26] by applying his theory of multiplicity estimates on group
varieties [27], and the precise determination of that constant is the central aspect of [5]
(see also [6]). Other results on the lower bound of linear forms in n logarithms with a de-
pendence on log B and explicit constants include [19,25]. For an extensive account on the
historical development, see [28]. An extension generalizing studies on logarithmic forms
to the p-adic domain has also been developed. In particular, Kunrui Yu [32–35] obtained
p-adic analogues of the results of Baker and Wüstholz [5] and subsequent improvement.
There  is  also  another  line  of  work  which  starts  with  the  results  of  Mignotte  and
Waldschmidt [20]. With their technique, the dependence on B in the bound is (log B)2
rather  than  log B,  but  the  constants  are  much  smaller.  So  for  many  problems,  lower
bounds  for  linear  forms  in  logarithms  obtained  are  sharper  when  B is  not  too  large
and  are  practical.  In  the  early  1990’s,  Laurent  introduced  his  method  of  interpolation
determinants,  which  when  applied  to  linear  forms  in  two  logarithms  provided  further

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

297

improvements to the size of the constants. In particular, his study in [14] was for n = 2,
with

|Λ| = |b2 log α2 − b1 log α1|,

where α1, α2 ≥ 1 are two real and multiplicatively independent algebraic numbers, b1 and
b2 are rational integers. The lower bound for log |Λ| involves a dependence on (log B)2
(here  B has  a  diﬀerent,  but  analogous,  expression  to  that  of  Baker  and  Wüstholz  [5])
but  the  numerical  constant  C in  the  lower  bound  was  greatly  reduced  to  a  size  of  less
than 100, compared to constants obtained by other results of linear forms in logarithms
for arbitrary n when taking n = 2. Further improvements on the constant were given by
Laurent, Mignotte and Nesterenko in [16] and Laurent in [15]. Bugeaud and Laurent [9]
obtained the p-adic analogue.

In 2006, Gouillon [12] modiﬁed the methodology used in [14] and succeeded in obtain-
ing lower bounds of linear forms in two logarithms where the dependence on B is log B,
while the constant C is of reasonable size.

The purpose of this paper is to obtain an analogue of Gouillon’s results for the non-
Archimedean  case.  We  manage  to  obtain  lower  bounds  where  the  dependence  on  B
(that is, the quantity depending on b1 and b2) is H (which is analogous to log B) and the
explicit  constant  is  of  reasonable  size  using  the  method  of  interpolation  determinants.
This is the ﬁrst explicit result for linear forms in two p-adic logarithms with a dependence
on log B instead of (log B)2 by this method. We shall present our theorem (Theorem 2.1)
and the Main Proposition in Section 2.

2.  Statements of the results

To begin with, we introduce some notations and the setting. Let p be a prime number.
Denote by Qp an algebraic closure of the p-adic ﬁeld Qp. The ﬁeld Qp has the ultrametric
absolute value |x|p = p−vp(x), where vp denotes the unique extension of the standard p-
adic  valuation  in  Qp normalized  by  vp(p)  = 1.  Let  α1,  α2 be  two  numbers  that  are
algebraic over Q and we regard them as elements of the ﬁeld Qp in the p-adic context.

We consider obtaining a lower bound for |Λ|p with

Λ = α1

b1 − α2

b2 ,

where b1 and b2 are positive rational integers. As in the complex case in [14] and [16],
we denote by h(α) the absolute logarithmic height of the complex algebraic number α,
that is,

(cid:2)

h(α) =

1
d

log |a| +

d(cid:3)

i=1

(cid:4)

log max(1, |α(i)|)

,

where the minimal polynomial of α over Q is written as  a

(cid:5)
d

i=1(X − α(i)).

298

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

The  results  depend  in  addition  on  several  parameters  related  to  the  ﬁeld  Kv =
Qp(α1, α2). Denote by e the ramiﬁcation index of the valuation group from Qp to Kv and
denote by f the residue class degree, also known as the inertia degree, of the extension.
Denote by κ ≥ 0 the integer satisfying the inequalities

Put

pκ−1 ≤ 2e
p − 1

< pκ.

D =

[Q(α1, α2) : Q]
f

.

(2.1)

Denote Uv as the multiplicative group of units K∗
Denote by U 1
α1 and α2 belong to Uv, that is

v (formed of x ∈ Kv with vp(x) = 0).
v the subgroup of principal units (for which vp(x − 1) > 0). We assume that

vp(α1) = vp(α2) = 0

in the rest of the paper. Denote by g the smallest positive integer such that

αi

g ∈ U 1
v

(i = 1, 2).

(2.2)

(2.3)

g − 1) > 0 and  vp(α2

g − 1) > 0.  To  show  the  existence,  by  [29,
That  is,  we  have  vp(α1
− 1)  > 0
Lemma  1.3],  there  exists  di ∈ Z with  0  ≤ di < pf − 1 such  that  vp(αiζ di
0
for  i  = 1, 2,  where  ζ0 is  a  (pf − 1)-th  primitive  root  of  unity.  Let  g be  the  smallest
positive  integer  such  that  d0g ≡ 0 mod pf − 1 where  d0 = (d1, d2).  Then  g is  the
smallest  positive  integer  such  that  dig ≡ 0 mod pf − 1 for  i = 1, 2.  By  (2.2),  we  have
0 )g − 1) =
vp(αx
0 )g−2 + · · · + 1) > 0 for i = 1, 2. It should be noted
vp(αiζ di
0
that g divides pf − 1. (See [9, Lemme 4].)

i ζ y) = 0 for all non-negative integers x, y so that vp(αg

0 )g−1 + (αiζ di

− 1) = vp((αiζ di

− 1) + vp((αiζ di

i

Let A1, A2 > 1 be two real numbers such that

(cid:6)

log Ai ≥ max

h(αi),

(cid:7)

log p
D

(i = 1, 2).

Furthermore, we denote

b(cid:2) =

b1
D log A2

+

b2
D log A1

.

We shall state the theorem.

Theorem  2.1. Suppose  that  α1 and  α2 are  multiplicatively  independent.  Then  we  have
the upper bound

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

299

vp(Λ) < C

(cid:9)

(cid:8)

p
p − 1

gD4
(log p)3

(cid:8)

Z1 log p
2D

(cid:9)

+ 4.85 + log D

H log A1 log A2

(2.4)

where

⎧
⎪⎪⎪⎨
⎪⎪⎪⎩

C = 4250,
C = 4650,
(cid:14)

C = 5500

C = 20650,
(cid:6)

(cid:15)

,

p−2
p

H = max

log b(cid:2) + log log p,

Z1 = 4,
Z1 = 3,
Z1 = 3
2 ,
Z1 = 1,

1000 log p
D

, 180

(cid:8)

Moreover, (2.5) can be replaced by

if p = 2,
if p = 3, or if p = 5, e ≥ 2,
if p ≥ 5, e = 1,
if p ≥ 7, e ≥ 2,

(cid:9)

(2.5)

(cid:7)

+ 4.85 + log D

log p

.

(2.6)

Z1 log p
2D

⎧
⎪⎪⎪⎨
⎪⎪⎪⎩

C = 4250,
C = 4650,
(cid:14)

C = 5500

C = 20650,

(cid:15)

,

p−2
p

Z1 = 4,
Z1 = 3,
Z1 = 3
2 ,
Z1 = 1,

if κ ≥ 2,
if κ = 1,

if κ = 0, e = 1,
if κ = 0, e ≥ 2.

(2.7)

The  deduction  for  each  scenario  classiﬁed  in  (2.5) and  that  for  the  corresponding
scenario  classiﬁed  in  (2.7) are  the  same.  This  will  be  evident  when  deducing  (8.22) in
Section 8.2 by referring to (2.1). Therefore, we shall mainly present the proof of (2.5) in
Theorem 2.1 in Section 8 and Section 9.

It should be noted that g ≤ pf − 1, and that the values 1000 and 180 in the expression
of  H in  (2.6) can  be  changed  and  the  value  of  C in  the  upper  bound  will  be  changed
accordingly. For example, if we take
(cid:6)

(cid:7)

(cid:8)

(cid:9)

H = max

log b(cid:2) + log log p,

500 log p
D

, 90

Z1 log p
2D

+ 4.85 + log D

log p

,

(cid:14)
then  C becomes  4690,  4970,  5650
and  21250  for  the  four  scenarios  respectively
in  (2.5) and  (2.7).  Results  of  some  variants  of  Theorem 2.1 are  listed  in  Table 1 in
Section 10.

p−2
p

(cid:15)

If we compare Theorem 2.1 with Théorème 3 from Bugeaud and Laurent [9], we notice
that their ﬁnal constant is much smaller and the dependence on log p is slightly better.
The main diﬀerence however is that our results yield a dependence on H, which is the
best possible, instead of H 2 in their results.

Theorem 2.1 and  the  variants  in  Table 1 are  derived  from  the  Main  Proposition,  to
be stated below, by using appropriate choices of parameters and values of intermediate
constants. The formulation of (2.16) in the Main Proposition comes out of the proof and
is the key for determining the parameters which enter in our ﬁnal results (i.e. Theorem 2.1
and the variants). We state it here to give the reader a ﬂavor of our method. It will be
more evident when we come back to it later. First, let us deﬁne the following additional

300

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

notations and consider the following setting. In the rest of the paper we denote by N0
the set N ∪ {0}.

We ﬁx a g-th primitive root of unity ζ in Qp. [9, Lemme 4] shows that ζ belongs to

the subﬁeld Kv. Using (2.2), we can write α1 and α2 uniquely as

αi = ζ mi θi,

θi ∈ U 1
v

(i = 1, 2)

(2.8)

0 = αiζ d(cid:2)

i for i = 1, 2. Then, we have αi = ζ −d(cid:2)

where m1, m2 are integers determined modulo g and that vp(θ1 −1) > 0 and vp(θ2 −1) >
0 , where d0 = (d1, d2) and ζ0 is a (pf − 1)-th primitive root
0. In fact, we can take ζ = ζ d0
of unity. Then ζ is a g-th primitive root of unity. Write di = d0d(cid:2)
i and let θi be such that
i θi = ζ miθi where 0 ≤ mi < g and
θi = αiζ di
−1) > 0 for i = 1, 2, showing the existence.
by [29, Lemma 1.3] that vp(θi −1) = vp(αiζ di
0
Suppose that αi = ζ m(cid:2)
i) = vp((θi −1) −(θ(cid:2)
i, θ(cid:2)
i θ(cid:2)
v for i = 1, 2. Then vp(θi −θ(cid:2)
−1)) > 0
∈ U 1
i )) > 0 and hence vp(ζ −mi −ζ −m(cid:2)
and thus vp(αi(ζ −mi −ζ −m(cid:2)
i ) > 0. This implies mi = m(cid:2)
i
modulo g and thus θi = θ(cid:2)
i for i = 1, 2, showing the uniqueness. Alternatively, one can
see  that  α1 and  α2 can  be  uniquely  represented  as  in  (2.8) by  applying  (2.2) and  [21,
Proposition 5.3].

i

i

Let  K, L be  in  N with  K ≥ 3 and  let  T1, T2, T3, R1, R2, R3, S1, S2, S3 be  in  N0.  We

set

R = R1 + R2 + R3,

S = S1 + S2 + S3,

T = T1 + T2 + T3

with T ≥ 2. For any pair of positive integers (b1, b2), denote by pu the greatest power of
p that divides simultaneously b1 and b2. That is,

u = vp(gcd(b1, b2)).

(2.9)

Denote

N =

(K + 1)(K + 2)(L + 1)
2

,

(cid:16)B =

Rb2 + Sb1
2K

, Ψ(n) = (R + n)(S + n)(T + 1).

Denote by g0, ω and ω0 real numbers which satisfy the lower bounds:

g0 ≥ 1
4

− gN

12Ψ(g)

,

ω ≥ 1 − gN
2Ψ(g)

,

ω0 ≥ 3Ψ(g)
2gN

.

(2.10)

(2.11)

Suppose that there exist residue classes c1, c2 and c3 modulo g such that the conditions

T1 ≥ K,

Card E1A ≥ K + 1,

(T1 + 1)Card E1B ≥ L + 1,
(T2 + 1)Card E2A ≥ K 2 + 1,

(T2 + 1)Card E2B ≥ 2KL + 1,
(T3 + 1)Card E3 ≥ 3K 2L + 1

(2.12)

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

301

where

E1A = {rb2 + sb1 : 0 ≤ r ≤ R1, 0 ≤ s ≤ S1, m1r + m2s ≡ c1 mod g} ,
(cid:18)

: 0 ≤ r ≤ R1, 0 ≤ s ≤ S1, m1r + m2s ≡ c1 mod g

E2A = {rb2 + sb1 : 0 ≤ r ≤ R2, 0 ≤ s ≤ S2, m1r + m2s ≡ c2 mod g} ,
(cid:18)

: 0 ≤ r ≤ R2, 0 ≤ s ≤ S2, m1r + m2s ≡ c2 mod g

(cid:17)
1 αpκs
αpκr

2

E1B =

(cid:17)
1 αpκs
αpκr

2

E2B =
(cid:17)

E3 =

(rb2 + sb1, αpκr

1 αpκs

2

) : 0 ≤ r ≤ R3, 0 ≤ s ≤ S3, m1r + m2s ≡ c3 mod g

,

,

(cid:18)

are satisﬁed. Furthermore, we introduce

(cid:2)

(cid:19)

(cid:4)

V =

1
4

1 − 1

L + 1

+

1 − 2

L + 1

(K + 2)(L + 1)λ,

(2.13)

where

0 < λ = ηϑ, with η = 1 − 10−50, ϑ =

⎧
⎪⎨

⎪⎩

p − 2
p − 1
pκ
,
2e

,

if p ≥ 5, e = 1,

otherwise.

Since K ≥ 3 and L ≥ 1, we have

V >

1
p − 1

.

(2.14)

(2.15)

Recall again that vp(α1) = vp(α2) = 0 in (2.2). Our Main Proposition is as follows.

Main Proposition. Suppose the following condition holds:

(cid:8)

≥

T +

(cid:9)

K
3

V
2

+

D
e log p

K
3(p − 1)
(cid:9)
(cid:8)

λ +
(cid:8)

N
2

log
(cid:8)

K
3

+
(cid:8)

+ (ωT + ω0)

2 + log

(cid:8)

(cid:8)

log (cid:16)B + log

107(K + 3)L
309ωT

+ 1

(cid:9)

T
KL
(cid:9)(cid:9)

(cid:9)

+

1454
309

+ 1
(cid:9)

(2.16)

+ pκ(L + 1)g0 ((R + g)h(α1) + (S + g)h(α2))

.

Then

|Λ|p > p−(V +u).

(2.17)

302

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Our  results  are  obtained  with  the  use  of  the  interpolation  determinant.  A  square
matrix δ with non-vanishing determinant γ, which is a polynomial in α1 and α2, is ﬁrst
constructed. The square matrix δ used in our proof is similar to that used by Gouillon
[12].  It  consists  of  more  parameters  than  that  used  in  Bugeaud  and  Laurent  [9].  Next,
we determine an analytic upper bound for |γ|p by assuming that (2.17) does not hold, as
well as an arithmetic lower bound for |γ|p. For the arithmetic lower bound we follow a
similar proof from Bugeaud and Laurent [9] (by means of Liouville’s estimate). We obtain
the  analytic  upper  bound  by  proceeding  with  reference  to  the  settings  and  deductions
in  the  proof  of  Bugeaud  and  Laurent  [9] and  the  proof  in  Gouillon  [12,13] (by  means
of  a  p-adic  version  of  Schwarz’s  lemma).  We  get  a  contradiction  from  which  the  Main
Proposition follows. Finally, Theorem 2.1 and the variants in Table 1 are derived from the
Main Proposition by using appropriate choices of parameters and values of intermediate
constants, so that all the required conditions (including (2.16)) are satisﬁed. Compared
with the complex case, in the p-adic setting there are parameters such as p and κ. This
explains why the Main Proposition looks similar but diﬀers from what has been worked
out  in  [9] and  [12].  The  choices  of  parameters,  intermediate  constants  and  subsequent
deductions  are  customized  not  only  to  satisfy  all  conditions  in  our  setting  but  also  to
yield a sharper ﬁnal bound.

The rest of this paper is arranged as follows. A brief description of the p-adic setting,
multiplicity  estimates  and  the  Δ-functions  will  be  presented  in  Section 3.  After  the
construction of the square matrix δ with non-vanishing determinant γ in Section 4, we
proceed with deducing the arithmetic lower bound for |γ|p, analytic upper bound for |γ|p
and  the  Main  Proposition  in  Section 5,  Section 6 and  Section 7 respectively.  Next,  we
derive  Theorem 2.1 using  the  Main Proposition  and  appropriate  choices  of  parameters
in  Section 8 and  Section 9.  Finally,  we  present  results  of  variants  of  Theorem 2.1 in
Section 10.

3.  Background on the p-adic setting, multiplicity estimates and the Δ-functions

In this section, background on the p-adic exponential and logarithmic functions, mul-

tiplicity estimates and the Δ-function will be presented.

3.1.  The p-adic exponential and logarithmic functions

The  convergence  of  exponential  and  logarithmic  functions  is  an  important  issue  in
the p-adic setting. There is a comprehensive description on the p-adic exponential and
logarithmic functions, normal series and functions as well as supernormality in Yu [29,
Sections 1.1–1.3]. We shall make use of some facts described there in our work.

Here we shall brieﬂy present some technical tools about the p-adic exponential function
and the p-adic logarithm. As usual, let Cp be the completion of the algebraic closure of
Qp and B(r) the open disc |x|p < r. Furthermore we introduce Op as the set of x ∈ Cp
such that |x|p ≤ 1 and write M for the set of x ∈ Op such that |x|p < p

p−1 .

− 1

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

303

Some  properties  of  the  exponential  function  ez and  the  logarithm  log z are  derived
which are necessary to deal with the proof of the proposition below. This means that we
have to study the formal power series

Exp(X) =

(cid:3)

n≥0

X n
n!

for the exponential function and at the same time its inverse, the power series

Log(1 + X) =

(cid:3)

n≥1

(−1)n−1X n
n

for the logarithm.

Exp. The formal power series for Exp(X) can be expressed as

Exp(X) = 1 + Xε(X)

(3.1)

for

ε(X) =

(cid:3)

n≥1

X n−1
n!

= 1 +

X
2

+

X 2
3!

+ higher order terms.

We write ez = Exp(X)|X=z. Then (3.1) means that |ez|p = 1 for z ∈ M.

Log. Similar to Exp(X) the formal power series for the logarithm can be rewritten as

Log(1 + X) = Xλ(X)

(3.2)

where

λ(X) =

(cid:3)

n≥1

(−1)n−1X n−1
n

= 1 − X
2

+ higher order terms.

The Log function maps M bijectively onto itself and has the property that the compo-
sition of the two power series Exp(X) and Log(X) give the identity:

z ∈ Mm (cid:7)→ ez ∈ 1 + Mm (cid:7)→ z ∈ Mm,

where M m is the ideal {x ∈ Op : |x|p < p
derives that

− m

p−1 }. We write log(z) = Log(X)|X=z. One

and deduces that

log(1 + z) = zλ(z)

304

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

| log(1 + z)|p = |z|p

for z ∈ M.

Exponential function (1 + X)Y . We deﬁne

(1 + X)Y = Exp(Y log(1 + X))

(3.3)

and easily one sees that the series on the right exists as a formal power series. The reason
is that its constant term is zero and one applies standard results from [8, Chapter IV,
Section 4]. We then deﬁne

(1 + a)z := (1 + X)Y

(cid:20)
(cid:20)

X=a,Y =z

for a ∈ M and z ∈ Op. The main objective is to establish the following statement.

Proposition 3.1. For x ∈ M, z ∈ Op we have

(1 + x)z = 1 + xzv(x, z)

with some power series v(S, T ) ∈ Qp[[S, T ]] such that v(x, z) ∈ Qp with |v(x, z)|p ≤ 1.

Proof. From (3.1) to (3.3) and the deﬁnition above Proposition 3.1 it becomes clear that

(1 + X)Y = 1 + XY λ(X)ε(Y log(1 + X)) = 1 + XY v(X, Y ).

Now  we  evaluate  (1 + X)Y at  X = x  ∈ M and  Y = z ∈ Op,  then  |λ(X)|p ≤ 1 and
|ε(Y log(1 + X))|p ≤ 1 so that |v(X, Y )|p ≤ 1, and that (1 + x)z maps Op into 1 + M.
The latter holds for Z and then by continuity (with respect to the p-adic absolute value)
also for Op. This establishes Proposition 3.1. (cid:2)

3.2.  Multiplicity estimates

We now state the theory of multiplicity estimate. It is an analogue of the theory used
in  [12,13] with  m  = 2.  Let  K be  an  algebraically  closed  ﬁeld  of  characteristic  0.  We
work  with  the  product  group  K2 × K× whose  group  law  is  written  additively  by  the
symbol  +.  For  any  element  (v0, v1) in  K2 and  any  element  w in  K× we  denote  brieﬂy
1, w(cid:2)) we  have
0, v(cid:2)
(v, w)  = (v0, v1, w)  ∈ K2 × K×.  For  (v, w)  = (v0, v1, w), (v(cid:2), w(cid:2))  = (v(cid:2)
(v, w) +(v(cid:2), w(cid:2)) = (v0+v(cid:2)
∂Y be a derivation operating on
the polynomial ring K[X, Y ]. Let T be a non-negative integer. We say that a polynomial
P ∈ K[X, Y ] vanishes to order > T with respect to D on the set Σ ⊆ K2 × K×, if for all
integers 0 ≤ t ≤ T , DtP vanishes identically on Σ.

1, w·w(cid:2)). Let D := ∂
∂X0

0, v1+v(cid:2)

+Y ∂

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

305

Theorem 3.2. Let K, L be in N, T1, T2, T3 be in N0 and let Σ1, Σ2, Σ3 be non-empty ﬁnite
sets  of  K2 × K×.  Denote  by  Σ1 + Σ2 + Σ3 the  sum-set  of  these  three  sets.  Denote  by
μj(W ×K×) and μj(W ×{1}) the number of distinct elements of Σj modulo W ×K× and
W × {1} respectively, where W is a vector subspace of K2. Assume that for all j = 1, 2
and any vector subspace W of K2 with dimension ≤ 2 − j, we have

(cid:9)

(cid:8)

Tj + 1
εj

μj(W × K×) > K j, where εj =

(cid:21)

if (1, 0) /∈ W,

1,
0, otherwise.

(3.4)

Assume further that for all j = 1, 2, 3 and any vector subspace W of K2 with dimension
≤ 3 − j, we have

(Tj + 1) μj(W × {1}) > jK j−1L.

(3.5)

Then  any  polynomial  P ∈ K[X, Y ] of  total  degree  ≤ K in  X and  of  degree  ≤ L in  Y
which vanishes on Σ1 + Σ2 + Σ3 to order > T1 + T2 + T3 with respect to D is identically
zero.

Proof. The proof for K = C is in [12, Theorem 3.1] and [13, Théorème 2.1]. By Lefschetz’s
principle  [10],  the  theorem  in  [12,13] holds  for  any  algebraically  closed  ﬁeld  K with
characteristic 0 described above. (cid:2)

3.3.  The Δ-functions and a variation

We shall present the Δ-functions and a variation. Deﬁne for any z ∈ C and any n ∈ N0

the functions Δ, which were introduced by Feldman [11], by

Δ(z; n) =

(z + 1) · · · (z + n)
n!

,

for  any  n  ∈ N,  and  Δ(z; 0)  = 1 for  n  = 0.  It  is  clear  that  Δ(z; n) takes  integer  value
for all z ∈ Z. It should also be noted that Δ(z; 0), Δ(z; 1), . . . , Δ(z; n) forms a basis for
the vector space of polynomials of degree ≤ n. Several variations of the Δ-function were
used in the literature, such as in [18,24]. In this paper we adopt the following variation.
For any a ∈ N0 and any b ∈ N we deﬁne the polynomial Δ(z; b, a) ∈ Q[z] of degree a by

Δ(z; b, a) = Δ(z; b)qΔ(z; r),

where by Euclidean division a = bq + r with 0 ≤ r < b. For any c ∈ N0 we denote

π(z; b, a, c) =

(cid:9)

c

(cid:8)

d
dz

1
c!

Δ(z; b, a) =

(cid:9)

c

(cid:8)

d
dz

1
c!

Δ(z; b)qΔ(z; r).

We write ν(b) for the least common multiple of 1, 2, . . . , b. Finally, denote

306

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Δ(l; b, a, c) = ν(b)cπ(l; b, a, c).

(3.6)

The following is a nice property of Δ(l; b, a, c).

Lemma 3.3. Let a, c be in N0 and b be in N. Then for any l ∈ N0, Δ(l; b, a, c) ∈ Z.

Proof. We modify the proof of [13, Lemme 3.2]. Since the degree of Δ(l; b, a) as a poly-
nomial  in  l is  equal  to  a,  it  is  trivial  that  Δ(l; b, a, c)  = 0  ∈ Z when  c  > a.  We  thus
assume that c ≤ a in what follows.
(cid:24)
First,  we  note  that  0  ≤ r < b and  notice  that  vp(b!)  =
Therefore,

(cid:22)∞

pu≤b

b
pu

b
pu

(cid:22)

u=1

=

.

(cid:23)

(cid:24)

(cid:23)

vp(b!qr!) =

(cid:8)

(cid:25)

(cid:3)

q

pu≤b

(cid:26)

(cid:25)

+

r
pu

b
pu

(cid:26)(cid:9)

.

(3.7)

Next,  denote  by  P = ((l + 1) · · · (l + b))q (l + 1) · · · (l + r) the  product  of  a terms  of
rational integers and denote by ρu the number of terms in P which are multiple of pu.
We have

vp(P ) = vp

(cid:8)(cid:8)

(l + b)!
l!

(cid:9)

(cid:9)

q (l + r)!
l!

∞(cid:3)

(cid:3)

=

ρu =

ρu,

u=1

pu≤b

where

(cid:8)(cid:25)

(cid:26)

(cid:25)

−

l
pu

l + b
pu

(cid:26)(cid:9)

(cid:8)(cid:25)

+

(cid:26)

(cid:25)

−

l
pu

l + r
pu

(cid:26)(cid:9)

(cid:25)

≥ q

(cid:26)

(cid:25)

+

(cid:26)

r
pu

b
pu

ρu = q

for all u ≥ 1.

If c out of a terms of numbers from P are deleted and if P (cid:2) denotes the product of the
remaining a − c terms of numbers, we have

vp(P (cid:2)) ≥

(cid:3)

pu≤b

max{ρu − c, 0} ≥

(cid:6)

(cid:25)

max

q

(cid:26)

(cid:25)

+

r
pu

b
pu

(cid:26)

(cid:7)

− c, 0

.

(cid:3)

pu≤b

We note that

Δ(l; b, a, c) =

ν(b)c
b!qr!

((l + 1) · · · (l + b))q (l + 1) · · · (l + r)

(cid:3)

(cid:27)

(l + j1)−1 · · · (l + jc)−1
(cid:30)
(cid:28)(cid:29)

(cid:31)

a
c

terms

(3.8)

(3.9)

where the summation is over all the
the sequence (fn)a
times,  in  sequel.  By  (3.6),  (3.7),  (3.8) and  the  fact  that  vp(ν(b)) =
that

possible selections of c integers j1, . . . , jc from
n=1 = (1, . . . , b, . . . , 1, . . . , b, 1, . . . , r), in which 1, . . . , b is repeated q
pu≤b 1,  it  follows

(cid:22)

(cid:31)
a
c

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

307

vp (Δ(l; b, a, c)) ≥ c · vp(ν(b)) − vp(b!qr!) +

(cid:3)

(cid:6)

(cid:25)

max

q

(cid:26)

(cid:25)

+

r
pu

b
pu

(cid:26)

(cid:7)

− c, 0

(cid:6)

(cid:8)

(cid:25)

max

0, c −

q

(cid:26)(cid:9)(cid:7)

pu≤b
(cid:25)
(cid:26)

+

r
pu

b
pu

=

(cid:3)

pu≤b

≥ 0.

Therefore, Lemma 3.3 follows. (cid:2)

The following lemma reveals an upper bound for |Δ(l; b, a, c)| when c ≤ a.

Lemma 3.4. Let a, c, q, r, l be in N0 and b be in N with a = bq + r, r < b and c ≤ a. Then
we have

|Δ(l; b, a, c)| < e

107bc
103

(cid:9)

(cid:8)

a
c

(l + b)a−c
ba

ea+b.

Proof. Using (3.9), we have

Δ(l; b, a, c) = ν(b)cΔ(l; b, a)

(cid:3)

(cid:27)

(l + j1)−1 · · · (l + jc)−1
(cid:28)(cid:29)
(cid:30)
(a
c) terms

.

Since ji ≤ b for all 1 ≤ i ≤ c, we get Δ(l; b, a)(l + j1)−1 · · · (l + jc)−1 ≤ (l+b)a−c
(cid:14)
b!qr!
the Taylor expansion of ex, we have eb = 1 +b +· · ·+ br
bb
r! +· · ·+ bb
b! +· · · so that
b!
ebqeb ≤ ea+b and thus  1
ba ea+b. Finally, we use ν(b) < exp(1.03883b) < exp
b!qr!
(see [32, p.62, (10.17)] and [23, p.71, (3.35)]). Therefore Lemma 3.4 follows. (cid:2)

. By using
(cid:15)
br
≤
r!
(cid:31)
107b
103

≤ 1

q (cid:31)

4.  Construction of matrices M, M,  !M and δ

Our  goal  in  this  section  is  to  obtain  a  square  matrix  δ with  det δ (cid:10)= 0 under  the
conditions  in  (2.12).  Then  we  shall  deduce  the  arithmetic  lower  bound  and  analytic
upper bound for |γ|p = | det δ|p in Sections 5 and 6 respectively.

Recall N and Ψ(1) as deﬁned in (2.10). To begin with, we construct a matrix, denoted

by M, of size N × Ψ(1) with N ≤ Ψ(1) whose entries are

(cid:2)

Dt

(cid:4)

(cid:20)
(cid:20)
(cid:20)

X k0
0
k0!

X k1

1 Y l

(0,rb2+sb1,αpκr

1 αpκ s

2

) = (rb2 + sb1)k1 lt−k0

(cid:9)

(cid:8)

t
k0

1 αpκsl
αpκrl

2

(4.1)

where (k0, k1, l) with 0 ≤ k0 + k1 ≤ K, 0 ≤ l ≤ L is the row index, while (r, s, t) with
0 ≤ r ≤ R,  0 ≤ s ≤ S,  0 ≤ t ≤ T is  the  column  index  (with  k0, k1, l, r, s, t ∈ N0)  and
where κ is as deﬁned in (2.1). Here we are considering α1 and α2 as elements of C.

Note that M is analogue to that constructed in [12,13] with α1 and α2 there replaced
by αpκ
1 and αpκ
2 . Next, we extract a matrix M, formed by columns (r, s, t) of M satisfying
m1r + m2s ≡ c modulo g, where c = c1 + c2 + c3 and c1, c2 and c3 are ﬁxed integers such

308

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

that the conditions in (2.12) hold. The ordering of the rows and columns for M and M
are not important.

Lemma 4.1. The matrix M has maximal rank, equal to the number of rows N .

1 and αpκ

2 , and the subsequent changes also made to the sets Σ1, Σ2 and Σ3.

Proof. The proof follows along the same lines as in [13] with α1 and α2 there replaced
by αpκ
We  proceed  by  contradiction  assuming  that  rank(M)  < N .  Then  there  exist  λ1, . . . ,
λN ∈ C,  not  all  zero,  such  that  if  we  denote  by  Li (i = 1, . . . , N )  the  rows  of M,  we
have the linear relationship

N(cid:3)

i=1

λiLi = 0,

where 0 is a zero row vector. Let P be the polynomial

P =

N(cid:3)

i=1

λi

X k0,i
0
k0,i!

X k1,i

1 Y li .

Note  that  P is  not  a  zero  polynomial.  Besides,  by  deﬁnition  0  ≤ k0,i + k1,i ≤ K and
0 ≤ li ≤ L for all i = 1, . . . , N , so that

degX P = max
1≤i≤N

{k0,i + k1,i} ≤ K,

degY P = max
1≤i≤N

{li} ≤ L.

Besides, we also notice that DtP vanishes on the set

ΣRS = {(0, rb2 + sb1, αpκr

1 αpκs

2

) : 0 ≤ r ≤ R, 0 ≤ s ≤ S, m1r + m2s ≡ c mod g}

for all 0 ≤ t ≤ T . Now, let Σ1, Σ2 and Σ3 be the sets

Σ1 = {(0, rb2 + sb1, αpκr
Σ2 = {(0, rb2 + sb1, αpκr
Σ3 = {(0, rb2 + sb1, αpκr

1 αpκs
1 αpκs
1 αpκs

2

2

2

) : 0 ≤ r ≤ R1, 0 ≤ s ≤ S1, m1r + m2s ≡ c1 mod g},

) : 0 ≤ r ≤ R2, 0 ≤ s ≤ S2, m1r + m2s ≡ c2 mod g},

) : 0 ≤ r ≤ R3, 0 ≤ s ≤ S3, m1r + m2s ≡ c3 mod g}

with c1 + c2 + c3 ≡ c mod g.

Observe that all these sets are subsets of C2 × C×. It can be easily checked that

ΣRS ⊇ Σ1 + Σ2 + Σ3

since R = R1 + R2 + R3, S = S1 + S2 + S3 and c = c1 + c2 + c3. Observe that Σ1 + Σ2 + Σ3
is deﬁned as in Section 3.2. It follows that the polynomial P vanishes on Σ1 + Σ2 + Σ3
with order > T = T1 + T2 + T3 with respect to the derivation D.

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

309

We shall now apply Theorem 3.2 with K = C to obtain a contradiction by verifying
assumptions (3.4) and (3.5) of Theorem 3.2. For this we recall that W is a subspace of
C2. We ﬁrst check the assumption (3.4). There are three scenarios.

For j = 1, the dimension of W must be ≤ 1. Two of the three scenarios arise here, as

we have either (1, 0)  /∈ W , or (1, 0) ∈ W . If (1, 0)  /∈ W , we have to check that

(T1 + 1) μ1(W × C×) ≥ K + 1.

(4.2)

As  μ1(W × C×) ≥ 1,  assumption  (4.2) is  therefore  implied  by  the  inequality  T1 ≥ K,
which is the ﬁrst condition in (2.12). Therefore, assumption (4.2) is veriﬁed. If (1, 0) ∈ W ,
we have a check on the inequality

μ1(W × C×) ≥ K + 1.

(4.3)

Since dim W ≤ 1, it is necessary that W = C × {0}. So, μ1(C × {0} × C×) = Card E1A.
Assumption (4.3) is thus implied by the second condition in (2.12).

For j = 2, we have dim W ≤ 0 and hence W = {(0, 0)}. With εj = 1, we have a check

on the inequality

(T2 + 1) μ2({(0, 0)} × C×) ≥ K 2 + 1.

(4.4)

Since μ2({(0, 0)} × C×) = Card E2A, the ﬁfth condition in (2.12) implies (4.4).

By  a  similar  deduction,  we  can  check  that  the  third,  fourth  and sixth  condition
in  (2.12) imply  assumption  (3.5).  According  to  Theorem 3.2,  P is  a  zero  polynomial.
However,  it  contradicts  the  fact  that  λi
(i  = 1, . . . , N ) are  not  all  zero.  Therefore,
rank(M) = N . (cid:2)

Now  we  follow  a  similar  argument  as  in  [12,  p.131] to  modify M.  First  we  perform
row operations to translate the term (rb2 + sb1)k1 in (4.1) to Δ(rb2 + sb1; k1) to obtain
the ﬁrst intermediate matrix whose entries are

Δ(rb2 + sb1; k1)lt−k0

(cid:9)

(cid:8)

t
k0

1 αpκsl
αpκrl

2

(4.5)

while  its  rank  stays  the  same  as  rank(M).  Next,  we  are  about  to  replace  lt−k0 by
π(l; T (cid:2), t, k0),  where  T (cid:2) ∈ N is  a  parameter  with  T (cid:2) < T to  be  chosen  in  Section 7.
Note that

lt−k0

(cid:9)

(cid:8)

t
k0

=

1
k0!

(cid:8)

d
dl

(cid:9)

k0

lt.

We  shall  make  use  of  Lemma 4.2 (which  corresponds  to  [12,  Lemma  4.2])  below  and
replace lt by a well chosen polynomial with the same degree.

310

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Lemma 4.2. Let T, T (cid:2) be in N with T (cid:2) < T . Let Q ∈ GLT +1(Q) be the matrix deﬁned by

(1, z, . . . , zT )Q = (Δ(z; T (cid:2), 0), . . . , Δ(z; T (cid:2), T )).

(4.6)

Then for any l, k0, t ∈ N0 with t ≤ T ,

π(l; T (cid:2), t, k0) =

(cid:9)

(cid:8)

ν
k0

qν,t

T(cid:3)

ν=0

lν−k0,

where the qν,t are the entries of Q.

Proof. Since each of Δ(z; T (cid:2), 0), . . . , Δ(z; T (cid:2), T ) is a polynomial in z with rational coef-
ﬁcients, the matrix Q is in GLT +1(Q). Let us denote by qν,t the entry in the (ν + 1)-th
row and (t + 1)-th column of Q. From (4.6), we have

Δ(z; T (cid:2), t) =

T(cid:3)

ν=0

qν,t zν,

∀ 0 ≤ t ≤ T.

Diﬀerentiating k0 times with respect to z and dividing by k0!, we have

π(l; T (cid:2), t, k0) =

(cid:9)

k0

(cid:8)

d
dl

1
k0!

Δ(l; T (cid:2), t) =

T(cid:3)

ν=0

qν,t
k0!

(cid:9)

k0

(cid:8)

d
dl

lν =

(cid:9)

(cid:8)

ν
k0

qν,t

T(cid:3)

ν=0

lν−k0. (cid:2)

Lemma 4.2 shows that a second intermediate matrix with entries

Δ(rb2 + sb1; k1) π(l; T (cid:2), t, k0)αpκrl

1 αpκsl

2

can be deduced from the ﬁrst intermediate matrix by linear operations among columns
of which r and s are ﬁxed, hence maintaining the same rank as M.

Furthermore, we multiply each row by ν(T (cid:2))k0 . We refer to (3.6) that Δ(l; T (cid:2), t, k0) =

ν(T (cid:2))k0π(l; T (cid:2), t, k0). As a result, we get a new matrix, denoted by  !M, with entries

Δ(rb2 + sb1; k1)Δ(l; T (cid:2), t, k0)αpκrl

1 αpκsl

2

(4.7)

in which Δ(rb2+sb1; k1) ∈ Z and Δ(l; T (cid:2), t, k0) ∈ Z by Lemma 3.3. It follows immediately
that rank( !M) = rank(M) = N .

For the last step we extract a square matrix of size N ×N , denoted by δ, with det δ (cid:10)= 0

from  !M. With a suitable ordering of rows and columns in δ we can write

(cid:14)

γ = det δ = det

Δ(rjb2 + sjb1; k1,i)Δ(li; T (cid:2), tj, k0,i)αpκrj li

1

αpκsj li

2

(cid:15)

.

(4.8)

1≤i,j≤N

Lemma 4.1 and the subsequent transformation of the matrix M mentioned above guar-
antee that the square matrix δ extracted consists of N columns (rν, sν, tν), ν = 1, . . . , N ,

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

311

of which 0 ≤ tν ≤ T and the same paired value of (rν, sν) appears at most (T + 1) times,
satisfying the conditions

0 ≤ rν ≤ R,

0 ≤ sν ≤ S, m1rν + m2sν ≡ c mod g.

(4.9)

Recall from (4.1) that (k0, k1, l) satisﬁes (0 ≤ k0 + k1 ≤ K, 0 ≤ l ≤ L). Denote i and j
as the row index and column index of δ respectively. We shall suppose that the rows in
δ are ordered in such a way that

(cid:23)

(cid:24)

i−1
• li =
(K+1)(K+2)/2
• k0,i ≤ k0,i+1, and
• whenever k0,i = k0,i+1 we have k1,i ≤ k1,i+1

,

for 1 ≤ i ≤ N . With this ordering we have k1,i = 0 whenever i = 1 or k0,i−1 +k1,i−1 = K.
Consider the polynomial

(cid:3)

N"

(cid:31)

P (X, Y ) =

sgn(σ)

σ

i=1

Δ(b2rσ(i) + b1sσ(i); k1,i)Δ(li; T (cid:2), tσ(i), k0,i)X lirσ(i) Y lisσ(i)

,

(4.10)
where  σ runs  over  all  permutations  σ ∈ SN ,  with  SN the  symmetric  group  on  N
elements,  and  sgn(σ) is  the  signature  of  the  permutation  σ.  As  discussed  in  (4.7),  we
notice  that  P (X, Y ) has  integer  coeﬃcients.  By  expanding  the  determinant  γ,  we  get
γ = P

. We shall ﬁrst present the following lemma for P (X, Y ).

(cid:15)

(cid:14)

1 , αpκ
αpκ

2

Lemma 4.3. Let P (X, Y ) be as in (4.10). Then for any q ∈ C, we have

P (X, Y ) = det

(cid:8)

(b2rj + b1sj − q)k1,i
k1,i!

(cid:9)

Δ(li; T (cid:2), tj, k0,i)X lirj Y lisj

.

(4.11)

1≤i,j≤N

Proof. Referring to (4.10), we have

P (X, Y ) = det

(cid:31)
Δ(rjb2 + sjb1; k1,i)Δ(li; T (cid:2), tj, k0,i)X lirj Y lisj

1≤i,j≤N .

Denote  ai as  the  i-th  row  in  P (X, Y ),  i.e.  ai = (Δ(rjb2 + sjb1; k1,i)Δ(li; T (cid:2), tj,
k0,i)X lirj Y lisj ), 1 ≤ j ≤ N . Next, denote
⎛

⎞

Q(q) = det

⎜
⎝

b1(q)
...
bN (q)

⎟
⎠

1≤i,j≤N

(cid:15)

(cid:14)

where  bi(q)  =
show that P (X, Y ) = Q(q). We note that ai can be expressed as

Δ(li; T (cid:2), tj, k0,i)X lirj Y lisj

(b2rj +b1sj −q)k1,i
k1,i!

,  1  ≤ j ≤ N .  It  suﬃces  to

312

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

(cid:21)

ai =

bi(q),
bi(q) +

(cid:22)

k1,i
x=1 mx ai−x,

if k1,i = 0,
otherwise

where mx ∈ C. Thus, if we start rewriting from the last row, we obtain

P (X, Y ) = det

⎛

⎜
⎜
⎜
⎜
⎝

⎞

⎟
⎟
⎟
⎟
⎠

a1
...
aN −1
bN (q)

k1,N(cid:3)

+

mx det

x=1

⎞

⎟
⎟
⎟
⎟
⎠

⎛

⎜
⎜
⎜
⎜
⎝

a1
...
aN −1
aN −x

⎞

⎟
⎟
⎟
⎟
⎠

.

⎛

⎜
⎜
⎜
⎜
⎝

a1
...
aN −1
bN (q)

= det

We proceed similarly to the next preceding row and so on and ﬁnally obtain P (X, Y ) =
Q(q). (cid:2)

5.  Arithmetic lower bound for |γ|p

Our goal of this section is to deduce the arithmetic lower bound for |γ|p. It is stated

in the following.

Proposition 5.1 (Arithmetic lower bound). We have the lower bound

log |γ|p > − D
e

(cid:8)

(cid:8)

KN
3

log (cid:16)B + log

(cid:8)

(cid:8)

(cid:8)

+ (ωT + ω0) N

1 + log

T
K(L + T (cid:2))
(cid:9)(cid:9)
L + T (cid:2)
T (cid:2)

(cid:9)

(cid:9)

+

11
3

+

107T (cid:2)
103

+ log(N !)

(cid:9)

+ N T (cid:2) + 2pκ (G1h(α1) + G2h(α2))

(5.1)

where G1, G2 are deﬁned in Lemma 5.8 and ω, ω0 are deﬁned in (2.11).

5.1.  Some auxiliary results

Before giving a proof to Proposition 5.1, we present some technical lemmata.

Lemma 5.2. Let K, L be in N and N be as in (2.10). We have the upper bound

⎛

L"

⎜
⎜
⎝

log

"

l=0

(k0,k1)∈N2
0
k0+k1≤K

⎞

⎟
⎠ ≤ KN
⎟
3

1
k0!

(cid:8)

11
6

(cid:9)

− log K

.

Proof. This follows from a slight modiﬁcation to the proof of [13, Lemme A.1 p.73–75].
We shall omit the proof. (cid:2)

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

313

(cid:24)

(cid:23)

(cid:24)
Lemma  5.3. Let  N ,  g,  g(cid:2),  g(cid:2)(cid:2) be  in  N and  R,  S,  T ,  R(cid:2),  S(cid:2) be  in  N0 with  R(cid:2) =
,
S(cid:2) =
and  g = g(cid:2)g(cid:2)(cid:2).  Let  m1,  m2,  c be  in  Z with  m1,  m2 and  g coprime.  Let
(r1, s1), . . . , (rN , sN ) be a sequence of N pairs of integers, among which the same paired
value  appears  at  most  (T + 1) times,  satisfying  condition  (4.9),  that  is  0  ≤ rν ≤ R,
0 ≤ sν ≤ S, m1rν + m2sν ≡ c mod g for all ν = 1, . . . , N . Then we have

S
g(cid:2)(cid:2)

R
g(cid:2)

(cid:23)

(R(cid:2) + 1)(S(cid:2) + 1)(T + 1) ≥ N.

(5.2)

Proof. The proof follows closely the ﬁrst part of the proof of [9, Lemme 10]. Denote

g(cid:2) = gcd(m2, g),

g(cid:2)(cid:2) = g/g(cid:2).

Since m1, m2 and g are coprime, we have gcd(m1, g(cid:2)) = 1. Denote by c(cid:2) an integer with
0 ≤ c(cid:2) ≤ g(cid:2) − 1 that satisﬁes m1c(cid:2) ≡ c mod g(cid:2). Note that such a condition for c(cid:2) is always
valid since gcd(m1, g(cid:2)) = 1. Then (4.9) implies

rν = c(cid:2) + g(cid:2)r(cid:2)
ν,

0 ≤ r(cid:2)
ν

≤ R(cid:2) :=

(cid:25)

(cid:26)

.

R
g(cid:2)

To  show  this,  we  write  rν = crν + g(cid:2)r(cid:2)
(4.9) to get m1(crν + g(cid:2)r(cid:2)

v with  0 ≤ crν ≤ g(cid:2) − 1 and  substitute  this  into

ν) + m2sν ≡ c mod g, which, by writing m2 = g(cid:2)u2, implies

m1crν + m1g(cid:2)r(cid:2)

ν + g(cid:2)u2sν ≡ m1c(cid:2) mod g(cid:2).

This gives m1(crν − c(cid:2)) ≡ 0 mod g(cid:2). Since gcd(m1, g(cid:2)) = 1, this gives crν ≡ c(cid:2) mod g(cid:2)
and we deduce that crν = c(cid:2). In addition, the same congruence (4.9) shows that for r ﬁxed,
the class of s modulo g(cid:2)(cid:2) is uniquely determined. To show this, we write sν = csν + g(cid:2)(cid:2)s(cid:2)
ν
,  0 ≤ csν ≤ g(cid:2)(cid:2) − 1. We substitute the expression into (4.9) to
with 0 ≤ s(cid:2)
ν
get

≤ S(cid:2) :=

S
g(cid:2)(cid:2)

(cid:23)

(cid:24)

m1rν + m2(csν + g(cid:2)(cid:2)s(cid:2)

ν) ≡ c mod g,

which, by writing m2 = g(cid:2)u2 and rν = c(cid:2) + g(cid:2)r(cid:2)

ν, implies

g(cid:2)(m1r(cid:2)

ν + u2csν) ≡ c − m1c(cid:2) mod g.

(5.3)

Therefore, when r is ﬁxed, r(cid:2)
that csν is uniquely determined modulo g(cid:2)(cid:2), suppose there exist csν1 , csν2 such that

ν is ﬁxed so that csν can be determined by (5.3). To show

g(cid:2)(m1r(cid:2)
m1r(cid:2)

ν + u2csν1 ) ≡ c − m1c(cid:2) ≡ g(cid:2)(m1r(cid:2)
≡ m1r(cid:2)
ν + u2csν1
≡ u2csν2 mod g(cid:2)(cid:2)
≡ csν2 mod g(cid:2)(cid:2)

u2csν1

csν1

ν + u2csν2 mod g(cid:2)(cid:2)

since gcd(u2, g(cid:2)(cid:2)) = 1.

ν + u2csν1 ) mod (g(cid:2)g(cid:2)(cid:2))

314

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Thus, as long as r is ﬁxed (i.e. r(cid:2) is ﬁxed), there are at most
+ 1
integers (r, s) satisfying condition (4.9). Therefore, we have (5.2). (cid:2)

S
g(cid:2)(cid:2)

(T + 1) pairs of

(cid:14)(cid:23)

(cid:24)

(cid:15)

Lemma 5.4. Let N be in N, R, S, T be in N0 and Ψ(1) be as in (2.10) with Ψ(1) ≥ N .
Let (t1, . . . , tN ) be a sequence of integers between 0 and T with each value appearing at
most (R + 1)(S + 1) times. Then we have

N(cid:3)

i=1

ti ≤ N

(cid:8)(cid:8)

1 − N

2Ψ(1)

(cid:9)

(cid:9)

.

T +

3Ψ(1)
2N

(cid:23)

(cid:24)

(5.4)

N
(R+1)(S+1)
(cid:22)
N

Proof. We deﬁne a =

rately. For Ψ(1) > N , we have
(cid:24)

i=1 ti ≤ (R + 1)(S + 1)
N , we have a =
Both  expressions  are  bounded  above  by  N T + (R + 1)(S + 1)T −
(cid:14)(cid:14)

N
(R+1)(S+1)

= T + 1 and

i=1 ti ≤ (R+1)(S+1)
(cid:22)

and consider the cases Ψ(1) > N and Ψ(1) = N sepa-
j=0 (T − j). Whereas for Ψ(1) =
j=1 ((T + 1) − j).
2(R+1)(S+1) + N
2 +

(cid:22)
a

(cid:22)
a

N 2

(cid:15)

(cid:23)

N

1
2 (R + 1)(S + 1) and hence by N

1 − N

2Ψ(1)

T + 3Ψ(1)
2N

(cid:15)
. (cid:2)

(cid:23)

(cid:24)

(cid:23)

Lemma  5.5. Let  N ,  g,  g(cid:2),  g(cid:2)(cid:2) be  in  N and  R,  S,  T ,  R(cid:2),  S(cid:2) be  in  N0 with  R(cid:2) =
,
(cid:24)
S(cid:2) =
, g = g(cid:2)g(cid:2)(cid:2) and (R(cid:2) + 1)(S(cid:2) + 1)(T + 1) ≥ N . Let (t1, . . . , tN ) be a sequence of
integers between 0 and T with each value appearing at most (R(cid:2) + 1)(S(cid:2) + 1) times. Then
we have

S
g(cid:2)(cid:2)

R
g(cid:2)

N(cid:3)

i=1

ti ≤ N (ωT + ω0)

where ω and ω0 are deﬁned in (2.11).

Proof. This  bound  is  obtained  at  once  from  inequality  (5.4) of  Lemma 5.4 after  using
the trivial bounds g(cid:2)(R(cid:2) + 1) ≤ R + g and g(cid:2)(cid:2)(S(cid:2) + 1) ≤ S + g. (cid:2)

(cid:23)

(cid:24)

(cid:23)

S
g(cid:2)(cid:2)

Lemma 5.6. Let K, L, T , T (cid:2), g, g(cid:2), g(cid:2)(cid:2) be in N and R, S, R(cid:2), S(cid:2) be in N0 with R(cid:2) =
,
(cid:24)
S(cid:2) =
, g = g(cid:2)g(cid:2)(cid:2) and T (cid:2) < T . Let N be as in (2.10) with (R(cid:2) + 1)(S(cid:2) + 1)(T + 1) ≥ N .
Let  (tk0,k1,l) be  a  sequence  of  N integers  between  0  and  T where  0 ≤ k0 + k1 ≤ K and
0 ≤ l ≤ L with k0, k1, l ∈ N0. Assume that each tk0,k1,l appears at most (R(cid:2) + 1)(S(cid:2) + 1)
times, then we have

R
g(cid:2)

⎛

L"

⎝

log

"

l=0

k0+k1≤K

⎞

|Δ(l; T (cid:2), tk0,k1,l, k0)|

⎠ <

(cid:8)

(cid:8)

log

KN
3

T
K(L + T (cid:2))
(cid:8)

(cid:9)

+

(cid:8)

+ (ωT + ω0)N

1 + log

(cid:9)

107T (cid:2)
103
(cid:9)(cid:9)

11
6

+

L + T (cid:2)
T (cid:2)

+ N T (cid:2)

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

315

where ω and ω0 are deﬁned in (2.11).

Proof. First, by Lemma 3.4 and noting that

|Δ(l; T (cid:2), tk0,k1,l, k0)| < e

107T

103

≤ T k0

k0! , for k0 ≤ tk0,k1,l we have

(cid:31)
tk0,k1 ,l
k0
(cid:9)

(cid:8)

(cid:2)

k0

tk0,k1,l
k0
(L + T (cid:2))tk0,k1,l−k0
T (cid:2) tk0,k1 ,l

≤ T k0
k0!

(l + T (cid:2))tk0,k1 ,l−k0
T (cid:2) tk0,k1 ,l

etk0,k1 ,l+T (cid:2)

etk0,k1,l+T (cid:2)+ 107T

103

(cid:2)

k0

.

The  above  upper  bound  is  also  valid  when  k0 > tk0,k1,l.  Next,  by  using  Lemma 5.2,
Lemma 5.5 and

(cid:22)

(cid:22)

k0+k1≤K k0 = KN
3 ,

L
l=0

L"

"

l=0

k0+k1≤K
⎛

|Δ(l; T (cid:2), tk0,k1,l, k0)|
⎛
⎞

L"

⎝

<

"

k0+k1≤K

l=0
⎛

L"

⎝

·

"

⎠

1
k0!

L"

⎝

"

l=0

k0+k1≤K
⎛
⎞

⎞

⎛

L"

⎝

⎠

T k0

(cid:8)

"

l=0

k0+k1≤K

(cid:9)

tk0 ,k1,l

⎞

⎠

L + T (cid:2)
T (cid:2)

(L + T (cid:2))−k0

⎠

L"

⎝

"

etk0,k1,l+T (cid:2)+ 107T

103

(cid:2)

⎞

k0

⎠

l=0

k0+k1≤K

l=0

k0+k1≤K

(cid:31)

≤ e

KN
3

11
6

−log K

KN
3

T

(cid:9)

(ωT +ω0)N

(cid:8)

L + T (cid:2)
T (cid:2)

(L + T (cid:2))− KN

3 eN (ωT +ω0+T (cid:2)+ 107KT

309

(cid:2)

).

Thus, the upper bound in Lemma 5.6 follows. (cid:2)

Lemma 5.7. Let  K,  L,  R,  S,  T be  in  N0 and  N ,  Ψ(1) be  as  in  (2.10) with  Ψ(1) ≥ N .
,  (1  ≤ ν ≤ N ).  For  each  sequence  of  integers
Let  lν be  deﬁned  as  lν =
(r(cid:2)
N ) between 0 and R such that none of them is repeated more than (S +1)(T +1)
times, we have the estimates

ν−1
(K+1)(K+2)/2

1, . . . , r(cid:2)

(cid:23)

(cid:24)

M (cid:2)
1

− G(cid:2)
1

≤

N(cid:3)

ν=1

lνr(cid:2)

ν

where

≤ M (cid:2)

1 + G(cid:2)

1

and M (cid:2)
2

− G(cid:2)
2

≤

N(cid:3)

ν=1

lνs(cid:2)

ν

≤ M (cid:2)

2 + G(cid:2)

2

M (cid:2)

1 =

M (cid:2)

2 =

L(r(cid:2)

L(s(cid:2)

1 + · · · + r(cid:2)
2
1 + · · · + s(cid:2)
2

N )

N )

, G(cid:2)

1 =

N (L + 1)(R + 1)
2

, G(cid:2)

2 =

N (L + 1)(S + 1)
2

(cid:8)

(cid:8)

1
4

1
4

(cid:9)

(cid:9)

,

.

− N

12Ψ(1)

− N

12Ψ(1)

Proof. The  estimate  for
can be obtained similarly. (cid:2)

(cid:22)

N

ν=1 lνr(cid:2)

ν is  Lemme  A.2  in  [13].  The  estimate  for

(cid:22)

N

ν=1 lνs(cid:2)

ν

316

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

The following lemma coincides with Lemma 5.7 when g = 1.

Lemma 5.8. Let K, L, R, S, T be in N0, g be in N, m1, m2, c be in Z with m1, m2 and
(cid:24)
, (1 ≤ ν ≤ N ).
g coprime and g0 be as in (2.11). Let lν be deﬁned as lν =
Let (r1, s1), . . . , (rN , sN ) be sequence of N pairs of integers, which among them the same
paired value appears at most (T + 1) times, satisfying condition (4.9), that is 0 ≤ rν ≤ R,
0 ≤ sν ≤ S, m1rν + m2sν ≡ c mod g for all ν = 1, . . . , N . Then we have the estimates

ν−1
(K+1)(K+2)/2

(cid:23)

M1 − G1 ≤

N(cid:3)

ν=1

lνrν ≤ M1 + G1, M2 − G2 ≤

N(cid:3)

ν=1

lνsν ≤ M2 + G2

(5.5)

where

M1 =

G1 =

,

L(r1 + · · · + rN )
2
N (L + 1)(R + g)g0
2

,

M2 =

G2 =

,

L(s1 + · · · + sN )
2
N (L + 1)(S + g)g0
2

.

(cid:22)

N

N

(cid:22)

ν=1 lνrν ≤ M1 + G1. The second result M2 −
Proof. We shall show that M1 − G1 ≤
ν=1 lνsν ≤ M2 + G2 can  be  obtained  similarly  by  simply  replacing  r with  s.
G2 ≤
(cid:14)(cid:23)
(T + 1) pairs  of  integers  (r, s) satisfying
By  Lemma 5.3,  there  are  at  most
+ 1
condition (4.9) while r (and hence r(cid:2)) is ﬁxed. Applying Lemma 5.7 to the sequence of
integers (r(cid:2)

N ) in Lemma 5.3 gives

1, . . . , r(cid:2)

S
g(cid:2)(cid:2)

(cid:15)

(cid:24)

M (cid:2)
1

− G(cid:2)
1

≤

N(cid:3)

ν=1

lνr(cid:2)

ν

≤ M (cid:2)

1 + G(cid:2)

1

,  G(cid:2)

1 = N (L+1)(R(cid:2)+1)
(cid:23)

2

(cid:14)

(cid:15)

−

1
4

N
12(R(cid:2)+1)(S(cid:2)+1)(T +1)

(cid:24)

.  Recall  that

in  Lemma 5.3 and

lν =

ν−1
(K+1)(K+2)/2

for  1  ≤ ν ≤ N .  We  get

1 = L(r(cid:2)

1+···+r(cid:2)
2

N )

where  M (cid:2)
rν = c(cid:2) + g(cid:2)r(cid:2)
ν
(cid:22)
N
ν=1 lν = N L

2 and thus

M (cid:2)

1g(cid:2) + c(cid:2)

N(cid:3)

ν=1

lν − g(cid:2)G(cid:2)

1

≤

N(cid:3)

ν=1

lν(c(cid:2) + g(cid:2)r(cid:2)

ν) ≤ M (cid:2)

1g(cid:2) + c(cid:2)

N(cid:3)

ν=1

lν + g(cid:2)G(cid:2)

1

M1 − g(cid:2)G(cid:2)

1

≤

N(cid:3)

ν=1

lνrν ≤ M1 + g(cid:2)G(cid:2)
1.

Trivially, we have the upper bound R(cid:2) +1 =
R
g(cid:2)
R + g) and g(cid:2)(cid:2)(S(cid:2) + 1) ≤ S + g. Therefore, g(cid:2)G(cid:2)
1

(cid:23)

(cid:24)

+1 ≤ R+g(cid:2)
g(cid:2)
≤ N (L+1)(R+g)

(that is (R(cid:2) +1)g(cid:2) ≤ R+g(cid:2) ≤
≤ G1. (cid:2)

− N 2(L+1)g

24(S+g)(T +1)

8

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

317

5.2.  Deduction of Proposition 5.1

We shall prove Proposition 5.1. It is based on the following p-adic analogue of Liou-

ville’s inequality.

Lemma 5.9 (p-adic analogue of Liouville’s inequality). For any polynomial P (X, Y ), with
integer coeﬃcients and all algebraic numbers ξ and ζ contained in Qp such that P (ξ, ζ) (cid:10)=
0, we have the lower bound

log |P (ξ, ζ)|p ≥ − [Q(ξ, ζ) : Q]

ef

(log L(P ) + (degX P )h(ξ) + (degY P )h(ζ)) ,

where  e and  f denote  as  before  the  ramiﬁcation  index  and  the  residue  degree  of  the
extension of Qp(ξ, ζ) over Qp, and where L(P ), the length of polynomial P , is the sum
of the absolute values of the coeﬃcients of P .

Proof. See Yu [29, Lemma 2.1]. (cid:2)

Proof of Proposition 5.1. By referring to P (X, Y ) in (4.10), γ in (4.8) and Lemma 4.3,
we notice that γ = P

, which can be expressed as

(cid:14)

(cid:15)

1 , αpκ
αpκ

2

(cid:3)

γ =

sgn(σ)

(cid:2)

N"

σ

i=1

(b2rσ(i) + b1sσ(i) − q)k1,i
k1,i!

Δ(li; T (cid:2), tσ(i), k0,i)α

pκlirσ(i)
1

pκlisσ(i)
α
2

(cid:4)

(5.6)
for any q ∈ C, where σ runs over all permutations σ ∈ SN and where sgn(σ) is the signa-
ture of the permutation σ. We choose q = Rb2+Sb1
. Then using Lemma 5.2, Lemma 5.6
(cid:22)
and

= KN

(cid:22)

(cid:22)

(cid:22)

2

3 , we deduce that

k0,i+k1,i≤K k1,i =

K(K+1)(K+2)
6

N
i=1 k1,i =

L
l=0

L
l=0

(cid:20)
(cid:20)
(cid:20)
Δ(li; T (cid:2), tσ(i), k0,i)
(cid:20)
(cid:20)

L(P ) =

σ

≤ N !

(cid:3)

N"

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:2)

i=1

N"

i=1

(b2rσ(i) + b1sσ(i) − q)k1,i
k1,i!
(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

max
σ

1
k1,i!

N"

(cid:4)

i=1
(cid:8)

(cid:4) KN

3

(cid:2)

(cid:16)BT
K(L + T (cid:2))

< N !

(cid:9)

(ωT +ω0)N

L + T (cid:2)
T (cid:2)

(b2rσ(i) + b1sσ(i) − q)k1,i

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20) max

σ

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

N"

i=1

(cid:20)
(cid:20)
(cid:20)
Δ(li; T (cid:2), tσ(i), k0,i)
(cid:20)
(cid:20)

(cid:8)

· exp

11KN
9

+

107KN T (cid:2)
309

(cid:9)

+ (ωT + ω0 + T (cid:2))N

.

(5.7)

Due to the deﬁnition of g in (2.3), the integers m1, m2 and g are coprime. We use (5.5)
N
N
i=1 lisσ(i) in  (5.6).  Denote  by  V1
i=1 lirσ(i) and
from  Lemma 5.8 to  estimate  both

(cid:22)

(cid:22)

318

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

(resp. V2) the integral part of M1 +G1 (resp. M2 +G2), and by U1 (resp. U2) the smallest
integer ≥ M1 − G1 (resp. M2 − G2). Then

(cid:15)

(cid:14)

1 , αpκ
αpκ

2

γ = P

= αpκV1
1

αpκV2
2

(cid:16)P

(cid:8)

(cid:9)

,

1
αpκ
1

,

1
αpκ
2

where  (cid:16)P (X, Y ) is a polynomial with integer coeﬃcients. Besides, the length L( (cid:16)P ) is equal
to L(P ), and the degree of X and Y for  (cid:16)P (X, Y ) are bounded respectively by V1 − U1
and V2 − U2.

Now we apply Lemma 5.9 to the polynomial  (cid:16)P , knowing that h(α

−pκ
i

) = pκh(αi) for

, to give the lower bound

i = 1, 2 and noting that D = [Q(α1,α2):Q]
(cid:9)(cid:20)
(cid:20)
(cid:20)
(cid:20)
p

≥ − D
e

1
αpκ
2

1
αpκ
1

log

(cid:16)P

(cid:20)
(cid:20)
(cid:20)
(cid:20)

(cid:8)

,

f

(cid:14)
log L( (cid:16)P ) + (degX
(cid:14)
(cid:15)
log L( (cid:16)P ) + pκ(V1 − U1)h(α1) + pκ(V2 − U2)h(α2)

) + (degY

(cid:16)P )h(α

(cid:16)P )h(α

−pκ
1

−pκ
2

(cid:15)
)

.

≥ − D
e

Note that L( (cid:16)P ) = L(P ), |α1|p = |α2|p = 1 and Vi − Ui ≤ 2Gi for i = 1, 2. Thus,

log |γ|

p = log

(cid:14)

(cid:20)
(cid:20)
(cid:20)P

1 , αpκ
αpκ

2

(cid:15)(cid:20)
(cid:20)
(cid:20)
p

≥ − D
e

(log L(P ) + 2pκ (G1h(α1) + G2h(α2))) .

The  lower  bound  in  (5.1) can  be  obtained  after  using  the  upper  bound  of  L(P ) in
(5.7). (cid:2)

6.  Analytic upper bound for |γ|p

The goal of this section is to deduce the analytic upper bound for |γ|p, which is stated

in

Proposition 6.1 (Analytic upper bound). Suppose that

|Λ|p ≤ p−(V +u),

where V > 1

p−1 is deﬁned in (2.13). Then

log |γ|p < N

(cid:8)

T λ − V
2

+

K
3

(cid:9)(cid:9)

(cid:8)

λ +

1
p − 1

log p.

6.1.  Some auxiliary results

(6.1)

(6.2)

We ﬁrst present some technical lemmata and the p-adic Schwarz’s lemma.

Lemma 6.2. For any n ∈ N, we have vp(n!) < n

p−1 .

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

319

Proof. See for example Neukirch [21, p.138–139]. (cid:2)

Lemma 6.3. Let θ be an element of Qp such that vp(θ − 1) > 0. Then

vp(θp − 1) =

⎧
⎪⎨

⎪⎩

p vp(θ − 1),

if vp(θ − 1) <

vp(θ − 1) + 1,

if vp(θ − 1) >

vp(θp − 1) ≥ p
p − 1

=

1
p − 1

+ 1,

if vp(θ − 1) =

1
p − 1
1
p − 1
1
p − 1

,

,

.

Proof. See [9, Lemme 3]. This has also been used for example in the proof of [29, Lemma
1.2] and [30, Lemma 1.1]). (cid:2)

Lemma 6.4. Suppose θ ∈ Kv satisﬁes vp(θ − 1) > 0 (that is vp(θ − 1) ≥ 1
be the integer satisfying the inequalities (2.1), that is  pκ−1 ≤ 2e

p−1 < pκ. Then

e ) and let κ ≥ 0

vp(θpκ − 1) ≥ pκ
2e

+

1
p − 1

>

1
p − 1

.

(6.3)

Proof. See Yu [31, Lemma 1.1]. (cid:2)

It  should  be  noted  that  if  p  ≥ 5,  e  = 1 (equivalently  if  κ  = 0,  e  = 1),  we  have
p−1 .

vp(θpκ − 1) = vp(θ − 1) ≥ 1 = p−2

p−1 > 1

p−1 + 1

Lemma 6.5. Let u be in N. For any root of unity ξ of order exactly pu, the ramiﬁcation
index  of  the  extension  Qp(ξ)/Qp is  equal  to  pu−1(p − 1).  Furthermore,  for  any  m ∈ N
not divisible by p, we have

vp(ζ − 1) = u.

(cid:3)

ζmpu
ζ(cid:8)=1

=1

Proof. See [9, Lemme 5, p.319]. (cid:2)

Lemma 6.6 (Krasner’s lemma). Let ξ and σ be in Qp. Let ξ1 = ξ, ξ2, . . . , ξd denote the
Galois conjugates of ξ over Qp. If  vp(σ − ξ) > vp(σ − ξi) for i = 2, . . . , d, then ξ belongs
to the ﬁeld Qp(σ).

Proof. See for example [22, p.130]. (cid:2)

Before  stating  the  p-adic  Schwarz’s  lemma,  we  introduce  some  notations.  Let  K  be
a complete ultrametric valuation ﬁeld of characteristic 0 with residual characteristic p.
n≥0 anX n be  a  formal  power  series  with  coeﬃcients  in  K  such  that  there
Let  f =
exists a real number R > 0 satisfying limn→+∞ |an|pRn = 0. Then, f deﬁnes an analytic

(cid:22)

320

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

function  on  the  disc  {z ∈ K : |z|p ≤ R}.  For  any  r ∈ R such  that  0 ≤ r ≤ R,  we  put
|f |r = supn≥0

|an|prn. We have

|f |r ≤ |f |R.

(6.4)

In particular, if K is algebraically closed, then |f |r = sup|z|p≤r
the maximum principle.

|f (z)|p and (6.4) expresses

Lemma 6.7 (p-adic Schwarz’s lemma). Let p be a prime number. Let M be in N0, r, R be
in R satisfying 0 < r ≤ R and f be an analytic function on the disc {z ∈ Cp : |z|p ≤ R}.
Assume f has a zero of multiplicity at least M at 0. Then

|f |r ≤

(cid:9)−M

(cid:8)

R
r

|f |R.

Proof. We  consider  the  function  z (cid:7)→ g(z)  = z−M f (z),  which  is  analytic  in  the  disc
{z ∈ Cp : |z|p ≤ R}.  Since  r ≤ R,  we  have  |g|r ≤ |g|R with  |g|r = r−M |f |r and
|g|R = R−M |f |R.  This  completes  the  proof.  See  also  [7,  Proposition  1] and  [17,  Satz
3]. (cid:2)

6.2.  Deduction of Proposition 6.1

In  this  section  we  deduce  the  analytic  upper  bound  for  |γ|p in  Proposition 6.1.  Our
proof follows ﬁrst the line of arguments of [9] and then [12] with an application of the
p-adic Schwarz’s lemma. We shall assume that (6.1) holds in this section.

Lemma 6.8. Recall θ1 and θ2 as deﬁned in (2.8). We introduce

(cid:8)

γ(cid:2) = det

(b2rj + b1sj − q)k1,i
k1,i!

Δ(li; T (cid:2), tj, k0,i)θpκlirj

1

θpκlisj

2

(cid:9)

(6.5)

1≤i,j≤N

where q is any number in C and set  (cid:16)Λ = θb1

1

− θb2

2 . Then we have

vp(γ) = vp(γ(cid:2)) and

vp(Λ) = vp( (cid:16)Λ).

Proof. We consider the determinant γ stated in (4.8) and utilize P (X, Y ) as deﬁned in
(4.10). Recall that γ = P

. By referring to (4.11), we get

(cid:14)

(cid:15)

1 , αpκ
αpκ

2

(cid:8)

γ = det

(b2rj + b1sj − q)k1,i
k1,i!

Δ(li; T (cid:2), tj, k0,i)αpκlirj

1

αpκlisj

2

(cid:9)

.

1≤i,j≤N

Since m1rj + m2sj ≡ c mod g (j = 1, . . . , N ), by rewriting α1, α2 as deﬁned in (2.8), we
obtain

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

321

γ = ζ cpκ(

(cid:22)

N

i=1 li)γ(cid:2).

Therefore, vp(γ) = vp(γ(cid:2)) follows because vp(ζ) = 0. Next, under the assumption (6.1),
since

Λ = αb1
1

− αb2

2 = ζ m1b1 θb1

1

− ζ m2b2 θb2
2

has positive valuation, m1b1 and m2b2 are necessarily in the same class modulo g. Thus,
it follows that vp(Λ) = vp( (cid:16)Λ). (cid:2)

Lemma 6.8 reveals that it suﬃces to verify Proposition 6.1 with α1 = θ1, α2 = θ2 being
principal units. We recall from (2.9) that u is such that pu divides exactly gcd(b1, b2). In
case that u > 0, we set

b(cid:2)
1 =

b1
pu ,

b(cid:2)
2 =

b2
pu ,

β =

b1
b2

=

b(cid:2)
1
b(cid:2)
2

,

σ =

1
1

θb(cid:2)
θb(cid:2)

2
2

(6.6)

and we may assume that p does not divide b(cid:2)
unity in Qp with the ordering

2. Let ξ1, . . . , ξpu be all the pu-th roots of

Let Λ(cid:2) be deﬁned as

vp(σ − ξ1) ≥ · · · ≥ vp(σ − ξpu).

Λ(cid:2) = θb(cid:2)

1
1

− ξ1θb(cid:2)
1 .

2

Lemma 6.9. Suppose that (6.1) holds. Then we have ξpκ

1 = 1 and the lower bound

vp(Λ(cid:2)) = vp(Λ) − u ≥ V.

(6.7)

(6.8)

(6.9)

Proof. We follow the line of arguments of [9, p.323–324] to achieve this. Note by using
(2.15), Lemma 6.8 and the hypothesis that

(cid:2)

vp(σpu − 1) = vp

In other words, we have

2pu
2

θb(cid:2)

− θb(cid:2)
1pu
1
θb(cid:2)
2pu
2

(cid:4)

(cid:2)

= vp

(cid:4)

(cid:16)Λ
θb2
2

= vp(Λ) ≥ V + u >

1
p − 1

+ u.

pu(cid:3)

v=1

vp(σ − ξv) = vp(Λ) ≥ V + u >

1
p − 1

+ u.

(6.10)

With  the  ordering  of  these  roots  as  in  (6.7),  we  shall  show  that  in  fact  vp(σ − ξ1)  >
vp(σ − ξ2). By the ultrametric inequality,

322

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

(cid:8)

ξv
ξ1

vp

(cid:9)

− 1

= vp(ξv − ξ1) ≥ min{vp(σ − ξv), vp(σ − ξ1)} = vp(σ − ξv)

(6.11)

for v = 2, . . . , pu. Next, we consider

vp(ξ − 1), where each of the ξ in the sum-

mation represents ξ = ξv
ξ1
of these valuations vp(ξ − 1), we have vp(ξ − 1) = vp
Therefore, using (6.10),

(cid:14)

(v = 2, 3, . . . , pu), so that ξ (cid:10)= 1 and ξpu

ξv
ξ1

− 1

(cid:15)

= 1. Besides, for each
≥ vp(σ − ξv) from (6.11).

(cid:22)

ξpu
ξ(cid:8)=1

=1

vp(σ − ξ1) +

(cid:3)

ξpu
ξ(cid:8)=1

=1

vp(ξ − 1) ≥ vp(σ − ξ1) +

pu(cid:3)

v=2

vp(σ − ξv)

(cid:14)

= vp

σpu − 1

(cid:15)

>

1
p − 1

+ u.

(cid:22)

According  to  Lemma 6.5,

p−1 .  We  claim
that this implies vp(σ − ξ1) > vp(σ − ξ2). Indeed, if vp(σ − ξ1) = vp(σ − ξ2), then with
the ultrametric inequality,

vp(ξ − 1) = u,  yielding  vp(σ − ξ1)  > 1

ξpu
ξ(cid:8)=1

=1

1
pw−1(p − 1)

= vp

(cid:8)

ξ2
ξ1

(cid:9)

− 1

= vp(ξ2 − ξ1) ≥ vp(σ − ξ2) >

1
p − 1

,

(cid:10)= 1, a contradiction. Lemma 6.6
where pw denotes the exact order of the root of unity  ξ2
ξ1
(Krasner’s lemma) then shows that ξ1 belongs to the ﬁeld Qp(σ) ⊆ Kv. If we denote by pw
the order of the root of unity ξ1, then the ramiﬁcation index of the extension Qp(ξ1)/Qp
equals  pw−1(p − 1) by  Lemma 6.5.  It  follows  from  Qp(σ) ⊆ Kv that  pw−1(p − 1) ≤ e.
Together with (2.1) we have

pw−1(p − 1) ≤ e <

1
2

pκ(p − 1).

It  follows  that  w ≤ κ,  and  ξpκ
Lemma 6.8 then show that

1 = 1.  To  prove  (6.9),  since  ξpu

1 = 1,  Lemma 6.3 and

vp(Λ) = vp( (cid:16)Λ) = vp(σpu − 1) = vp

(cid:2)(cid:8)

(cid:9)

pu

σ
ξ1

(cid:4)

− 1

= vp(σ − ξ1) + u = vp(Λ(cid:2)) + u.

We note that the equality vp(Λ) = vp(Λ(cid:2)) + u also results directly from the ultrametric
inequality. By (6.1), the lower bound (6.9) follows. (cid:2)

Now we introduce the function ΦI(z) for z ∈ Cp, represented in the form of a deter-
minant of an N ×N matrix, with (i, j) indicating the i-th row and j-column respectively,
satisfying

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

323

|z|p ≤ pλ

(6.12)

where λ is as in (2.14). Let I be a subset of {1, . . . , N } and σi,j be in Qp with |σi,j|p ≤ 1.
We deﬁne

ΦI (z) := ± det

(cid:2)

(cid:4)

Φ+
Φ−

I (z)
I (z)

(6.13)

where Φ+

I (z) = (Ci,j(z)) for i ∈ I, Φ−

I (z) = (σi,jCi,j(z)) for i  /∈ I with

Ci,j(z) =

(z(rj + sjβ))k1,i
k1,i!

Δ(li; T (cid:2), tj, k0,i)θ1

pκliz(rj +sj β)

(6.14)

and  ±1 is  chosen  for  the  determinant  depending  on  the  positioning  of  the  rows.
(Lemma 6.11 and (6.20) reveal another representation for ΦI(z).)

The following lemma (Lemma 6.10) provides a lower bound for vp(ΦI (z)).

Lemma 6.10. For any set I ⊆ {1, . . . , N } and for any z ∈ Cp with |z|p ≤ pλ, we have

vp(ΦI (z)) > − KN
3

(cid:8)

(cid:9)

.

λ +

1
p − 1

Proof. We write ξ1,j = rj + sjβ. Expanding the determinant ΦI (z) in (6.13) gives

ΦI (z) =

(cid:3)

σ∈SN

sgn(σ)θ1

pκz

(cid:22)

N
i=1 liξ1,σ(i)

(cid:2)

N"

i=1

(zξ1,σ(i))k1,i
k1,i!

(cid:4)

Δ(li; T (cid:2), tσ(i), k0,i)

"

i /∈I

σi,σ(i)

where σ runs over all permutations σ ∈ SN , sgn(σ) is the signature of the permutation
σ, and σi,σ(i) = σi,j ∈ Qp with j = σ(i). We have |σi,σ(i)|p ≤ 1. Thus,

vp(ΦI (z)) ≥ min
σ∈SN

= min
σ∈SN

⎧
⎨
⎩vp
⎧
⎪⎪⎨
⎪⎪⎩

vp

⎛

pκz

⎝θ1

(cid:22)

N
i=1 liξ1,σ(i)

(cid:2)

N"

i=1

(zξ1,σ(i))k1,i
k1,i!

Δ(li; T (cid:3), tσ(i), k0,i)

(cid:4)

"

i /∈I

σi,σ(i)

(cid:14)

θ1

pκz

(cid:22)

N
i=1 liξ1,σ(i)

(cid:15)

+ vp

(cid:4)

(cid:2)

N"

i=1

(zξ1,σ(i))k1,i
k1,i!

⎞

⎠

⎫
⎬

⎭

+ vp

(cid:2)

N"

i=1

(cid:14)

(a). Determination of vp

θ1

(cid:4)

Δ(li; T (cid:3), tσ(i), k0,i)

+

⎫
⎪⎪⎬
⎪⎪⎭
(cid:30)

.

(cid:3)

(cid:31)

vp
(cid:27)

i /∈I

σi,σ(i)
(cid:28)(cid:29)
≥0

pκz

(cid:22)

N
i=1 liξ1,σ(i)

(cid:15)
.

We shall apply a similar argument as in Section 3.1 to θ1

(cid:22)

pκz

N

i=1 liξ1,σ(i) . First consider

324

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

(cid:2)(cid:2)

exp

z

N(cid:3)

i=1

(cid:4)

(cid:14)

(cid:14)

liξ1,σ(i)

log

1 +

(cid:4)

(cid:15)(cid:15)

pκ − 1

θ1

with log the p-adic logarithm. We shall show that

(cid:2)

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

z

N(cid:3)

i=1

(cid:4)

(cid:14)

(cid:14)

liξ1,σ(i)

log

1 +

pκ − 1

θ1

(cid:15)(cid:15)

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

p

< p

− 1

p−1 .

1

− 1)  ≥ p−2

By  Lemma 6.4,  we  have  (6.3),  that  is  vp(θpκ
vp(θpκ
converges and
(cid:20)
(cid:20)
(cid:20)log

p−1 > 1

p−1 + 1

pκ − 1

(cid:15)(cid:15)(cid:20)
(cid:20)
(cid:20)

1 +

(cid:20)
(cid:20)
(cid:20)θ1

θ1

=

(cid:14)

(cid:14)

p−1 > 1
p−1 .  In  particular,
(cid:15)(cid:15)
(cid:14)
p−1 for  p  ≥ 5,  e  = 1.  Therefore,  log
θ1

2e + 1

pκ − 1

1 +

− 1)  ≥ pκ

(cid:14)

1

pκ − 1

(cid:14)

(cid:15)

−

ϑ+ 1

p−1

≤ p

− 1

p−1

< p

(cid:20)
(cid:20)
(cid:20)

p

p

where ϑ is as in (2.14). Besides, since li, rσ(i), sσ(i) ∈ Z ⊂ Zp, |β|p =

ξ1,σ(i) = rσ(i) + sσ(i)β ∈ Zp and hence
1.

(cid:22)

N

i=1 liξ1,σ(i) ∈ Zp. Therefore,

Furthermore, for z ∈ Cp such that |z|p ≤ pλ,

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)z

N(cid:3)

i=1

liξ1,σ(i)

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

p

= |z|p

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

N(cid:3)

i=1

liξ1,σ(i)

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

p

≤ pλ < pϑ.

(cid:20)
(cid:20)
(cid:20)

(cid:20)
(cid:20)
(cid:20) b(cid:2)
1
b(cid:2)
(cid:20)
2
(cid:22)
(cid:20)
(cid:20)

≤ 1, so that

p
N
i=1 liξ1,σ(i)

(cid:20)
(cid:20)
(cid:20)

≤

p

Therefore,

(cid:2)

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)

z

N(cid:3)

i=1
(cid:14)(cid:14)

Therefore, exp

z

(cid:4)

(cid:14)

(cid:14)

liξ1,σ(i)

log

1 +

pκ − 1

θ1

(cid:20)
(cid:20)
(cid:15)(cid:15)
(cid:20)
(cid:20)
(cid:20)

p

(cid:14)

(cid:15)

−

ϑ+ 1

p−1

< pϑp

= p

− 1

p−1 .

(cid:15)

(cid:14)

(cid:14)

log

1 +

pκ − 1

θ1

(cid:15)(cid:15)(cid:15)

converges and we have

N
i=1 liξ1,σ(i)
(cid:2)(cid:2)

N(cid:3)

(cid:22)

(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)exp

(cid:4)

(cid:14)

(cid:14)

z

liξ1,σ(i)

log

1 +

θ1

i=1

pκ − 1

(cid:15)(cid:15)

(cid:4)(cid:20)
(cid:20)
(cid:20)
(cid:20)
(cid:20)
p

= 1.

We have

(cid:22)

pκz

θ1

N

i=1 liξ1,σ(i) =

(cid:14)

(cid:14)

1 +

θ1
(cid:2)(cid:2)

= exp

z

(cid:15)(cid:15)

z

(cid:22)

N
i=1 liξ1,σ(i)

pκ − 1

(cid:4)

(cid:14)

(cid:14)

liξ1,σ(i)

log

1 +

(cid:4)

(cid:15)(cid:15)

pκ − 1

θ1

N(cid:3)

i=1

and thus

(cid:20)
(cid:20)
(cid:20)θ1

(cid:22)

pκz

N
i=1 liξ1,σ(i)

(cid:20)
(cid:20)
(cid:20)

p

= 1. Equivalently,

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

325

(cid:14)

vp

θ1

pκz

(cid:22)

N
i=1 liξ1,σ(i)

(cid:15)

= 0.

(6.15)

(b). Bound for vp

(cid:2)

(cid:5)

N
i=1

(zξ1,σ(i))k1,i
k1,i!

(cid:4)

.

Since ξ1,j = rj + sjβ, we know that vp(ξ1,σ(i)) ≥ 0. Thus,

(cid:4)

(cid:2)

N"

i=1

vp

(zξ1,σ(i))k1,i
k1,i!

= −vp

≥ −vp

(cid:2)

N"

(cid:2)

i=1
N"

i=1

(cid:4)

N(cid:3)

(cid:31)

k1,i!

+

k1,i vp

zξ1,σ(i)

(cid:4)

k1,i!

+

i=1

KN
3

vp(z),

where, using Lemma 6.2,

(cid:2)

N"

(cid:4)

vp

k1,i!

= (L + 1)vp

⎛

⎝

"

⎞

k1,i!

⎠ = (L + 1)

K(cid:3)

(K + 1 − n)vp(n!)

i=1

k0,i+k1,i≤K

n=2

< (L + 1)

K(cid:3)

(K + 1 − n)

n=2

n
p − 1

=

L + 1
p − 1

· K
6

(K + 4)(K − 1) <

KN
3(p − 1)

.

Therefore with |z|p ≤ pλ we have

(cid:2)

N"

i=1

vp

(cid:4)

(zξ1,σ(i))k1,i
k1,i!

> − KN
3

(cid:8)

(cid:9)

.

λ +

1
p − 1

(6.16)

(c). Bound for vp
By Lemma 3.3,

(cid:14)(cid:5)
N

(cid:15)
i=1 Δ(li; T (cid:2), tσ(i), k0,i)

.

(cid:2)

N"

i=1

vp

(cid:4)

Δ(li; T (cid:2), tσ(i), k0,i)

=

N(cid:3)

(cid:31)

vp

i=1

Δ(li; T (cid:2), tσ(i), k0,i)

≥ 0.

(6.17)

By (6.15), (6.16) and (6.17), we obtain the result stated in Lemma 6.10. (cid:2)

Next,  we  wish  to  obtain  a  lemma  (Lemma 6.12)  which  concerns  the  multiplicity  of
zeros  for  ΦI (z).  Before  achieving  this,  we  start  by  rewriting  ΦI (z).  We  shall  make  use
of the function ϕi(z0, z1) as stated in (6.19), which is deﬁned for all (z0, z1) with |z0|p <
− 1
p

p−1 and |z1|p < pϑ. The following lemma concerns Ci,j(z) in (6.14).

Lemma 6.11. For all 1 ≤ i, j ≤ N , we have

T(cid:3)

Ci,j(z) =

qνj ,tj

νj =0

(cid:9)

νj

(cid:8)

∂
∂z0

ϕi(zξj)

(6.18)

326

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

where qνj ,tj is as in Lemma 4.2,
with

(cid:15)

νj

(cid:14)

∂
∂z0

ϕi(zξj) represents ( ∂
∂z0

(cid:20)
(cid:20)
)νj ϕi(z0, z1)

(z0,z1)=(zξj ),

ϕi(z0, z1) =

zk1,i
1
k1,i!

ν(T (cid:2))k0,i
k0,i!

zk0,i
0

ez0li θ1

pκliz1

and

ξj = (ξ0,j, ξ1,j) = (0, rj + sjβ).

(6.19)

Proof. This lemma can be deduced from Lemma 4.2. Indeed, if νj ≥ k0,i,

(cid:9)

νj

(cid:8)

∂
∂z0

zk0,i
0

ez0li =

(cid:8)

νj(cid:3)

(cid:9)

νj
x

k0,i!
(k0,i − x)!

zk0,i−x

0

lνj −k0,i

i

ez0li

x=0
x(cid:8)=k0,i
(cid:8)

+

(cid:9)

νj
k0,i

k0,i! lνj −k0,i

i

ez0li

so that

T(cid:3)

νj =0

qνj ,tj

(cid:9)

νj

(cid:8)

∂
∂z0

ϕi(zξj) =

(zξ1,j)k1,i
k1,i!

ν(T (cid:2))k0,i θpκlizξ1,j

1

T(cid:3)

νj =0

qνj ,tj

(cid:9)

(cid:8)

νj
k0,i

lνj −k0,i

i

Whereas if νj < k0,i,

(cid:31)

νj
k0,i

= 0, and

= Ci,j(z).

(cid:9)

νj

(cid:8)

∂
∂z0

zk0,i
0

ez0li =

(cid:8)

νj(cid:3)

x=0

(cid:9)

νj
x

k0,i!
(k0,i − x)!

zk0,i−x

0

lνj −k0,i

i

ez0li

thus

(cid:22)
T
νj =0 qνj ,tj

(cid:15)

νj

(cid:14)

∂
∂z0

ϕi(zξj) = 0 = Ci,j(z) by Lemma 4.2. (cid:2)

Using Lemma 6.11, we expand the determinant ΦI(z) in (6.13) to get

(cid:3)

N"

ΦI (z) =

qνj ,tj ΦI,ν(z),

(6.20)

where

(cid:14)(cid:14)

(cid:15)

(ν1,... ,νN )∈NN
0
νj ≤T,1≤j≤N

j=1

ΦI,ν(z) = ± det

(cid:2)

(cid:4)

Φ+
Φ−

I,ν(z)
I,ν(z)

νj

(cid:15)

(cid:14)

(cid:14)

(cid:15)

νj

I,ν(z) =

for i  /∈ I
with Φ+
and ±1 is chosen for the determinant depending on the positioning of the rows. Therefore,
in order to obtain a lower bound for the multiplicity of zeros for ΦI(z), it suﬃces to obtain

I,ν(z) =

ϕi(zξj)

ϕi(zξj)

for i ∈ I, Φ−

∂
∂z0

∂
∂z0

σi,j

(6.21)

(cid:15)

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

327

a lower bound for the multiplicity of zeros for ΦI,ν(z), denoted by M , for all N -tuples
(ν1, . . . , νN ), 0 ≤ νj ≤ T (j = 1, . . . , N ).

We rewrite  ϕi(z0, z1) = pi(z0, z1)eli(z0+z1w) where

w = log(θpκ
1 )

(6.22)

with log the p-adic logarithm and

pi(z0, z1) =

1
k1,i!

ν(T (cid:2))k0,i
k0,i!

z0

k0,i z1

k1,i

is  a  monomial  of  total  degree  ≤ K,  since  k0,i + k1,i ≤ K.  To  facilitate  the  proof  of
Lemma 6.12, we modify ΦI,ν(z) in (6.21). We apply the change of variable Z0 = z0 + z1w
so that eli(z0+z1w) = eliZ0. This change of variable, being a translation with respect to
the variable z0, is natural as for any continuous function

f (z0, z1)

(cid:20)
(cid:20)
(z0, z1)=(0, zξ1,j ) =

(cid:9)

(cid:8)

∂
∂Z0

f (Z0 − z1w, z1)

(cid:20)
(cid:20)

(Z0, z1)=(zξ1,j w, zξ1,j ).

(cid:9)

(cid:8)

∂
∂z0

We denote

Ψ+

I,ν (z) =

(cid:8)(cid:8)

(cid:9)

νj

∂
∂Z0

(cid:9)

(cid:8)

(cid:8)

φi(zxj )

for i ∈ I, Ψ

−
I,ν (z) =

σi,j

(cid:9)

νj

∂
∂Z0

(cid:9)

φi(zxj )

for i /∈ I,

where

φi(Z0, z1) = qi(Z0, z1)eliZ0,

xj = ((rj + sjβ)w, rj + sjβ),

qi(Z0, z1) =

k0,i(cid:3)

τ =0

pi,τ Z0

k0,i−τ z1

τ +k1,i ,

pi,τ =

1
k1,i!

ν(T (cid:2))k0,i
k0,i!

(−w)τ

(cid:9)

(cid:8)

k0,i
τ

for 1 ≤ i, j ≤ N . Note that the degree of z1 in the polynomial qi(Z0, z1) is at most K. It
can be veriﬁed that the function ΦI,ν(z) then becomes

ΦI,ν(z) = ΨI,ν(z) = ± det

(cid:2)

(cid:4)

Ψ+
Ψ−

I,ν(z)
I,ν(z)

(6.23)

where ±1 is chosen for the determinant depending on the positioning of the rows. Further-
more, we note that β ∈ Zp from (6.6), vp(z) > −ϑ from (6.12) and that vp(w) ≥ ϑ + 1
p−1
from (6.22), (3.2) and Lemma 6.4, where ϑ is as in (2.14). Thus, for the substitution of
the value z(rj + sjβ)w to Z0 in the exponential function eliZ0, we have

vp(liz(rj + sjβ)w) = vp(li(rj + sjβ)) + vp(z) + vp(w) >

1
p − 1

.

328

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Now we present the following lemma (Lemma 6.12), which concerns the multiplicity of
zeros for ΦI (z). As already remarked before, it suﬃces to obtain a lower bound for the
multiplicity of zeros for ΦI,ν(z) for all N -tuples (ν1, . . . , νN ), 0 ≤ νj ≤ T (j = 1, . . . , N ).

Lemma 6.12. For  any  set  I ⊆ {1, . . . , N } with  cardinality  |I|,  the  function  ΦI(z) has  a
zero at the origin with multiplicity of at least M , where

M ≥ max

(cid:8)

(cid:6)

|I|
2

|I| + 1
K + 1

− K
2

(cid:9)

(cid:7)

− 1

− T N, 0

.

Proof. First, we take Taylor’s expansion with respect to the variable Z0 for the function
φi(Z0, z1). That is,

φi(Z0, z1) = qi(Z0, z1)

∞(cid:3)

u=0

(liZ0)u
u!

=

(cid:3)

k0,i(cid:3)

u≥0

τ =0

pi,τ

u

li
u!

z1

τ +k1,i Z0

u+k0,i−τ .

It gives, for all 1 ≤ j ≤ N , an expansion of the form

(cid:9)

νj

(cid:8)

∂
∂Z0

(cid:3)

k0,i(cid:3)

φi(Z0, z1) =

pi,τ

u≥0

τ =0

(cid:9)

(cid:8)

u

li
u!

u + k0,i − τ
νj

νj! z1

τ +k1,i Z0

u+k0,i−τ −νj .

Further, with the change of variable τ0 = u + k0,i − τ and τ1 = τ + k1,i, we get

(cid:9)

νj

(cid:8)

∂
∂Z0

φi(Z0, z1) =

τ1=k1,i

k0,i+k1,i(cid:3)

(cid:3)

(cid:9)

νj! di,τ0,τ1Z0

τ0−νj z1

τ1

(cid:8)

τ0
νj

τ0+τ1≥k0,i+k1,i
(cid:9)
(cid:8)

K(cid:3)

(cid:3)

=

τ0≥0

τ1=0

τ0
νj

νj! di,τ0,τ1Z0

τ0−νj z1

τ1

(6.24)

where di,τ0,τ1 = pi,τ
k0,i + k1,i if li > 0 and when τ0 + τ1 (cid:10)= k0,i + k1,i if li = 0.

τ0+τ −k0,i
li
τ0+τ −k0,i! with di,τ0,τ1 = 0 when τ1 < k1,i, τ1 > k0,i + k1,i, τ0 + τ1 <

Using the expression (6.24) above, we expand ΦI,ν(z) (that is ΨI,ν(z)) by modifying

the entries in the submatrix Ψ+

I,ν(z) to

(cid:3)

K(cid:3)

(cid:8)

τ0,i≥0

τ1,i=0

(cid:9)

τ0,i
νj

νj! di,τ0,i,τ1,i(z(rj + sjβ)w)τ0,i−νj (z(rj + sjβ))τ1,i .

We take ξ1,j = rj + sjβ as before. Now ΦI,ν(z) (that is ΨI,ν(z)) can be written as

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

329

ΦI,ν (z) = ± det

(cid:22)

⎛

⎝

τ0,i≥0
(cid:14)
∂
∂Z0

σi,j

(cid:22)
(cid:15)

(cid:31)

K
τ1,i=0
νj

τ0,i
νj
φi(zxj )
(cid:31)

(cid:3)

± det

⎛

⎝

=

=

(τ0,i,τ1,i),i∈I
τ0,i≥0, τ1,i≤K

(cid:3)

(cid:2)

"

(τ0,i,τ1,i),i∈I
τ0,i≥0, τ1,i≤K

i∈I

νj ! di,τ0,i,τ1,i (zξ1,j w)τ0,i−νj (zξ1,j )τ1,i

(cid:14)

τ0,i
νj
σi,j

νj ! di,τ0,i,τ1,i wτ0,i−νj ξ
φi(zxj )

νj

(cid:15)

∂
∂Z0

τ0,i+τ1,i−νj
1,j

zτ0,i+τ1,i−νj

(cid:4)

di,τ0,i,τ1,i zτ0,i+τ1,i−T

(± det ΩI,τ (z)),

⎞
⎠ }i ∈ I
}i /∈ I
⎞
⎠ }i ∈ I
}i /∈ I

where the entries in ΩI,τ (z) are the functions

Wi,j(z) =

⎧
⎨

⎩

(cid:31)

τ0,i
νj
σi,j

(cid:14)

(cid:15)

νj! wτ0,i−νj ξτ0,i+τ1,i−νj
1,j
φi(zxj),

νj

∂
∂Z0

zT −νj ,

i ∈ I,
i /∈ I

with  0  ≤ νj ≤ T .  The  matrix  ΩI,τ (z) is  of  rank  < N ,  in  the  case  where  there  exist
i, i(cid:2) ∈ I, such that i (cid:10)= i(cid:2) and (τ0,i, τ1,i) = (τ0,i(cid:2), τ1,i(cid:2)). It follows that the multiplicity of
zeros of ΦI,ν(z) is greater than or equal to the minimum value of the sums

(cid:3)

(τ0,i,τ1,i),i∈I
τ1,i≤K

(τ0,i + τ1,i − T ),

where  all  couples  (τ0,i, τ1,i) are  pairwise  distinct,  while  excluding  the  scenarios  that
di,τ0,τ1 = 0 in the i-th row for i ∈ I.

By referring to the proof of [13, Lemme A.4], we note that the proof still applies to our
situation for obtaining a lower bound for the multiplicity of zeros of ΦI,ν(z), after taking
into account scenarios with di,τ0,τ1 = 0 mentioned above. Therefore, it suﬃces to adopt
− T N . Finally, due
the bound obtained in [13, Lemme A.4], that is
to the way that ΦI,ν(z) is deﬁned, the actual minimum possible value of M is zero. (cid:2)

|I|+1
K+1

− K
2

− 1

|I|
2

(cid:14)

(cid:15)

We have acquired all necessary lemmata to deduce the analytic upper bound for |γ|p

(that is, the lower bound for vp(γ)) in Proposition 6.1 as follows.

Proof of Proposition 6.1. It is clear from Lemma 6.8 that vp(γ) = vp(γ(cid:2)). We now expand
γ(cid:2) deﬁned  in  (6.5).  Recall  from  (6.6) that  we  assume  p (cid:2) b(cid:2)
2.  From  the  relation  in  (6.8)
−b
that  θb(cid:2)
1 Λ(cid:2))
1 = 1 from Lemma 6.9, we obtain

and noting that ξpκ

2 = θ

= θ

(cid:2)
b
1 (1−θ
1
ξ1

−Λ(cid:2)
ξ1

b
1

(cid:2)
1

(cid:2)
1

2

θb(cid:2)

2pκlisj
2

= θb(cid:2)

1pκlisj
1

(1 − θ

−b(cid:2)
1 Λ(cid:2))pκlisj
1

(1 ≤ i, j ≤ N ).

(6.25)

By inequalities (6.3) in Lemma 6.4,

vp(θpκ

i

− 1) ≥ ϑ +

1
p − 1

>

1
p − 1

.

330

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Secondly,  by  Lemma 6.9 and  (2.15),  vp(Λ(cid:2))  ≥ V > 1
should  also  be  noted  that  vp(pκlisj/b(cid:2)
power 1/b(cid:2)

2 and taking β as deﬁned in (6.6) gives

p−1 so  that  vp(θ
p−1 .  It
2)  ≥ κ  ≥ 0.  Raising  both  sides  of  (6.25) to  the

−b(cid:2)
1 Λ(cid:2))  > 1
1

θpκlisj

2

= θpκβlisj

1

(1 − θ

−b(cid:2)
1 Λ(cid:2))pκlisj /b(cid:2)
2.
1

By  applying  Proposition 3.1 in  Section 3.1 to  (1 − θ
and z = pκlisj/b(cid:2)

2, we get

−b(cid:2)
1 Λ(cid:2))pκlisj /b(cid:2)
1

2 with  x  = −θ

−b(cid:2)
1 Λ(cid:2)
1

θpκlisj

2

= θpκβlisj

1

(1 + σi,jΛ(cid:2))

(1 ≤ i, j ≤ N ),

where σi,j = −θ
we deduce that

−b(cid:2)
1
1

pκlisj/b(cid:2)

2v(x, z) ∈ Qp with |v(x, z)|p ≤ 1. In addition, as lisj/b(cid:2)

2

(6.26)

∈ Zp,

|σi,j|p ≤ p−κ ≤ 1.

Now  we  substitute  (6.26) into  the  determinant  γ(cid:2) displayed  in  (6.5).  By  Lemma 4.2,
multilinearity of determinants, taking q = 0 and noting (3.6),

(cid:22)

γ(cid:2) = b
2

N
i=1 k1,i

γ(cid:2)(cid:2)

where  γ(cid:2)(cid:2) = det (ci,j(1 + σi,jΛ(cid:2)))1≤i,j≤N with

ci,j =

(rj + sjβ)k1,i
k1,i!

Δ(li; T (cid:2), tj, k0,i)θpκli(rj +sj β)

1

.

Trivially,

vp(γ(cid:2)) = vp
(cid:27)

(cid:14)

(cid:15)

(cid:30)

(cid:22)
b
2

N
i=1 k1,i
(cid:28)(cid:29)
≥0

+ vp(γ(cid:2)(cid:2)) ≥ vp(γ(cid:2)(cid:2)),

(6.27)

so we shall now focus on obtaining a lower bound for vp(γ(cid:2)(cid:2)). By further expanding γ(cid:2)(cid:2),

(cid:3)

γ(cid:2)(cid:2) =

I⊆{1,... ,N }

(Λ(cid:2))N −|I| γI

(6.28)

where |I| is the cardinality of I and

γI := ± det

(cid:2)

(cid:4)

+

−

γI
γI

+ = (ci,j) for i ∈ I, γI

− = (σi,j ci,j) for i  /∈ I and ±1 is chosen for the determinant
with γI
depending  on  the  positioning  of  the  rows.  Referring  to  the  function  ΦI(z) deﬁned  in
(6.13), it can be observed that

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

331

ΦI (1) = γI .

(cid:2)

(cid:4)

γ+
I,ν
γ−
I,ν

Alternatively, we write γI =
(cid:14)(cid:14)

(cid:15)

(cid:15)

νj

(cid:22)

(cid:5)

(ν1,... ,νN )∈NN
0
νj (cid:2)T,1(cid:2)j(cid:2)N
for  i ∈ I and  γ−

N

j=1 qνj ,tj γI,ν, where γI,ν = ± det
(cid:15)

(cid:14)

(cid:14)

(cid:15)

νj

∂
∂z0

I,ν =

for  i  /∈ I and
with  γ+
±1 is chosen for the determinant depending on the positioning of the rows. We refer to
ΦI (z) in (6.20) and note that ΦI (1) = γI .

ϕi(ξj)

ϕi(ξj)

I,ν =

∂
∂z0

σi,j

We have shown in Lemma 6.12 that the function ΦI (z) has a zero at the origin with
multiplicity of at least M . We apply Lemma 6.7 (p-adic Schwarz’s lemma) with r = 1,
R = pλ, f = ΦI (z) to get

|γI |p = |ΦI (1)|p ≤

 −M

(cid:31)

pλ

max
|z|p=pλ

|ΦI (z)|p.

(6.29)

We  refer  to  the  lower  bound  for  vp(ΦI (z)) obtained  in  Lemma 6.10,  which  essentially
gives an upper bound for max|z|p=pλ |ΦI (z)|p. With the fact that pλ > 1 from (2.14), we
obtain

−λ max

(cid:17)

(cid:14)

|I|
2

|I|+1
K+1

− K
2

(cid:15)
−1

|γI |p < p

(cid:18)

(cid:14)

(cid:15)

−T N,0

KN
3

λ+ 1

p−1

(cid:14)

(cid:14)

−

|I|
2

|I|+1
K+1

− K
2

(cid:15)
−1

≤ p

(cid:15)

−T N

λ+ KN
3

λ+ 1

p−1

p
(cid:14)

Equivalently,

vp(γI ) >

(cid:8)

(cid:8)

|I|
2

|I| + 1
K + 1

− K
2

(cid:9)

(cid:9)

− 1

− T N

λ − KN
3

(cid:15)

.

(cid:8)

(cid:9)

.

λ +

1
p − 1

We shall now obtain the upper bound for |γ|p, which is the same as the upper bound for
|γ(cid:2)|p by Lemma 6.8 and we already have |γ(cid:2)|p ≤ |γ(cid:2)(cid:2)|p due to (6.27). We refer to (6.28)
and note from Lemma 6.9 that vp(Λ(cid:2)) ≥ V . Hence,

vp(γ(cid:2)(cid:2)) ≥ min

I⊆{1,... ,N }

{(N − |I|)V + vp(γI )}

where |I| is the cardinality of I. But the upper bound for |γI|p derived before does not
depend on I. So the minimum for (N − |I|)V + vp(γI ) is independent of I. Thus,

vp(γ(cid:2)) ≥ vp(γ(cid:2)(cid:2))
(cid:6)

> min
|I|

(N − |I|)V +

(cid:8)

(cid:8)

|I|
2

|I| + 1
K + 1

− K
2

(cid:9)

(cid:9)

− 1

− T N

λ − KN
3

(cid:8)

λ +

1
p − 1

(cid:9)(cid:7)

.

We shall minimize the following expression with respect to |I|:

(N − |I|)V +

(cid:8)

(cid:8)

|I|
2

|I| + 1
K + 1

− K
2

(cid:9)

(cid:9)

− 1

− T N

λ.

(6.30)

332

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Note  that  (6.30) is  a  second  degree  polynomial  in  the  variable  |I|.  The  minimum  is
reached  on  R at  the  value  |I| =
(K + 1).  The  minimum  value  is
then

λ + K+2

− 1

2(K+1)

(cid:15)

(cid:14)

V

4

N V − V 2(K + 1)

2λ

− K(K + 3)V
4

− K 2(K + 3)2λ
32(K + 1)

− N T λ.

(6.31)

Similar  to  [12],  we  wish  to  simplify  (6.31) by  obtaining  its  lower  bound  in  the  form
−N T λ instead. It suﬃces to ﬁnd the value of the parameter V satisfying the quadratic
N V
2

inequality

V 2(K + 1)
2λ

+

K(K + 3)V
4

+

K 2(K + 3)2λ
32(K + 1)

≤ N V
2

.

(6.32)

It is checked that condition (6.32) is satisﬁed for V deﬁned in (2.13). As a result,

vp(γ) = vp(γ(cid:2)) >

N V
2

− N T λ − KN
3

(cid:9)

(cid:8)

λ +

1
p − 1

where λ is as in (2.14). It is equivalent to (6.2) in Proposition 6.1. (cid:2)

7.  Proof of the Main Proposition

We now present the proof of the Main Proposition.

Proof of the Main Proposition. Suppose on the contrary of (2.17) that we have (6.1). We
shall demonstrate that there is a contradiction to condition (2.16) in the Main Proposi-
tion. Combining the results from Proposition 5.1, Proposition 6.1, using the inequality
(cid:14)
N ! ≤

for N ≥ 6 and the fact that log

, we obtain

< log

 N

(cid:15)

(cid:31)

(cid:31)

T
K(L+T (cid:2))

T
KL

N
2

(cid:8)

<

T +

V
2

(cid:9)

K
3
(cid:8)

+

K
3

λ +

K
3(p − 1)
(cid:8)

+

log (cid:16)B + log
(cid:8)

T
KL
(cid:8)

+ (ωT + ω0)

1 + log

D
e log p
(cid:9)

+

11
3
L + T (cid:2)
T (cid:2)

(cid:9)

(cid:9)

(cid:8)

(cid:8)

log

N
2
107T (cid:2)
103

+
(cid:9)(cid:9)

+ T (cid:2) +

2pκ
N

(7.1)

(cid:9)

(G1h(α1) + G2h(α2))

.

The value of the variable T (cid:2) is now chosen so that RHS of (7.1) is preferably the smallest.
By a similar deduction as in [13], we take for simplicity

(cid:25)

T (cid:2) =

(cid:26)

309ωT
309 + 107K

+ 1 ≥ 309ωT

107(K + 3)

.

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

333

(cid:14)

(cid:15)

(cid:14)

(cid:15)

(cid:31)

107K
309 + 1
This gives log
the deﬁnitions of G1 and G2 in Lemma 5.8, it follows that

309ωT + 1

< log

and

107(K+3)L

L+T (cid:2)
T (cid:2)

T (cid:2) ≤ 107K

309 + 1 + ωT . Using

(cid:8)

<

T +

(cid:9)

K
3

V
2

λ +

K
3(p − 1)
(cid:8)

+ (ωT + ω0)

2 + log

+
(cid:8)

(cid:8)

(cid:8)

log

D
e log p

(cid:8)

N
2

(cid:9)

+
(cid:9)(cid:9)

K
3

log (cid:16)B + log

(cid:9)

(cid:8)

(cid:9)

T
KL

+

1454
309

107(K + 3)L
309ωT

+ 1

+ 1
(cid:9)

+ pκ(L + 1)g0 ((R + g)h(α1) + (S + g)h(α2))

.

However, this contradicts condition (2.16) and therefore proves the Main Proposition. (cid:2)

8.  Preparation for the proof of Theorem 2.1

Our goal is to obtain Theorem 2.1 by using appropriate formulae and numerical choices
of parameters involved in the Main Proposition. The proof will be divided into two cases
which will be further described in Section 9. The deduction for each scenario classiﬁed
in  (2.5) ((i)  p  = 2,  (ii)  p  = 3,  or  p  = 5, e  ≥ 2,  (iii)  p  ≥ 5, e  = 1,  (iv)  p  ≥ 7, e  ≥ 2)
and  that  for  the  corresponding  scenario  classiﬁed  in  (2.7) ((i)  κ  ≥ 2,  (ii)  κ  = 1,  (iii)
κ = 0, e = 1, (iv) κ = 0, e ≥ 2) are the same. This will be evident when deducing (8.22)
in Section 8.2 by referring to (2.1). Therefore, we shall mainly present the proof of (2.5)
in Theorem 2.1.

8.1.  Choice of parameters and estimates

We list the choices and assumptions of parameters that appear in the Main Proposition
deﬁned in (2.10)

and are generated during the deduction. Recall N = (K+2)(K+1)(L+1)
and η = 1 − 10−50 deﬁned in (2.14). We put

2

ω0

X1

g0
0.24

ω
(cid:24)
0.94 12.45 4.35 12000 1.5 1

Scenario
p = 2
p = 3, or
p = 5, e ≥ 2
p ≥ 5, e = 1
0.94 12.45 4.85 10400 1.3 2
p ≥ 7, e ≥ 2 0.2385 0.931 10.8 3.35 31360 3.92 1

0.94 12.45 4.35 12000 1.5 1

0.24

0.24

Y1 Y2 Y3 Z1 Z2 Z3 Z4 Z5
1 1.43 1.4

4 720 4

1

4 720 3
9 810 3
2
3 540 1

1

2
3
1

1 1.59 1.5

(8.1)

1
D 1.58 1.5
1 2.82 2.8

where g0, ω and ω0 are deﬁned in (2.11) and their values are obtained by determining
the upper bound of  Ψ(g)
gN in (8.18). The quantities Y1, Y2 and Z1 are extracted from the
choice of log E∗ in (8.5). The quantity Y3 is extracted from the choice of H in (8.6) and
we  have  Y2Y3 = 180.  The  values  of  X1 and  all  other  quantities  in  (8.1) arise  from  the
deduction of (8.17) and the modiﬁcation of condition (2.16) in Section 8.2 respectively.

334

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Let C0 and C1 be positive real numbers to be speciﬁed later, which satisfy

8000 ≤ C0 ≤ 10000,
(cid:21)

C1 ≥

10,
2,

if p ≥ 7, e ≥ 2,
otherwise.

(8.2)

(8.3)

We further pose the following conditions.

ai =

D log Ai
log p
(cid:6)

≥ max
(cid:8)

(cid:6)

Dh(αi)
log p

log E∗ ≥ max

(cid:6)

Y1
D

, Y2 ·
(cid:8)

ηZ1 log p
2D
(cid:9)

+ 2 +

ω
3

H ≥ max

log

b2
a1

b1
a2

,

1000 log p
D

(cid:7)

, 1

,

(i = 1, 2)

(8.4)

(cid:9)(cid:7)

,

(8.5)

log C0 + ω log D
(cid:7)

, Y3 log E∗ log p

.

(8.6)

+

(cid:6)

We introduce

(cid:8)

J =

2D log E∗
√
a1a2
g0

(cid:9)

1/3

, Γ = min

(cid:19)

S∗ = g1/3J(K + 1)2/3

K + 1
2

(cid:7)

, L + 1

, R∗ = g1/3J(K + 1)2/3

(cid:19)

a2
a1

,

, T ∗ =

a1
a2

g1/3(L + 1)(K + 1)2/3
J 2

.

In our proof the following expressions for the parameters

K = [C0ga1a2D log E∗],

(cid:25)

L =

R1 =

S1 =

,

,

(cid:26)

,

C1DH
log p
(cid:8)

R∗
J

g
K + 1

(cid:8)

S∗
J

g
K + 1

T1 = max

(cid:6)(cid:25)

(cid:26)

L + 1
K + 1

-

(cid:9)

1/6

-

(cid:9)

1/6

,

R2 =

S2 =

,

(cid:7)

, K

,

T2 =

(cid:25)

(cid:25)

(cid:25)

(cid:26)

(cid:26)

(cid:26)

,

,

,

R∗
Γ1/3

S∗
Γ1/3

T ∗
Γ1/3

(cid:24)

(cid:23)
31/3R∗

,

R3 =

(cid:24)

(cid:23)
31/3S∗

,

S3 =

(cid:24)

(cid:23)
31/3T ∗

T3 =

are used. From (8.1) to (8.6), the following inequalities can be deduced:

(cid:21)

log E∗ ≥

Y1/2,
Y1,

if p ≥ 7, e ≥ 2,
otherwise,

K + 1 ≥ X1,

(8.7)

(8.8)

(8.9)

(8.10)

(8.11)

(8.12)

(8.13)

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

335

L + 1 ≥

(cid:21)

(cid:21)

10000,
2000,

if p ≥ 7, e ≥ 2,
otherwise,

31/3 +

1
Γ1/3

≤

1.489,
1.522,

if p ≥ 7, e ≥ 2,
otherwise.

(8.14)

(8.15)

Besides, we recall that R = R1 + R2 + R3, S = S1 + S2 + S3 and T = T1 + T2 + T3. Using
(8.9) to (8.11), we obtain

⎛

(cid:14)

R ≤ R∗

⎜
⎝

(cid:15)

1/6

g
K+1
J

⎛

(cid:14)

S ≤ S∗

⎜
⎝

(cid:15)

1/6

g
K+1
J

⎞

⎟
⎠ ,

1
Γ1/3

⎞

⎟
⎠

1
Γ1/3

+ 31/3 +

+ 31/3 +

(8.16)

and

g2/3
0

(L + 1)(K + 1)

(cid:14)

22/3C 1/3

0 D log E∗

1 +

1
g(X1−1)

(cid:31)
31/3 + 1
Γ1/3
(cid:15)

1/3

≤ T ≤ max

(cid:6)(cid:25)

L + 1
K + 1

(cid:26)

(cid:7)

(cid:8)

, K

+ T ∗

31/3 +

(cid:9)

1
Γ1/3

(8.17)
where  X1 is  as  in  (8.1).  These  bounds  enable  us  to  show  that  the  values  of  g0,  ω and
ω0 in (8.1) satisfy (2.11). The main step involved is to obtain an estimate for the upper
bound

Ψ(g)
gN

=

(R + g)(S + g)(T + 1)
gN

< 2g ·

R
g + 1
(K + 1)2/3

·

S
g + 1
(K + 1)2/3

·

T + 1
(L + 1)(K + 1)2/3

.

(8.18)

The computations are tedious but elementary. We omit the details here.

8.2.  Modiﬁcation of condition (2.16) with choices of parameters

Our goal is to establish inequality (8.32), which is given at the end of this section. We
shall show that using our choice and conditions of parameters in Section 8.1, condition
(2.16) in  the  Main  Proposition  can  be  implied  by  inequality  (8.32).  We  proceed  by
if p ≥ 5, e = 1,
otherwise

proving several lemmata and a proposition. Recall that λ =

(cid:21)

η(p−2)
p−1 ,
ηpκ
2e ,

in (2.14). Denote

(cid:2)

(cid:19)

Θ =

1
8

1 − 1

L + 1

+

1 − 2

L + 1

(cid:4)

.

(8.19)

336

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Using (2.13), condition (2.16) becomes:
(cid:9)

(cid:8)

Θ(K + 2)(L + 1)λ ≥

T +

λ +

K
3
(cid:8)

K
3(p − 1)
(cid:8)

+

D
e log p
(cid:9)

log
(cid:9)

(cid:8)

(cid:8)

(cid:9)

N
2

+

K
3

log (cid:16)B + log
(cid:8)

T
KL
(cid:8)

+

1454
309

+ (ωT + ω0)

2 + log

107(K + 3)L
309ωT

(cid:9)(cid:9)

+ 1

+ 1
(cid:9)

+ pκ(L + 1)g0 ((R + g)h(α1) + (S + g)h(α2))

.

With the use of (2.14), this is rearranged to

Θ(K + 1)(L + 1)η
2

≥ Ξ

where

(cid:8)

Ξ = − Θ(L + 1)η
(cid:8)

2

+
(cid:8)

T +
(cid:9)

+

Y4D
e log p

N
2

log
(cid:8)

(cid:9)

K
3

+

K
3
(cid:8)

+ (ωT + ω0)

2 + log

+

Y4K
3(p − 1)

η
2
(cid:8)

(cid:8)

log (cid:16)B + log

107(K + 3)L
309ωT

+ 1

+ 1

(8.20)

(8.21)

(cid:9)

(cid:9)

+

1454
309

(cid:9)

T
KL
(cid:9)(cid:9)

+

Y4Dpκ
e log p

(L + 1)g0 ((R + g)h(α1) + (S + g)h(α2))

2(p−2) if p ≥ 5, e = 1 and Y4 = e

with Y4 = p−1
We  begin  with  several  steps  to  obtain  the  ﬁrst  upper  bound  for  Ξ.  The  steps  involved
are:

pκ otherwise.

(a). we use  e ≤ D,  log N
(b). we use  h(αi) ≤ log Ai = ai log p
(c). we observe from (2.1) that

2 < 2 log

(cid:31)

K+2
2

+ log(L + 1),

D ,  (i = 1, 2) by referring to (8.4),

(i). if p = 2, we have κ ≥ 2 so we take pκ ≥ 4,
(ii). if p = 3, or if p = 5, e ≥ 2, we have κ ≥ 1 so we take pκ ≥ 3,
(iii). if p ≥ 5, e = 1, we have κ = 0 so we take pκ = 1 and use  p−1
p−2
(iv). if p ≥ 7, e ≥ 2, we have κ ≥ 0 so we take pκ ≥ 1.
Alternatively,
(i). if κ ≥ 2, we have p ≥ 2 so we take pκ ≥ 4,
(ii). if κ = 1, we have p ≥ 3 so we take pκ ≥ 3,
(iii). if κ = 0, e = 1, we have pκ = 1 and p ≥ 5 so we use  p−1
p−2
(iv). if κ = 0, e ≥ 2, we have p ≥ 7 so we take pκ ≥ 1.

≤ 4

3 , and

≤ 4

3 , and

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

337

In particular, step (c) above indicates that the deduction for each scenario in (2.5) and
that for the corresponding scenario in (2.7) are the same. This gives

Ξ <

ηK
6

(cid:27)

+

DK
3Z1 log p

(cid:8)

log (cid:16)B +

(cid:8)

+

DT
Z1 log p
(cid:27)

Z1η log p
2D

(cid:8)

(cid:9)

(cid:8)

1454
309

6
K

K + 2
2

+

log
(cid:28)(cid:29)
terms with K as key term

(cid:8)

+ 2ω + ω log

(cid:28)(cid:29)
terms with T as key term

107(K + 3)L
309ωT

+ log

+ 1

(cid:9)(cid:9)

(cid:30)

(cid:9)

T
KL

+

Z3 log p
p − 1

(cid:9)

(cid:30)

(cid:27)

+ Z2g0(L + 1) ((R + g)a1 + (S + g)a2)
(cid:30)
(cid:28)(cid:29)
terms with g0
(cid:8)

(cid:8)

+

D
Z1 log p

2ω0 + ω0 log

107(K + 3)L
309ωT

(cid:9)

(cid:9)

+ 1

+ 1 + log(L + 1)

− Θ(L + 1)η
2

(8.22)

where Z1, Z2 and Z3 are as in (8.1).

Ξ

We shall now derive several lemmata towards a larger upper bound for Ξ, a proposition
2 .  Then  we
to  obtain  the  upper  bound  for
require that the lower bound for  Θη
Ξ
(K+1)(L+1) .
This  assertion  will  be  justiﬁed  in  Section 9.1.  This  will  show  that  condition  (2.16) is
satisﬁed  with  our  choice  of  parameters.  We  start  with  obtaining  an  upper  bound  for
several  terms  with  K as  key  term  in  (8.22).  The  following  lemma  is  similar  to  [12,
Lemma 5.1] and [13, Lemme 5.2].

(K+1)(L+1) ,  and  then  a  lower  bound  for  Θη
2 supersedes the upper bound obtained for

Lemma 8.1. With the use of (8.1) to (8.17), we have

log (cid:16)B +

1454
309

+

6
K

log

(cid:8)

(cid:9)

(cid:8)

+ log

(cid:9)

T
KL

K + 2
2

+

Z3 log p
p − 1

≤ H − Z4.

Proof. We present the proof for p ≥ 7, e ≥ 2. The proof for the other scenarios is similar
and shall be omitted. It is noted that D ≥ e ≥ 2. Going back to the deﬁnition of  (cid:16)B in
(2.10), we start with deducing the upper bound for  R
K . This can be achieved by
adopting the upper bounds for R and S in (8.16) and the choice of K in (8.7). We obtain

K and  S

R

=

S

=

(cid:31)

1 + 1
K
K + 1
(cid:31)
1 + 1
K
K + 1

R
K

S
K

≤

1 + 1
K
a1

≤

1 + 1
K
a2

(cid:2)

(cid:2)

√

1

C0D log E∗ +

√

1

C0D log E∗ +

(cid:8)

(cid:8)

2
g0C0

2
g0C0

(cid:9)

1/3

(cid:8)

(cid:9)

1/3

(cid:8)

31/3 +

31/3 +

(cid:9)(cid:4)

(cid:9)(cid:4)

,

.

1
Γ1/3

1
Γ1/3

Together with (8.3), (8.5) and (8.13), we get  R
K

≤ 0.16
a1

and  S
K

≤ 0.16
a2

, and hence

338

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

(cid:8)

log (cid:16)B ≤ log

(cid:9)

b1
a2

− 2.52.

(8.23)

+

b2
a1
(cid:31)

Next, we make use of (8.13) to obtain  6

K log

K+2
2

≤ 0.0019 and use (8.2), (8.5), (8.13),
(cid:14)

(cid:15)(cid:14)

(cid:15)

(8.14), g0 in (8.1) and the upper bound for T in (8.17) to get  T
KL
0.0048.  Now  making  use  of  (8.6),  (8.23) and  these  two  upper  bounds,  Lemma 8.1 fol-
lows. (cid:2)

(K+1)(L+1)

K+1

L+1

≤

1+ 2

1+ 2

≤ T

Next, we shall obtain an upper bound for terms with T as key term in (8.22).

Lemma 8.2. With the use of (8.1), (8.2), (8.5), (8.13) and (8.17), we have

DT
Z1 log p

(cid:8)

Z1η log p
2D

+ 2ω + ω log

(cid:8)

107(K + 3)L
309ωT

(cid:9)(cid:9)

+ 1

<

DT (cid:24) log E∗
Z1 log p

.

Proof. The proof for p ≥ 7, e ≥ 2 is presented as follows. We begin with obtaining the
.  First,  we  use  (8.1),  (8.13),  and  the  lower  bound
upper  bound  for  log
for T in (8.17) to get

309ωT + 1

107(K+3)L

(cid:14)

(cid:15)

(K + 3)L
T

<

K + 3
K + 1

· (K + 1)(L + 1)
T

≤ 2.87C 1/3

0 D log E∗.

Then, by using (8.1), (8.2), (8.5) and D ≥ e ≥ 2, we deduce that

Z1η log p
2D
(cid:8)

+ 2ω + ω log

<

η log p
2D

+ 2 +

ω
3

< (cid:24) log E∗.

(cid:8)

107(K + 3)L
309ωT

(cid:9)

+ 1
(cid:9)

(cid:8)

log C0 + ω log D

+ ω log log E∗ =

3 +

ω log log E∗
log E∗

(cid:9)

log E∗

(8.24)

The proof for the other scenarios is similar and shall be omitted. (cid:2)

We remark that as a consequence of (8.24), we obtain an upper bound for two terms
(cid:15)

(cid:14)

in (8.22), namely 2ω0 + ω0 log

107(K+3)L

309ωT + 1

< ω0(cid:17)

ω log E∗.

Now we group the term  DT (cid:17) log E∗

Z1 log p

obtained as upper bound in Lemma 8.2 with the

terms with g0 in (8.22). We make use of the upper bounds for R, S in (8.16) to obtain

Ra1 + Sa2 ≤ 2g1/3

√

(cid:8)

a1a2

g1/6

√

K + 1 + J(K + 1)2/3

31/3 +

(cid:8)

(cid:9)(cid:9)

1
Γ1/3

,

(8.25)

which is used together with the upper bound for T in (8.17) to yield

DT (cid:24) log E∗
Z1 log p

+ Z2g0(L + 1) ((R + g)a1 + (S + g)a2) < Φ +

D(cid:24) log E∗
Z1 log p

(cid:8)

(cid:9)

,

L + 1
K + 1

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

339

where g0, (cid:24), Z1 and Z2 are as in (8.1) and

Φ =

D(cid:24) log E∗K
Z1 log p
(cid:8)
(cid:24)
2Z1 log p

+

+ Z2gg0(L + 1)(a1 + a2) + 2Z2g0(L + 1)

ga1a2(K + 1)

(cid:9)

(cid:8)

+ 2Z2

g2/3
0

(2ga1a2D log E∗)1/3(L + 1)(K + 1)2/3

31/3 +

.

(cid:9)

.

1
Γ1/3

(8.26)

Up to now, we have deduced the upper bound

Ξ <

ηK
6

+

DK(H − Z4)
3Z1 log p
(cid:14)
ω0(cid:24)
ω

D
Z1 log p

+

+ Φ +

D(cid:24) log E∗
Z1 log p

L + 1
K + 1
(cid:15)
log E∗ + 1 + log(L + 1)

− Θ(L + 1)η
2

(cid:8)

(cid:9)

We rewrite the upper bound for Ξ in (8.27) as

D(K + 1)H
3Z1 log p

+

Kη
6

− Z4DK
3Z1 log p

+ Φ + Ω,

where Z1, Z4 and Φ are deﬁned in (8.1) and (8.26) respectively and

Ω = − Θ(L + 1)η

2

+

D
Z1 log p

+ 1 + log(L + 1) + (cid:24)

(cid:8)
− H
3
(cid:8)

L + 1
K + 1

+

ω0(cid:24)
ω

(cid:9)

log E∗
(cid:9)

log E∗

.

(8.27)

.

(8.28)

(8.29)

We  shall  deduce  a  larger  upper  bound  for  Ξ than  that  stated  above.  We  proceed  by
deducing that Ω < 0 in the following lemma.

Lemma 8.3. Let Φ and Ω be as in (8.26) and (8.29) respectively. We have Ω < 0 and

Ξ <

D(K + 1)H
3Z1 log p

+

Kη
6

− Z4DK
3Z1 log p

+ Φ,

(8.30)

where Z1 and Z4 are as in (8.1).

Proof. First we note that by using (8.7), (8.8) and (8.14) we obtain Ω < Ω1 + Ω2, where

Ω1 = − Θ(L + 1)y1η
2
Ω2 = − Θ(L + 1)(1 − y1)η

+

D
Z1 log p

2

(1.1 + log(C1H)) +

+

D
Z1 log p

(cid:8)

− H
3

+

ω0(cid:24)
ω

(cid:24)(L + 1)
C0Z1g log p

,

log E∗ + log

(cid:9)(cid:9)

(cid:8)

D
log p

340

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

with  y1 ∈ R,  0 < y1 ≤ 1.  To  show  that  Ω1 < 0,  we  take  y1 = 0.95,  make  use  of  (8.8),
(8.14) and the fact that Θ ≥ 0.24 by referring to (8.19) to verify that Ω1 is a decreasing
function in the variable C1H. Then we deduce from (8.3) and (8.6) that Ω1 < 0.

Next, we can show that Ω2 < 0 by using (8.1), (8.5), (8.6) and (8.8). We obtain that

(cid:14)

(cid:14)

(cid:15)(cid:15)

(cid:14)

Ω2 <

D

−100 log E∗ + log

D
log p

Z1 log p

D

−20 (2 + ω log D) + log

<

Z1 log p

(cid:14)

(cid:15)(cid:15)

D
log p

< 0.

Thus, we have Ω < 0 and (8.30). (cid:2)

Finally,  we  present  the  following  proposition,  which  gives  an  upper  bound  for

Ξ
(K+1)(L+1) .

Proposition 8.4. We have

Ξ
(K + 1)(L + 1)

<

1
3Z1C1

+

2Z2g0
C0D log E∗ min{a1, a2}

+

+

(cid:24) log E∗
Z1C1H
(cid:14)

+

η log p
6C1DH
(cid:15)

−

(cid:17)

2Z1 log p + 2Z2
C 1/3
0

g2/3
0 21/3

Z5
3Z1C1H
(cid:2)

+

2Z2g0
(C0D log E∗)1/2
(cid:8)

(cid:6)

31/3 +

min

C0ga1a2D log E∗
2

(cid:7)(cid:9)−1/3

(cid:4)

,

C1DH
log p

,

where g0, (cid:24), Z1, Z2 and Z5 are as in (8.1).

Proof of Proposition 8.4. We begin by dividing (8.30) in Lemma 8.3 by (K + 1)(L + 1)
and then using the choices of K and L in (8.7) and (8.8) respectively to get

Ξ
(K + 1)(L + 1)

<

1
3Z1C1

+

η log p
6C1DH

−

Z5
3Z1C1H

+

Φ
(K + 1)(L + 1)

.

The result follows by adopting the deﬁnition of Φ in (8.26) and using again the choices
of K and L in (8.7) and (8.8) respectively. (cid:2)

Finally, we obtain a lower bound for the term  Θη

2 , which is actually the LHS of (8.20)
divided  by  (K + 1)(L + 1).  This  is  simply  done  by  referring  to  the  deﬁnition  of  Θ in
(8.19) and to the choice of L in (8.8). This yields

(cid:2)

(cid:19)

Θη
2

≥ η
16

1 − log p
C1DH

+

1 − 2 log p
C1DH

(cid:4)

.

(8.31)

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

341

We require that the lower bound for  Θη
for

Ξ

(K+1)(L+1) obtained in Proposition 8.4. That is, we require that

2 obtained in (8.31) supersedes the upper bound

(cid:2)

(cid:19)

η
16

1 − log p
C1DH
(cid:14)

+

(cid:15)

−

(cid:17)

2Z1 log p + 2Z2
C 1/3
0

(cid:4)

−

1 − 2 log p
C1DH
(cid:2)

g2/3
0 21/3

2Z2g0
(C0D log E∗)1/2
(cid:6)
(cid:8)

31/3 +

min

(cid:7)(cid:9)−1/3

(cid:4)

C0ga1a2D log E∗
2

C1DH
log p

,

≥ 1

3Z1C1

+

2Z2g0
C0D log E∗ min{a1, a2} +

(cid:24) log E∗
Z1C1H

+

η log p
6C1DH

−

Z5
3Z1C1H

(8.32)

holds,  where  g0,  (cid:24),  Z1,  Z2 and  Z5 are  as  in  (8.1).  This  would  imply  that  condition
(2.16) holds.  As a conclusion,  we have shown that under the choices and conditions of
parameters in Section 8.1, (8.32) implies condition (2.16) in the Main Proposition.

9.  Proof of Theorem 2.1

In this section we assume that α1 and α2 are multiplicatively independent. We shall
prove (2.5) in Theorem 2.1 (the proof is also applicable to (2.7)) by considering separately
the following two cases:

Case 1 (rb2 + sb1 are all distinct):
For any class c modulo g and for i = 1, 2, 3,

Card {rb2 + sb1 : 0 ≤ r ≤ Ri, 0 ≤ s ≤ Si, m1r + m2s ≡ c mod g}
= Card {(r, s) : 0 ≤ r ≤ Ri, 0 ≤ s ≤ Si, m1r + m2s ≡ c mod g} .

(9.1)

Case 2 (rb2 + sb1 are not all distinct):
There exists a class c modulo g and a certain i ∈ {1, 2, 3} such that

Card {rb2 + sb1 : 0 ≤ r ≤ Ri, 0 ≤ s ≤ Si, m1r + m2s ≡ c mod g}
< Card {(r, s) : 0 ≤ r ≤ Ri, 0 ≤ s ≤ Si, m1r + m2s ≡ c mod g} .

(9.2)

9.1.  Deduction for Case 1

We notice that our choice of parameters from (8.7) to (8.11) satisﬁes the four inequal-

ities

342

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

T1 ≥ K,

(R1 + 1)(S1 + 1) ≥ g · max

(R2 + 1)(S2 + 1) ≥ g · max

(cid:6)

(cid:6)

K + 1,

(cid:7)

,

L + 1
T1 + 1

2KL + 1
T2 + 1

,

K 2 + 1
T2 + 1

(cid:7)

,

(R3 + 1)(S3 + 1) ≥ g · 3K 2L + 1
T3 + 1

.

(9.3)

Using  (9.1) and  the  assumption  that  α1 and  α2 are  multiplicatively  independent,  we
have

g(cid:3)

c=1
g(cid:3)

c=1

Card {rb2 + sb1 : 0 ≤ r ≤ Ri, 0 ≤ s ≤ Si, m1r + m2s ≡ c mod g} = (Ri + 1)(Si + 1),

(cid:17)
1 αpκs
αpκr

2

Card

: 0 ≤ r ≤ Ri, 0 ≤ s ≤ Si, m1r + m2s ≡ c mod g

= (Ri + 1)(Si + 1)

(cid:18)

for i = 1, 2 and

g(cid:3)

c=1

Card

(cid:17)
(rb2 + sb1, αpκr

1 αpκs

2

) : 0 ≤ r ≤ R3, 0 ≤ s ≤ S3, m1r + m2s ≡ c mod g

(cid:18)

= (R3 + 1)(S3 + 1).

By using (9.3) and the pigeonhole principle, we conclude that there exist residue classes
c1, c2 and c3 modulo g such that the conditions in (2.12) hold.

Next we adopt the following explicit expressions for parameters, which can be shown

to fulﬁll conditions (8.2) to (8.6) trivially. We recall that Y2 and Z1 are as in (8.1).

C0
C1
log E∗

p = 2
8900
3.81

(cid:6)

(cid:8)

H max

log

p = 3, or p = 5, e ≥ 2
8900
4.17
(cid:8)

p ≥ 5, e = 1
8220
6.01

(cid:9)

Y2 ·
(cid:9)

Z1 log p
2D

+ 4.85 + log D

(cid:8)

b2
a1

+

b1
a2

,

1000 log p
D

, 180

Z1 log p
2D

p ≥ 7, e ≥ 2
9680
12.79

(9.4)

(cid:9)

(cid:7)

+ 4.85 + log D

log p

It remains to show that the choices fulﬁll inequality (8.32), and hence condition (2.16).
We shall consider the scenario when p ≥ 7, e ≥ 2 and note that D ≥ e ≥ 2. We substitute
all  the  parameters  in  (9.4) and  (8.1) into  both  the  LHS  and  RHS  of  inequality  (8.32).
Besides,  we  notice  that  log E∗ = 1
≥ 2,  so  H ≥ 1080 log p.  We
3
get:

log p
2D + 4.85 + log D

(cid:15)

(cid:14)

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

343

LHS ≥ η
16

(cid:8)

(cid:14)

1 −

1
2160C1

(cid:15)

(cid:19)

+

1 −

3.35
2 log 7 + 2

0.23852/321/3

−

96801/3

2
2160C1
(cid:2)

(cid:9)

− 2(0.2385)

(9680(2)2)1/2
(cid:6)
(cid:8)

31/3 +

min

2160C1,

(cid:7)(cid:9)−1/3

(cid:4)

2(2)C0g
2

> 0.02634,

(cid:8)

(cid:24) log E∗ +

η log p
6D

(cid:9)

− 2.8
3
(cid:9)

RHS ≤ 1
3C1
≤ 1
3C1
≤ 1
3C1

=

1
3C1

+

+

+

+

2g0
C0D log E∗ +

g0
C0 log E∗ +
g0
C0 log E∗ +
1
540C1 log E∗

1
540C1(log E∗)(log p)
(cid:24)
1
log p
540C1

−

(cid:8)

(cid:8)

(cid:8)

1
540C1
(cid:8)

1
log 7

0.2385(540)(12.79)
9680

(cid:27)

(cid:28)(cid:29)
<0

2.8
3(log E∗)(log p)
(cid:24) − 2.8

(cid:9)

+

3 log E∗
− 2.8
3 log 7

+

η
6(2) log E∗

(cid:9)

η
12 log E∗
(cid:9)

+

η
12

+

(cid:30)

(cid:24)
540C1 log 7

< 0.02632 < LHS.

Thus, (8.32) is fulﬁlled, which implies that condition (2.16) is fulﬁlled.

Note that pu is the greatest power of p dividing both b1 and b2. Using u ≤ log min{b1,b2}

,

(cid:17)

(cid:14)

(cid:15)

(cid:18)

log p

log b1 ≤ a2 max

log

b1
a2

, 1

and (8.4), we can obtain the upper bound for u as

u ≤ D2

(log p)3 log A1 log A2 H.

(9.5)

(9.5), the fact that V < 1

Finally,  we  refer  to  the  lower  bound  for  |Λ|p in  (2.17),  use  (8.4),  (8.7),  (8.8),  (9.4),
2 (K + 2)(L + 1)λ from (2.13) and get from (2.1) and (2.14) that
if p ≥ 5, e = 1
otherwise

with η = 1 − 10−50, we get

0 < λ =

≤ ηp

(cid:21)

η(p−2)
p−1 ,
ηpκ
2e

p−1 ,

vp(Λ) <

1
2
≤ 1
2

(K + 2)(L + 1)λ + u
(cid:8)

9680gD3 log A1 log A2
3(log p)2

·

< 20650

(cid:8)

12.79DH
log p
(cid:9)

(cid:8)

(cid:9)

+ 1

ηp
p − 1
(cid:8)

p
p − 1

gD4
(log p)3

log p
2D

(cid:8)

log p
2D

(cid:9)

(cid:9)

+ 4.85 + log D

+ 2

D2

+

(log p)3 H log A1 log A2

(cid:9)

+ 4.85 + log D

H log A1 log A2.

Thus, Theorem 2.1 is proved for Case 1 when p ≥ 7, e ≥ 2. The deduction for the other
scenarios is similar and shall be omitted.

344

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

9.2.  Deduction for Case 2

We shall obtain a stronger upper bound for vp(Λ) for Case 2 using Liouville’s inequal-
ity,  referring  to  the  line  of  arguments  in  [9].  From  (9.2),  there  exist  at  least  two  pairs
(r1, s1), (r2, s2) with 0 ≤ r1, r2 ≤ Ri and 0 ≤ s1, s2 ≤ Si such that

b2(r1 − r2) + b1(s1 − s2) = 0

and m1(r1 − r2) + m2(s1 − s2) ≡ c − c ≡ 0 mod g.

Observe that |r1 − r2| ≤ Ri ≤ R and |s1 − s2| ≤ Si ≤ S, thus there is a pair of integers
(r0, s0) (cid:10)= (0, 0) satisfying |r0| ≤ Ri ≤ R and |s0| ≤ Si ≤ S with

r0b2 + s0b1 = 0,

m1r0 + m2s0 ≡ 0 mod g.

We write r =
can write

r0

gcd(r0,s0) , s =

s0

gcd(r0,s0) and then b1 = nr and b2 = −ns, n ∈ Z. Then we

Λ = αb1
1

− αb2

2 = αnr
1

− α−ns

2 = α−ns

2

(cid:8)(cid:8)

αr
1
α−s
2

(cid:9)

n

(cid:9)

− 1

=

"

(cid:31)

ξn=1

αr
1

− ξα−s
2

.

As n = gcd(b1, b2) = n(cid:2)pu with gcd(n(cid:2), p) = 1, Lemma 6.5 shows that

(cid:22)

vp(ξ − 1) =

ξn=1
ξ(cid:8)=1

u. Proceeding as in the proof of Lemma 6.9, there exists a unique n-th root of unity μ
such that

(cid:31)

(cid:31)

vp

vp

αr
1
αr
1

− μα−s
2
− μα−s
2

≥ vp(Λ) − u,
(cid:31)
αr
1

> vp

− ξα−s
2

(ξn = 1, ξ (cid:10)= μ)

(9.6)

p−1 + u. Then, Lemma 6.6 shows that μ belongs to the ﬁeld Qp(αr

since vp(Λ) > 1
Kv.
Consider that ζ is a root of unity of order exactly g. We can write μ = ζ mξ, for an integer
m and a pκ-th root of unity ξ. The reason is that the class in Uv/U 1
v of the component
of  μ of  order  prime  to  p is  generated  by  the  classes  of  α1 and  α2,  and  that  the  order
(cid:31)
of  the  p-primary  component  of  μ divides  pκ.  Since  ξ ∈ U 1
> 0,  a
reduction modulo U 1

− μα−s
2
v implies the congruence m1r ≡ −m2s + m mod g. Then,

v and  vp

1αs

αr
1

2) ⊆

m · gcd(r, s) ≡ m1r + m2s ≡ 0 mod g.

Now,  let  g(cid:2) be  such  that  g(cid:2) =
divisible by g(cid:2). This gives the upper bounds

g

gcd(m,g) .  The  congruence  above  shows  that  gcd(r, s) is

|r| ≤ R
g(cid:2)

and

|s| ≤ S
g(cid:2) .

We apply Liouville’s inequality to the polynomial X − Y and obtain

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

345

(cid:20)
(cid:20)αr

1

log

− μα−s
2

(cid:20)
(cid:20)

p

≥ − [Q(α1, α2, μ) : Q]
[Qp(α1, α2, μ) : Qp]
(cid:8)

≥ − [Q(α1, α2, μ) : Q]

ef

(cid:8)

log 2 +

log 2 +

(cid:9)
R
S
g(cid:2) h(α1) +
g(cid:2) h(α2)
(cid:9)
S
g(cid:2) h(α2)

R
g(cid:2) h(α1) +

.

Furthermore, ζ m is the root of unity of order exactly g(cid:2). We have the upper bound

[Q(α1, α2, μ) : Q]
ef

≤ [Q(α1, α2) : Q] · [Q(ζ m) : Q] · [Q(ξ) : Q]
ef

≤ Dg(cid:2)pκ−1(p − 1)
e

≤ 2Dg(cid:2).

By (8.4), we get

(cid:20)
(cid:20)αr

1

log

− μα−s
2

(cid:20)
(cid:20)
p

(cid:8)

≥ −2Dg(cid:2)

log 2 +

(cid:8)

≥ −2

gD log 2
log p

Using (8.5), (8.7) and (8.25),

(cid:20)
(cid:20)αr

−s
1 − μα
2

(cid:20)
(cid:20)

p

log

≥ −2(K + 1)

(cid:2)

gD log 2
(K + 1) log p
(cid:8)

1
D log E∗C0

+

(cid:2)

+ 2

√

(cid:9)

Rh(α1)
g(cid:2)

+

Sh(α2)
g(cid:2)

(cid:9)

+ Ra1 + Sa2

log p.

+

2
g0C0

(cid:9)

1/3

(cid:8)

(cid:9)(cid:4)(cid:4)

log p.

31/3 +

1
Γ1/3

By (8.1), (8.2), (8.4), (8.7), (8.12), (8.13) and (8.14),

(cid:2)

gD log 2
(K + 1) log p

+ 2

√

1
D log E∗C0

+

(cid:9)

1/3

(cid:8)

(cid:8)

2
g0C0

31/3 +

1
Γ1/3

(cid:9)(cid:4)

< 1.

Thus, vp

(cid:31)

αr
1

− μα−s
2

< 2(K + 1). Together with (9.6) we get the result

vp(Λ) ≤ vp

(cid:31)

αr
1

− μα−s
2

+ u < 2(K + 1) + u.

(9.7)

The  upper  bound  for  Case  2  in  (9.7) is  obviously  stronger  than  that  obtained  in  Case
1. As a conclusion, Theorem 2.1 is proved for the scenario when p ≥ 7, e ≥ 2. The proof
for the other scenarios is similar and shall be omitted.

10.  Variants of Theorem 2.1

By applying the Main Proposition, we can obtain various theorems by having proper

choice of parameters and the values of intermediate constants within the deduction.

346

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

Table 1
Some variants of Theorem 2.1.

For p = 2 in (2.5),
and for κ ≥ 2 in (2.7)
x1
200
200
200
250
250
250
300
300
300
350
350
350

x3
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93

x2
25
30
35
25
35
45
32
48
55
35
50
55

C0
9780
9900
9950
9810
9960
9950
9950
9950
9960
9970
9990
9990

500
500
500
650
650
650
850
850
850
1000
1000
1000
1500
1500
1500
2000
5000

60
75
90
80
100
120
90
120
150
120
150
180
180
225
270
360
900

4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85

8400
8490
8570
8600
8670
8710
8700
8730
8800
8800
8900
8900
9050
9080
9130
9210
9330

C1
4.48
4.28
4.13
4.36
4.07
3.92
4.05
3.87
3.78
3.94
3.78
3.75

4.68
4.52
4.37
4.31
4.21
4.1
4.12
4.04
3.94
3.95
3.85
3.81
3.65
3.61
3.55
3.45
3.35

C2
5500
5320
5160
5360
5090
4890
5060
4830
4720
4930
4730
4700

4930
4810
4690
4640
4570
4470
4490
4420
4340
4350
4290
4250
4140
4100
4060
3980
3920

For p = 3, or for p = 5, e ≥ 2 in (2.5),
and for κ = 1 in (2.7)
x1
200
200
200
250
250
250
300
300
300
350
350
350

C0
9800
9890
9960
9820
9910
9920
9930
9920
9960
9930
9960
9970

x3
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93

C1
4.65
4.51
4.38
4.56
4.36
4.23
4.33
4.19
4.1
4.25
4.12
4.09

x2
25
30
35
25
35
45
32
48
55
35
50
55

C2
5720
5600
5480
5620
5420
5260
5390
5210
5120
5290
5150
5110

500
500
500
650
650
650
850
850
850
1000
1000
1000
1500
1500
1500
2000
5000

60
75
90
80
100
120
90
120
150
120
150
180
180
225
270
360
900

4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85

8400
8500
8560
8600
8680
8690
8710
8800
8800
8850
8900
8900
9050
9070
9110
9230
9340

4.89
4.76
4.64
4.59
4.5
4.43
4.43
4.33
4.28
4.27
4.21
4.17
4.04
4.01
3.96
3.87
3.79

5150
5070
4970
4940
4890
4820
4830
4770
4720
4730
4690
4650
4580
4550
4520
4470
4430

The values 1000 and 180 in the expression of H in (2.6) of Theorem 2.1 can be changed
and the value of C in (2.5) and (2.7) of Theorem 2.1 will be changed accordingly. In fact,
if  we  change  these  two  values,  we  shall  also  change  the  values  of  1000 and  Y3 in  (8.6)
accordingly.  We  can  use  the  same  deductions  as  before  to  obtain  new  values  for  (8.1)
and other intermediate inequalities correspondingly. The quantities Y1, Y2, Z1 which are
extracted from (8.5) and Z2, Z3 which are extracted from (8.22) can be kept unchanged.
After obtaining a new requirement in place of (8.32), we adopt explicit expressions for
log E∗ and  H,  new  choices  for  C0,  C1 in  place  of  (9.4) and  go  through  the  deductions
thereafter  to  obtain  variants  of  Theorem 2.1.  The  value  4.85  in  (9.4) gives  an  upper

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

347

Table 1 (continued)

For p ≥ 5, e = 1 in (2.5),
and for κ = 0, e = 1 in (2.7)
(Note: C2 = p−2
p C (cid:3)
2)
x3
x2
x1
4.93
25
200
4.93
30
200
4.93
35
200
4.93
25
250
4.93
35
250
4.93
45
250
4.93
32
300
4.93
48
300
4.93
55
300
4.93
35
350
4.93
50
350
4.93
55
350

C0
8000
8000
8020
8020
8020
8030
8060
8060
8060
8090
8090
8080

500
500
500
650
650
650
850
850
850
1000
1000
1000
1500
1500
1500
2000
5000

60
75
90
80
100
120
90
120
150
120
150
180
180
225
270
360
900

4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85

8010
8010
8030
8050
8050
8070
8110
8150
8160
8160
8200
8220
8270
8280
8280
8320
8380

C1
7.06
6.96
6.86
6.96
6.8
6.67
6.75
6.6
6.53
6.64
6.52
6.5

6.43
6.38
6.32
6.28
6.25
6.19
6.17
6.11
6.07
6.09
6.04
6.01
5.97
5.95
5.94
5.9
5.84

C (cid:3)
2
6300
6210
6130
6220
6080
5970
6060
5930
5860
5980
5880
5850

5740
5690
5650
5630
5600
5560
5570
5540
5510
5530
5510
5500
5490
5480
5470
5460
5450

For p ≥ 7, e ≥ 2 in (2.5),
and for κ = 0, e ≥ 2 in (2.7)
x1
200
200
200
250
250
250
300
300
300
350
350
350

C0
9970
9980
9980
9990
9980
9990
9990
9980
9980
9990
9990
9980

x3
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93
4.93

x2
25
30
35
25
35
45
32
48
55
35
50
55

500
500
500
650
650
650
850
850
850
1000
1000
1000
1500
1500
1500
2000
5000

60
75
90
80
100
120
90
120
150
120
150
180
180
225
270
360
900

4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85
4.85

9470
9430
9510
9510
9550
9620
9620
9610
9640
9680
9680
9680
9780
9790
9780
9810
9850

C1
14.07
13.76
13.65
14.02
13.53
13.22
13.63
13.16
13.02
13.5
13.09
13.02

13.82
13.69
13.4
13.47
13.23
13
13.18
13
12.89
12.87
12.82
12.79
12.6
12.56
12.56
12.49
12.38

C2
23400
22910
22580
23370
22530
22030
22720
21920
21680
22500
21810
21680

21830
21530
21250
21360
21070
20860
21150
20830
20720
20780
20700
20650
20550
20510
20480
20430
20340

bound  for  2 + ω
diﬀerently when deducing variants of Theorem 2.1.

3 log C0 so  that  (8.5) and  (8.6) are  satisﬁed.  This  value  may  be  chosen

As an illustration, we give a list of modiﬁcations to the values of C0, C1 in each setting

and state the corresponding variants obtained in Table 1. Here,

(cid:6)

H = max

log b(cid:2) + log log p,

x1 log p
D

, x2

(cid:8)

Z1 log p
2D

(cid:9)

(cid:7)

+ x3 + log D

log p

and

348

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

vp(Λ) < C2

(cid:8)

(cid:9)

p
p − 1

gD4
(log p)3

(cid:8)

Z1 log p
2D

(cid:9)

+ x3 + log D

H log A1 log A2

where Z1 is as in (8.1). The deductions are very similar to the previous sections and we
shall omit them here.

For simplicity in comparison, we adopt x3 = 4.85 for the settings with 500 ≤ x1 ≤ 5000

and adopt x3 = 4.93 for the settings with 200 ≤ x1 ≤ 350.

Data availability

No data was used for the research described in the article.

Acknowledgments

The author is very grateful to Professor Gisbert Wüstholz for his guidance and advice
to  explore  the  ﬁeld  of  linear  forms  in  logarithms  and  related  issues,  and  to  this  work.
She is indebted to him for his great support and encouragement.
The author would also like to thank Professor Clemens Fuchs for his help in the revision
of  the  paper,  the  anonymous  reviewer  for  valuable  comments,  Professor  Robert  Tichy
and all mathematicians who oﬀered help and suggestions.
The  author  acknowledges  the  support  of  the  Austrian  Science  Fund  (FWF)  under  the
projects P26114 and F5510-N26.

References

[1] A. Baker, Linear forms in the logarithms of algebraic numbers I, Mathematika 13 (1966) 204–216.
[2] A. Baker, Linear forms in the logarithms of algebraic numbers II, Mathematika 14 (1967) 102–107.
[3] A. Baker, Linear forms in the logarithms of algebraic numbers III, Mathematika 14 (1967) 220–228.
[4] A. Baker, Linear forms in the logarithms of algebraic numbers IV, Mathematika 15 (1968) 204–216.
[5] A. Baker, G. Wüstholz, Logarithmic forms and group varieties, J. Reine Angew. Math. 442 (1993)

19–62.

[6] A. Baker, G. Wüstholz, Logarithmic Forms and Diophantine Geometry, New Mathematical Mono-

graphs, vol. 9, Cambridge University Press, Cambridge, 2007.

[7] D. Bertrand, Lemmes de Schwarz et lemmes d’approximations dans les domaines ultramétriques,
in: Groupe d’Étude d’Analyse Ultramétrique (3e année: 1975/76), no. 2 (Marseille-Luminy, 1976),
Exp. No. J8, Secrétariat Math., Paris, 1977, 12 pp.

[8] N. Bourbaki, Algebra II, Chapters 4–7, Springer, Berlin, Heidelberg, 2003.
[9] Y. Bugeaud, M. Laurent, Minoration eﬀective de la distance p-adique entre puissances de nombres

algébriques, J. Number Theory 61 (2) (1996) 311–342.

[10] P.C. Eklof, Lefschetz’s principle and local functors, Proc. Am. Math. Soc. 37 (1973) 333–339.
[11] N.I. Feldman, Estimation of a linear form in the logarithms of algebraic numbers, Mat. Sb. 76 (1968)
304–319; and similar titles, Mat. Sb. 77 (1968) 423–436; Usp. Mat. Nauk 23 (1968) 185–186; Dokl.
Akad. Nauk 182 (1968) 1278–1279.

[12] N. Gouillon, Explicit lower bounds for linear forms in two logarithms, J. Théor. Nr. Bordx. 18 (1)

[13] N. Gouillon, Minorations explicites de formes linéaires en deux logarithmes, Thesis, Université de

la Méditerranée Aix-Marseille II, 2003.

[14] M.  Laurent,  Linear  forms  in  two  logarithms  and  interpolation  determinants,  Acta  Arith.  66 (2)

(2006) 125–146.

(1994) 181–199.

K.C. Chim / Journal of Number Theory 266 (2025) 295–349

349

[15] M. Laurent, Linear forms in two logarithms and interpolation determinants II, Acta Arith. 133 (4)

(2008) 325–348.

[16] M.  Laurent,  M.  Mignotte,  Y.  Nesterenko,  Formes  linéaires  en  deux  logarithms  et  déterminants

d’interpolation, J. Number Theory 55 (2) (1995) 285–321.

[17] K. Mahler, Über transzendente P -adische Zahlen, Compos. Math. 2 (1935) 259–275.
[18] E.M. Matveev, On the arithmetic properties of the values of generalized binomial polynomials, Mat.

Zametki 54 (4) (1993) 76–81; English transl., Math. Notes 54 (1993) 1031–1034.

[19] E.M. Matveev, An explicit lower bound for a homogeneous rational linear form in logarithms of
algebraic numbers. II, Izv. Ross. Akad. Nauk, Ser. Mat. 64 (6) (2000) 125–180, translation in Izv.
Math. 64 (6) (2000) 1217–1269.

[20] M. Mignotte, M. Waldschmidt, Linear forms in two logarithms and Schneider’s method, Math. Ann.

231 (3) (1977/78) 241–267.

[21] J. Neukirch, Algebraic Number Theory, Grundlehren der Mathematischen Wissenschaften [Funda-
mental Principles of Mathematical Sciences], vol. 322, Springer-Verlag, Berlin, 1999. Translated from
the 1992 German original and with a note by Norbert Schappacher, with a foreword by G. Harder.
[22] A.M.  Robert,  A  Course  in  p-Adic  Analysis,  Graduate  Texts  in  Mathematics,  vol. 198,  Springer-

[23] J.B. Rosser, L. Schoenfeld, Approximate formulas for some functions of prime numbers, Ill. J. Math.

Verlag, New York, 2000.

6 (1962) 64–94.

[24] R. Tijdeman, On the equation of Catalan, Acta Arith. 29 (2) (1976) 197–209.
[25] M.  Waldschmidt,  Minorations  de  combinaisons  linéaires  de  logarithmes  de  nombres  algébriques,

Can. J. Math. 45 (1) (1993) 176–224.

[26] G.  Wüstholz,  A  new  approach  to  Baker’s  theorem  on  linear  forms  in  logarithms.  III,  in:  New
Advances  in  Transcendence  Theory,  Durham,  1986,  Cambridge  Univ.  Press,  Cambridge,  1988,
pp. 399–410.

[27] G. Wüstholz, Multiplicity estimates on group varieties, Ann. Math. (2) 129 (3) (1989) 471–500.
[28] G. Wüstholz, Obituary of Alan Baker FRS, Acta Arith. 189 (4) (2019) 309–345.
[29] Kunrui Yu, Linear forms in p-adic logarithms, Acta Arith. 53 (2) (1989) 107–186.
[30] Kunrui Yu, Linear forms in p-adic logarithms II, Compos. Math. 74 (1) (1990) 15–113.
[31] Kunrui Yu, Linear forms in p-adic logarithms III, Compos. Math. 91 (3) (1994) 241–276.
[32] Kunrui Yu, p-adic logarithmic forms and group varieties I, J. Reine Angew. Math. 502 (1998) 29–92.
[33] Kunrui Yu, p-adic logarithmic forms and group varieties II, Acta Arith. 89 (4) (1999) 337–378.
[34] Kunrui Yu, p-adic logarithmic forms and group varieties III, Forum Math. 19 (2) (2007) 187–280.
[35] Kunrui Yu, p-adic logarithmic forms and a problem of Erdős, Acta Math. 211 (2) (2013) 315–382.


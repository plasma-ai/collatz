mathematics of computation
volume 64,n umber 209
january 1995,p ages 411-426
DENSITY BOUNDS FOR THE 3jc+ 1 PROBLEM.
I. TREE-SEARCHM ETHOD
DAVID APPLEGATEA ND JEFFREY C. LAGARTAS
Dedicated to the memory ofD. H. Lehmer
Abstract. The 3x+l function T(x) takes the values (3x+l)/2 if x is odd
and x/2 if x is even. Let a be any integer with a £ 0 (mod 3). If nk(a)
counts the number of « with T^k\n) = a , then for all sufficiently large k ,
(1.302)* < nk(a) < (1.359)* . If na(x) counts the number of « with |«| < x
which eventually reach a under iteration by T, then for sufficiently large x ,
na(x) > x-65. The proofs are computer-intensive.
1. Introduction
The 3*-rT problem concerns the iteration of the function T: Z -> Z defined
by
2^tl if x = i (mod 2),
(1.1) T(x) = S[
f if x = 0 (mod 2).
The 3x + 1 conjecture asserts that, for all « > 1, some iterate T^k\n) = 1.
More generally, it is conjectured that T has finitely many cycles under iteration
and that every « e Z eventually enters a cycle (cf. Lagarias [6]). The 3x + 1
conjecture has been verified for all « < 5.6 x 1013 by Leavens and Vermeulen
[8].
One approach to these conjectures is to study how many integers « below a
given bound x have some T^k\n) = 1. More generally, for any a <=Z , set
(1.2) na(x) = #{«: |«| < x and some T{k)(n) = a, k>0}.
It is well known that the growth of na(x) depends on the residue class of a
(mod 3). If a = 0 (mod 3), then the preimages of a under iterates of T are
exactly {2ka: k > 1} ; hence na(x) grows logarithmically with x. The other
cases are covered by the following conjecture.
Conjecture A. For each a^O (mod 3), there is a positive constant ca such that
na(x) > cax for all x > \a\.
In any case, one has, for a ^ 0 (mod 3),
(1.3) na(x)>xy fovx>xo(a),
Received by the editor February 9, 1993 and, in revised form, December 17, 1993.
1991M athematicsS ubjectC lassificationP. rimary 11B37,2 6A18;S econdary3 9B12,5 8F08.
©1995 American Mathematical Society
0025-5718/95 $1.00+ $.25 per page
411

| 412 | DAVID APPLEGATEA  | ND J. C LAGARIAS |
| --- | ----------------- | ---------------- |
for some constant  y > 0.  This was first shown by Crandall  [3], with  y = .05.
Crandall's  approach  directly  studies  the  tree  of  preimages  of  a  under  T.
Sander  [9] strengthened  Crandall's  approach  to obtain  y = .30.  Krasikov  [5]
introduced  a different  method  which  derives  a system  of difference  inequal-
ities  with  variables  associated  to congruence  classes  (mod  3k).  Using  these
inequalities  for  k = 2,  he obtained  y = .43.  Wirsching  [10] used Krasikov's
| inequalities with k = 3 to obtain  | y = .48 . |     |
| ---------------------------------- | --------- | --- |
In studying  na(x),  a related problem  concerns the size of the tree of preim-
| ages of  a  under  T.  | Let                |       |
| ---------------------- | ------------------ | ----- |
| (1.4)                  | nk(a):=#{n:T^k\n)  | = a}. |
Lagarias and Weiss [7] proved a result implying that,  for  a ^  0 (mod 3),  the
average size of  nk(a)  as a  varies is  \(\)k  . They conjectured
| Conjecture B. For each  | a^O  (mod 3), |     |
| ----------------------- | ------------- | --- |
/4N   k(l+0(l))
| (1.5)  | nk(a) =  ( t)  | as k -> oo. |
| ------ | -------------- | ----------- |
For  a  not in a cycle, they showed that
| (1.6)  | \(</2)k<nk(a)<2(y/3)k, |     |
| ------ | ---------------------- | --- |
by studying all possible trees of backward  iterates  of depth  4.
The  object  of this  paper  and  its sequel  is to obtain  improved  bounds  for
na(x)  and  nk(a),  using computer-assisted  proofs.  This paper  obtains  bounds
based on the tree-search  approach  started  by Crandall,  while the sequel obtains
bounds  for  na(x)  derived  from  Krasikov's  difference  inequalities.
In §2 we study trees  ¡Tk(a)  containing  all  « ^  0 (mod  3)  with  T^(n)  = a
for  some  j  <  k.  The  structure  of this  tree  depends  only on  a  (mod  3k+x).
Each leaf  «  of the tree is assigned a weight which counts the number  of iterates
r(,)(«)  =  1 (mod  2),  for  0 <  / < k -  1 .  By computer  search  we find, for all
k < 30,  upper  and  lower bound  statistics  concerning  the number  of leaves of
such trees having  a fixed weight.  An immediate  consequence  is
Theorem  1.1.  For any  a^O  (mod  3),  and for all sufficiently large  k,
| (1.7)  | (1.302053)* < nk(a) < (1.358386)*. |     |
| ------ | ---------------------------------- | --- |
The  proof  of  Theorem  1.1 is unavoidably  computer-intensive;  in  effect  it
| searches all trees of depth  | 30. |     |
| ---------------------------- | --- | --- |
The upper bound  and lower bound  statistics  for number  of leaves lie within
a small constant  factor  of  (f)* . They appear  to have a narrower  distribution
than  that  predicted  by the branching  process models for  3x + 1 trees studied
| in [7], as we show in detail  | elsewhere [2]. |     |
| ----------------------------- | -------------- | --- |
In §3 we use Chernoff bounds  to obtain  lower bounds  for the number  of leaves
in such trees having  a large weight.  Considering  trees of depth  k , we obtain  a
bound  y*kf or the exponent  y in (1.3) by optimizing  a "large deviations"  bound
for the  number  of heavily  weighted  leaves in a "worst-case"  tree  of depth  k .
Taking  k = 30, we obtain

|     | DENSITYB  | OUNDS FOR THE 3x + 1 PROBLEM.I  |     | 413 |
| --- | --------- | ------------------------------- | --- | --- |
Theorem  1.2. For each  a£0  (mod  3),  there is a positive constant  ca such that
| (1.8)  |     | Ka(x) > cax-6i   for all x > \a\. |     |     |
| ------ | --- | --------------------------------- | --- | --- |
This exponent  improves on previous bounds; however, in part II we will show
| that Krasikov's  | inequalities  | give still better  | exponents. |     |
| ---------------- | ------------- | ------------------ | ---------- | --- |
In  §3 we also obtain  upper  bounds  for  the number  of leaves in any tree
J~k{a)  that have a large weight.  Korec [4] showed for all  ß > ft  := {2||  that
the set {«: some |r(fc)(«)| < \n\P} has density one. We describe an approach to
lower the bound  ft  using such upper bound estimates. This approach becomes
effective, however, only if a certain threshold is exceeded, and it is not reached
| by tree depth  | k = 30. |            |          |     |
| -------------- | ------- | ---------- | -------- | --- |
|                |         | 2.   3x +  | 1  TREES |     |
Throughout  this section  we suppose  that  a ^  0 (mod  3).  The  preimages
under  T~x  of  a  form  an infinite labelled by tree  3~(a),  whose root node is
labelled  a  and whose nodes at the  kin  level are labelled by  {«: T^k\n)  = a) .
Note that  if  a  is not in a cycle, then no two nodes of  !T(a)  have the same
label, while if  a  is in a cycle then labels will be repeated.  The tree  ^{a)  is
| constructed  | recursively using the multivalued  |     | operator |     |
| ------------ | ---------------------------------- | --- | -------- | --- |
if « = 0, 1 (mod 3),
if « = 2 (mod 3).
Each node  «  at level  k  of the tree is connected  to one or two nodes at depth
k + 1 of the tree, which are labelled  using the labels in  T~x(n).
In studying  asymptotic  properties  of  nk(a),  it proves  convenient  to throw
out all preimages  « = 0 (mod 3), and to estimate  instead the quantity
| (2.1)  | n*k(a): = #{«: T^k)(n) = a and « ^ 0 (mod 3)}. |     |     |     |
| ------ | ---------------------------------------------- | --- | --- | --- |
It is easy to show that
|     |     | n*k(a) <nk(a)  | <kn*k(a) |     |
| --- | --- | -------------- | -------- | --- |
(see Lemma 3.1 of [7]); hence  n*k(a) and  nk(a)  have similar exponential  growth
| rates in  | k  as  k —*o o . |     |     |     |
| --------- | ---------------- | --- | --- | --- |
Thus,  following  [7], we study  the  smaller  tree  !3~*(a.) resulting  by deleting
all nodes  « = 0 (mod  3)  from  EF(a).  The inverse operator  (T*)~x  of  T  on
| the restricted    | domain  | {«: « ^ 0 (mod  | 3)}  is                   |                   |
| ----------------- | ------- | --------------- | ------------------------- | ----------------- |
|                   |         | j  {2«}         | if « = 1,4,               | 5,  or 7 (mod 9), |
| (2.2)        (rV( | »»={    |                 |                           |                   |
|                   |         | {2n,2^}         |    if « = 2 or 8 (mod 9). |                   |
Let  ?7~k(a) denote  the depth-/:  subtree  of  !T(a)  ; see Figure 2.1 (next page)
| for ^(4)  | and ^*(4). |     |     |     |
| --------- | ---------- | --- | --- | --- |
We next assign weights to nodes and edges of the tree which keep track of
3x + 1 iterates  (mod 2).  An edge connecting  2«  and  «  is assigned weight 0,
while one connecting  2«^i  and  «  is assigned weight  1.  Each node of a tree
(except the root) is then assigned weight equal to the sum of the weights of the
edges connecting  it to the root node.  Thus a leaf  /  of !Tk*(a) is assigned
(2.3)  weight(/) := #{/: r(,)(/) = 1 (mod 2),  0<  / < k-  1}.

| 414 |     | DAVID APPLEGATE AND J. C LAGARIAS |     |     |     |
| --- | --- | --------------------------------- | --- | --- | --- |
• 128 »40 #13
(»64   <r20
(»32   o 10
f 16   J»5
*4
|     |               | ^5(4)         |                            | ^f(4) |     |
| --- | ------------- | ------------- | -------------------------- | ----- | --- |
|     | Figure  2.1.  | 3.x + 1 tree  | ^5 (4) and pruned tree ^*  |       | (4) |
The weight approximately  measures the size of the node label, namely,
| (2.4)        |                                         | / < 3-weight(/)2fca- |     |     |     |
| ------------ | --------------------------------------- | -------------------- | --- | --- | --- |
| In addition  | it can be shown that                    |                      |     |     |     |
| (2.5)        | / = (l + o(l))3-weigh,(/)2*a   asit^oo, |                      |     |     |     |
for all those / having weight( /) < -fek.
The  branching  structure  of the  tree  ^k(a),  together  with  the  weights  of
all its nodes and edges, is completely determined  by the congruence class of  a
(mod 3*+1) ; thus the number of distinct tree structures  ^¡*(a)  is at most  2-3* .
We study various statistics  concerning the leaves of the trees  ^k{a).  Let
Wj(a)  count the number  of leaves of  ^k(a)  having weight  j.  This gives the
vector of weights
| (2.6)  |     | w£(fl) := (wk(a),  | wk(a),  | ...  , wk(a)). |     |
| ------ | --- | ------------------ | ------- | -------------- | --- |
Now let  Nk(a)  count  the number  of leaves of ETk*(a), and we have
| (2.7)  |     | N*k(a) = wk(a)  | + wk(a)  + ■■■+  wk(a). |     |     |
| ------ | --- | --------------- | ----------------------- | --- | --- |
It  is obvious  that  nk(a)  <  Nk(a),  and  equality  holds  whenever  a  is not  in
a cycle of  T.  Theorem  3.1 of  [7] showed  that  the  expected  size  E[Nk (a)]
averaged over residue  classes  a (mod  3k+x) with  a ^ 0 (mod  3) is
Em (a)]
(2.8)
We study the quantities
N+(k) := max{/V¿(a): a (mod 3*+1) with a ± 0 (mod 3)},
N~(k)  := n\\n{N*k(d): a (mod 3*+1) with a £ 0 (mod 3)}.
We also  study  the  majorant  vectors  v/+(k)  and  the  minorant  vectors  w~(/c)
which  we now define.  We say that  a vector  w =  (wo, ...  , wk)  majorizes  a
| vector  | w' = (w0,  ...  | , w'k) if |      |        |     |
| ------- | --------------- | --------- | ---- | ------ | --- |
|         |                 |           | w    | 0<i<k, |     |
|         |                 | ¿>lt-,,>¿ | k-j: |        |     |
j=o 7=0

|                      | DENSITYB OUNDSF OR THE 3x + 1 PROBLEM.I   |     |       | 415 |
| -------------------- | ----------------------------------------- | --- | ----- | --- |
| while  w minorizes   | w'  if                                    |     |       |     |
|                      | i                                         | i   |       |     |
|                      | 2>k-;<X>*-j,    o<                        |     | »•<*. |     |
|                      | ;=0                                       | 7=0 |       |     |
| The majorant  vector |                                           |     |       |     |
yy+(k):=(w^(k),wl+(k),...,wk+(k))
is the smallest vector majorizing all the  vr*k(a)a nd is determined  by the condi-
tions
(2.9)    É  w+_j(k) = max j ¿  w£_j(a) : a (mod 3*+1)w  ith a =é0  (mod 3) i ,
| j=0  | [j=0  |     |     | J   |
| ---- | ----- | --- | --- | --- |
0 < i < k.
| Similarly, the minorant          | vector                |     |              |     |
| -------------------------------- | --------------------- | --- | ------------ | --- |
|                                  | w-(k):=(wö(k),w-(k),  |     | ...  ,wk(k)) |     |
| is determined  by the conditions |                       |     |              |     |
| (2'. 10)                         | Í  '                  |     |              | 1   |
~/¡2wk-j(a) -  mni { ^2wk-j(a):  a (m°d 3k+l) witn a^O  (mod 3) > ,
| 7=0  | [j=0  |     |     | J   |
| ---- | ----- | --- | --- | --- |
0 < / < k.
It is easy to see that these definitions imply that
k
| (2.11a)  | #+(*) = £>t(fc), |     |     |     |
| -------- | ---------------- | --- | --- | --- |
7=0
| (2.11b)  | N-{k)=  |  Y,wJl-k)- |     |     |
| -------- | ------- | ---------- | --- | --- |
7=0
In view of (2.8), we have
| (2.12)  | N~(k)<  (jj  |   <N+(k),  |        k>l. |     |
| ------- | ------------ | ---------- | ----------- | --- |
We computed  the vectors  w+(/c) and  w~(fc) for  1 < A;<  30 ; the data for
w~(k)  and  N~(k)  appear  in Table  2.1 (next page), and  that  for  w+(k)  and
N+(k)  in Table 2.2 (see p. 417). Details on the computational  method are given
at the end of the section.
The associated growth rates are
| (2.13)                  | g-(k)  = N~(k)x/k;        g+(k) = N+(k)i/k |     |     |     |
| ----------------------- | ------------------------------------------ | --- | --- | --- |
| They are tabulated for  | 1 < k < 30 in Tables 2.1 and 2.2.          |     |     |     |

| 416 |       | DAVIDA                    | PPLEGATEA ND J. C. LAGARIAS |                      |       |
| --- | ----- | ------------------------- | --------------------------- | -------------------- | ----- |
|     |       | Table  2.1. Lower bounds  |                             | for growth           | rates |
|     | N-(k) | <T(*)                     |                             | minorizing vector w  | (fc)  |
|     |       | 1 1.000000                | 1 0                         |                      |       |
1.000000 1 0 0
1.000000 1000
1.189207 11000
1.148698 110000
1.200937 12 00000
1.219014 12 100000
1.222845 122000000
1.220285 1230000000
|     | 10  | 1.245731    | 13320000000                       |            |     |
| --- | --- | ----------- | --------------------------------- | ---------- | --- |
|     | 11  | 11 1.243575 | 134300000000                      |            |     |
|     | 12  | 16 1.259921 | 1455                              | 100000000  |     |
|     | 13  | 20 1.259155 | 14663000000000                    |            |     |
|     | 14  | 27 1.265436 | 14885                             | 1000000000 |     |
|     | 15  | 36 1.269853 | 14 10 10 83000000000              |            |     |
|     | 16  | 48 1.273731 | 15 11 13 11 7000000000            |            |     |
|     | 17  | 64 1.277162 | 15 12 18 17 8300000000.           |            |     |
|     |     | 87 1.281596 | 1 6 14 23 20 16 7 0 0 0 0 0 0 0 0 |            |     |
18
|                       | 114  | 1.283093        | 1 6 16 272823 11 20000000                      |               |     |
| --------------------- | ---- | --------------- | ---------------------------------------------- | ------------- | --- |
|                       | 154  | 1.286400        | 1 6 18 32 39 29 21 8 0 0 0 0 0 0 0 ..          |               |     |
|                       | 206  | 1.288796        | 1 6 20 38 49 45 31 13 3 0 0 0 0 0 0            |               |     |
|                       | 274  | 1.290645        | 1 7 22 45 61 61 43 26 8 0 0 0 0 0 0            |               |     |
|                       | 363  | 1.292112        | 1 7 24 52 77 81 62 40 17 2 0 0 0 0 0           |               |     |
|                       | 484  | 1.293804        | 1 8 26 60 92 106 91 62 29 9 0 0 0 0 0 ...      |               |     |
|                       | 649  | 1.295656        | 1 8 29 69 115 135 127 92 54 17 2 0 0 0 0 ...   |               |     |
|                       | 868  | 1.297239        | 1 8 32 79 139 175 171 134 83 38 8 0 0 0 0      |               |     |
|                       | 1159 | 1.298627        | 1 8 35 89 164 223 232 189 131 63 22 2 0 0 ...  |               |     |
|                       | 1549 | 1.299961        | 1 9 38 100 193 276 307 269 194 108 45 9 0 0    |               |     |
|                       | 2052 | 1.300807        | 1 9 40 113 227 339 401 366 275 171 83 25 2 0   |               |     |
|                       | 2747 | 1.302053        | 1 10 43 127 265 418 510 506 402 266 134 56 9 0 |               |     |
| Theorem 2.1. For any  |      | k > 1, and any  |                                                | a^0  (mod 3), |     |
(2.14)  g-(k)  < \iminf  N*(a)x/J < lim sup N*(a) X'J<   g+(k).
In addition,
| (2.15)  | g-(k)  | < \iminfn*(a)x/j  |     | < limsup«^)1^  | < g+(k). |
| ------- | ------ | ----------------- | --- | -------------- | -------- |
Proof.  Since each tree of depth  jk  splits into trees of depth  k attached  to each
leaf of the tree of depth  j(k  -  1), we get by an easy induction
|     |     | N~(k)J  | < N*k(a) <N+(k)J. |     |     |
| --- | --- | ------- | ----------------- | --- | --- |
For  0 < I < k , we obviously have
N-(ky<NJk+l(a)<N+(kY+x.
| Taking  | jkih  roots and letting  |     | j —»o c yields (2.14). |     |     |
| ------- | ------------------------ | --- | ---------------------- | --- | --- |

DENSITY BOUNDS FOR THE 3x + 1  PROBLEM. I 417
|     | Table  | 2.2. Upper  | bounds  | for growth  | rates |
| --- | ------ | ----------- | ------- | ----------- | ----- |
*+0)
|     | 9 + (*)      |                                          | majoriziag  | vector  | w+(4) |
| --- | ------------ | ---------------------------------------- | ----------- | ------- | ----- |
|     | 2.000000     | 1 1                                      |             |         |       |
|     | 1.732051     | 1 1 1                                    |             |         |       |
|     | 1.587401     | 1111                                     |             |         |       |
|     | 1.565085     | 12 111                                   |             |         |       |
|     | 1.515717     | 122111                                   |             |         |       |
|     | 10 1.467799  | 1222111                                  |             |         |       |
|     | 14 1.457916  | 13322                                    | 111         |         |       |
|     | 18 1.435189  | 134322                                   | 111         |         |       |
|     | 24 1.423498  | 135532                                   | 2 111       |         |       |
|     | 32 1.414214  | 14665                                    | 322  111    |         |       |
|     | 42 1.404650  | 147965322111                             |             |         |       |
|     | 55 1.396466  | 148  11 10 65322111                      |             |         |       |
|     | 74 1.392474  | 1 5 10 14 13 10 6 5 3 2 2 1 1 1          |             |         |       |
|     | 100 1.389495 | 1 5 12 17 20 14 10 6 5 3 2 2 1 1 1       |             |         |       |
|     | 134 1.386140 | 1 5 13 21 26 23 14 10 6 5 3 2 2 1 1 1    |             |         |       |
|     | 1.382456     | 1 5 15 26 30 32 24 14 10 6 5 3 2 2 1 1 1 |             |         |       |
178
|     | 237 1.379403 | 1 6 16 31 38 41 35 24 14 10 6 5 3 2 2 1 1 1       |     |     |     |
| --- | ------------ | ------------------------------------------------- | --- | --- | --- |
|     | 311 1.375583 | 1 6 18 36 49 50 47 35 24 14 10 6 5 3 2 2 1 1 1    |     |     |     |
|     | 1.373035     | 1 7 20 42 63 65 62 49 35 24 14 10 6 5 3 2 2 1 1 1 |     |     |     |
413
|     | 548 1.370689 | 1 7 24 50 76 88 82 67 49 35 24 14 10 6 5 3 2 2 1 1 1      |     |     |     |
| --- | ------------ | --------------------------------------------------------- | --- | --- | --- |
|     | 736 1.369361 | 1 8 27 58 92 118 114 96 68 50 35 24 14 10 6 5 3 2 2 1 1   |     |     |     |
|     | 988 1.368124 | 1 8 30 69 112 149 153 137 1066 9 50 35 24 14 10 6 5 3 2 2 |     |     |     |
1 1 1
23 1314 1.366442 1 8 30 75 133 185 209 188 152 110 69 50 35 24 14 10 6 5
322  111
24 1744 1.364786 1 8 32 84 158 229 269 257 208 164 111 69 50 35 24 14 10
|     |     | 65322  | 111 |     |     |
| --- | --- | ------ | --- | --- | --- |
Hi" 2309 1.363129 1 9 35 94 186 277 339 347 291 229 167 111 69 50 35 24 14
10 6 5 3 2 2 1 1 1
26 3084 1.362061 1 9 40 113 223 341 431 457 410 320 236 169 110 70 50 35
24 14 10 6 5 3 2 2 1 1 1
27 4130 1.361207 1 10 43 126 267 418 551 601 571 455 337 242 173 111 70
50 35 24 14 10 6 5 3 2 2 I 1 1
28 5500 1.360142 1 10 47 141 293 499 695 793 779 654 484 348 247 174 111
70 50 35 24 14 10 6 5 3 2 2 1 1 1
ÜT
|     | 7336 1.359226 | 1 10 50 158 341 595 856 1026 1044 926 712 506 352 250 |     |     |     |
| --- | ------------- | ----------------------------------------------------- | --- | --- | --- |
174 111 70 50 35 24 14 10 6 5 3 2 2 1 1 1
| 30  | 9788 1.358386 | 1 10 53 174 408 708 1053 1310 1382 1279 1025 749 517 |     |     |     |
| --- | ------------- | ---------------------------------------------------- | --- | --- | --- |
359 251 174 111 70 50 35 24 14 10 6 5 3 2 2 1 1 1
| To prove the upper  | bound  | in (2.15), use |     |     |     |
| ------------------- | ------ | -------------- | --- | --- | --- |
nj(a)<jn*(a)<jN*(a),
and  (2.14).  The lower bound  in (2.15) is immediate  if  a  is not in a cycle of
T,  since  n*(a)  = N*(a)  in this case.  If  a  is in a cycle, then the tree  ¿F*(a)
| contains  some  | a1 not in a cycle, say at level /.  |                 |             | In that case |     |
| --------------- | ----------------------------------- | --------------- | ----------- | ------------ | --- |
|                 |                                     | n*(a)>n*_l(a')  | = N*_l(a'), |              |     |
and the lower bound  (2.15) follows from the lower bound  (2.14) for N*_¡(a').    D

418 DAVID APPLEGATE AND J. C. LAGARIAS
Theorem  1.1 follows immediately  from this result, using the  k = 30 entries
of Tables 2.1 and 2.2.
How fast  do  N+(k)  and  N~(k)  grow?  In order  for  Conjecture  B to be
derivable from Theorem 2.1, it is necessary that
4
| lim g+(k) =  | lim g  (k) = -. |     |
| ------------ | --------------- | --- |
| k—>oo        | k—*oo           | J   |
We restate this as the following conjecture.
ConjectureC.  Both  N+(k)  and  N~(k)  are  (J)*(i-wKi)) as  k-^oo.
This  conjecture  is stronger  than  Conjecture  B, because  it bounds  extreme
values over all trees of depth  k,  while Conjecture  B applies to the quantities
nk(a),  which as  k —►oo  should behave like "random"  trees.  To compare  the
data with this conjecture, we give in Table 2.3 the quantities  (|)fc  and the ratios
{%)k(N-(k))-1  and  (^)~kN+(k).  Formula  (2.8) implies that these ratios must
both be at least 1, for all k > 1.
| Table  2.3. Normalized  | extreme values |     |
| ----------------------- | -------------- | --- |
| (D*                     | (OV-wr1        |     |
JV+(t)(i)"
| 1.333333 | 1.333333 | 1.500000 |
| -------- | -------- | -------- |
| 1.777778 | 1.777778 | 1.687500 |
| 2.370370 | 2.370370 | 1.687500 |
| 3.160494 | 1.580247 | 1.898438 |
| 4.213992 | 2.106996 | 1.898438 |
| 5.618656 | 1.872885 | 1.779785 |
| 7.491541 | 1.872885 | 1.868774 |
|          | 1.997744 | 1.802032 |
9.988721
| 13.318295    | 2.219716 | 1.802032 |
| ------------ | -------- | -------- |
| 10 17.757727 | 1.973081 | 1.802032 |
| 23.676969    | 2.152452 | 1.773876 |
11
| 12 31.569292 | 1.973081 | 1.742199 |
| ------------ | -------- | -------- |
| 13 42.092389 | 2.104619 | 1.758038 |
| 56.123185    | 2.078636 | 1.781795 |
14
| 15 74.830914 | 2.078636 | 1.790704 |
| ------------ | -------- | -------- |
| 16 99.774552 | 2.078636 | 1.784022 |
| 133.032736   | 2.078636 | 1.781516 |
17
| 18 177.376981 | 2.038816 | 1.753328 |
| ------------- | -------- | -------- |
| 19 236.502641 | 2.074585 | 1.746281 |
| 20 315.336855 | 2.047642 | 1.737824 |
| 21 420.449140 | 2.041015 | 1.750509 |
| 22 560.598854 | 2.045981 | 1.762401 |
| 747.465138    | 2.059133 | 1.757942 |
| 996.620184    | 2.059133 | 1.749914 |
| 1328.826912   | 2.047499 | 1.737623 |
| 1771.769217   | 2.041209 | 1.740633 |
| 2362.358955   | 2.038273 | 1.748253 |
1.746136
| 3149.811941 | 2.033449 |          |
| ----------- | -------- | -------- |
| 4199.749254 | 2.046614 | 1.746771 |
| 5599.665672 | 2.038466 | 1.747961 |

|     | DENSITYB  | OUNDS FOR THE 3x + 1 PROBLEM.I   |     | 419 |
| --- | --------- | -------------------------------- | --- | --- |
The data support Conjecture C, and even suggest the following stronger con-
jecture.
Conjecture  C  .  There are positive constants  C+  and  C~  such that
C- (¿J   < N~(k)<  N+(k)<  C+( ^j
for all sufficientlyl arge k.
Lagarias  and  Weiss [7] developed  branching  process  models  intended  to
mimic the behavior  of  3x + 1 trees.  For the branching  process models  &[3j]
with  j  > 2  of [7] we prove elsewhere [2] that the analogue of Conjecture  C is
true, but the analogue of the stronger Conjecture  C  is false.  That is,  3x + 1
trees empirically have a narrower variation  of leaf counts than that predicted
by such stochastic models.  This deviation  merits an explanation,  and we raise
this as an open question.
The computation  of Tables 2.1 and  2.2 was done  as follows.  For a given
a (mod 3fc+1) with  a =*0   (mod 3),  let  mwk(a)  denote the maximum  weight
of a leaf of the tree J^*(a).  Then all trees Fk*{a')  with  a'=  a (mod 3mw^+x)
have identical branching structure and node weights. In doing the computation
we group all these trees together, specifying them by a single congruence class
a  (mod  3/+1) where  / =  mwk(a),  which we call a clone.  Let  Rk  count  the
number of distinct  clones of depth  k  having a maximum  weight leaf of weight
/.  The values of  Rk  up to  k = 23 are given in Table 2.4 (next page).
| The quantities  | Rk  | satisfy the identity |     |     |
| --------------- | --- | -------------------- | --- | --- |
k
| (2.16)  |     | E**3*"^2*3*- |     |     |
| ------- | --- | ------------ | --- | --- |
/=o
| Let  R(k)  | count the total number of clones of depth  |     |     | k , |
| ---------- | ------------------------------------------ | --- | --- | --- |
k
| (2.17)  |     | Ä(fc):=E*f. |     |     |
| ------- | --- | ----------- | --- | --- |
/=o
Then  R(k)  counts all possible tree structures  of depth  k  that  occur using the
3x + 1 function.  Data  on  R(k)  and on  R(k)x/k  also appear  in Table 2.4.  By
means of
| .      | iiDf-1(2fl)  |              | if«  =1,4,     | 5,  or7(mod9), |
| ------ | ------------ | ------------ | -------------- | -------------- |
| w-(a)  | = <          |              |                |                |
|        | \wk-x(2a)    | + wk:x(2^-)  |   iffl  = 2,8  | (mod 9),       |
for 0 < i < k, and
| ,       | s      ( mwk_x(2a)   ifa=l,4,5,  |     | or 7 (mod 9),    |     |
| ------- | -------------------------------- | --- | ---------------- | --- |
| mwk(a)  | =  <  ,                          |     | ,,    ..       , |     |
t max {mwk_x(2a),  mwk_x (^y1)  + 1}    if a = 2 or 8 (mod 9),
all clones  of depth  k  can  be  identified.  In addition,  w£(») and  mwk(-)  are
computed  in  0(kR(k))  operations  from  a hash table containing  w£_,(•)  and

| 420 |     | DAVIDA  PPLEGATEA    | ND J. C. LAGARIAS |
| --- | --- | -------------------- | ----------------- |
|     |     | Table  2.4. Revalues |                   |
*f
1=0 (£«)
4.000000 1 3
2.828427 053
|     | 14   | 2.410142 0383                                         |     |
| --- | ---- | ----------------------------------------------------- | --- |
|     | 24   | 2.213364 028  113                                     |     |
|     | 42   | 2.111786 0 1 8 16 14 3                                |     |
|     | 76   | 2.058112 0 0 7 22 27 17 3                             |     |
|     | 138  | 2.021608 0 0 3 24 47 41 20 3                          |     |
|     | 254  | 1.998040 0 0 1 17 66 86 58 23 3                       |     |
|     | 470  | 1.981070 0 0 0 10 64 147 142 78 26 3                  |     |
|     | 876  | 1.969021 0 0 0 3 49 1892 84 218 1012 9 3              |     |
|     | 1638 | 1.959794 0 0 0 0 28 1834 51 497 317 127 32 3          |     |
|     | 3070 | 1.952517 0 0 0 0 9 135 555 926 809 442 1563 5 3       |     |
|     | 5766 | 1.946696 0 0 0 0 1 74 520 1387 1713 12465 96 188 38 3 |     |
10850
1.941981 0 0 0 0 0 24 375 16283 000 2937 1837 782 223 41 3
|     | 20436 | 1.938026 0 0 0 0 0 3 199 14714 2555 8314 7522 614 10032 61 |     |
| --- | ----- | ---------------------------------------------------------- | --- |
443
16 38550 1.934757 0 0 0 0 0 0 66 10194 767 9654 104747 3443 612 1262
302 47 3
17 72806 1.932012 0000009  525 4131 130121 96621 77031 09344 869
15623 46 50 3
18 137670 1.929706 0 0 0 0 0 0 0 1692 759 138913 08993 68742 8516 15781
6426 19063 93 53 3
19 260612 1.927757 0000000  22 1364 115193 9599 65747 64880 44170
221858 327 22974 43 56 3
20 493824 1.926099 00000000  415 73894 01959 82621 284211 08515
662223 0490 106192 738 496 59 3
|     | 936690 | 1.924694 0000000048  | 3484 31803 1196442 18068 234608 |
| --- | ------ | -------------------- | ------------------------------- |
1741749 657341087 133523 232 552 62 3
|     | 1778360 | 1.923498 000000000  | 968 19569 1152513 101074 42990 |
| --- | ------- | ------------------- | ------------------------------ |
406347 270156 137515 54417 16579 3782 611 65 3
|     | 3379372 | 1.922483 00000000090  | 8687 869673 581367 174508 38789 |
| --- | ------- | --------------------- | ------------------------------- |
673955 407052 191781 70974 20356 4391 673 68 3
mwk(-)  for all clones of depth  k -  1. In the actual computation,  memory was
exhausted  by the hash table at  k  =  21,  so  w*(-) and  mw¡(-)  for clones of
| depth  / > 21 were recomputed  |     | as needed. |     |
| ------------------------------ | --- | ---------- | --- |
The quantity  R(k)  grows at a somewhat slower exponential  growth rate than
2 • 3k , which makes the computation  feasible up to  k = 30.  By analogy with a
branching  process model in Lagarias and Weiss [7] one expects that there is a
constant  6 such that  R(k)  = 9k^x+0^  as k —>o c , and empirically we estimate
1.87 < Ö < 1.92. Here, the lower bound 1.87 comes from R(k)xHk+x},w hich is
monotonically  increasing  for  8 < k < 28 . Observe also that  Rk = 0  for small
values  of  /,  which  occurs  because  branching  of the  tree  is unavoidable.  By
analogy with branching  process models,  one expects that there  exists a positive
constant  <f>su chthat  Rk = 0 for / < (d)+o(l))k  and Rk > 0 for (d)+o(l))k  <
I < k , as k —>o c .

DENSITY BOUNDS FOR THE 3x + 1  PROBLEM. I 421
3. Large  deviation  estimates:  lower  bounds  and  upper  bounds
We use minorant  vectors to get lower bounds  for  y in (1.3), as follows. For
| any constant  a e (0,  | 1], set                |     |                 |        |
| ---------------------- | ---------------------- | --- | --------------- | ------ |
| N*(a ; a) := #{/:      | / is a leaf in ^¡*(a)  |     | with weight(/)  | > aj}. |
By (2.4) all such leaves satisfy the bound
| (3.1)  | /<exp(/'(log2-alog3))a. |     |     |     |
| ------ | ----------------------- | --- | --- | --- |
If we set x exp(y(log2  -  alog3))a  , and  let  j  —>o c , then  we obtain  for any
e > 0 that
|     | na{x)  > x7~e,  |    all x > Jto(e), |     |     |
| --- | --------------- | ------------------ | --- | --- |
where
| (3.2) | y~  i—ö-\—ïhrninf-(log/V*(a;a)). |             |     |     |
| ----- | -------------------------------- | ----------- | --- | --- |
|       | log2-alog3                       |   7-oo   j  | J   |     |
We next use the minorant  vector  w~(/c) to obtain an asymptotic lower bound
for Nj(a;  a).  Form a minorizing tree !Tk~~c onsisting of N~(k)  leaves of depth
one, with exactly  w~(k)  of these leaves having edges assigned the weight  i,
for  0 <  i <  k.  Now, for all  j  >  1,  recursively  construct  the  concatenated
minorizing  tree1 ^k~{j)  by setting  ¿7~k~{l)=  3~k~ with root node labelled  1
and then forming  &k~{j) from ^k~(j  -  1) by attaching copies of the tree £Tk~
to each leaf of ^k~(j  -  1) ■ Each leaf of &~k~{j)i s assigned a weight consisting
| of the sum of edge weights from it to the root node.  |                            |     | Let |     |
| ----------------------------------------------------- | -------------------------- | --- | --- | --- |
| (3.3)                                                 | w-(kt»:=(xk(j),...,xkk(j)) |     |     |     |
be a vector counting the number  of leaves of ZTk~U) °f weight  /,  for  0 < i <
jk  .  (The notation  yf~(k)^*^  is intended  to indicate  repeated  convolution  of
w~(/c), as explained below.) Note also that the number of leaves of ^k~{j)  is
N~(ky  . We claim that
| (3.4)  | w_(/c)(*y) minorizes  |     | vt~(jk). |     |
| ------ | --------------------- | --- | -------- | --- |
To prove the claim,  it suffices to show that  w~(fc)(*j) minorizes  each  w*k(a).
We proceed by induction  on j,  it being obviously true for 7 = 1.  Take any tree
■9]k(a) and view it as a tree  !3{j_X)k(a)w  ith various trees  ^k(b)  attached  to its
leaves. By the induction  hypothesis (3.4), the tree ^~(j-l)  can have its leaves
paired with those of ^[j^X)k(a) in such a way that each leaf of !Tk~(j-  1) has a
weight no larger than the corresponding  leaf of ^-■^(a),  and  Ï7[j_xxk(a) may
have some unpaired  leaves left over. Then replace  ^¡j-XXk(a) with  ¿7~k~(-j   1),
and  throw  away all trees  !Tk(b) attached  to the  unpaired  nodes;  the  weight
vector of the resulting new tree minorizes  that of the old tree  ^¡k(a).  Next, in
the resulting  tree,  replace each tree  ^k(b)  with the tree  ^k~ , and the weight
vector of the resulting tree minorizes the one before. This final tree is ^~(j)  ■
hence we have shown that  w~(kY*J) minorizes  w*k(a), and the induction  step
follows.
'The  tree  ^¡TU)  has depth  j,  but we will show that  its leaf counts  minorize  those of any
3x + 1  tree of depth jk , see (3.4).

| 422  |     |     | DAVID APPLEGATEA  |     | ND J. C. LAGARIAS |     |     |
| ---- | --- | --- | ----------------- | --- | ----------------- | --- | --- |
Now (3.4) yields the lower bound
| (3.5)  |     |     | N*k(a;a)>p-k(a):=  |     |     | E  xk(j). |     |
| ------ | --- | --- | ------------------ | --- | --- | --------- | --- |
i>jka
The right side of (3.5) depends only on  v/~(k)  and can be estimated  in a stan-
dard  fashion  (see Lemma  3.1 below).  We can then  interpolate  estimates  for
| N*k+l(a;a)  | using       |     |                   |     |        |               |     |
| ----------- | ----------- | --- | ----------------- | --- | ------ | ------------- | --- |
|             | N*k+l(a;a)  |     | > 7Y*+1)J(fae;a   |     | + j^,  |        0<l<k. |     |
We estimate the right side of (3.5) using a "large deviations"  bound in prob-
ability theory.  To do this, we assign a value to each node of the tree  ¿Tk~.  Each
leaf of weight  i  has value  / = 2*3"'.  (These values actually approximate  the
ratio of a leaf label to the root label.)  We can use this scheme to recursively
assign values to all the nodes of the trees  ¿7~k~{j>) s tarting by assigning the root
node the value  1. Next, let  Zk~ be a random  variable  which draws a leaf  /  of
^~(1)  uniformly, and has
| (3.6)  |     |     | Z~ := log/  = k log 2 -  |     |     | i log 3. |     |
| ------ | --- | --- | ------------------------ | --- | --- | -------- | --- |
The convolved random variable  (Zk)(*^  then equals  log/,  where  / is the value
of a leaf of ^¡.~{j)  drawn uniformly.  Now, the right side of (3.5) counts exactly
| those leaves of Fk~(j)  |         |                        | with l = 2jk3~i < 2*3-*"  |     |     | ; hence    |             |
| ----------------------- | ------- | ---------------------- | ------------------------- | --- | --- | ---------- | ----------- |
| (3.7)                   | p-k(a)  | = (N-(k)yPTob[(Zky*JÏ  |                           |     |     | < jk(log2  | -  alog3)]. |
The estimation  of (3.7) is a standard  "large deviations"  result.
Lemma  3.1.  The random  variable  Z = Zk   has moment  generating  function
Mk-(8) = E[e°*] = £p£2k°3-«,
| whose Legendre  |     | transform  | is  |     |     |     |     |
| --------------- | --- | ---------- | --- | --- | --- | --- | --- |
gk(ß):=Sup[ßd-\ogMk(d)].
06R
| //  0 < log 2 -  | a log 3 < ¿E[Z~],  |     |     | then                             |     |     |     |
| ---------------- | ------------------ | --- | --- | -------------------------------- | --- | --- | --- |
| (3.8)            | Jim ±-(\ogp-k(a))  |     |     | = ^(logN-(k)-gk(k(\og2-alog3))). |     |     |     |
Proof.  This is just an application  of Chernoff s theorem  (see [7, Lemma 2.1].   D
Combining (3.2), (3.5), (3.7), and (3.8) yields the bound
log/V-(fc)-^-(/c(log2-alog3))
| [     '  |     | y~  |     | A:(log2-alog3) |     |     |     |
| -------- | --- | --- | --- | -------------- | --- | --- | --- |
provided
|     |     | 0<log2-«log3<l£[Z1-,  |     |     |     | = iè^. |        |
| --- | --- | --------------------- | --- | --- | --- | ------ | ------ |
|     |     |                       |     |     |     | i=0    | v    ' |

| DENSITYB  | OUNDS FOR THE 3x + 1  PROBLEM.I  |     |     | 423 |
| --------- | -------------------------------- | --- | --- | --- |
For  each value  of  k  it remains  to optimize  the bound  (3.9) by choosing  the
optimal  a = a*k.
Data  on the expected  value  \_E[Zk],  the optimal  cutoff value  a*k,  and the
resulting  lower  bound  yk  are given  in Table  3.1.  The  quantity  j¿E[Zk]  is
always greater than the expected growth rate of labels on a random  branch of a
"random" tree &¿(a), which is log2-  \ log3 = .418494 (cf. [7, Theorem 3.3]).
The data  shows that  ^E[Zk]  is not  a monotonically  decreasing  function  of
k . Consequently,  the estimates  y*ka re also not monotonically  increasing, but
tend  to increase.  The largest value we found  was  y$0 = .654717;  this proves
Theorem  1.2. It is natural to conjecture that  \E[Zk]  —>lo g 2-  \ log 3 and that
yk —»1  as  k —>o o.
We similarly use majorant  vectors  w+(k)  to get upper bounds  on  N*(a ; a).
Table  3.1.  Lower bound  exponent  yk and exceptional  set ex-
ponent  xk  f°r upper bound
|     | Lower Bounds |     | Upper Bounds |     |
| --- | ------------ | --- | ------------ | --- |
Wi
| lE\Zi    |                  | ÏÏ       |          | Xk       |
| -------- | ---------------- | -------- | -------- | -------- |
| 0.693147 | 0.000000         | 0.000000 | 0.143841 | 0.693147 |
| 0.693147 | 0.000000         | 0.000000 | 0.143841 | 0.549306 |
| 0.693147 | o.oooooc0.000000 |          | 0.143841 | 0.462098 |
| 0.555821 | 0.146657         |          |          |          |
|          |                  | 0.318622 | 0.189617 | 0.446038 |
| 0.583286 | 0.113143         | 0.240657 | 0.198772 | 0.413368 |
| 0.571079 | 0.123454         | 0.324572 | 0.198772 | 0.381467 |
0.172320
| 0.536203    |          | 0.380922 | 0.233524 | 0.371315 |
| ----------- | -------- | -------- | -------- | -------- |
| 0.528355    | 0.177998 | 0.392520 | 0.243021 | 0.354660 |
| 0.530390    | 0.171384 | 0.385017 | 0.255737 | 0.344757 |
| 10 0.510045 | 0.208448 | 0.451594 | 0.274301 | 0.335695 |
| il 0.511558 | 0.200535 | 0.443546 | 0.284140 | 0.327324 |
| 12 0.504323 | 0.215607 | 0.481701 | 0.291987 | 0.320073 |
| 13 0.498777 | 0.222555 | 0.487401 | 0.307148 | 0.314558 |
| 14 0.492607 | 0.233806 | 0.507598 | 0.316480 | 0.310239 |
| 15 0.487666 | 0.239897 | 0.521993 | 0.322570 | 0.306111 |
| 16 0.485727 | 0.241974 | 0.531764 | 0.327843 | 0.302016 |
| 17 0.482109 | 0.250439 | 0.544585 | 0.332942 | 0.298374 |
| 18 0.479177 | 0.254813 | 0.558130 | 0.336952 |          |
0.294522
| 19 0.477077 | 0.258955 | 0.564602 | 0.342297 | 0.291267 |
| ----------- | -------- | -------- | -------- | -------- |
| 20 0.471641 | 0.268750 | 0.581699 | 0.347626 | 0.288169 |
| 21 0.469158 | 0.274193 | 0.591224 | 0.352461 | 0.285683 |
IE
| 0.467338    | 0.277591 | 0.599240 | 0.356174 | 0.283427 |
| ----------- | -------- | -------- | -------- | -------- |
| 23 0.465503 | 0.281793 | 0.606344 | 0.357878 | 0.281210 |
| 24 0.463229 | 0.286125 | 0.614848 | 0.360225 | 0.279030 |
| 28 0.461643 | 0.288560 | 0.621639 | 0.362450 | 0.276928 |
26
| 0.459970    | 0.292749 | 0.629568 | 0.365854 | 0.275026 |
| ----------- | -------- | -------- | -------- | -------- |
| 27 0.458350 | 0.296715 | 0.636608 | 0.368401 | 0.273360 |
| 28 0.456692 | 0.299908 | 0.643504 | 0.369927 | 0.271726 |
| 29 0.455602 | 0.303753 | 0.649338 | 0.371744 | 0.270171 |
| 30 0.454481 | 0.305943 | 0.654717 | 0.373635 | 0.268692 |

| 424  |     | DAVID APPLEGATE AND J. C. LAGARIAS |     |     |     |
| ---- | --- | ---------------------------------- | --- | --- | --- |
We construct trees ¿Tk+a nd  ¿?k~+{j)a nalogously to the lower bound case, using
| w+(fc) instead of w~(k).  |     | The vector |     |     |     |
| ------------------------- | --- | ---------- | --- | --- | --- |
*+(k)^:=(yk(j),...,ykk(j))
enumerates  the number  of leaves in the tree  ¿7k+(j) of different weights.  We
then show, analogously to the lower bound case, that
| (3.10)  |     | w+(fc)W)m  |     | ajorizes vf+{jk), |     |
| ------- | --- | ---------- | --- | ----------------- | --- |
from which we conclude
| (3.11)  |     | N*k(a;a)<P;k(a):=  |     |     | £#(/). |
| ------- | --- | ------------------ | --- | --- | ------ |
i>jka
The right side of (3.11) is estimated by a Chernoff inequality argument.  Let Zk
be a random variable which draws a leaf  /  from  ¿7~k+{l)u niformly  and assigns
the value  log(/),  similarly to (3.6).  The convolution  (Z¿")(*-') then  describes
| the value  | log(/)  for a random  |     | leaf of  | ¿7~k+{j>) a n<i we nave |     |
| ---------- | --------------------- | --- | -------- | ----------------------- | --- |
P+k(a) = (7V-+(À:))>Prob[(Z+)^<> j k(log2  - a log 3)].
| The Chernoff bound formula  |     |     | is analogous to Lemma 3.1. |     |     |
| --------------------------- | --- | --- | -------------------------- | --- | --- |
Lemma 3.2.  The random  variable  Z = Zk  has moment generating function
|     |     | W   | = E^2"3-», |     |     |
| --- | --- | --- | ---------- | --- | --- |
¿=o      v ;
whose Legendre transform is
gk+(ß):=sup[ßd-logMk+(e)].
eeR
| //  log 2 - a log 3 > \-E[Z£],  |                   |     | then |                                   |     |
| ------------------------------- | ----------------- | --- | ---- | --------------------------------- | --- |
| (3.12)                          | limj^(logP;k(a))  |     |      | = ^(\ogN+(k)-gk+(k(log2-alog3))). |     |
Table 3.1 presents  data on  %E[Zk].  It is always less than the expected growth
rate  log 2 -  £ log 3 = .418494  of labels on a random  branch  of a "random"  tree
^ic(a).  Empirically,  it appears  to be a monotone  function  of  k,  unlike  the
lower bound  case.  It is natural  to conjecture  that  ^E[Zk+] —>lo g2 -  \ log3  as
k —>o o .
Upper  bound  estimates  for  N*(a;  a)  are  also relevant  to proving  results
saying that "almost all" integers decrease under iteration  by  T.  Currently the
| best quantitative     | result of this kind is that of Korec [4]. |          |              |     |                  |
| --------------------- | ----------------------------------------- | -------- | ------------ | --- | ---------------- |
| Theorem 3.1 (Korec).  |                                           | For any  | ß > ßc := g  |     | = .7925  the set |
S(ß):={n:some\T^k\n)\<\n\ß}
has density one.
Korec's  method  actually shows that almost  all  {«:  |«| < x}  satisfy
logx
| (3.13)  |     | \T{k)(n)\<x»,  |     |    fork  | =   |
| ------- | --- | -------------- | --- | -------- | --- |
Llog2
| as  x -» oo, for any fixed  |     | ß > ßc. |     |     |     |
| --------------------------- | --- | ------- | --- | --- | --- |

|     | DENSITYB  | OUNDSF OR THE 3x + 1 PROBLEM.I  |     |     |     | 425 |
| --- | --------- | ------------------------------- | --- | --- | --- | --- |
We show below that  one can get improved  bounds  for  ßc  in Theorem  3.1
provided that the quantity
| (3.14)  | xl ■= ^ogN+(k)  |     | - gk+(k(log2-   |     | l/2(log3))) |     |
| ------- | --------------- | --- | --------------- | --- | ----------- | --- |
is sufficiently small.  This quantity  is the upper bound  (3.12) with  a =  1/2,  and
its values are given in Table 3.1.
| Consider  | the set of "bad elements" |     |     |     |     |     |
| --------- | ------------------------- | --- | --- | --- | --- | --- |
logx
| Rs(x) | := In:  \n\ < x and no T^(x)  |     |     | < xx  | ô for 1 < j  | <   |
| ----- | ----------------------------- | --- | --- | ----- | ------------ | --- |
log 2
| The cardinality  | of  R¿(x)              | decreases as S —►0  and |     |           |     |     |
| ---------------- | ---------------------- | ----------------------- | --- | --------- | --- | --- |
| (3.15)           | limlog#(^(x))=J//log2V |                         |     |           |     |     |
| v      '         | ,5-0      logx         |                         |     | Vl og 3 y |     |     |
where  H(t)  = -ílog2í-(l  —í ) log2(l -t)  is the binary entropy function  (cf. [6,
Theorem D]). Almost all  {«: |«| < x)  satisfy (3.13).  We can get an improve-
ment if almost  all such  T(k\n)  with  k =  j^||    do not lie in a "bad element"
set Rs(xP),  for some fixed ô > 0.  How many such « can hit a particular "bad"
element  y ? They must lie in the tree of preimages of  y,  at height  j  =  î^*  j
so we need an upper bound for the number of leaves /  in such a tree, at this
height,  having  y «  x-8 and  I < x.  Such leaves correspond  to paths  having
a  >  j  as explained  in  [7, §2], and  we can apply2 the  upper  bounds  (3.11)-
(3.13) to bound  the number  of such leaves by  e\p(Xk\^ij)  ■ Now the number
| of such "bad elements" as  |               | ß —>ß c and  |     | ô —►0  satisfies |              |     |
| -------------------------- | ------------- | ------------ | --- | ---------------- | ------------ | --- |
|                            | log#(*,(*'))  | = (.94995^+  |     |                  | o(l))  log*; |     |
hence the number  of preimages  « < x  which these generate is at most
-((•94995£p+ï|2M
| This bound will be  | 0(xx            | E) for some  |        | e' > 0, if and only if |           |     |
| ------------------- | --------------- | ------------ | ------ | ---------------------- | --------- | --- |
| (3.16)              | Xk<  log2-  \h  |              | (JH!)  | log3=                  |  .171331. |     |
As the data  of Table  3.1 show, however,  for  k < 30  we are a long way from
attaining the bound (3.16).
The assumption  that  3x + 1 trees behave like the branching  process models
of  [7] leads  to the  heuristic  prediction  that  Xk —*0   as  k  -*  oo.  If so, this
approach to lowering  ßc should eventually work, for  k  large enough.  The data
of Table 3.1 indicate that the smallest k for which (3.16) holds will be so large
that it will be impossible  to compute  by an exhaustive tree search.
Acknowledgment
We are indebted to T. H. Foregger for a critical reading and to a referee for
helpful comments.
2To get a rigorous bound, one must also count a few extra leaves having  a < j , which creep in
because  7"_1 has  *&yl instead of  ^  . However a rigorous variant of (2.5) can be used to show
that these leaves make an asymptotically negligible contribution.

426 DAVIDA PPLEGATEA ND J. C. LAGARIAS
BIBLIOGRAPHY
1. D. Applegate and J. C. Lagarias, Density bounds for the 3x + 1 problem. Il, Krasikov
inequalities,M ath. Comp.6 4 (1995), 427-438.
2. _, On the distribution of 3x + 1 trees, Experimental Math, (to appear).
3. R. E. Crandall, On the " 3x + 1 " problem,M ath. Comp. 32 (1978), 1281-1292.
4. I. Korec, A density estimatef or the 3x + 1 problem, Math. Slovaca 44 (1994), 85-89.
5. I. Krasikov, How many numbers satisfy the 3x + 1 conjecture"!, Internat. J. Math. Math.
Sei. 12(1989), 791-796.
6. J. C. Lagarias, The 3x+l problem and its generalizations, Amer. Math. Monthly 92 (1985),
3-21.
7. J. C. Lagarias and A. Weiss, The 3x + 1 problem: Two stochastic models, Ann. Appl.
Probab. 2(1992), 229-261.
8. G. T. Leavens and M. Vermeulen, 3x+1 search programs, Comput. Math. Appl. 24 (1992),
no. 11, 79-99.
9. J. W. Sander, On the (3N + \)-conjecture,A cta Arith. 55 (1990), 241-248.
10. G. Wirsching, An improved estimate concerning 3N + 1 predecessor sets, Acta Arith. 63
(1993), 205-210.
AT&T Bell Laboratories, Murray Hill, New Jersey 07974
E-mail address, D. Applegate: davidareseaxch.att.com
E-mail address, J. C. Lagarias: j cl<5research. att. com
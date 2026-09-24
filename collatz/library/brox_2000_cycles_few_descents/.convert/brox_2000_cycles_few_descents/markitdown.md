ACTA ARITHMETICA
XCII.2 (2000)
Collatz cycles with few descents
by
T. Brox (Stuttgart)
1. Introduction. Let T : Z → Z be the function defined by T(x) = x/2
if x is even, T(x) = (3x+1)/2 if x is odd. T is known as the 3x+1 function
(see [4], [7]). We are interested in the cycles of T, referred to as 3x+1 cycles
(see[3]–[5]).ThewellknownFiniteCycleConjectureassertsthatT hasonly
finitely many cycles. In this note we generalize a theorem due to R. Steiner
(see [4], [6]).
In order to state the result in a concise form, we consider instead of T a
slightly different function T defined by the unique decomposition
1
(1.1) 2k(x)T (x) = 3x+1 (x odd),
1
wherek(x) ≥ 1isthemultiplicityoftheprimefactor2inthenumber3x+1.
Note that T is only defined for odd integers. For each odd argument the
1
iteration Tk(x)(x) is equal to T (x). An odd integer x is called descending if
1
k(x) ≥ 2.
In what follows, a cycle of T is called a Collatz cycle. By definition,
1
we can represent a Collatz cycle by a tuple Γ = (x ,...,x ) consisting of
1 n
distinct odd integers (n ≥ 1). By |Γ| we denote the number of elements in
Γ, i.e. the period of the Collatz cycle. Each Collatz cycle consists of the odd
elements in a 3x+1 cycle, and conversely. If k denotes the sum of k(x) over
all elements of a Collatz cycle, then k is the period of the corresponding
3x+1 cycle. Let δ(Γ) be the number of descending elements in a Collatz
cycle Γ.
Theorem 1.1. The number of Collatz cycles satisfying δ(Γ) < 2log|Γ|
is finite.
We will prove Theorem 1.1 in the following sections. In Section 4 we
briefly discuss the extension of Theorem 1.1 to 3x + d mapping (see [2]).
The theorem of R. Steiner states that the fixed point 1 is the only positive
2000 Mathematics Subject Classification: 11D61, 11Z05.
[181]

| 182 |     |     |     |     | T.  | Brox |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
Collatz cycle with δ(Γ) = 1. It is easy to deduce the following corollary of
| Theorem | 1.1, | using | Lemma | 2.2 | in Section | 2.  |     |     |     |     |
| ------- | ---- | ----- | ----- | --- | ---------- | --- | --- | --- | --- | --- |
Corollary 1.2. For each fixed ν ≥ 1 the number of Collatz cycles with
| δ(Γ) ≤ | ν is finite. |     |     |     |     |     |     |     |     |     |
| ------ | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2. A divisibility problem. In this section we express the existence
problemofaCollatzcyclebyanappropriateperiodicsequence(seeSections
2, 5 of [3]). Given an odd integer x , consider the iteration x = T (x ).
|       |       |     |         |     | 0      |        |     |     | m   | 1 m−1 |
| ----- | ----- | --- | ------- | --- | ------ | ------ | --- | --- | --- | ----- |
| Let k | = k(x | ).  | Because | of  | (1.1), | we get |     |     |     |       |
| m     |       | m−1 |         |     |        |        |     |     |     |       |
2kmx
| (2.1) |     |     |     | =   | 3x  | +1  | (m  | ≥ 1), |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
|       |     |     |     | m   | m−1 |     |     |       |     |     |
where it is required that x ,x ,... are odd. Proceeding iteratively, we im-
1 2
| mediately | obtain |             |     |     |     |     |           |     |     |     |
| --------- | ------ | ----------- | --- | --- | --- | --- | --------- | --- | --- | --- |
| (2.2)     |        | 2k1+...+kmx |     | =   | 3mx | +ϕ  | (k ,...,k |     | ).  |     |
|           |        |             |     | m   | 0   | m−1 | 1         |     | m−1 |     |
| Here ϕ    | = 1    | and         |     |     |     |     |           |     |     |     |
0
Xm
|       |     |           |     |     | 3m−l2u1+...+ul |     |     |            | Rm), |     |
| ----- | --- | --------- | --- | --- | -------------- | --- | --- | ---------- | ---- | --- |
| (2.3) | ϕ   | (u ,...,u |     | ) = |                |     |     | ((u ,...,u | ) ∈  |     |
|       | m   | 1         | m   |     |                |     |     | 1          | m    |     |
l=0
where u +...+u is zero if l = 0. For further references see Section 2 of [3].
|     | 1   | l   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Assume now (x 0 ,...,x n−1 ) is a Collatz cycle. By construction, k i ≥ 1
| for 1 ≤ | i ≤ n. | Since | x = | x , | (2.2) implies |           |     |     |     |     |
| ------- | ------ | ----- | --- | --- | ------------- | --------- | --- | --- | --- | --- |
|         |        |       | n   | 0   |               |           |     |     |     |     |
|         |        |       | Mx  | =   | ϕ             | (k ,...,k |     | ),  |     |     |
|         |        |       |     | 0   | n−1           | 1         | n−1 |     |     |     |
where
| (2.4) |     |     | M = | 2k −3n, |     | k = k | +...+k |     | .   |     |
| ----- | --- | --- | --- | ------- | --- | ----- | ------ | --- | --- | --- |
|       |     |     |     |         |     |       | 1      | n   |     |     |
Consider (x ,...,x ) and (k ,...,k ) as n-periodic sequences {x } ,
|       | 0       |        | n−1  |      | 1         | n     |        |           |     | i i∈Z |
| ----- | ------- | ------ | ---- | ---- | --------- | ----- | ------ | --------- | --- | ----- |
| {k }  | . Since | we can | take | each | x as      | start | value, | we obtain |     |       |
| i i∈Z |         |        |      |      | i         |       |        |           |     |       |
| (2.5) |         | Mx     | =    | ϕ    | (k ,...,k |       | )      | (i ∈      | Z). |       |
|       |         |        | i    | n−1  | i+1       | i+n−1 |        |           |     |       |
Hence M divides the right hand side of (2.5) for each i. Since the Collatz
cycle consists of distinct elements, n is the smallest period of {k }, by (2.5).
i
Conversely, let {k } be any periodic sequence of positive integers. Let
i i∈Z
| n be the | smallest | period |     | of {k | }. Define | M   | and k | by (2.4). | Let |     |
| -------- | -------- | ------ | --- | ----- | --------- | --- | ----- | --------- | --- | --- |
i
|     |     | F   | = ϕ | (k  | ,...,k |       | )   | (i ∈ Z). |     |     |
| --- | --- | --- | --- | --- | ------ | ----- | --- | -------- | --- | --- |
|     |     |     | i   | n−1 | i+1    | i+n−1 |     |          |     |     |
Note that F does not depend on k . Plainly {F } is n-periodic. Because of
|           | i            |     |     |        | i        |             | i   |     |     |     |
| --------- | ------------ | --- | --- | ------ | -------- | ----------- | --- | --- | --- | --- |
| (2.3) and | periodicity, |     | we  | get by | a simple | computation |     |     |     |     |
2kiF
| (2.6) |     |     |     | =   | 3F  | +M  | (i ∈ | Z). |     |     |
| ----- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
|       |     |     |     | i   | i−1 |     |      |     |     |     |

|            |     |              | Collatz | cycles      | with | few        | descents |            | 183 |
| ---------- | --- | ------------ | ------- | ----------- | ---- | ---------- | -------- | ---------- | --- |
| Since each | k   | is positive, |         | we conclude |      | from (2.3) | and      | (2.4) that |     |
i
| (2.7) |     |     | gcd(2·3,F |     | ) = | 1 (i | ∈ Z), |     |     |
| ----- | --- | --- | --------- | --- | --- | ---- | ----- | --- | --- |
i
| (2.8) |     |     |     | gcd(2·3,M) |     | =   | 1.  |     |     |
| ----- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
Because of (2.6) and (2.7), k and F are uniquely determined by F . If
|     |     |     |     | i   | i   |     |     |     | i−1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
F = F , then |m−l| is a period of {k }. Hence F ,...,F are distinct. We
| l   | m   |     |     |     |     | i   | 1   | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
are now ready to prove the following lemmas (see also Section 5 of [3]).
Lemma 2.1. Let M = 2k − 3n. Then either M (cid:45)F (1 ≤ i ≤ n) or
i
M |F (1≤i≤n). The latter case corresponds to a Collatz cycle (x ,...,x ),
| i     |       |     |     |     |     |     |     | 1   | n   |
| ----- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| where | x = F | /M. |     |     |     |     |     |     |     |
|       | i     | i   |     |     |     |     |     |     |     |
Proof. Assume that M |F for one i. Then (2.6)–(2.8) imply that for
i
all i, M|F and x = F /M is odd. Dividing (2.6) by M, we arrive at
|       | i     |       | i    | i         |         |     |          |               |     |
| ----- | ----- | ----- | ---- | --------- | ------- | --- | -------- | ------------- | --- |
| x = T | (x ), | since | each | x is odd. | Plainly |     | x ,...,x | are distinct. |     |
| i     | 1 i−1 |       |      | i         |         |     | 1        | n             |     |
Lemma 2.2.If{k }generatesaCollatzcycle,thenk = k +...+k ≤ 2n.
|     |     |     | i   |     |     |     |     | 1 n |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In particular, for each n ≥ 1, the number of Collatz cycles with |Γ| = n is
finite.
Proof. If {k } generates a Collatz cycle, then x = F /M, by Lemma
|     |     | i   |     |     |     |     |     | i i |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2.1. If we multiply (2.6) from i = 1 to i = n, a simple reduction yields
Yn
|     |     |     | 2k  |     |        |     | 4n, |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
|     |     |     |     | =   | (3+1/x |     | ) ≤ |     |     |
i−1
i=1
| since |1/x | | ≤ | 1. Hence | k   | ≤ 2n. |     |     |     |     |     |
| ---------- | --- | -------- | --- | ----- | --- | --- | --- | --- | --- |
i
Remark 2.3. By Lemma 2.1, since k = 1 (i ∈ Z) has period 1, there
i
exists at most one Collatz cycle with δ(Γ) = 0, and this Collatz cycle has
to be a fixed point. In fact, −1 = 1/(2−3) is a non-descending fixed point.
3. Algebraic reformulation. In order to prove Theorem 1.1, we re-
formulate the divisibility problem in a more convenient form. As before let
{k } be a periodic sequence of positive integers. Let n be the smallest
i i∈Z
| period | of {k }. | Define |     |     |     |     |     |     |     |
| ------ | -------- | ------ | --- | --- | --- | --- | --- | --- | --- |
i
| ϕe (u   | ,...,u    | )   | = 2u1ϕ | (u  | ,...,u | )−2ϕ | (u  | ,...,u )            |     |
| ------- | --------- | --- | ------ | --- | ------ | ---- | --- | ------------------- | --- |
| n       | 1         | n   |        | n−1 | 2      | n    | n−1 | 1 n−1               |     |
|         |           |     |        |     |        |      |     | ((u ,...,u ) ∈ Rn). |     |
|         |           |     |        |     |        |      |     | 1 n                 |     |
| Because | of (2.3), | we  | obtain |     |        |      |     |                     |     |
nX−1
3n−(l+1)2u1+...+ul{2ul+1−1−1}.
| (3.1) | ϕe n | (u 1 ,...,u | n ) | = 2 |     |     |     |     |     |
| ----- | ---- | ----------- | --- | --- | --- | --- | --- | --- | --- |
l=0
| For each | i ∈ Z | define |     |     |     |     |     |     |     |
| -------- | ----- | ------ | --- | --- | --- | --- | --- | --- | --- |
Fe
|     |     |     |     | = ϕe | (k    | ,...,k | ).  |     |     |
| --- | --- | --- | --- | ---- | ----- | ------ | --- | --- | --- |
|     |     |     |     | i    | n i+1 |        | i+n |     |     |

184 T. Brox
Then (2.6) implies
(3.2) Fe = 2ki+1F −2F = F +M (i ∈ Z).
i i+1 i i
Let ν be the number of indices i such that 1 ≤ i ≤ n and k ≥ 2.
i
We assume ν ≥ 1. Define strictly ascending numbers τ(1),...,τ(ν) by 1 ≤
τ(j) ≤ n and k ≥ 2. Put τ(0) = τ(ν)−n. For 1 ≤ j ≤ ν let
τ(j)
h = k −1, n = τ(j)−τ(j −1).
j τ(j) j
Consider(h ,...,h ),(n ,...,n )asν-periodicsequences{h } ,{n } .
1 ν 1 ν i i∈Z i i∈Z
By construction, the two sequences consist of positive integers, and ν is the
smallest common period. Also by construction,
(3.3) n = n +...+n , k = h+n,
1 ν
where
(3.4) h = h +...+h .
1 ν
Given (t ,...,t ) ∈ Rν and (u ,...,u ) ∈ Rν−1, put
0 ν−1 1 ν−1
(3.5) ψ (t ,u ,t ,u ,...,t )
2ν−1 0 1 1 2 ν−1
νX−1
= 2t0+u1+...+tl−1+ul{2tl −1}3ul+1+...+uν−1,
l=0
where the sum in the 2-exponent (3-exponent) is zero if l = 0 (l = ν −1).
For each j ∈ Z define
(3.6) H = ψ (h ,n ,h ,n ,...,h ).
j 2ν−1 j j+1 j+1 j+2 j+ν−1
Thus H does not depend on n . Note that H > 0 for each j ∈ Z. Note also
j j j
that {H } is ν-periodic. We assert
j
(3.7) Fe = 2nj+1H (j ∈ Z).
τ(j) j+1
By shift, it is enough to verify (3.7) for j = 0. Also by shift, we can assume
that τ(0) = 0. Then τ(j) equals n +...+n (1 ≤ j ≤ ν). In (3.1) only
1 j
those terms can survive which are placed at l+1 = τ(j). Hence
Xν
Fe = 2 3n−τ(j)2h1+...+hj−1+τ(j)−1{2hj −1}.
τ(0)
j=1
In the last formula we take the 2-exponent n −1 outside the sum. After
1
some rearrangement, the remaining sum is easily identified as H .
1
Conversely, let {h } , {n } be any periodic sequences consisting of
j j∈Z j j∈Z
positive integers. Let ν be the smallest common period of both sequences.
Define h, k, n by (3.3) and (3.4). Let H be given by (3.6). Up to shift, {k }
j i
is uniquely determined by both sequences, i.e. by {h ,n ,h ,n ,...}. Also
0 1 1 2
n is the smallest period of {k }. Because of (2.8), (3.2) and (3.7), we can
i
reformulate Lemma 2.1.

|     |     |     | Collatz | cycles | with few | descents |     |     | 185 |
| --- | --- | --- | ------- | ------ | -------- | -------- | --- | --- | --- |
Lemma 3.1. Let M = 2k − 3n. Then either M (cid:45)H (1 ≤ j ≤ ν) or
j
M |H (1 ≤ j ≤ ν). The latter case corresponds to a Collatz cycle with
j
| |Γ| = n | and δ(Γ) | =   | ν.  |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
4. Minimum of the H-sequence. In this section we prove Theorem
1.1 assuming the truth of Lemma 5.1, which will be stated and proved in
Section 5. Consider a pair {h j } j∈Z , {n j } j∈Z of periodic sequences consisting
of positive integers. Define ν, h, k, n as described in the preceding section.
By Lemma 3.1, since each H > 0, the two sequences cannot generate a
j
| Collatz | cycle if |     |     |     |         |           |     |     |     |
| ------- | -------- | --- | --- | --- | ------- | --------- | --- | --- | --- |
| (4.1)   |          |     | min | H   | < |M| = | |2k −3n|. |     |     |     |
j
0≤j≤ν−1
To prove Theorem 1.1, it is enough, by Lemma 2.2 and Remark 2.3, to show
| (4.1) holds | for | all sufficiently |     | large | n, assuming | that | ν < 2logn. |     |     |
| ----------- | --- | ---------------- | --- | ----- | ----------- | ---- | ---------- | --- | --- |
Firstweconsiderthelefthandsideof(4.1).Letθ = log 3andθ = θ−1.
|     |     |     |     |     |     |     | 2   | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Notethatθ 1 > 0.InordertoestimateH j ,wereplacethebracketinside(3.5)
| by 2hj+l. | Because | of  | periodicity, |     | an easy rearrangement |     | yields |     |     |
| --------- | ------- | --- | ------------ | --- | --------------------- | --- | ------ | --- | --- |
νX−1
|     |     |     | 3−nH |     | 2−nj+Sj,l |          |     |     |     |
| --- | --- | --- | ---- | --- | --------- | -------- | --- | --- | --- |
|     |     |     |      | <   |           | (j ∈ Z), |     |     |     |
j
l=0
where
Xl
|     |     | S   | =   | (h  | −θ n      | ) (l ≥ | 0). |     |     |
| --- | --- | --- | --- | --- | --------- | ------ | --- | --- | --- |
|     |     |     | j,l |     | j+i 1 j+i |        |     |     |     |
i=0
| As a functional |            | of both     | sequences |         | define |         |     |     |     |
| --------------- | ---------- | ----------- | --------- | ------- | ------ | ------- | --- | --- | --- |
|                 |            |             | E =       | min     | {−n +  | max S   | }.  |     |     |
|                 |            |             |           |         | j      | j,l     |     |     |     |
|                 |            |             | 0≤j≤ν−1   |         |        | 0≤l≤ν−1 |     |     |     |
| By an           | elementary | estimation, |           |         |        |         |     |     |     |
|                 |            |             |           | min3−nH | <      | ν2E.    |     |     |     |
j
j
| We claim | that |     |     |     |            |     |     |     |     |
| -------- | ---- | --- | --- | --- | ---------- | --- | --- | --- | --- |
| (4.2)    |      |     |     | E ≤ | max(0,∆)−A | n,  |     |     |     |
ν
where
/(θν
|     |     | A = | θ   | −1), | ∆ = | h−θ n = | k−θn. |     |     |
| --- | --- | --- | --- | ---- | --- | ------- | ----- | --- | --- |
|     |     | ν   | 1   |      |     | 1       |       |     |     |
But (4.2) is a consequence of Lemma 5.1 below, applied with x = θ n ,
|           |           |           |         |           |                 |     |     | j   | 1 j |
| --------- | --------- | --------- | ------- | --------- | --------------- | --- | --- | --- | --- |
| y j = h j | , α = 1/θ | 1 . Hence |         | we obtain |                 |     |     |     |     |
|           |           |           | min3−nH |           | ν2max(0,∆)−Aνn. |     |     |     |     |
|           |           |           |         |           | j <             |     |     |     |     |
j
| Let γ = | 1−2logθ | =          | 0.0788... |      | If we assume  | that ν | < 2logn, | then |     |
| ------- | ------- | ---------- | --------- | ---- | ------------- | ------ | -------- | ---- | --- |
|         |         | (θν −1)−1n |           | θ−νn | n1−νlogθ/logn |        | nγ,      |      |     |
|         |         |            |           | >    | =             |        | >        |      |     |

| 186   |            |      |         |     |                       | T. Brox |     |     |     |
| ----- | ---------- | ---- | ------- | --- | --------------------- | ------- | --- | --- | --- |
| and   | it follows | that |         |     |                       |         |     |     |     |
|       |            |      | min3−nH |     | logn·21+max(0,∆)−θ1nγ |         |     |     |     |
| (4.3) |            |      |         |     | j <                   |         |     | .   |     |
j
We now consider the right hand side of (4.1). By elementary analysis we
get
|     |     | 3−n|M| |     | = |2∆−1| |     | ≥ min(|∆|,1)2max(0,∆)−1. |     |     |     |
| --- | --- | ------ | --- | -------- | --- | ------------------------ | --- | --- | --- |
Note that we have n ≥ 1 and k = h + n ≥ 2. By definition, |∆| < 1 if
k > θn−1 and k < θn+1, otherwise |∆| ≥ 1. A result of A. Baker and
N. Feldman (see Theorem 3.1 in [1]) implies the existence of an effectively
| computable |     | constant |     | C > | 0 such | that |     |     |     |
| ---------- | --- | -------- | --- | --- | ------ | ---- | --- | --- | --- |
0
|       | |∆|  | > |klog2−nlog3| |     |     | >   | {max(k,n)}−C0 |     | (k ≥ 2, n | ≥ 1). |
| ----- | ---- | --------------- | --- | --- | --- | ------------- | --- | --------- | ----- |
| Since | θn+1 | >               | n,  |     |     |               |     |           |       |
{θn+1}−C0,
|     |     |     |     |     | |∆| > |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
and therefore
|       |     |     | 3−n|M| |     | {θn+1}−C02max(0,∆)−1. |     |     |     |     |
| ----- | --- | --- | ------ | --- | --------------------- | --- | --- | --- | --- |
| (4.4) |     |     |        |     | >                     |     |     |     |     |
If n is large enough, the right side of (4.3) is smaller than the right side of
| (4.4), | which | gives | (4.1). |     |     |     |     |     |     |
| ------ | ----- | ----- | ------ | --- | --- | --- | --- | --- | --- |
Remark4.1.WebrieflysketchtheextensionofTheorem1.1tothe3x+d
mapping, where d is a positive integer prime to 2 and 3. Define T according
1
to (1.1), where the right hand side is replaced by 3x+d. Now k(x) is the
multiplicityof2inthenumber3x+d.DefineaCollatzcycle,descendingand
δ(Γ) as in Section 1. After an obvious modification of (2.1), in (2.2) replace
ϕ by dϕ . Note that the definition of ϕ is not affected (m ≥ 0).
| m−1 |     | m−1 |     |     |     |     |     | m   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Hence multiplythe righthand side of (2.5) with d. If (2.6) is multiplied with
d, it follows that F can be replaced by dF in Lemma 2.1. Similarly to the
|       |          |     | i    |         |             |     | i       |             |     |
| ----- | -------- | --- | ---- | ------- | ----------- | --- | ------- | ----------- | --- |
| proof | of Lemma |     | 2.2, | if {k i | } generates | a   | Collatz | cycle, then |     |
Yn
|     |     |     |     | 2k = | (3+d/x |     | ) ≤ (3+d)n. |     |     |
| --- | --- | --- | --- | ---- | ------ | --- | ----------- | --- | --- |
i−1
i=1
| Henceputk |     | ≤ C | ninLemma2.2,whereC |     |     |     | = log | (3+d).InLemma3.1put |     |
| --------- | --- | --- | ------------------ | --- | --- | --- | ----- | ------------------- | --- |
|           |     |     | 1                  |     |     |     | 1     | 2                   |     |
dH instead of H . Finally multiply the left hand side of (4.1) with d. The
| j   |     |     | j   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
additional factor d causes no harm for the conclusion that the inequality is
| true | if n is | large | enough | and | ν < | 2logn. |     |     |     |
| ---- | ------- | ----- | ------ | --- | --- | ------ | --- | --- | --- |
5. Upper value of E. Let there be given an integer ν ≥ 1 and real
numbers r > 0, s > 0. Let {x } , {y } be ν-periodic sequences of
|              |     |      |         |        | j         | j∈Z  | j j∈Z  |      |     |
| ------------ | --- | ---- | ------- | ------ | --------- | ---- | ------ | ---- | --- |
| non-negative |     | real | numbers |        | such that |      |        |      |     |
|              |     |      | x       | +...+x | =         | r, y | +...+y | = s. |     |
|              |     |      | 1       |        | ν         |      | 1      | ν    |     |

Collatz cycles with few descents 187
For each j ∈ Z and l ≥ 0 define
Xl
S = (y −x ).
j,l j+i j+i
i=0
Lemma 5.1. For any real α > 0,
min {−αx + max S } ≤ max(0,s−r)−r/(βν −1),
j j,l
0≤j≤ν−1 0≤l≤ν−1
where β = 1+1/α.
Proof. (a) Reduction to the case r = s. If r 6= s, put ye = ry /s. Then
j j
se= r and
Xl Xl
s−r
Xl
S = (y −ye )+ (ye −x ) = y +Se .
j,l j+i j+i j+i j+i j+i j,l
s
i=0 i=0 i=0
Hence
max S ≤ max(0,s−r)+ max Se .
j,l j,l
0≤l≤ν−1 0≤l≤ν−1
Thus we have to prove the assertion for the case r = s.
(b)Elimination of {y }.Wesupposer = s.Then{S } isν-periodic.
j 0,l l≥0
By a simple shift, we can assume
S = maxS = 0.
0,ν−1 0,l
l≥0
If 1 ≤ j ≤ ν −1, then
νX−1 Xj−1 Xj−1
max S = (y −x ) = (x −y ) ≤ x .
j,l i i i i i
0≤l≤ν−1
i=j i=0 i=0
Note that the last inequality is sharp if y = 0 (0 ≤ j ≤ ν−2) and y = r.
j ν−1
Now we have to estimate the minimum of
(5.1) −αx ,−αx +x ,−αx +x +x ,...,−αx +x +...+x .
0 1 0 2 0 1 ν−1 0 ν−2
(c) Linear optimization. Consider x = (x ,...,x ) as a vector in Rν.
0 ν−1
Define linear functionals L ,...,L according to (5.1). Let f(x) be the
0 ν−1
minimumofL x,...,L x.LetB betheaffinesubspacex +...+x = r.
0 ν−1 0 ν−1
We assert
(5.2) supf(x) = −r/(βν −1).
x∈B
In order to prove (5.2), consider the vector
b = r(β−1)(βν −1)−1(β0,β1,...,βν−1).
Plainly b ∈ B. An easy computation shows
(5.3) L b = L b = ... = L b.
0 1 ν−1

| 188 |     |     |     | T. Brox |     |     |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- |
Next, f(b) equals the right hand side of (5.2). Let U be the linear subspace
where the sum of coordinates equals zero. If x ∈ B, then x = b+u (u ∈ U).
By (5.3),
|     | f(x) = | f(b)+minL |     | j u = | f(b)+f(u) |     | (x ∈ B). |     |
| --- | ------ | --------- | --- | ----- | --------- | --- | -------- | --- |
j
We have to show f(u) ≤ 0. Assume the contrary, that is, each number
L u,...,L u is positive. Since L u > 0, we get u < 0. Since u < 0 and
| 0   | ν−1 |     |     | 0   |     | 0   |     | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
L u > 0, we get u < 0. Repeating the argument, each u is negative, which
| 1           | 1      |     |     |     |     |     | j   |     |
| ----------- | ------ | --- | --- | --- | --- | --- | --- | --- |
| contradicts | u ∈ U. |     |     |     |     |     |     |     |
Acknowledgements. We thank the referee for useful hints and im-
provements.
References
| [1] A. Baker, | Transcendental |     | Number | Theory, | Cambridge | Univ. | Press, | 1975. |
| ------------- | -------------- | --- | ------ | ------- | --------- | ----- | ------ | ----- |
[2] E. G. Belaga and M. Mignotte, Embedding the 3x+1 conjecture in a 3x+d
| context, | Experiment. | Math. | 7 (1998), | 145–152. |     |     |     |     |
| -------- | ----------- | ----- | --------- | -------- | --- | --- | --- | --- |
[3] L. Halbeisen and N. Hungerbu¨hler, Optimal bounds for the length of rational
| Collatz | cycles, Acta | Arith. | 78 (1997), | 227–239. |     |     |     |     |
| ------- | ------------ | ------ | ---------- | -------- | --- | --- | --- | --- |
[4] J. C. Lagarias,The 3x+1 problem and its generalizations, Amer. Math. Monthly
| 92 (1985), | 3–23. |     |     |     |     |     |     |     |
| ---------- | ----- | --- | --- | --- | --- | --- | --- | --- |
[5] —, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), 33–53.
[6] R. P. Steiner, A theorem on the Syracuse Problem, in: Proc. 7th Manitoba Conf.
| on Numerical | Mathematics, |     | 1977, | Winnipeg, | 1978, | 553–559. |     |     |
| ------------ | ------------ | --- | ----- | --------- | ----- | -------- | --- | --- |
[7] G.J.Wirsching,TheDynamicalSystemGeneratedbythe3n+1Function,Lecture
| Notes              | in Math. 1681, | Springer, |     | Berlin, 1998. |     |     |     |     |
| ------------------ | -------------- | --------- | --- | ------------- | --- | --- | --- | --- |
| Helblingstr.       | 21             |           |     |               |     |     |     |     |
| D-70565 Stuttgart, | Germany        |           |     |               |     |     |     |     |
E-mail: thomas.brox@daimlerchrysler.com
|     |     |     | Received   | on   | 12.2.1999    |     |     |        |
| --- | --- | --- | ---------- | ---- | ------------ | --- | --- | ------ |
|     |     | and | in revised | form | on 15.9.1999 |     |     | (3554) |
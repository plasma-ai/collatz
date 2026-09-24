3202
yaM
21
]TN.htam[
1v49370.5032:viXra
Remarks on sums of reciprocals of fractional parts
Bence Borda
Graz University of Technology
Steyrergasse 30, 8010 Graz, Austria
Email: borda@math.tugraz.at
Keywords: Diophantine approximation, continued fraction,
small fractional parts, Diophantine sum, metric numbertheory
Mathematics Subject Classification (2020): 11J54, 11J71, 11J83
Abstract
N −1 N −1 −1
The Diophantine sums knαk and n knαk appear in many different areas
n=1 n=1
including the ergodic theory of circle rotations, lattice point counting and random walks, often
P P
in connection with Fourier analytic methods. Beresnevich, Haynes and Velani gave estimates
for these and related sums in terms of the Diophantine approximation properties of α that are
sharp up to a constant factor. In the present paper, we remove the constant factor gap between
the upper and the lower estimates, and thus find the precise asymptotics for a wide class of
irrationals. Ourmethods apply to sums withthe fractionalpartinsteadofthe distance fromthe
nearest integer function, and to sums involving shifts knα+βk as well. We also comment on a
higher dimensional generalizationof these sums.
1 Introduction
The subject of this paper is the asymptotic behavior of the Diophantine sums
N N
1 1
and (1)
knαk nknαk
n=1 n=1
X X
for various irrational α, where k·k denotes the distance from the nearest integer function. These
sums appear in many different fields such as uniform distribution theory [21, 28], multiplicative
Diophantine approximation [4, 13], lattice point counting in polygons [2, 9, 22, 23, 31], dynamical
systems [10, 15, 16, 17] and random walks [6, 7, 8, 33]. We refer to [3, 4] for a comprehensive survey.
The behavior of the more general sum N n−pknαk−q is highly sensitive to the value of the
n=1
exponents p,q ≥ 0 [27]. Sharp estimates in the case p = q = 2 were given in [2], and in the case
P
p = q > 1 in [11]. The case p > q leads to convergent series for certain irrationals [12]. For higher
dimensional generalizations of the sums in (1), see [1, 19, 20, 29].
Hardy and Littlewood [22, 23, 24], Haber and Osgood [21], Kruse [27] and more recently Beres-
nevich, Haynes and Velani [4] gave estimates for the sums in (1) in terms of the Diophantine
approximation properties of α that are sharp up to a constant factor. The main goal of the present
paper is to remove the constant factor gap between the upper and the lower estimates, thereby
establishing the precise asymptotics.
Recall that an irrational α is called badly approximable if inf nknαk > 0. The best known
n∈N
estimates for such an α are1 [4]
N N
1 1 1
N logN ≤ ≪ N logN and (logN)2 ≤ ≤ 33(logN)2+O(logN).
knαk 2 nknαk
n=1 n=1
X X
Our first result improves these.
1Forthe sake of readability, with a slight abuse of notation in all error terms logx:=logmax{e,x}.
1

Theorem 1. Let α be a badly approximable irrational. For any N ≥ 1,
|              | N         |           |         |       |       | N     |       |                 |     |     |
| ------------ | --------- | --------- | ------- | ----- | ----- | ----- | ----- | --------------- | --- | --- |
|              |           | 1         |         |       |       |       | 1     |                 |     |     |
|              |           |           |         |       |       | and   |       | (logN)2+O(logN) |     |     |
|              |           | =         | 2N logN | +O(N) |       |       |       | =               |     |     |
|              | knαk      |           |         |       |       |       | nknαk |                 |     |     |
|              | n=1 X     |           |         |       |       | n=1 X |       |                 |     |     |
| with implied | constants | depending |         | only  | on α. |       |       |                 |     |     |
The only previously known precise asymptotic result (without a constant factor gap between
the upper and the lower estimates) for the sums in (1) appeared in an obscure paper of Erd˝os from
| 1948 [18], | in which | he showed |     | that    |     |     |       |           |             |     |
| ---------- | -------- | --------- | --- | ------- | --- | --- | ----- | --------- | ----------- | --- |
|            | N        |           |     |         |     | N   |       |           |             |     |
|            |          |           | 1   |         |     |     | 1     |           |             |     |
|            |          |           | ∼   | 2N logN |     | and |       | ∼ (logN)2 | for a.e. α. | (2) |
|            |          | knαk      |     |         |     |     | nknαk |           |             |     |
|            | n=1      |           |     |         |     | n=1 |       |           |             |     |
|            | X        |           |     |         |     | X   |       |           |             |     |
knαk≥1/(2N)
This result seems to have escaped the attention of several later authors who subsequently proved
weaker estimates in the metric setting. We learned about (2) from the recent historical survey [3],
and it served as the starting point of our investigations. Our next result improves (2) by finding the
| precise | order of the | error | term. |     |     |     |     |     |     |     |
| ------- | ------------ | ----- | ----- | --- | --- | --- | --- | --- | --- | --- |
Theorem 2. Let c > 0 be an arbitrary constant, and let ϕ be a positive nondecreasing function on
∞
| (0,∞). | If 1/ϕ(k) |     | < ∞, | then for | a.e. | α,  |     |     |     |     |
| ------ | --------- | --- | ---- | -------- | ---- | --- | --- | --- | --- | --- |
k=1
|     | P   |     | N   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
|     |     |     |     | =   | 2N logN | +O(Nϕ(logN)1/2), |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | ---------------- | --- | --- | --- | --- |
knαk
n=1
X
knαk≥c/N
N
1
(logN)2+O(ϕ(logN)+logN
|     |     |     |     | =   |     |     |     | loglogN) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- |
nknαk
n=1
X
∞
with implied constants depending only on c, ϕ and α. If 1/ϕ(k) = ∞, then for a.e. α the sets
k=1
|     |     |     |     | N   |     |     | P   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
|     |     | N   | ∈ N | :   |      | ≥ 2N logN | +Nϕ(logN)1/2 |     | ,   |     |
| --- | --- | --- | --- | --- | ---- | --------- | ------------ | --- | --- | --- |
|     |     | (   |     |     | knαk |           |              |     | )   |     |
n=1
X
knαk≥c/N
N
1
(logN)2+ϕ(logN)
|     |     |     | N   | ∈ N : |     | ≥   |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
nknαk
|     |     |     | (   |     |     |     |     | )   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n=1
X
| have upper | asymptotic | density |     | 1.  |     |     |     |     |     |     |
| ---------- | ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
Recall that the upper asymptotic density of a set A ⊆ N is defined as limsup |A∩[1,N]|/N.
N→∞
| In particular, | for | a.e. α | we have |     |     |     |     |     |     |     |
| -------------- | --- | ------ | ------- | --- | --- | --- | --- | --- | --- | --- |
N
1
+O(N(logN)1/2(loglogN)1/2+ε),
|     |     |     |     | = 2N | logN |     |     |     |     |     |
| --- | --- | --- | --- | ---- | ---- | --- | --- | --- | --- | --- |
knαk
n=1 X
knαk≥c/N
|     |     |     | N   | 1                             |     |     |     |     |     |     |
| --- | --- | --- | --- | ----------------------------- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | = (logN)2+O(logN(loglogN)1+ε) |     |     |     |     |     |     |
nknαk
n=1
X
with any ε > 0, but these fail with ε = 0. Note that the cutoff knαk ≥ c/N in the first sum is
(nlognloglogn)−1
necessary, as for a.e. α we have knαk < for infinitely many n ∈N.
Our main results, Theorems 3 and 4 on the sums in (1) with a general irrational α are presented
in Section 2. We discuss closely related sums involving fractional parts and shifts knα+βk, and
| comment | on a higher | dimensional |     | generalization |     | in Section | 3.  |     |     |     |
| ------- | ----------- | ----------- | --- | -------------- | --- | ---------- | --- | --- | --- | --- |
2

| 2 Main | estimates |     |     |     |     |     |     |     |     |     |     |
| ------ | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
For the rest of the paper, α is an irrational number with continued fraction α = [a ;a ,a ,...]
0 1 2
K
and convergents p /q = [a ;a ,a ,...,a ]. Set s = a . We refer to [26] for a general
|              |     | k         | k   | 0 1        | 2   | k   | K   | k=1 k |     |     |     |
| ------------ | --- | --------- | --- | ---------- | --- | --- | --- | ----- | --- | --- | --- |
| introduction | to  | continued |     | fractions. |     |     |     |       |     |     |     |
P
| 2.1 General |     | irrationals |     |     |     |     |     |     |     |     |     |
| ----------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In this section, we prove our main estimates for the sums in (1) with a general irrational α.
Theorem 3. Let c > 0 be an arbitrary constant. For any K ≥ 0 and q ≤ N < q ,
|     |     |     |     |     |     |     |     |     |     | K K+1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
N
|     |     |     |     |     | 1   |         |     | 1/2      |     |      |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | -------- | --- | ---- | --- |
|     |     |     |     |     | =   | 2N logN | +O  | (a +logs |     | )N . |     |
|     |     |     |     |     |     |         |     | K+1      | K+1 |      |     |
knαk
n =1
|     |     |     | X   |     |     |     | (cid:16) |     |     | (cid:17) |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- | -------- | --- |
knαk≥c/N
| If in addition | 4(ca |     | )1/2q | ≤ N, | then |     |     |     |     |     |     |
| -------------- | ---- | --- | ----- | ---- | ---- | --- | --- | --- | --- | --- | --- |
|                |      | K+1 |       | K    |      |     |     |     |     |     |     |
N
1
|     |     |     |     |     | ≥   | 2N logN | +q  | −O((logs |     | )N). |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | -------- | --- | ---- | --- |
|     |     |     |     |     |     |         | K+1 |          | K+1 |      |     |
knαk
n=1
X
knαk≥c/N
| The implied | constants |          | depend | only | on  | c.  |     |     |     |     |     |
| ----------- | --------- | -------- | ------ | ---- | --- | --- | --- | --- | --- | --- | --- |
| Proof. If   | N ≤       | 4c, then |        |      |     |     |     |     |     |     |     |
N
|     |     |     |     |     |     |     | 1    | N2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- |
|     |     |     |     |     | 0 ≤ |     | ≤    | ≪ 1, |     |     |     |
|     |     |     |     |     |     |     | knαk | c    |     |     |     |
n=1
|                |     |           |         |     |     | knαk≥c/N X |             |         |     |     |     |
| -------------- | --- | --------- | ------- | --- | --- | ---------- | ----------- | ------- | --- | --- | --- |
| and the claims |     | trivially | follow. | We  | may | thus       | assume that | N > 4c. |     |     |     |
∞
Summing the identity knαk−1 = t−21 dt over all 1 ≤ n ≤ N such that knαk ≥ c/N
|     |     |     |     |     | 0   |     | {knαk≤t} |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- |
yields
R
N
|     |     |     |     | 1    |     | ∞ 1 |       |           |      |           |     |
| --- | --- | --- | --- | ---- | --- | --- | ----- | --------- | ---- | --------- | --- |
|     |     |     |     |      | =   | |{1 | ≤ n ≤ | N : c/N ≤ | knαk | ≤ t}| dt. | (3) |
|     |     |     |     | knαk |     | t2  |       |           |      |           |     |
Zc/N
n=1 X
knαk≥c/N
Let R = 1(s +N/q )+c, and note that c/N ≤ R/N ≤1/2. The latter inequality follows from the
K K
8
assumption c < N/4 and the general estimate s ≤ q , which can be easily seen e.g. by induction
|     |     |     |     |     |     |     | K K |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
on K. We will estimate the integral in (3) on the intervals [c/N,R/N], [R/N,1/2] and [1/2,∞)
separately.
| The integral |     | on [1/2,∞) |     | is negligible: |     |       |          |          |     |         |     |
| ------------ | --- | ---------- | --- | -------------- | --- | ----- | -------- | -------- | --- | ------- | --- |
|              |     |            | ∞   |                |     |       |          |          | ∞   |         |     |
|              |     |            | 1   |                |     |       |          |          | N   |         |     |
|              |     |            | |{1 | ≤ n≤           | N   | : c/N | ≤ knαk ≤ | t}| dt ≤ |     | dt= 2N. | (4) |
|              |     |            | t2  |                |     |       |          |          | t2  |         |     |
|              |     | Z1/2       |     |                |     |       |          | Z1/2     |     |         |     |
Consider now the integral on [R/N,1/2]. Let D N (α) denote the discrepancy of the point set {nα},
| 1 ≤ n ≤ | N. That | is, |     |     |     |     |     |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
N
|     |     |     |     | D   | (α) = | sup             | 1 ({nα})−λ(I)N |     | ,        |     |     |
| --- | --- | --- | --- | --- | ----- | --------------- | -------------- | --- | -------- | --- | --- |
|     |     |     |     | N   |       |                 | I              |     |          |     |     |
|     |     |     |     |     |       | I⊆[0,1](cid:12) |                |     | (cid:12) |     |     |
|     |     |     |     |     |       |                 | (cid:12)X n=1  |     | (cid:12) |     |     |
|     |     |     |     |     |       |                 | (cid:12)       |     | (cid:12) |     |     |
where the supremum is over all intervals I ⊆(cid:12)[0,1], and λ is the Leb(cid:12)esgue measure. In particular,
|     |     |     |     |     |     |     | (cid:12) |     | (cid:12) |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | -------- | --- | --- |
c
|{1 ≤ n ≤ N : c/N ≤ knαk ≤ t}| = 2 t− N +O(D (α)) uniformly in t ∈[R/N,1/2].
N
N
|     |     |     |     |     |     | (cid:16) | (cid:17) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | -------- | --- | --- | --- | --- |
3

A classical discrepancy estimate [28, p. 126] states that D (α) ≤ 2(s +N/q )≪ R. Therefore
N K K
1/2 1 1/2 2Nt−2c+O(D (α))
N
|{1 ≤ n ≤ N : c/N ≤ knαk ≤ t}| dt= dt
t2 t2 (5)
ZR/N ZR/N
= 2N logN +O(N logR).
Finally, consider the integral on [c/N,R/N]. We will show that
R/N 1
1/2
|{1 ≤ n ≤ N : knαk ≤ t}| dt ≪ (a +logR)N. (6)
t2 K+1
Zc/N
For any 1 ≤ n < n′ ≤ N we have 1 ≤ n′ −n < q , hence by the best rational approximation
K+1
property of continued fraction convergents, kn′α − nαk ≥ kq αk ≥ 1/(2q ). The pigeonhole
K K+1
principle thus shows that
|{1 ≤ n ≤ N : knαk ≤ t}| ≤ 4q t+1,
K+1
therefore
R/N 1
|{1 ≤ n ≤ N : knαk ≤ t}| dt ≪ q logR. (7)
t2 K+1
Zc/N
The previous formula implies (6) whenever N ≫ q .
K+1
It remains to prove (6) when, say, N < q /4. Let A = {1 ≤ n ≤ N : q | n} and
K+1 K
B = {1 ≤ n ≤ N : q ∤ n}. Consider an element n = jq ∈ A with some integer 1 ≤ j ≤ N/q ,
K K K
and observe that kjq αk ≤ t implies that j ≤ 2q t. In particular,
K K+1
N
|{n∈ A : knαk ≤ t}| ≤ min ,2q t .
K+1
q
(cid:26) K (cid:27)
If N ≤ (q q )1/2, then
K K+1
R/N 1 R/N N/q N2
K 1/2
|{n ∈ A : knαk ≤ t}| dt ≤ dt≤ ≪ a N.
t2 t2 cq K+1
Zc/N Zc/N K
If N > (q q )1/2, then again
K K+1
R/N 1 cN/(qKqK+1) 2q t ∞ N/q
K+1 K
|{n ∈A : knαk ≤ t}| dt≤ dt+ dt
t2 t2 t2
Zc/N Zc/N ZcN/(qKqK+1)
N2
≪ q log +q
K+1 K+1
q q
K K+1
1/2
≪ a N.
K+1
ConsidernowB = {n ∈ B : jq < n < (j+1)q }withsomeinteger 0 ≤ j < ⌈N/q ⌉. Observe
j K K K
that|nα−np /q | ≤ n/(q q ) < 1/q , andthatnp (mod q )attains nonzeroresidueclasses.
K K K K+1 K K K
Therefore the set {nα}, n ∈ B coincides with {ℓ/q : 1 ≤ ℓ ≤ q −1} (or a subset thereof in case
j K K
j = ⌈N/q ⌉−1) up to an error of 1/q .
K K
Since sgn(α − p /q ) = (−1)K, for all n ∈ B with np 6≡ (−1)K−1 (mod q ), we have
K K j K K
knαk ≥ 1/q . The identity q p − q p = (−1)K shows that the unique n ∈ B with
K K K−1 K−1 K j
np ≡ (−1)K−1 (mod q ) is n = jq +q . The assumption N < q /4 ensures that
K K K K−1 K+1
1 N 1 1
k(jq +q )αk = kq αk−jkq αk ≥ − · > .
K K−1 K−1 K
2q q q 4q
K K K+1 K
4

In particular, knαk ≥ 1/(4q ) for all n ∈ B. Since {nα}, n ∈ B is well approximated by (a subset
K j
of) {ℓ/q : 1 ≤ ℓ ≤ q −1}, we have
K K
|{n ∈ B : knαk ≤ t}|≪ q t uniformly in 1/(4q ) ≤ t ≤ 1/2,
j K K
and by summing over 0≤ j < ⌈N/q ⌉,
K
|{n ∈ B : knαk ≤ t}|≪ Nt uniformly in 1/(4q ) ≤ t ≤ 1/2.
K
Therefore
R/N 1 R/N Nt
|{n ∈ B : knαk ≤ t}| dt ≪ dt≪ N logR.
t2 t2
Zc/N Z1/(4qK)
Adding our estimates for n ∈ A and n ∈ B leads to (6). Formulas (3)–(6) yield
N
1
1/2 1/2
= 2N logN +O (a +logR)N = 2N logN +O (a +logs )N ,
knαk K+1 K+1 K+1
n X =1 (cid:16) (cid:17) (cid:16) (cid:17)
knαk≥c/N
as claimed.
Suppose now that 4(ca )1/2q ≤ N, and let us prove the lower bound. We may assume that
K+1 K
a is large in terms of c. In particular, R/N > 8c/N, and formulas (3)–(5) yield
K+1
N 1 8c/N 1
≥ 2N logN + |{1≤ n ≤ N : c/N ≤ knαk ≤ t}| dt−O(N logR).
knαk t2
n=1 Zc/N
X
knαk≥c/N
Let c/N ≤ t ≤ 8c/N. Observe that (q +q )c/N ≤ j ≤ tq implies both c/N ≤ kjq αk ≤ t
K K+1 K+1 K
and j ≤ N/q , the latter by the assumption 4(ca )1/2q ≤ N. Therefore
K K+1 K
|{1 ≤ n ≤ N : c/N ≤ knαk ≤ t}| ≥ tq −(q +q )c/N −1,
K+1 K K+1
and so
8c/N 1 7 N
|{1 ≤ n ≤N : c/N ≤ knαk ≤ t}| dt ≥ (log8)q − (q +q )− ≥ q −O(N).
t2 K+1 8 K K+1 c K+1
Zc/N
Hence
N
1
≥ 2N logN +q −O(N logR)= 2N logN +q −O((logs )N),
K+1 K+1 K+1
knαk
n=1
X
knαk≥c/N
as claimed.
Theorem 4. For any K ≥ 0 and q ≤ N < q ,
K K+1
N 1 π2 1 K+1
= (logN)2+ s +a +O a 1/2 loga +(logs )logN
nknαk 6 K K+1 j2 k k K+1
!
n
X
=1 1≤j
X
≤N/qK
X
k=1
with a universal implied constant.
5

Proof. We estimate the contribution of the terms with knαk < 1/(2n) and knαk ≥ 1/(2n) sepa-
rately.
Let 0 ≤ k ≤ K, and consider the integers q ≤ n < q . If knαk < 1/(2n), then by Legendre’s
k k+1
theorem [26, p. 30] we have q | n. A given multiple n= jq satisfies kjq αk < 1/(2jq ) if and only
k k k k
if j < (2q kq αk)−1/2. Therefore
k k
1 1
= ,
nknαk jq kjq αk
k k
qk≤
X
n<qk+1 1≤j<(2qXkkqkαk)−1/2
knαk<1/(2n)
consequently
N K−1
1 1 1
= +
nknαk jq kjq αk jq kjq αk
k k K K
knαk
n
X
<
=
1
1
/(2n)
X
k=0 1≤j<(2qXkkqkαk)−1/2 1≤j≤min{(2qKkXqKαk)−1/2,N/qK}
K−1 1 π2 1 1
−1/2 −1/2
= +O(a ) + +O(a )
q kq αk 6 k+1 q kq αk  j2 K+1 
X
k=0 k k (cid:18) (cid:19) K K 1≤j
X
≤N/qK
π2 K 1 K+1  
1/2
= a +a +O a .
6 k K+1 j2 k
!
X
k=1 1≤j
X
≤N/qK
X
k=1
(8)
Letting
N
1
T = ,
N
knαk
n=1
X
knαk≥1/(2N)
we have
n n−1
1 1 1 1
1 = −
{knαk≥1/(2n)}
nknαk n kℓαk kℓαk
!
ℓ=1 ℓ=1
X X
kℓαk≥1/(2n) kℓαk≥1/(2n)
n−1
1 1
= T −T −
n n−1
n kℓαk
!
ℓ=1
X
1/(2n)≤kℓαk<1/(2(n−1))
n−1
T −T
= n n−1 +O 1 .
{1/(2n)≤kℓαk<1/(2(n−1))}
n
!
ℓ=1
X
Summation by parts resp. switching the order of summation leads to
N N−1 N−1
1 T T
= n + N +O 1 .
{1/(2N)≤kℓαk<1/(2ℓ)}
nknαk n(n+1) N
!
n=1 n=1 ℓ=1
X X X
knαk≥1/(2n)
As above, Legendre’s theorem shows that 1 ≪ a 1/2 , hence the error term
qk≤ℓ<qk+1 {kℓαk<1/(2ℓ)} k+1
in the previous formula is N−11 ≪ K+1a 1/2 . An application of Theorem 3
ℓ=1 {1/(2N)≤kPℓαk<1/(2ℓ)} k=1 k
P P
6

| with c= | 1/2 gives |     |     |     |     |     |     |     |     |     |     |     |     |     |
| ------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1/2
|     | N−1 |        | T   | N−1 | 2logn |     | K      |        |     | a   | N−1  | logs |     |     |
| --- | --- | ------ | --- | --- | ----- | --- | ------ | ------ | --- | --- | ---- | ---- | --- | --- |
|     |     |        | n   |     |       |     |        |        |     | k+1 |      | K+1  |     |     |
|     |     |        |     | =   |       | +O  |        |        |     | +   |      |      |     |     |
|     |     | n(n+1) |     |     | n+1   |     |       |        |     | n   |      | n    |    |     |
|     | n=1 |        |     | n=1 |       |     | k=0qk≤ | n<qk+1 |     |     | n =1 |      |     |     |
|     | X   |        |     | X   |       |     | X      | X      |     |     | X    |      |     |     |
|     |     |        |     |     |       |     | K+1   |        |     |     |      |      |    |     |
1/2
|     |     |     |     | = (logN)2+O |     |     |     | a loga | +(logs |     | )logN |     | ,   |     |
| --- | --- | --- | --- | ----------- | --- | --- | --- | ------ | ------ | --- | ----- | --- | --- | --- |
|     |     |     |     |             |     |     |     | k      | k      |     | K+1   |     |     |     |
|     |     |     |     |             |     |     |     |        |        |     |       | !   |     |     |
k=1
X
1/2
| and T N | /N ≪ logN |     | +a  | +logs | K+1 | . Therefore |     |     |     |     |     |     |     |     |
| ------- | --------- | --- | --- | ----- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
K+1
|                |             | N    |            | 1   |           |     | K+1 |     |      |        |     |       |     |     |
| -------------- | ----------- | ---- | ---------- | --- | --------- | --- | --- | --- | ---- | ------ | --- | ----- | --- | --- |
|                |             |      |            |     | (logN)2+O |     |     | 1/2 |      |        |     |       |     |     |
|                |             |      |            |     | =         |     |     | a   | loga | +(logs |     | )logN | ,   |     |
|                |             |      | nknαk      |     |           |     |     | k   |      | k      | K+1 |       |     |     |
|                |             |      |            |     |           |     |     |     |      |        |     |       | !   |     |
|                |             | n=1  |            |     |           |     |     | k=1 |      |        |     |       |     |     |
|                | knαk≥1/(2n) | X    |            |     |           |     |     | X   |      |        |     |       |     |     |
| which together |             | with | (8) proves | the | claim.    |     |     |     |      |        |     |       |     |     |
2.2 Corollaries
Theorems 3 and 4 establish the asymptotics of the sums in (1) for a large class of irrational α. For
| instance, | we immediately |     | obtain |     |     |     |     |     |     |     |     |     |     |     |
| --------- | -------------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
N
1
|     |     |     |     |     |     | ∼   | 2N  | logN | if a | = o(k2), |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---- | -------- | --- | --- | --- | --- |
k
knαk
n=1
X
knαk≥c/N
N
1
|     |     |     |     |     |     |     | (logN)2 |     |          | o(k2). |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- | -------- | ------ | --- | --- | --- | --- |
|     |     |     |     |     |     | ∼   |         |     | if s k = |        |     |     |     |     |
nknαk
n=1 X
As a further example, consider Euler’s number e = [2;1,2,1,...,1,2n,1,...]. The convergent de-
nominators grow at the rate logq = (k/3)logk+O(k), and s = K2/9+O(K). Theorems 3 and
|     |     |     |     |     | k   |     |     |     |     | K   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
4 thus give
N
|     |     |     |      | 1   |         |     | N(logN)1/2   |     |     |     |     |     |     |     |
| --- | --- | --- | ---- | --- | ------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |      | =   | 2N logN | +O  |              |     |     | ,   |     |     |     |     |
|     |     |     | knek |     |         |     | (loglogN)1/2 |     |     |     |     |     |     |     |
|     |     |     |      |     |         |     |              |     |     | !   |     |     |     |     |
n=1
knαk≥c/N X
|     |     |     | N   |     |     | π2  |     | (logN)2 |     |     | (logN)3/2 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --------- | --- | --- | --- |
1
|     |     |     |     | =   | (logN)2+ |     | ·   |     | +O  |     |     |     | .   |     |
| --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(loglogN)2
|     |     |     | nknek |     |     |     | 6   |     |     |  (loglogN)1/2 |     |     | !   |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- |
n=1
X
We will need certain basic facts from the metric theory of continued fractions in order to deduce
π2
the a.e. asymptotics from Theorems 3 and 4. Khinchin and L´evy showed that logq k ∼ k for
12log2
a.e. α, whereas Borel and Bernstein proved that given a positive function ϕ, for a.e. α we have
∞
a ≥ ϕ(k) for infinitely many k ∈ N if and only if 1/ϕ(k) = ∞. A theorem of Diamond and
| k      |         |         |      |     |         |           |        | k=1  |     |     |     |     |     |     |
| ------ | ------- | ------- | ---- | --- | ------- | --------- | ------ | ---- | --- | --- | --- | --- | --- | --- |
| Vaaler | [14] on | trimmed | sums | of  | partial | quotients | states | that |     |     |     |     |     |     |
P
K
|     |     |     |     |     | a     | −max |       | a   | 1    |     |      |     |     |     |
| --- | --- | --- | --- | --- | ----- | ---- | ----- | --- | ---- | --- | ---- | --- | --- | --- |
|     |     |     | lim | k=1 | k     |      | 1≤k≤K | k = |      | for | a.e. | α.  |     | (9) |
|     |     |     | K→∞ |     | KlogK |      |       |     | log2 |     |      |     |     |     |
P
We refer to the monograph [25] for the proof of all these results and for more context.
7

Proof of Theorem 2. Assume first that ∞ 1/ϕ(k) < ∞. By the Khinchin–L´evy and Borel–
k=1
Bernstein theorems mentioned above, we have a ≤ ϕ(K/100) ≤ ϕ(logN) for all but finitely
K+1
P
many K, and also logs ≪ logK ≪ loglogN. Theorem 3 thus yields
K+1
N
1
|     |     |     |     |     | = 2N | logN | +O(Nϕ(logN)1/2 |     | +N  | loglogN). |     |
| --- | --- | --- | --- | --- | ---- | ---- | -------------- | --- | --- | --------- | --- |
knαk
n=1
X
knαk≥c/N
Sinceϕisnondecreasingand ∞ 1/ϕ(k) < ∞, wehave k/ϕ(k) → 0. Inparticular, theN loglogN
k=1
error term in the previous formula is negligible compared to Nϕ(logN)1/2, as claimed.
P
|     | By the | Diamond–Vaaler |     | theorem  | (9), |                  |     |     |                |     |          |
| --- | ------ | -------------- | --- | -------- | ---- | ---------------- | --- | --- | -------------- | --- | -------- |
|     | s      | ≪              | max | a +KlogK |      | ≪ ϕ(K/100)+KlogK |     |     | ≪ ϕ(logN)+logN |     | loglogN. |
|     | K+1    |                |     | k        |      |                  |     |     |                |     |          |
1≤k≤K+1
| Theorem |     | 4 thus yields |     |     |     |     |     |     |     |     |     |
| ------- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
N
1
(logN)2+O(ϕ(logN)+logN
|     |     |     |     |     | =   |     |     |     |     | loglogN), |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- |
nknαk
n=1 X
as claimed.
Assumenextthat ∞ 1/ϕ(k) = ∞. Fixasmallε> 0. Thefunctionϕ∗(x) = 4ε−2ϕ(100x)+xis
k=1
also positive and nondecreasing, and satisfies ∞ 1/ϕ∗(k) = ∞. By the Borel–Bernstein theorem,
k=1
P
for a.e. α we have a ≥ ϕ∗(K) ≥ K for infinitely many K. Theorem 3 gives that for infinitely
|     |     |     | K+1 |     |     |     | P   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1/2
| many | K and | any | 4(ca | )1/2q | ≤ N | ≤ ε−1a | q ,   |     |     |     |     |
| ---- | ----- | --- | ---- | ----- | --- | ------ | ----- | --- | --- | --- | --- |
|      |       |     | K+1  |       | K   |        | K+1 K |     |     |     |     |
N
1
|     |     |     |     |     | ≥   | 2N logN | +q K+1 | −O((logs |     | K+1 )N) |     |
| --- | --- | --- | --- | --- | --- | ------- | ------ | -------- | --- | ------- | --- |
knαk
n=1 X
knαk≥c/N
|     |     |     |     |     | ≥   | 2N logN | +εa | 1/2 N | −O(N | loglogN) |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | ----- | ---- | -------- | --- |
K+1
ε
|     |     |     |     |     | ≥   | 2N logN | +   | a 1/2 N |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | ------- | --- | --- | --- |
2 K+1
+Nϕ(logN)1/2.
|                |     |     |       |            | ≥       | 2N logN |            |     |     |     |     |
| -------------- | --- | --- | ----- | ---------- | ------- | ------- | ---------- | --- | --- | --- | --- |
| In particular, |     | the | upper | asymptotic | density |         | of the set |     |     |     |     |
N
1
|     |     |     |     | N ∈ N | :   |      | ≥ 2N | logN | +Nϕ(logN)1/2 |     |     |
| --- | --- | --- | --- | ----- | --- | ---- | ---- | ---- | ------------ | --- | --- |
|     |     |     | (   |       |     | knαk |      |      |              | )   |     |
n=1
X
knαk≥c/N
1−4c1/2ε.
is at least Since ε > 0 was arbitrary, the upper asymptotic density is 1, as claimed.
Similarly, for a.e. α we have a = max a ≥ 2ϕ(100K) + KlogKloglogK for in-
|     |     |     |     |     | K+1 |     | 1≤k≤K+1 | k   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- |
finitely many K. Theorem 4 gives that for infinitely many K and any q ≤ N < q ,
|     |     |     |     |     |     |     |     |     |     | K   | K+1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
N
1
|     |     |     |       | ≥ (logN)2+a |     |     | −O(a 1/2 | loga | +logN | loglogN) |     |
| --- | --- | --- | ----- | ----------- | --- | --- | -------- | ---- | ----- | -------- | --- |
|     |     |     |       |             |     | K+1 |          |      | K+1   |          |     |
|     |     |     | nknαk |             |     |     | K+1      |      |       |          |     |
n=1 X
1
|                |     |     |     | ≥ (logN)2+ |     | a     | ≥ (logN)2+ϕ(logN). |     |     |     |     |
| -------------- | --- | --- | --- | ---------- | --- | ----- | ------------------ | --- | --- | --- | --- |
|                |     |     |     |            |     | 2 K+1 |                    |     |     |     |     |
| In particular, |     | the | set |            |     |       |                    |     |     |     |     |
N
1
|     |     |     |     | N   | ∈ N : |     | ≥ (logN)2+ϕ(logN) |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | ----------------- | --- | --- | --- | --- |
nknαk
|     |     |     |     | (   | n=1 |     |     |     |     | )   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
X
| has | upper | asymptotic | density |     | 1, as claimed. |     |     |     |     |     |     |
| --- | ----- | ---------- | ------- | --- | -------------- | --- | --- | --- | --- | --- | --- |
8

| 2.3 Badly |     | approximable |     |     | irrationals |     |     |     |     |     |     |
| --------- | --- | ------------ | --- | --- | ----------- | --- | --- | --- | --- | --- | --- |
In the special case of a badly approximable α Theorems 3 and 4 yield the value of the sums in (1)
up to an error O(N loglogN) resp. O(logN loglogN). We now show how to modify the proof to
| remove | the factor | loglogN |     | from | the | error terms. |     |     |     |     |     |
| ------ | ---------- | ------- | --- | ---- | --- | ------------ | --- | --- | --- | --- | --- |
Proof of Theorem 1. We have knαk ≥ c/N for all 1 ≤ n ≤ N with a suitably small constant
| 0 < c < | 1/2 depending |     | only | on  | α, hence |     |        |     |        |         |     |
| ------- | ------------- | --- | ---- | --- | -------- | --- | ------ | --- | ------ | ------- | --- |
|         |               |     |      | N   |          | ∞   |        |     |        |         |     |
|         |               |     |      |     | 1        | 1   |        |     |        |         |     |
|         |               |     |      |     | =        |     | |{1 ≤n | ≤ N | : knαk | ≤t}|dt. |     |
t2
knαk
|     |     |     |     | n=1 |     | Zc/N |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
X
| The contribution |     | of  | the integral |     | on [1/2,∞) |            | is negligible: |         |      |         |     |
| ---------------- | --- | --- | ------------ | --- | ---------- | ---------- | -------------- | ------- | ---- | ------- | --- |
|                  |     |     | ∞            | 1   |            |            |                |         | ∞    | N       |     |
|                  |     |     |              | |{1 | ≤ n        | ≤ N : knαk | ≤              | t}|dt ≤ |      | dt= 2N. |     |
|                  |     |     |              | t2  |            |            |                |         |      | t2      |     |
|                  |     |     | Z1/2         |     |            |            |                |         | Z1/2 |         |     |
To estimate the integral on [c/N,1/2], we use the local discrepancy estimates [30, Theorem 2]
K
max (|{1 ≤ n ≤N : {nα} ≤ t}|−tN) = {q t}(a (1−{q t})+{q t}−{q t})+O(1),
|     |     |     |     |     |     |     |     | k   | k+1 | k k+1 | k−1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
1≤N<qK+1
k=1
X
k even
K
min (|{1 ≤ n ≤N : {nα} ≤ t}|−tN) = − {q t}(a (1−{q t})+{q t}−{q t})+O(1)
|     |     |     |     |     |     |     |     | k   | k+1 | k k+1 | k−1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
1≤N<qK+1
X k=1
|     |     |     |     |     |     |     | k odd |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
with universal implied constants, where {·} is the fractional part function. In the special case of a
badly approximable α these estimates immediately show that for all 1 ≤ N < q ,
K+1
|      |       |     |      |            |     | K   |       |        | K    | K               |     |
| ---- | ----- | --- | ---- | ---------- | --- | --- | ----- | ------ | ---- | --------------- | --- |
| ||{1 | ≤ n ≤ | N : | {nα} | ≤ t}|−tN|≪ |     | {q  | t}+1≪ |        | q t+ | 1+1≪ log(tN)+1. |     |
|      |       |     |      |            |     |     | k     |        | k    |                 |     |
|      |       |     |      |            |     | k=1 |       | k=1    |      | k=1             |     |
|      |       |     |      |            |     | X   |       | X      |      | X               |     |
|      |       |     |      |            |     |     |       | qk≤1/t |      | qk>1/t          |     |
k
In the last step we used the fact that q j ≤ 3q k , and that there are ≪ log(B/A)+1 convergent
j=1
denominators q that fall in any given interval [A,B]. Since −α is also badly approximable, we
k
P
can similarly estimate the number of 1 ≤ n ≤ N such that {−nα} ≤ t, that is, {nα} ≥ 1−t. In
particular,
|{1 ≤ n ≤ N : knαk ≤ t}| = 2tN +O(log(tN)+1) uniformly in 0< t ≤ 1/2. (10)
We mention that (10) can also be easily deduced from an explicit formula for the local discrepancy
| due to T. | So´s | [32]. | Hence |     |     |            |     |         |         |        |     |
| --------- | ---- | ----- | ----- | --- | --- | ---------- | --- | ------- | ------- | ------ | --- |
|           |      |       | 1/2   | 1   |     |            |     |         |         |        |     |
|           |      |       |       | |{1 | ≤ n | ≤ N : knαk | ≤   | t}|dt = | 2N logN | +O(N), |     |
t2
Zc/N
and the claim N 1/knαk = 2N logN + O(N) follows. Summation by parts then yields
n=1
| N 1/(nknαk) |     | =   | (logN)2+O(logN), |     |     | as claimed. |     |     |     |     |     |
| ----------- | --- | --- | ---------------- | --- | --- | ----------- | --- | --- | --- | --- | --- |
| n=1         |     | P   |                  |     |     |             |     |     |     |     |     |
P
9

| 3 Related |     | Diophantine     |     |     | sums  |     |     |     |     |     |     |
| --------- | --- | --------------- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
| 3.1 Sums  |     | with fractional |     |     | parts |     |     |     |     |     |     |
Theorems 1, 2, 3, 4 have perfect analogues with the distance from the nearest integer function k·k
| replaced | by the | fractional | part | function |     | {·}. |     |     |     |     |     |
| -------- | ------ | ---------- | ---- | -------- | --- | ---- | --- | --- | --- | --- | --- |
| Theorem  | 5.     |            |      |          |     |      |     |     |     |     |     |
Let c > 0 be an arbitrary constant. For any K ≥ 0 and q K ≤ N < q K+1 ,
N
1
|     |     |        |      |     |        |     | (1       | 1 / | 2     |     |          |
| --- | --- | ------ | ---- | --- | ------ | --- | -------- | --- | ----- | --- | -------- |
|     |     |        |      | =   | N logN | +O  | {K+1odd} | a   | +logs | K+1 | )N .     |
|     |     |        | {nα} |     |        |     |          | K   | + 1   |     |          |
|     |     | n X =1 |      |     |        |     | (cid:16) |     |       |     | (cid:17) |
{nα}≥c/N
)1/2q
| If in addition |     | 4(ca K+1 | K   | ≤ N | and | K +1 | is odd, then |     |     |     |     |
| -------------- | --- | -------- | --- | --- | --- | ---- | ------------ | --- | --- | --- | --- |
N
1
|     |     |     |     |     | ≥   | N logN | +q K+1 | −O((logs | K+1 | )N). |     |
| --- | --- | --- | --- | --- | --- | ------ | ------ | -------- | --- | ---- | --- |
{nα}
n=1 X
{nα}≥c/N
The implied constants depend only on c. Further, for any K ≥ 0 and q ≤ N < q ,
|     |     |       |     |            |     |     |        |          |     | K         | K+1 |
| --- | --- | ----- | --- | ---------- | --- | --- | ------ | -------- | --- | --------- | --- |
|     |     | N     |     |            |     | π2  | K      |          |     |           |     |
|     |     |       | 1   | 1          |     |     |        |          |     |           | 1   |
|     |     |       |     | = (logN)2+ |     |     | a +1   |          | a   |           |     |
|     |     |       |     |            |     |     | k      | {K+1odd} | K+1 |           | j2  |
|     |     | n{nα} |     | 2          |     | 6   |        |          |     |           |     |
|     |     | n =1  |     |            |     |     | k= 1   |          |     | 1≤j ≤N/qK |     |
|     |     | X     |     |            |     |     | X od d |          |     | X         |     |
k
K+1
1/2
|     |     |     |     | +O  |     | a   | loga +(logs |     | )logN |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | ----- | --- | --- |
|     |     |     |     |     |     | k   | k           | K+1 |       |     |     |
|     |     |     |     |     |     |     |             |     |       | !   |     |
k=1
Xodd
k
| with a universal |     | implied | constant. |     |     |     |     |     |     |     |     |
| ---------------- | --- | ------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof.
This is a straightforward modification of the proof of Theorems 3 and 4. The parity condi-
tions follow from the fact that p /q < α < p /q for all k ≥ 0.
|     |      |           |     | 2k   | 2k  |     | 2k+1 2k+1 |     |     |     |     |
| --- | ---- | --------- | --- | ---- | --- | --- | --------- | --- | --- | --- | --- |
| The | same | holds for | the | sums |     |     |           |     |     |     |     |
|     |      |           |     | N    |     |     |           | N   |     |     |     |
|     |      |           |     |      |     | 1   |           |     | 1   |     |     |
and
|     |     |     |     |     | 1−{nα} |     |     | n(1−{nα}) |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --------- | --- | --- | --- |
|     |     |     |     | n=1 |        |     |     | n=1       |     |     |     |
|     |     |     |     | X   |        |     |     | X         |     |     |     |
1−{nα}≥c/N
with “odd” replaced by “even”. Theorem 2 also remains true with knαk replaced either by {nα}/2
or by (1 − {nα})/2. The proof is identical to that of Theorem 2; note that the Borel–Bernstein
theorem holds without any monotonicity assumption on ϕ, so the parity conditions do not cause
any difficulty.
A straightforward modification of the proof of Theorem 1 similarly shows that for any badly
| approximable |       | α,         |      |          |     |            |       |       |                    |     |     |
| ------------ | ----- | ---------- | ---- | -------- | --- | ---------- | ----- | ----- | ------------------ | --- | --- |
|              | N     |            |      |          |     |            | N     |       |                    |     |     |
|              |       | 1          |      |          |     |            |       | 1     | 1                  |     |     |
|              |       | =N         | logN | +O(N)    |     | and        |       |       | = (logN)2+O(logN), |     |     |
|              |       | {nα}       |      |          |     |            |       | n{nα} | 2                  |     |     |
|              | n=1 X |            |      |          |     |            | n=1 X |       |                    |     |     |
| and the      | same  | holds with | {nα} | replaced |     | by 1−{nα}. |       |       |                    |     |     |
10

| 3.2 | Shifted | sums |     |     |     |     |     |     |     |     |     |
| --- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Some of our methods apply to shifted Diophantine sums as well. Here we only focus on the case
of a badly approximable α, for which we find the precise asymptotics. All previously known results
on shifted Diophantine sums have a constant factor gap between the upper and the lower estimates
[4, 5].
Theorem 6. Let α be a badly approximable irrational, and let β ∈ R. For any N ≥ 1,
N
1
|     |     |     |     |     |     | = 2N | logN | +O(N | loglogN) |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ---- | ---- | -------- | --- | --- |
knα+βk
n=1
nX6=n0
with an implied constant depending only on α, where is an integer for
|     |     |     |     |     |     |     |     | n 0 = | n 0 (α,β,N) | ∈ [1,N] |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | ----------- | ------- | --- |
which min knα+βk = kn α+βk. If in addition inf (nloglogn)knα+βk> 0, then
|        | 1≤n≤N   |              |           | 0     |           |            |                  | n∈N     |                  |        |                 |
| ------ | ------- | ------------ | --------- | ----- | --------- | ---------- | ---------------- | ------- | ---------------- | ------ | --------------- |
| N      |         |              |           |       |           |            | N                |         |                  |        |                 |
|        | 1       |              |           |       |           |            |                  | 1       |                  |        |                 |
|        |         | = 2N         | logN      | +O(N  | loglogN), |            |                  |         | = (logN)2+O(logN |        | loglogN)        |
|        | knα+βk  |              |           |       |           |            |                  | nknα+βk |                  |        |                 |
| n=1    |         |              |           |       |           |            | n=1              |         |                  |        |                 |
| X      |         |              |           |       |           |            | X                |         |                  |        |                 |
| with   | implied | constants    | depending |       | only      | on α and   | β.               |         |                  |        |                 |
| Proof. |         |              |           |       | n′        |            | k(nα+β)−(n′α+β)k |         |                  |        |                 |
|        | For     | any integers | 1         | ≤ n < | ≤         | N, we have |                  |         |                  | ≥ 2c/N | with a suitably |
small constant c > 0 depending only on α. In particular, for all 1 ≤ n ≤ N, n 6= n we have
0
knα+βk ≥ c/N. One readily checks that formulas (3), (4), (5) and (7) in the proof of Theorem 3
| remain | true | with an arbitrary |     | shift | β,  | hence |     |     |     |     |     |
| ------ | ---- | ----------------- | --- | ----- | --- | ----- | --- | --- | --- | --- | --- |
N
1
|     |     |     |     |     |     | = 2N | logN | +O(N | loglogN), |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ---- | ---- | --------- | --- | --- |
knα+βk
nX6=n0 n=1
as claimed.
Under the additional assumption inf n∈N (nloglogn)knα+βk >0 the contribution of the n = n 0
termisO(N loglogN),thus N 1/knα+βk = 2N logN+O(N loglogN),asclaimed. Summation
n=1
by parts then yields N 1/(nknα+βk) = (logN)2+O(logN loglogN), as claimed.
n=1
P
anyPbadly
| Similarly, |     | for |     | approximable |     | α and | any β | ∈ R, |     |     |     |
| ---------- | --- | --- | --- | ------------ | --- | ----- | ----- | ---- | --- | --- | --- |
N
1
|     |     |     |     |     |     | = N | logN | +O(N | loglogN) |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ---- | -------- | --- | --- |
{nα+β}
n=1 X 6=n′
n
0
with an implied constant depending only on α, where n′ = n′(α,β,N) ∈ [1,N] is an integer for
|     |     |     |     |     |     |     |     | 0   | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
which min {nα+β} = {n′α+β}. If in addition inf (nloglogn){nα+β} > 0, then
|     | 1≤n≤N  |          |      | 0   |           |     |         | n∈N |                  |     |          |
| --- | ------ | -------- | ---- | --- | --------- | --- | ------- | --- | ---------------- | --- | -------- |
| N   |        |          |      |     |           |     | N       |     |                  |     |          |
|     | 1      |          |      |     |           |     |         | 1   | 1                |     |          |
|     |        | = N logN | +O(N |     | loglogN), |     |         |     | = (logN)2+O(logN |     | loglogN) |
|     | {nα+β} |          |      |     |           |     | n{nα+β} |     | 2                |     |          |
| n=1 |        |          |      |     |           |     | n=1     |     |                  |     |          |
| X   |        |          |      |     |           |     | X       |     |                  |     |          |
with implied constants depending only on α and β. The same holds with {nα + β} replaced by
1−{nα+β}.
11

3.3 A higher dimensional generalization
There are several natural higher dimensional generalizations of the sums in (1), which have been
studied using Fourier analysis [1, 29], geometry of numbers [4] and lattices [19, 20]. In this setting,
a vector α ∈ Rd is called badly approximable if inf knkd ·kn α +···+n α k > 0, where
n∈Zd\{0} ∞ 1 1 d d
knk = max |n |. Here we only comment on a result of Fregoli [19], who showed that for any
∞ 1≤k≤d k
badly approximable vector α ∈ Rd,
1
NdlogN ≪ ≪ NdlogN.
kn α +···+n α k
1 1 d d
n∈[−NX,N]d\{0}
His main result in fact yields the precise asymptotics of the previous sum, in particular giving an
alternative proof of Theorem 1 based on lattices.
Theorem 7. Let α ∈ Rd be a badly approximable vector. For any N ≥ 1,
1
= d2d+1NdlogN +O(Nd),
kn α +···+n α k
1 1 d d
n∈[−NX,N]d\{0}
1
= d22d(logN)2+O(logN)
knkd ·kn α +···+n α k
∞ 1 1 d d
n∈[−NX,N]d\{0}
with implied constants depending only on α.
Proof. The main result [19, Proposition 1.3] states that
|{n ∈ [−N,N]d\{0} : kn α +···+n α k ≤ t}|= 2d+1tNd+O td/(d+1)Nd2/(d+1)
1 1 d d
(cid:16) (cid:17)
uniformly in 0 < t ≤ 1/2. Using this instead of formula (10), the rest of the proof is identical to
that of Theorem 1. Writing
N
1 1 1
= ,
knkd ·kn α +···+n α k ℓd kn α +···+n α k
∞ 1 1 d d 1 1 d d
n∈[−NX,N]d\{0}
X
ℓ=1 kn
X
k∞=ℓ
the second claim follows from summation by parts.
Acknowledgments
The author is supported by the Austrian Science Fund (FWF) project M 3260-N.
References
[1] J. Beck: Probabilistic Diophantine approximation, I. Kronecker sequences. Ann. of Math. 140 (1994), no. 2,
449–502.
[2] J.Beck: ProbabilisticDiophantineApproximation.RandomnessinLatticePointCounting.SpringerMonographs
in Mathematics, Springer, Cham, 2014.
[3] J. Bell: Sums, series, and products in Diophantine approximation. arXiv:2302.05857.
[4] V. Beresnevich, A. Haynesand S.Velani: Sums of reciprocals of fractional parts and multiplicative Diophantine
approximation. Mem. Amer. Math. Soc. 263 (2020), no. 1276.
[5] V. Beresnevich and N. Leong: Sums of reciprocals and the three distance theorem. arXiv:1712.03758.
12

[6] I. Berkes and B. Borda: On the discrepancy of random subsequences of {nα}. ActaArith. 191 (2019), 383–415.
[7] I. Berkes and B. Borda: Random walks on the circle and Diophantine approximation. To appear in J. Lond.
| Math. Soc. | https://doi.org/10.1112/jlms.12749. |     |     |     |
| ---------- | ----------------------------------- | --- | --- | --- |
[8] I. Berkes and M. Weber: On the convergence of Pc f(n x). Mem. Amer. Math. Soc. 201 (2009), no. 943.
|     |     |     | k k |     |
| --- | --- | --- | --- | --- |
[9] B.Borda: Lattice points inalgebraic cross-polytopes andsimplices.DiscreteComput.Geom.60(2018),145–169.
[10] B.Borda: OnthedistributionofSudlerproducts andBirkhoffsumsfortheirrationalrotation.arXiv:2104.06716.
[11] B. Borda: On the theorem of Davenport and generalized Dedekind sums. J. NumberTheory 172 (2017), 1–20.
[12] F. Chamizo and B. Martin: The convergence of certain Diophantine series. J. Number Theory 229 (2021),
179–198.
[13] S. Chow and N. Technau: Littlewood and Duffin–Schaeffer-type problems in Diophantine approximation. To
| appear in | Mem. Amer. Math. | Soc. arXiv:2010.09069. |     |     |
| --------- | ---------------- | ---------------------- | --- | --- |
[14] H. Diamond and J. Vaaler: Estimates for partial sums of continued fraction partial quotients. Pacific J. Math.
| 122 (1986), | 73–82. |     |     |     |
| ----------- | ------ | --- | --- | --- |
[15] D.DolgopyatandB.Fayad: DeviationsofergodicsumsfortoraltranslationsII.Boxes.Publ.Math.Inst.Hautes
E´tudes
| Sci. | 132 (2020), 293–352. |     |     |     |
| ---- | -------------------- | --- | --- | --- |
[16] D.DolgopyatandB.Fayad: Limittheoremsfortoraltranslations.HyperbolicDynamics,FluctuationsandLarge
Deviations 227–277. Proc. Sympos. PureMath. 89. Amer. Math. Soc., Providence, RI,2015.
[17] D. Dolgopyat and O. Sarig: Quenched and annealed temporal limit theorems for circle rotations. Ast´erisque415
(2020), 57–83.
[18] P. Erd˝os: Some remarks on Diophantine approximations. J. Indian Math. Soc. 12 (1948), 67–74.
[19] R. Fregoli: Sums of reciprocals of fractional parts. Int.J. NumberTheory 15 (2019), 789–797.
[20] R. Fregoli: Sums of reciprocals of fractional parts II. With an Appendix by M. Bjo¨rklund, R. Fregoli and A.
| Gorodnik. | arXiv:2304.02566. |     |     |     |
| --------- | ----------------- | --- | --- | --- |
[21] S.Haberand C.Osgood: On the sum Phnαi−t and numerical integration. PacificJ.Math.31 (1969), 383–394.
[22] G.HardyandJ.Littlewood: Someproblemsof Diophantineapproximation: aseries ofcosecants. Bull.Calcutta
| Math. Soc. | 20 (1930), 251–266. |     |     |     |
| ---------- | ------------------- | --- | --- | --- |
[23] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled
| triangle. Proc. | London Math. | Soc. 20 (1921), | 15–36. |     |
| --------------- | ------------ | --------------- | ------ | --- |
[24] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled
| triangle. (Second | memoir.) | Abh.Math. Sem. | Univ.Hamburg1 | (1922), 211–248. |
| ----------------- | -------- | -------------- | ------------- | ---------------- |
[25] M.IosifescuandC.Kraaikamp: MetricalTheoryofContinuedFractions.MathematicsanditsApplications,547.
| Kluwer Academic | Publishers, | Dordrecht,2002. |     |     |
| --------------- | ----------- | --------------- | --- | --- |
[26] A. Khinchin: Continued Fractions. Universityof Chicago Press, Chicago, Ill.-London, 1964.
[27] A. Kruse: Estimates of PN k−shkxi −t. Acta Arith.12 (1966/1967), 229–261.
k=1
[28] L. Kuipers and H. Niederreiter: Uniform Distribution of Sequences. Pure and Applied Mathematics. Wiley-
| Interscience, | New York-London-Sydney,1974. |     |     |     |
| ------------- | ---------------------------- | --- | --- | --- |
[29] T. Lˆeand J. Vaaler: Sums of products of fractional parts. Proc. Lond. Math. Soc. 111 (2015), 561–590.
[30] L. Ro¸cadas and J. Schoißengeier: On the local discrepancy of (nα)-sequences. J. Number Theory 131 (2011),
1492–1497.
[31] M. Skriganov: On integer points in polygons. Ann.Inst.Fourier (Grenoble) 43 (1993), 313–323.
[32] V. T. S´os: On the discrepancy of the sequence {nα}. Topics in number theory (Proc. Colloq., Debrecen, 1974),
pp. 359–367. Colloq. Math. Soc. J´anos Bolyai, Vol. 13, North-Holland,Amsterdam, 1976.
[33] M. Weber: Discrepancy of randomly sampled sequences of reals. Math. Nachr. 271 (2004), 105–110.
13
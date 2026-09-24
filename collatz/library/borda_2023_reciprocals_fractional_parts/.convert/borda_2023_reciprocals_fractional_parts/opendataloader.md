Remarks on sums of reciprocals of fractional parts

arXiv:2305.07394v1 [math.NT] 12 May 2023

Bence Borda

Graz University of Technology Steyrergasse 30, 8010 Graz, Austria Email: borda@math.tugraz.at

Keywords: Diophantine approximation, continued fraction, small fractional parts, Diophantine sum, metric number theory Mathematics Subject Classiﬁcation (2020): 11J54, 11J71, 11J83

Abstract

The Diophantine sums Nn=1 nα −1 and Nn=1 n−1 nα −1 appear in many diﬀerent areas including the ergodic theory of circle rotations, lattice point counting and random walks, often in connection with Fourier analytic methods. Beresnevich, Haynes and Velani gave estimates for these and related sums in terms of the Diophantine approximation properties of α that are sharp up to a constant factor. In the present paper, we remove the constant factor gap between the upper and the lower estimates, and thus ﬁnd the precise asymptotics for a wide class of irrationals. Our methods apply to sums with the fractional part instead of the distance from the nearest integer function, and to sums involving shifts nα + β as well. We also comment on a higher dimensional generalization of these sums.

# 1 Introduction

The subject of this paper is the asymptotic behavior of the Diophantine sums

N

1 nα

n=1

and

N

1 n nα

n=1

(1)

for various irrational α, where · denotes the distance from the nearest integer function. These sums appear in many diﬀerent ﬁelds such as uniform distribution theory [21, 28], multiplicative Diophantine approximation [4, 13], lattice point counting in polygons [2, 9, 22, 23, 31], dynamical systems [10, 15, 16, 17] and random walks [6, 7, 8, 33]. We refer to [3, 4] for a comprehensive survey.

The behavior of the more general sum Nn=1 n−p nα −q is highly sensitive to the value of the exponents p,q ≥ 0 [27]. Sharp estimates in the case p = q = 2 were given in [2], and in the case p = q &gt; 1 in [11]. The case p &gt; q leads to convergent series for certain irrationals [12]. For higher dimensional generalizations of the sums in (1), see [1, 19, 20, 29].

Hardy and Littlewood [22, 23, 24], Haber and Osgood [21], Kruse [27] and more recently Beresnevich, Haynes and Velani [4] gave estimates for the sums in (1) in terms of the Diophantine approximation properties of α that are sharp up to a constant factor. The main goal of the present paper is to remove the constant factor gap between the upper and the lower estimates, thereby establishing the precise asymptotics.

Recall that an irrational α is called badly approximable if infn∈N n nα &gt; 0. The best known estimates for such an α are1 [4]

N log N ≤

N

1 nα

≪ N log N and

n=1

- 1

- 2


(log N)2 ≤

N

1 n nα

≤ 33(log N)2 + O(log N).

n=1

Our ﬁrst result improves these.

1For the sake of readability, with a slight abuse of notation in all error terms log x := log max{e, x}.

- Theorem 1. Let α be a badly approximable irrational. For any N ≥ 1, N

n=1

1 nα

= 2N log N + O(N) and

N

n=1

1 n nα

= (log N)2 + O(log N)

with implied constants depending only on α.

The only previously known precise asymptotic result (without a constant factor gap between the upper and the lower estimates) for the sums in (1) appeared in an obscure paper of Erd˝os from 1948 [18], in which he showed that

N

n=1 nα ≥1/(2N)

1 nα

∼ 2N log N and

N

n=1

1 n nα

∼ (log N)2 for a.e. α. (2)

This result seems to have escaped the attention of several later authors who subsequently proved weaker estimates in the metric setting. We learned about (2) from the recent historical survey [3], and it served as the starting point of our investigations. Our next result improves (2) by ﬁnding the precise order of the error term.

- Theorem 2. Let c &gt; 0 be an arbitrary constant, and let ϕ be a positive nondecreasing function on (0,∞). If ∞k=1 1/ϕ(k) &lt; ∞, then for a.e. α,


N

1 nα

= 2N log N + O(Nϕ(log N)1/2),

n=1 nα ≥c/N

N

1 n nα

= (log N)2 + O(ϕ(log N) + log N log log N)

n=1

with implied constants depending only on c, ϕ and α. If ∞k=1 1/ϕ(k) = ∞, then for a.e. α the sets

N ∈ N :

N

1 nα

≥ 2N log N + Nϕ(log N)1/2 ,

n=1 nα ≥c/N

N ∈ N :

N

1 n nα

≥ (log N)2 + ϕ(log N)

n=1

have upper asymptotic density 1.

Recall that the upper asymptotic density of a set A ⊆ N is deﬁned as limsupN→∞ |A ∩ [1,N]|/N. In particular, for a.e. α we have

N

1 nα

n=1 nα ≥c/N

= 2N log N + O(N(log N)1/2(log log N)1/2+ε),

N

1 n nα

= (log N)2 + O(log N(log log N)1+ε)

n=1

with any ε &gt; 0, but these fail with ε = 0. Note that the cutoﬀ nα ≥ c/N in the ﬁrst sum is necessary, as for a.e. α we have nα &lt; (nlog nlog log n)−1 for inﬁnitely many n ∈ N.

Our main results, Theorems 3 and 4 on the sums in (1) with a general irrational α are presented in Section 2. We discuss closely related sums involving fractional parts and shifts nα + β , and comment on a higher dimensional generalization in Section 3.

# 2 Main estimates

For the rest of the paper, α is an irrational number with continued fraction α = [a0;a1,a2,...] and convergents pk/qk = [a0;a1,a2,... ,ak]. Set sK = Kk=1 ak. We refer to [26] for a general introduction to continued fractions.

- 2.1 General irrationals In this section, we prove our main estimates for the sums in (1) with a general irrational α.


- Theorem 3. Let c &gt; 0 be an arbitrary constant. For any K ≥ 0 and qK ≤ N &lt; qK+1, N


1 nα

= 2N log N + O (a1K/+12 + log sK+1)N .

n=1 nα ≥c/N

If in addition 4(caK+1)1/2qK ≤ N, then

N

1 nα

n=1 nα ≥c/N

≥ 2N log N + qK+1 − O((log sK+1)N).

The implied constants depend only on c. Proof. If N ≤ 4c, then

N

N2 c

1 nα

0 ≤

≤

≪ 1,

n=1 nα ≥c/N

and the claims trivially follow. We may thus assume that N &gt; 4c.

Summing the identity nα −1 = 0 ∞ t−21{ nα ≤t} dt over all 1 ≤ n ≤ N such that nα ≥ c/N yields

N

∞

1 t2

1 nα

=

|{1 ≤ n ≤ N : c/N ≤ nα ≤ t}| dt. (3)

c/N

n=1 nα ≥c/N

Let R = 81(sK +N/qK)+c, and note that c/N ≤ R/N ≤ 1/2. The latter inequality follows from the assumption c &lt; N/4 and the general estimate sK ≤ qK, which can be easily seen e.g. by induction on K. We will estimate the integral in (3) on the intervals [c/N,R/N], [R/N,1/2] and [1/2,∞) separately.

The integral on [1/2,∞) is negligible:

∞

1 t2

|{1 ≤ n ≤ N : c/N ≤ nα ≤ t}| dt ≤

1/2

∞

N t2

dt = 2N. (4)

1/2

Consider now the integral on [R/N,1/2]. Let DN(α) denote the discrepancy of the point set {nα}, 1 ≤ n ≤ N. That is,

N

1I({nα}) − λ(I)N ,

DN(α) = sup

I⊆[0,1]

n=1

where the supremum is over all intervals I ⊆ [0,1], and λ is the Lebesgue measure. In particular,

c N

|{1 ≤ n ≤ N : c/N ≤ nα ≤ t}| = 2 t −

N + O(DN(α)) uniformly in t ∈ [R/N,1/2].

- A classical discrepancy estimate [28, p. 126] states that DN(α) ≤ 2(sK + N/qK) ≪ R. Therefore 1/2

R/N

1 t2

|{1 ≤ n ≤ N : c/N ≤ nα ≤ t}| dt =

1/2

R/N

2Nt − 2c + O(DN(α)) t2

dt

= 2N log N + O(N log R).

(5)

Finally, consider the integral on [c/N,R/N]. We will show that

R/N

c/N

1 t2

|{1 ≤ n ≤ N : nα ≤ t}| dt ≪ (a1K/+12 + log R)N. (6)

For any 1 ≤ n &lt; n′ ≤ N we have 1 ≤ n′ − n &lt; qK+1, hence by the best rational approximation property of continued fraction convergents, n′α − nα ≥ qKα ≥ 1/(2qK+1). The pigeonhole principle thus shows that

|{1 ≤ n ≤ N : nα ≤ t}| ≤ 4qK+1t + 1, therefore

R/N

c/N

1 t2

|{1 ≤ n ≤ N : nα ≤ t}| dt ≪ qK+1 log R. (7)

The previous formula implies (6) whenever N ≫ qK+1. It remains to prove (6) when, say, N &lt; qK+1/4. Let A = {1 ≤ n ≤ N : qK | n} and

- B = {1 ≤ n ≤ N : qK ∤ n}. Consider an element n = jqK ∈ A with some integer 1 ≤ j ≤ N/qK, and observe that jqKα ≤ t implies that j ≤ 2qK+1t. In particular,


|{n ∈ A : nα ≤ t}| ≤ min

If N ≤ (qKqK+1)1/2, then

R/N

c/N

1 t2

|{n ∈ A : nα ≤ t}| dt ≤

R/N

c/N

N qK

,2qK+1t .

N2 cqK

N/qK t2

≪ a1K/+12 N.

dt ≤

If N &gt; (qKqK+1)1/2, then again

R/N

cN/(qKqK+1)

1 t2

2qK+1t t2

|{n ∈ A : nα ≤ t}| dt ≤

dt +

c/N

c/N

N2 qKqK+1

≪ qK+1 log

+ qK+1

≪ a1K/+12 N.

∞

N/qK t2

dt

cN/(qKqK+1)

Consider now Bj = {n ∈ B : jqK &lt; n &lt; (j+1)qK} with some integer 0 ≤ j &lt; ⌈N/qK⌉. Observe that |nα−npK/qK| ≤ n/(qKqK+1) &lt; 1/qK, and that npK (mod qK) attains nonzero residue classes. Therefore the set {nα}, n ∈ Bj coincides with {ℓ/qK : 1 ≤ ℓ ≤ qK − 1} (or a subset thereof in case j = ⌈N/qK⌉ − 1) up to an error of 1/qK.

Since sgn(α − pK/qK) = (−1)K, for all n ∈ Bj with npK  ≡ (−1)K−1 (mod qK), we have nα ≥ 1/qK. The identity qKpK−1 − qK−1pK = (−1)K shows that the unique n ∈ Bj with

npK ≡ (−1)K−1 (mod qK) is n = jqK + qK−1. The assumption N &lt; qK+1/4 ensures that

N qK

1 qK+1

1 4qK

- 1

- 2qK


−

·

&gt;

.

(jqK + qK−1)α = qK−1α − j qKα ≥

In particular, nα ≥ 1/(4qK) for all n ∈ B. Since {nα}, n ∈ Bj is well approximated by (a subset of) {ℓ/qK : 1 ≤ ℓ ≤ qK − 1}, we have

|{n ∈ Bj : nα ≤ t}| ≪ qKt uniformly in 1/(4qK) ≤ t ≤ 1/2, and by summing over 0 ≤ j &lt; ⌈N/qK⌉,

|{n ∈ B : nα ≤ t}| ≪ Nt uniformly in 1/(4qK) ≤ t ≤ 1/2. Therefore

R/N

R/N

1 t2

Nt t2

|{n ∈ B : nα ≤ t}| dt ≪

dt ≪ N log R.

c/N

1/(4qK)

Adding our estimates for n ∈ A and n ∈ B leads to (6). Formulas (3)–(6) yield

N

1 nα

= 2N log N + O (aK1/+12 + log R)N = 2N log N + O (a1K/+12 + log sK+1)N ,

n=1 nα ≥c/N

as claimed.

Suppose now that 4(caK+1)1/2qK ≤ N, and let us prove the lower bound. We may assume that aK+1 is large in terms of c. In particular, R/N &gt; 8c/N, and formulas (3)–(5) yield

N

1 nα

≥ 2N log N +

n=1 nα ≥c/N

8c/N

1 t2

|{1 ≤ n ≤ N : c/N ≤ nα ≤ t}| dt − O(N log R).

c/N

Let c/N ≤ t ≤ 8c/N. Observe that (qK + qK+1)c/N ≤ j ≤ tqK+1 implies both c/N ≤ jqKα ≤ t and j ≤ N/qK, the latter by the assumption 4(caK+1)1/2qK ≤ N. Therefore

|{1 ≤ n ≤ N : c/N ≤ nα ≤ t}| ≥ tqK+1 − (qK + qK+1)c/N − 1, and so

8c/N

1 t2

|{1 ≤ n ≤ N : c/N ≤ nα ≤ t}| dt ≥ (log 8)qK+1 −

c/N

- 7

- 8


N c

(qK + qK+1) −

≥ qK+1 − O(N).

Hence

N

1 nα

≥ 2N log N + qK+1 − O(N log R) = 2N log N + qK+1 − O((log sK+1)N),

n=1 nα ≥c/N

as claimed.

- Theorem 4. For any K ≥ 0 and qK ≤ N &lt; qK+1, N


π2 6

1 n nα

1 j2

= (log N)2 +

sK + aK+1

+ O

n=1

1≤j≤N/qK

K+1

a1k/2 log ak + (log sK+1)log N

k=1

with a universal implied constant.

Proof. We estimate the contribution of the terms with nα &lt; 1/(2n) and nα ≥ 1/(2n) separately.

Let 0 ≤ k ≤ K, and consider the integers qk ≤ n &lt; qk+1. If nα &lt; 1/(2n), then by Legendre’s theorem [26, p. 30] we have qk | n. A given multiple n = jqk satisﬁes jqkα &lt; 1/(2jqk) if and only if j &lt; (2qk qkα )−1/2. Therefore

1 n nα

qk≤n&lt;qk+1 nα &lt;1/(2n)

1 jqk jqkα

=

,

1≤j&lt;(2qk qkα )−1/2

consequently

N

1 n nα

n=1 nα &lt;1/(2n)

K−1

1 jqk jqkα

=

k=0 1≤j&lt;(2qk qkα )−1/2

1 jqK jqKα

+

1≤j≤min{(2qK qKα )−1/2,N/qK}

+ O(a−K1+1/2)

 

K−1

π2 6

1 qk qkα

1 j2

1 qK qKα

+ O(a−k+11/2) +

=



k=0

1≤j≤N/qK

K

K+1

π2 6

1 j2

a1k/2 .

+ O

ak + aK+1

=

k=1

k=1

1≤j≤N/qK

(8) Letting

N

1 nα

TN =

,

n=1 nα ≥1/(2N)

we have

1 n

1 n nα

1{ nα ≥1/(2n)} =

1 n

=

n

1 ℓα

−

ℓ=1 ℓα ≥1/(2n)

n−1

1 ℓα

ℓ=1 ℓα ≥1/(2n)

n−1

1 ℓα

Tn − Tn−1 −

ℓ=1 1/(2n)≤ ℓα &lt;1/(2(n−1))

Tn − Tn−1 n

+ O

=

n−1

1{1/(2n)≤ ℓα &lt;1/(2(n−1))} .

ℓ=1

Summation by parts resp. switching the order of summation leads to

N

1 n nα

=

n=1 nα ≥1/(2n)

N−1

Tn n(n + 1)

+

n=1

TN N

+ O

N−1

1{1/(2N)≤ ℓα &lt;1/(2ℓ)} .

ℓ=1

k≤ℓ&lt;qk+1 1{ ℓα &lt;1/(2ℓ)} ≪ a1k/+12 , hence the error term in the previous formula is ℓ N=1−1 1{1/(2N)≤ ℓα &lt;1/(2ℓ)} ≪ Kk=1+1 a1k/2. An application of Theorem 3

As above, Legendre’s theorem shows that q

with c = 1/2 gives

N−1

Tn n(n + 1)

n=1

+ O 

N−1

2log n n + 1

=

n=1

= (log N)2 + O

 

a1k/+12 n

N−1

K

log sK+1 n

+



n=1

k=0 qk≤n&lt;qk+1

K+1

a1k/2 log ak + (log sK+1)log N ,

k=1

and TN/N ≪ log N + aK1/+12 + log sK+1. Therefore

N

1 n nα

= (log N)2 + O

n=1 nα ≥1/(2n)

K+1

a1k/2 log ak + (log sK+1)log N ,

k=1

which together with (8) proves the claim.

## 2.2 Corollaries

Theorems 3 and 4 establish the asymptotics of the sums in (1) for a large class of irrational α. For instance, we immediately obtain

N

1 nα

∼ 2N log N if ak = o(k2),

n=1 nα ≥c/N

N

1 n nα

∼ (log N)2 if sk = o(k2).

n=1

As a further example, consider Euler’s number e = [2;1,2,1,... ,1,2n,1,...]. The convergent denominators grow at the rate log qk = (k/3)log k + O(k), and sK = K2/9 + O(K). Theorems 3 and 4 thus give

N

1 ne

= 2N log N + O

n=1 nα ≥c/N

N

π2 6

1 n ne

= (log N)2 +

n=1

N(log N)1/2 (log log N)1/2

,

(log N)2 (log log N)2

·

+ O

(log N)3/2 (log log N)1/2

.

We will need certain basic facts from the metric theory of continued fractions in order to deduce

the a.e. asymptotics from Theorems 3 and 4. Khinchin and Le´vy showed that log qk ∼ 12 log 2π2 k for a.e. α, whereas Borel and Bernstein proved that given a positive function ϕ, for a.e. α we have

ak ≥ ϕ(k) for inﬁnitely many k ∈ N if and only if ∞k=1 1/ϕ(k) = ∞. A theorem of Diamond and Vaaler [14] on trimmed sums of partial quotients states that

K k=1 ak − max1≤k≤K ak

=

lim

K log K

K→∞

1 log 2

for a.e. α. (9)

We refer to the monograph [25] for the proof of all these results and for more context.

Proof of Theorem 2. Assume ﬁrst that ∞k=1 1/ϕ(k) &lt; ∞. By the Khinchin–Le´vy and Borel– Bernstein theorems mentioned above, we have aK+1 ≤ ϕ(K/100) ≤ ϕ(log N) for all but ﬁnitely many K, and also log sK+1 ≪ log K ≪ log log N. Theorem 3 thus yields

N

1 nα

n=1 nα ≥c/N

= 2N log N + O(Nϕ(log N)1/2 + N log log N).

Since ϕ is nondecreasing and ∞k=1 1/ϕ(k) &lt; ∞, we have k/ϕ(k) → 0. In particular, the N log log N error term in the previous formula is negligible compared to Nϕ(log N)1/2, as claimed.

By the Diamond–Vaaler theorem (9), sK+1 ≪ max

ak + K log K ≪ ϕ(K/100) + K log K ≪ ϕ(log N) + log N log log N.

1≤k≤K+1

- Theorem 4 thus yields N


1 n nα

n=1

= (log N)2 + O (ϕ(log N) + log N log log N),

as claimed.

Assume next that ∞k=1 1/ϕ(k) = ∞. Fix a small ε &gt; 0. The function ϕ∗(x) = 4ε−2ϕ(100x)+x is also positive and nondecreasing, and satisﬁes ∞k=1 1/ϕ∗(k) = ∞. By the Borel–Bernstein theorem, for a.e. α we have aK+1 ≥ ϕ∗(K) ≥ K for inﬁnitely many K. Theorem 3 gives that for inﬁnitely many K and any 4(caK+1)1/2qK ≤ N ≤ ε−1a1K/+12 qK, N

1 nα

≥ 2N log N + qK+1 − O((log sK+1)N)

n=1 nα ≥c/N

≥ 2N log N + εa1K/+12 N − O(N log log N) ≥ 2N log N +

ε 2

a1K/+12 N

≥ 2N log N + Nϕ(log N)1/2. In particular, the upper asymptotic density of the set

N ∈ N :

N

1 nα

≥ 2N log N + Nϕ(log N)1/2

n=1 nα ≥c/N

is at least 1 − 4c1/2ε. Since ε &gt; 0 was arbitrary, the upper asymptotic density is 1, as claimed.

Similarly, for a.e. α we have aK+1 = max1≤k≤K+1 ak ≥ 2ϕ(100K) + K log K log log K for inﬁnitely many K. Theorem 4 gives that for inﬁnitely many K and any qK ≤ N &lt; qK+1,

N

1 n nα

≥ (log N)2 + aK+1 − O(a1K/+12 log aK+1 + log N log log N)

n=1

- 1

- 2


≥ (log N)2 +

aK+1 ≥ (log N)2 + ϕ(log N). In particular, the set

N

1 n nα

≥ (log N)2 + ϕ(log N)

N ∈ N :

n=1

has upper asymptotic density 1, as claimed.

## 2.3 Badly approximable irrationals

In the special case of a badly approximable α Theorems 3 and 4 yield the value of the sums in (1) up to an error O(N log log N) resp. O(log N log log N). We now show how to modify the proof to remove the factor log log N from the error terms.

Proof of Theorem 1. We have nα ≥ c/N for all 1 ≤ n ≤ N with a suitably small constant

- 0 &lt; c &lt; 1/2 depending only on α, hence


N

1 nα

=

n=1

∞

1 t2

|{1 ≤ n ≤ N : nα ≤ t}|dt.

c/N

The contribution of the integral on [1/2,∞) is negligible:

∞

1 t2

|{1 ≤ n ≤ N : nα ≤ t}|dt ≤

1/2

∞

N t2

dt = 2N.

1/2

To estimate the integral on [c/N,1/2], we use the local discrepancy estimates [30, Theorem 2]

K

max

(|{1 ≤ n ≤ N : {nα} ≤ t}| − tN) =

1≤N&lt;qK+1

k=1 k even

min

(|{1 ≤ n ≤ N : {nα} ≤ t}| − tN) = −

1≤N&lt;qK+1

{qkt}(ak+1(1 − {qkt}) + {qk+1t} − {qk−1t}) + O(1),

K

{qkt}(ak+1(1 − {qkt}) + {qk+1t} − {qk−1t}) + O(1)

k=1 k odd

with universal implied constants, where {·} is the fractional part function. In the special case of a badly approximable α these estimates immediately show that for all 1 ≤ N &lt; qK+1,

||{1 ≤ n ≤ N : {nα} ≤ t}| − tN| ≪

K

K

{qkt} + 1 ≪

k=1 qk≤1/t

k=1

K

1 + 1 ≪ log(tN) + 1.

qkt +

k=1 qk&gt;1/t

In the last step we used the fact that kj=1 qj ≤ 3qk, and that there are ≪ log(B/A)+1 convergent denominators qk that fall in any given interval [A,B]. Since −α is also badly approximable, we can similarly estimate the number of 1 ≤ n ≤ N such that {−nα} ≤ t, that is, {nα} ≥ 1 − t. In particular,

|{1 ≤ n ≤ N : nα ≤ t}| = 2tN + O (log(tN) + 1) uniformly in 0 &lt; t ≤ 1/2. (10)

We mention that (10) can also be easily deduced from an explicit formula for the local discrepancy due to T. So´s [32]. Hence

1/2

1 t2

|{1 ≤ n ≤ N : nα ≤ t}|dt = 2N log N + O(N),

c/N

and the claim Nn=1 1/ nα = 2N log N + O(N) follows. Summation by parts then yields N n=1 1/(n nα ) = (log N)2 + O(log N), as claimed.

# 3 Related Diophantine sums

## 3.1 Sums with fractional parts

Theorems 1, 2, 3, 4 have perfect analogues with the distance from the nearest integer function · replaced by the fractional part function {·}.

- Theorem 5. Let c &gt; 0 be an arbitrary constant. For any K ≥ 0 and qK ≤ N &lt; qK+1, N


1 {nα}

= N log N + O (1{K+1 odd}a1K/+12 + log sK+1)N .

n=1 {nα}≥c/N

If in addition 4(caK+1)1/2qK ≤ N and K + 1 is odd, then

N

1 {nα}

n=1 {nα}≥c/N

≥ N log N + qK+1 − O((log sK+1)N).

The implied constants depend only on c. Further, for any K ≥ 0 and qK ≤ N &lt; qK+1,

K

N

π2 6

1 j2

- 1

- 2


1 n{nα}

(log N)2 +

ak + 1{K+1 odd}aK+1

=

n=1

k=1 k odd

1≤j≤N/qK

K+1

a1k/2 log ak + (log sK+1)log N

+ O

k=1 k odd

with a universal implied constant. Proof. This is a straightforward modiﬁcation of the proof of Theorems 3 and 4. The parity conditions follow from the fact that p2k/q2k &lt; α &lt; p2k+1/q2k+1 for all k ≥ 0.

The same holds for the sums

N

1 1 − {nα}

n=1 1−{nα}≥c/N

and

N

1 n(1 − {nα})

n=1

with “odd” replaced by “even”. Theorem 2 also remains true with nα replaced either by {nα}/2 or by (1 − {nα})/2. The proof is identical to that of Theorem 2; note that the Borel–Bernstein theorem holds without any monotonicity assumption on ϕ, so the parity conditions do not cause any diﬃculty.

A straightforward modiﬁcation of the proof of Theorem 1 similarly shows that for any badly approximable α,

N

1 {nα}

= N log N + O(N) and

n=1

N

n=1

and the same holds with {nα} replaced by 1 − {nα}.

1 n{nα}

- 1

- 2


(log N)2 + O(log N),

=

## 3.2 Shifted sums

Some of our methods apply to shifted Diophantine sums as well. Here we only focus on the case of a badly approximable α, for which we ﬁnd the precise asymptotics. All previously known results on shifted Diophantine sums have a constant factor gap between the upper and the lower estimates [4, 5].

- Theorem 6. Let α be a badly approximable irrational, and let β ∈ R. For any N ≥ 1,


N

1 nα + β

= 2N log N + O(N log log N)

n=1 n =n0

with an implied constant depending only on α, where n0 = n0(α,β,N) ∈ [1,N] is an integer for which min1≤n≤N nα + β = n0α + β . If in addition infn∈N(nlog log n) nα + β &gt; 0, then

N

1 nα + β

= 2N log N + O(N log log N),

n=1

N

1 n nα + β

= (log N)2 + O(log N log log N)

n=1

with implied constants depending only on α and β.

Proof. For any integers 1 ≤ n &lt; n′ ≤ N, we have (nα + β) − (n′α + β) ≥ 2c/N with a suitably small constant c &gt; 0 depending only on α. In particular, for all 1 ≤ n ≤ N, n = n0 we have

nα + β ≥ c/N. One readily checks that formulas (3), (4), (5) and (7) in the proof of Theorem 3 remain true with an arbitrary shift β, hence

N

1 nα + β

= 2N log N + O(N log log N),

n=1 n =n0

as claimed.

Under the additional assumption infn∈N(nlog log n) nα+β &gt; 0 the contribution of the n = n0 term is O(N log log N), thus Nn=1 1/ nα+β = 2N log N +O(N log log N), as claimed. Summation by parts then yields Nn=1 1/(n nα + β ) = (log N)2 + O(log N log log N), as claimed.

Similarly, for any badly approximable α and any β ∈ R,

N

1 {nα + β}

= N log N + O(N log log N)

n=1 n =n′0

with an implied constant depending only on α, where n′0 = n′0(α,β,N) ∈ [1,N] is an integer for which min1≤n≤N{nα + β} = {n′0α + β}. If in addition infn∈N(nlog log n){nα + β} &gt; 0, then

N

1 {nα + β}

= N log N + O(N log log N),

n=1

N

1 n{nα + β}

=

n=1

- 1

- 2


(log N)2 + O(log N log log N)

with implied constants depending only on α and β. The same holds with {nα + β} replaced by

- 1 − {nα + β}.


## 3.3 A higher dimensional generalization

There are several natural higher dimensional generalizations of the sums in (1), which have been studied using Fourier analysis [1, 29], geometry of numbers [4] and lattices [19, 20]. In this setting, a vector α ∈ Rd is called badly approximable if infn∈Zd\{0} n d∞ · n1α1 + ··· + ndαd &gt; 0, where

n ∞ = max1≤k≤d |nk|. Here we only comment on a result of Fregoli [19], who showed that for any badly approximable vector α ∈ Rd,

1 n1α1 + ··· + ndαd

Nd log N ≪

≪ Nd log N.

n∈[−N,N]d\{0}

His main result in fact yields the precise asymptotics of the previous sum, in particular giving an alternative proof of Theorem 1 based on lattices.

- Theorem 7. Let α ∈ Rd be a badly approximable vector. For any N ≥ 1,


1 n1α1 + ··· + ndαd

= d2d+1Nd log N + O(Nd),

n∈[−N,N]d\{0}

1 n d∞ · n1α1 + ··· + ndαd

= d22d(log N)2 + O(log N)

n∈[−N,N]d\{0}

with implied constants depending only on α. Proof. The main result [19, Proposition 1.3] states that

|{n ∈ [−N,N]d\{0} : n1α1 + ··· + ndαd ≤ t}| = 2d+1tNd + O td/(d+1)Nd2/(d+1)

uniformly in 0 &lt; t ≤ 1/2. Using this instead of formula (10), the rest of the proof is identical to that of Theorem 1. Writing

N

1 n d∞ · n1α1 + ··· + ndαd

1 ℓd

=

ℓ=1

n∈[−N,N]d\{0}

1 n1α1 + ··· + ndαd

,

n ∞=ℓ

the second claim follows from summation by parts.

# Acknowledgments

The author is supported by the Austrian Science Fund (FWF) project M 3260-N.

# References

- [1] J. Beck: Probabilistic Diophantine approximation, I. Kronecker sequences. Ann. of Math. 140 (1994), no. 2, 449–502.
- [2] J. Beck: Probabilistic Diophantine Approximation. Randomness in Lattice Point Counting. Springer Monographs in Mathematics, Springer, Cham, 2014.
- [3] J. Bell: Sums, series, and products in Diophantine approximation. arXiv:2302.05857.
- [4] V. Beresnevich, A. Haynes and S. Velani: Sums of reciprocals of fractional parts and multiplicative Diophantine approximation. Mem. Amer. Math. Soc. 263 (2020), no. 1276.
- [5] V. Beresnevich and N. Leong: Sums of reciprocals and the three distance theorem. arXiv:1712.03758.


- [6] I. Berkes and B. Borda: On the discrepancy of random subsequences of {nα}. Acta Arith. 191 (2019), 383–415.
- [7] I. Berkes and B. Borda: Random walks on the circle and Diophantine approximation. To appear in J. Lond. Math. Soc. https://doi.org/10.1112/jlms.12749.
- [8] I. Berkes and M. Weber: On the convergence of ckf(nkx). Mem. Amer. Math. Soc. 201 (2009), no. 943.
- [9] B. Borda: Lattice points in algebraic cross-polytopes and simplices. Discrete Comput. Geom. 60 (2018), 145–169.
- [10] B. Borda: On the distribution of Sudler products and Birkhoﬀ sums for the irrational rotation. arXiv:2104.06716.
- [11] B. Borda: On the theorem of Davenport and generalized Dedekind sums. J. Number Theory 172 (2017), 1–20.
- [12] F. Chamizo and B. Martin: The convergence of certain Diophantine series. J. Number Theory 229 (2021), 179–198.
- [13] S. Chow and N. Technau: Littlewood and Duﬃn–Schaeﬀer-type problems in Diophantine approximation. To appear in Mem. Amer. Math. Soc. arXiv:2010.09069.
- [14] H. Diamond and J. Vaaler: Estimates for partial sums of continued fraction partial quotients. Paciﬁc J. Math. 122 (1986), 73–82.
- [15] D. Dolgopyat and B. Fayad: Deviations of ergodic sums for toral translations II. Boxes. Publ. Math. Inst. Hautes Etudes´ Sci. 132 (2020), 293–352.
- [16] D. Dolgopyat and B. Fayad: Limit theorems for toral translations. Hyperbolic Dynamics, Fluctuations and Large Deviations 227–277. Proc. Sympos. Pure Math. 89. Amer. Math. Soc., Providence, RI, 2015.
- [17] D. Dolgopyat and O. Sarig: Quenched and annealed temporal limit theorems for circle rotations. Aste´risque 415

(2020), 57–83.

- [18] P. Erd˝os: Some remarks on Diophantine approximations. J. Indian Math. Soc. 12 (1948), 67–74.
- [19] R. Fregoli: Sums of reciprocals of fractional parts. Int. J. Number Theory 15 (2019), 789–797.
- [20] R. Fregoli: Sums of reciprocals of fractional parts II. With an Appendix by M. Bjo¨rklund, R. Fregoli and A. Gorodnik. arXiv:2304.02566.
- [21] S. Haber and C. Osgood: On the sum nα −t and numerical integration. Paciﬁc J. Math. 31 (1969), 383–394.
- [22] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: a series of cosecants. Bull. Calcutta Math. Soc. 20 (1930), 251–266.
- [23] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled triangle. Proc. London Math. Soc. 20 (1921), 15–36.
- [24] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled triangle. (Second memoir.) Abh. Math. Sem. Univ. Hamburg 1 (1922), 211–248.
- [25] M. Iosifescu and C. Kraaikamp: Metrical Theory of Continued Fractions. Mathematics and its Applications, 547. Kluwer Academic Publishers, Dordrecht, 2002.
- [26] A. Khinchin: Continued Fractions. University of Chicago Press, Chicago, Ill.-London, 1964.
- [27] A. Kruse: Estimates of Nk=1 k−s kx −t. Acta Arith. 12 (1966/1967), 229–261.
- [28] L. Kuipers and H. Niederreiter: Uniform Distribution of Sequences. Pure and Applied Mathematics. WileyInterscience, New York-London-Sydney, 1974.
- [29] T. Leˆ and J. Vaaler: Sums of products of fractional parts. Proc. Lond. Math. Soc. 111 (2015), 561–590.
- [30] L. Ro¸cadas and J. Schoißengeier: On the local discrepancy of (nα)-sequences. J. Number Theory 131 (2011), 1492–1497.
- [31] M. Skriganov: On integer points in polygons. Ann. Inst. Fourier (Grenoble) 43 (1993), 313–323.
- [32] V. T. S´os: On the discrepancy of the sequence {nα}. Topics in number theory (Proc. Colloq., Debrecen, 1974), pp. 359–367. Colloq. Math. Soc. J´anos Bolyai, Vol. 13, North-Holland, Amsterdam, 1976.
- [33] M. Weber: Discrepancy of randomly sampled sequences of reals. Math. Nachr. 271 (2004), 105–110.



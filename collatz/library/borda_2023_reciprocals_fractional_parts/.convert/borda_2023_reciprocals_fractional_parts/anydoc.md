## Remarks on sums of reciprocals of fractional parts

Bence Borda Graz University of Technology Steyrergasse 30, 8010 Graz, Austria Email: borda@math.tugraz.at

Keywords: Diophantine approximation, continued fraction, small fractional parts, Diophantine sum, metric number theory Mathematics Subject Classification (2020): 11J54, 11J71, 11J83

Abstract ∑N −1 ∑N −1 −1 The Diophantine sums n=1 ‖nα‖ and n=1 n ‖nα‖ appear in many different areas including the ergodic theory of circle rotations, lattice point counting and random walks, often in connection with Fourier analytic methods. Beresnevich, Haynes and Velani gave estimates for these and related sums in terms of the Diophantine approximation properties of α that are sharp up to a constant factor. In the present paper, we remove the constant factor gap between the upper and the lower estimates, and thus find the precise asymptotics for a wide class of irrationals. Our methods apply to sums with the fractional part instead of the distance from the nearest integer function, and to sums involving shifts ‖nα + β‖ as well. We also comment on a higher dimensional generalization of these sums.

## 1 Introduction

The subject of this paper is the asymptotic behavior of the Diophantine sums

∑ N 1 ∑ N 1 and (1) ‖nα‖ n‖nα‖ n=1 n=1

for various irrational α, where ‖ · ‖ denotes the distance from the nearest integer function. These sums appear in many different fields such as uniform distribution theory [21, 28], multiplicative Diophantine approximation [4, 13], lattice point counting in polygons [2, 9, 22, 23, 31], dynamical systems [10, 15, 16, 17] and random walks [6, 7, 8, 33]. We refer to [3, 4] for a comprehensive survey. ∑ N −p −q The behavior of the more general sum n=1 n ‖nα‖ is highly sensitive to the value of the exponents p, q ≥ 0 [27]. Sharp estimates in the case p = q = 2 were given in [2], and in the case p = q > 1 in [11]. The case p > q leads to convergent series for certain irrationals [12]. For higher dimensional generalizations of the sums in (1), see [1, 19, 20, 29].

# arXiv:2305.07394v1 [math.NT] 12 May 2023

Hardy and Littlewood [22, 23, 24], Haber and Osgood [21], Kruse [27] and more recently Beres- nevich, Haynes and Velani [4] gave estimates for the sums in (1) in terms of the Diophantine approximation properties of α that are sharp up to a constant factor. The main goal of the present paper is to remove the constant factor gap between the upper and the lower estimates, thereby establishing the precise asymptotics. Recall that an irrational α is called badly approximable if infn∈Nn‖nα‖ > 0. The best known estimates for such an α are¹ [4]

∑ N 1 1 ∑ N 1 N log N ≤ ≪ N log N and (log N) 2 ≤ ≤ 33(log N) 2 + O(log N). ‖nα‖ 2 n‖nα‖ n=1 n=1

### Our first result improves these.

For the sake of readability, with a slight abuse of notation in all error terms log x := log max{e, x}.

Theorem 1. Let α be a badly approximable irrational. For any N ≥ 1,

∑ N ∑ N = 2N log N + O(N) and = (log N) + O(log N) ‖nα‖ n‖nα‖ n=1 n=1

with implied constants depending only on α.

The only previously known precise asymptotic result (without a constant factor gap between the upper and the lower estimates) for the sums in (1) appeared in an obscure paper of Erd˝os from 1948 [18], in which he showed that

∑ N 1 ∑ N 1 ∼ 2N log N and ∼ (log N) 2 for a.e. α. (2) ‖nα‖ n‖nα‖ n=1 n=1 ‖nα‖≥1/(2N)

This result seems to have escaped the attention of several later authors who subsequently proved weaker estimates in the metric setting. We learned about (2) from the recent historical survey [3], and it served as the starting point of our investigations. Our next result improves (2) by finding the precise order of the error term.

Theorem 2. Let c > 0 be an arbitrary constant, and let ϕ be a positive nondecreasing function on ∑ ∞ (0, ∞). If k=1 1/ϕ(k) < ∞, then for a.e. α,

∑ N 1 = 2N log N + O(N ϕ(log N) 1/2 ), ‖nα‖ n=1 ‖nα‖≥c/N

∑ N 1 = (log N) 2 + O(ϕ(log N) + log N log log N) n‖nα‖ n=1 ∑ ∞ with implied constants depending only on c, ϕ and α. If k=1 1/ϕ(k) = ∞, then for a.e. α the sets { N } ∑ 1 N ∈ N : ≥ 2N log N + N ϕ(log N) 1/2, ‖nα‖ n=1 ‖nα‖≥c/N {} ∑ N 1 N ∈ N : ≥ (log N) 2 + ϕ(log N) n‖nα‖ n=1

### have upper asymptotic density 1.

Recall that the upper asymptotic density of a set A ⊆ N is defined as lim supN →∞|A ∩ [1, N]|/N. In particular, for a.e. α we have

∑ N 1 = 2N log N + O(N (log N) 1/2 (log log N) 1/2+ε ), ‖nα‖ n=1 ‖nα‖≥c/N

∑ N 1 = (log N) 2 + O(log N (log log N) 1+ε ) n‖nα‖ n=1

with any ε > 0, but these fail with ε = 0. Note that the cutoff ‖nα‖ ≥ c/N in the first sum is necessary, as for a.e. α we have ‖nα‖ < (n log n log log n) −1 for infinitely many n ∈ N. Our main results, Theorems 3 and 4 on the sums in (1) with a general irrational α are presented in Section 2. We discuss closely related sums involving fractional parts and shifts ‖nα + β‖, and comment on a higher dimensional generalization in Section 3.

## 2 Main estimates

For the rest of the paper, α is an irrational number with continued fraction α = [a₀; a₁, a₂,.. .] ∑ K and convergents pk/qk= [a₀; a₁, a₂,..., ak]. Set sK= k=1 ak. We refer to [26] for a general introduction to continued fractions.

### 2.1 General irrationals

In this section, we prove our main estimates for the sums in (1) with a general irrational α.

Theorem 3. Let c > 0 be an arbitrary constant. For any K ≥ 0 and qK≤ N < qK+1,

∑ N 1 ( 1/2 ) = 2N log N + O (a K+1 + log sK+1)N. ‖nα‖ n=1 ‖nα‖≥c/N

If in addition 4(caK+1) 1/2 q K≤ N, then

∑ N 1 ≥ 2N log N + qK+1− O((log sK+1)N). ‖nα‖ n=1 ‖nα‖≥c/N

The implied constants depend only on c.

Proof. If N ≤ 4c, then ∑ N 1 N² 0 ≤ ≤ ≪ 1, ‖nα‖ c n=1 ‖nα‖≥c/N

and the claims trivially follow. We may thus assume that ∫ N > 4c. −1 ∞ −2 Summing the identity ‖nα‖ = 0 t 1{‖nα‖≤t}dt over all 1 ≤ n ≤ N such that ‖nα‖ ≥ c/N yields ∑ N 1 ∫ ∞ 1 = 2 |{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| dt. (3) ‖nα‖c/Nt n=1 ‖nα‖≥c/N

Let R = 8 1 (sK+ N/qK) + c, and note that c/N ≤ R/N ≤ 1/2. The latter inequality follows from the assumption c < N/4 and the general estimate sK≤ qK, which can be easily seen e.g. by induction on K. We will estimate the integral in (3) on the intervals [c/N, R/N], [R/N, 1/2] and [1/2, ∞) separately. The integral on [1/2, ∞) is negligible: ∫ ∞ ∫ ∞ 1 N t² |{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| dt ≤ t² dt = 2N. (4) 1/2 1/2

Consider now the integral on [R/N, 1/2]. Let DN (α) denote the discrepancy of the point set {nα}, 1 ≤ n ≤ N. That is, ∣ ∣ ∣∑N∣ ∣ ∣ DN (α) = sup ∣ 1I({nα}) − λ(I)N ∣, I⊆[0,1]∣ n=1 ∣

where the supremum is over all intervals I ⊆ [0, 1], and λ is the Lebesgue measure. In particular, ( c ) |{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| = 2 t − N + O(DN (α)) uniformly in t ∈ [R/N, 1/2]. N

A classical discrepancy estimate [28, p. 126] states that DN (α) ≤ 2(sK+ N/qK) ≪ R. Therefore

∫ 1/2 ∫ 1/2 2N t − 2c + O(DN (α)) t² |{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| dt = t² dt

(5)
R/N R/N = 2N log N + O(N log R).

Finally, consider the integral on [c/N, R/N]. We will show that

∫ R/N 11/2 t² |{1 ≤ n ≤ N : ‖nα‖ ≤ t}| dt ≪ (a K+1 + log R)N. (6) c/N

For any 1 ≤ n < n ′ ≤ N we have 1 ≤ n ′ − n < qK+1, hence by the best rational approximation property of continued fraction convergents, ‖n ′ α − nα‖ ≥ ‖qKα‖ ≥ 1/(2qK+1). The pigeonhole principle thus shows that

|{1 ≤ n ≤ N : ‖nα‖ ≤ t}| ≤ 4qK+1t + 1,

therefore ∫ R/N 1 t² |{1 ≤ n ≤ N : ‖nα‖ ≤ t}| dt ≪ qK+1log R. (7) c/N

The previous formula implies (6) whenever N ≫ qK+1. It remains to prove (6) when, say, N < qK+1/4. Let A = {1 ≤ n ≤ N : qK| n} and B = {1 ≤ n ≤ N : qK∤ n}. Consider an element n = jqK∈ A with some integer 1 ≤ j ≤ N/qK, and observe that ‖jqKα‖ ≤ t implies that j ≤ 2qK+1t. In particular, {} N |{n ∈ A : ‖nα‖ ≤ t}| ≤ min, 2qK+1t. q K

If N ≤ (qKqK+1) 1/2, then

∫ R/N ∫ R/N 2 1 N/qKN1/2 t² |{n ∈ A : ‖nα‖ ≤ t}| dt ≤ t² dt ≤ cqK ≪ a K+1

N.
c/N c/N

If N > (qKqK+1) 1/2, then again

∫ R/N ∫ cN/(qKqK+1) ∫ ∞ 1 2qK+1t N/qK t² |{n ∈ A : ‖nα‖ ≤ t}| dt ≤ t² dt + t² dt c/N c/N cN/(qKqK+1) N² ≪ qK+1log + qK+1 q KqK+1 1/2 ≪ a K+1

N.
Consider now Bj= {n ∈ B : jqK< n < (j + 1)qK} with some integer 0 ≤ j < ⌈N/qK⌉. Observe that |nα − npK/qK| ≤ n/(qKqK+1)<1/qK, and that npK(mod qK) attains nonzero residue classes. Therefore the set {nα}, n ∈ Bjcoincides with {ℓ/qK: 1 ≤ ℓ ≤ qK− 1} (or a subset thereof in case j = ⌈N/qK⌉ − 1) up to an error of 1/qK. Since sgn(α − pK/qK) = (−1) K, for all n ∈ Bjwith npK6≡ (−1) K−1 (mod qK), we have ‖nα‖ ≥ 1/qK. The identity qKpK−1− qK−1pK= (−1) K shows that the unique n ∈ Bjwith npK≡ (−1) K−1 (mod qK) is n = jqK+ qK−1. The assumption N < qK+1/4 ensures that

N ‖(jqK+ qK−1)α‖ = ‖qK−1α‖ − j‖qKα‖ ≥ − · >. 2qKqKqK+14qK

In particular, ‖nα‖ ≥ 1/(4qK) for all n ∈ B. Since {nα}, n ∈ Bjis well approximated by (a subset of) {ℓ/qK: 1 ≤ ℓ ≤ qK− 1}, we have

|{n ∈ Bj: ‖nα‖ ≤ t}| ≪ qKt uniformly in 1/(4qK) ≤ t ≤ 1/2,

and by summing over 0 ≤ j < ⌈N/qK⌉,

|{n ∈ B : ‖nα‖ ≤ t}| ≪ N t uniformly in 1/(4qK) ≤ t ≤ 1/2.

Therefore ∫ ∫ R/N 1 R/N N t t² |{n ∈ B : ‖nα‖ ≤ t}| dt ≪ t² dt ≪ N log R. c/N 1/(4qK)

Adding our estimates for n ∈ A and n ∈ B leads to (6). Formulas (3)–(6) yield

∑ N 1 ( 1/2 ) ( 1/2 ) = 2N log N + O (a K+1 + log R)N = 2N log N + O (a K+1 + log sK+1)N, ‖nα‖ n=1 ‖nα‖≥c/N

as claimed. Suppose now that 4(caK+1) 1/2 q K≤ N, and let us prove the lower bound. We may assume that aK+1is large in terms of c. In particular, R/N > 8c/N, and formulas (3)–(5) yield

∑ N 1 ∫ 8c/N 1 ≥ 2N log N + 2 |{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| dt − O(N log R). ‖nα‖c/Nt n=1 ‖nα‖≥c/N

Let c/N ≤ t ≤ 8c/N. Observe that (qK+ qK+1)c/N ≤ j ≤ tqK+1implies both c/N ≤ ‖jqKα‖ ≤ t and j ≤ N/qK, the latter by the assumption 4(caK+1) 1/2 q K≤ N. Therefore

|{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| ≥ tqK+1− (qK+ qK+1)c/N − 1,

and so ∫ 8c/N 1 7 N t² |{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| dt ≥ (log 8)qK+1− 8 (qK+ qK+1) − c ≥ qK+1− O(N). c/N

Hence

∑ N 1 ≥ 2N log N + qK+1− O(N log R) = 2N log N + qK+1− O((log sK+1)N), ‖nα‖ n=1 ‖nα‖≥c/N

as claimed.

Theorem 4. For any K ≥ 0 and qK≤ N < qK+1,

∑ N 1 π² ∑ 1 K ∑ +1 1/2 ()

= (log N) 2 + s + a + O a log a + (log s) log N K K+1 2 k k K+1 n‖nα‖ 6 j n=1 1≤j≤N/qKk=1

### with a universal implied constant.

Proof. We estimate the contribution of the terms with ‖nα‖ < 1/(2n) and ‖nα‖ ≥ 1/(2n) sepa- rately. Let 0 ≤ k ≤ K, and consider the integers qk≤ n < qk+1. If ‖nα‖ < 1/(2n), then by Legendre’s theorem [26, p. 30] we have qk| n. A given multiple n = jqksatisfies ‖jqkα‖ < 1/(2jqk) if and only if j < (2qk‖qkα‖) −1/2. Therefore

∑ 1 ∑ 1 =, n‖nα‖ −1/2 jq ‖jq α‖

|q ≤n<q|‖q α‖)|k k|
|---|---|---|
|‖nα‖<1/(2n)|||

k k+1 1≤j<(2qk k

consequently

∑ N 1 K ∑ −1 ∑ 1 ∑ 1 = + n‖nα‖ −1/2 jq ‖jq α‖k k −1/2 jqK‖jqKα‖ n=1 k=0 1≤j<(2q k ‖qkα‖) 1≤j≤min{(2qK‖qKα‖),N/qK} ‖nα‖<1/(2n)   K ∑ −1(2) ∑ 1 π−1/21 1−1/2 = + O(a k+1 ) +  2 + O(a K+1 ) q ‖q α‖ k k6 qK‖qKα‖ j k=0 1≤j≤N/qK () 2 ∑K∑K+1∑ π 11/2 = ak+ aK+1 2 + O a k. 6 j k=1 1≤j≤N/qKk=1

(8)
Letting ∑ N 1 TN =, ‖nα‖ n=1 ‖nα‖≥1/(2N)

we have ()

|n|n−1|
|---|---|
|ℓ=1|ℓ=1|
|‖ℓα‖≥1/(2n)|‖ℓα‖≥1/(2n)|
||n−1|
|n n−1|ℓ=1|

∑ ∑ 1 1 1 1 1{‖nα‖≥1/(2n)}= − n‖nα‖ n ‖ℓα‖ ‖ℓα‖

() 1 ∑ 1 = T − T − n ‖ℓα‖ 1/(2n)≤‖ℓα‖<1/(2(n−1)) () n−1 ∑ Tn− Tn−1 = + O 1{1/(2n)≤‖ℓα‖<1/(2(n−1))}. n ℓ=1

Summation by parts resp. switching the order of summation leads to

|N|N −1 n|N −1|
|---|---|---|
|n=1 ‖nα‖≥1/(2n)|n=1|ℓ=1 {1/(2N)≤‖ℓα‖<1/(2ℓ)}|

∑ 1 ∑ T TN ∑ ()

= + + O 1. n‖nα‖ n(n + 1) N

∑1/2 As above, Legendre’s theorem shows that q k ≤ℓ<qk+1 1{‖ℓα‖<1/(2ℓ)}≪ a k+1, hence the error term ∑ N −1 ∑ K+1 1/2 in the previous formula is ℓ=1 1{1/(2N)≤‖ℓα‖<1/(2ℓ)}≪ k=1 a k. An application of Theorem 3

with c = 1/2 gives   N ∑ −1 N ∑ −1 ∑ K ∑ 1/2 N ∑ −1 Tn2 log n ak+1log sK+1 = +O +  n(n + 1) n + 1 n n n=1 n=1 k=0 qk≤n<qk+1n=1 () K

|||K +1|1/2||
|---|---|---|---|---|
|||k=1|k k|K+1|

∑ +1 2 = (log N) + O a log a + (log s) log N,

1/2 and TN /N ≪ log N + a K+1 + log sK+1. Therefore

()

|N|2 K +1 1/2|
|---|---|
|n=1 ‖nα‖≥1/(2n)|k=1 k|

∑ 1 ∑ = (log N) + O a log a + (log s) log N, k K+1 n‖nα‖

which together with (8) proves the claim.

### 2.2 Corollaries

Theorems 3 and 4 establish the asymptotics of the sums in (1) for a large class of irrational α. For instance, we immediately obtain

∑ N 1 ∼ 2N log N if a = o(k ), 2 k ‖nα‖ n=1 ‖nα‖≥c/N

∑ N 1 ∼ (log N) 2 if s = o(k ). 2 k n‖nα‖ n=1

As a further example, consider Euler’s number e = [2; 1, 2, 1,..., 1, 2n, 1,.. .]. The convergent de- nominators grow at the rate log qk= (k/3) log k + O(k), and sK= K²/9 + O(K). Theorems 3 and 4 thus give

∑ N 1 N (log N) 1/2 ()

= 2N log N + O 1/2, ‖ne‖ (log log N) n=1 ‖nα‖≥c/N () ∑ N 1 π² (log N) 2 (log N) 3/2 = (log N) 2 + · + O. n‖ne‖ 6 (log log N) 2 (log log N) 1/2 n=1

We will need certain basic facts from the metric theory of continued fractions in order to deduce π² the a.e. asymptotics from Theorems 3 and 4. Khinchin and L´evy showed that log qk∼ 12 log 2 k for

a.e. α, whereas Borel and Bernstein proved that given a positive function ϕ, for a.e. α we have
∑ ∞ ak≥ ϕ(k) for infinitely many k ∈ N if and only if k=1 1/ϕ(k) = ∞. A theorem of Diamond and Vaaler [14] on trimmed sums of partial quotients states that

∑ K k=1 ak− max1≤k≤Kak1 lim = for a.e. α. (9) K→∞ K log K log 2

We refer to the monograph [25] for the proof of all these results and for more context.

∑ ∞ Proof of Theorem 2. Assume first that k=1 1/ϕ(k) < ∞. By the Khinchin–L´evy and Borel– Bernstein theorems mentioned above, we have aK+1≤ ϕ(K/100) ≤ ϕ(log N) for all but finitely many K, and also log sK+1≪ log K ≪ log log N. Theorem 3 thus yields

∑ N 1 = 2N log N + O(N ϕ(log N) 1/2 + N log log N). ‖nα‖ n=1 ‖nα‖≥c/N ∑ ∞ Since ϕ is nondecreasing and k=1 1/ϕ(k) < ∞, we have k/ϕ(k) → 0. In particular, the N log log N error term in the previous formula is negligible compared to N ϕ(log N) 1/2, as claimed. By the Diamond–Vaaler theorem (9),

sK+1≪ max ak+ K log K ≪ ϕ(K/100) + K log K ≪ ϕ(log N) + log N log log N. 1≤k≤K+1

### Theorem 4 thus yields

∑ N 1 = (log N) 2 + O (ϕ(log N) + log N log log N), n‖nα‖ n=1

as claimed. ∑ ∞ ∗ −2 Assume next that k=1 1/ϕ(k) = ∞. Fix a small ε > 0. The function ϕ (x) = 4ε ϕ(100x)+x is ∑ ∞ ∗ also positive and nondecreasing, and satisfies k=1 1/ϕ (k) = ∞. By the Borel–Bernstein theorem, for a.e. α we have aK+1≥ ϕ ∗ (K ) ≥ K for infinitely many K. Theorem 3 gives that for infinitely 1/2 −1 1/2 many K and any 4(caK+1) qK≤ N ≤ ε a K+1 q K,

∑ N 1 ≥ 2N log N + qK+1− O((log sK+1)N) ‖nα‖ n=1 ‖nα‖≥c/N 1/2 ≥ 2N log N + εa K+1 N − O(N log log N) ε1/2 ≥ 2N log N + a K+1 N 2 ≥ 2N log N + N ϕ(log N) 1/2.

In particular, the upper asymptotic density of the set {} ∑ N 1 N ∈ N : ≥ 2N log N + N ϕ(log N) 1/2 ‖nα‖ n=1 ‖nα‖≥c/N

is at least 1 − 4c 1/2 ε. Since ε > 0 was arbitrary, the upper asymptotic density is 1, as claimed. Similarly, for a.e. α we have aK+1= max1≤k≤K+1ak≥ 2ϕ(100K) + K log K log log K for in- finitely many K. Theorem 4 gives that for infinitely many K and any qK≤ N < qK+1,

∑ N 11/2 ≥ (log N) 2 + a − O(a log a + log N log log N) K+1 K+1 K+1 n ‖nα‖ n=1 212 ≥ (log N) + aK+1≥ (log N) + ϕ(log N). 2

In particular, the set {} ∑ N 1 N ∈ N : ≥ (log N) 2 + ϕ(log N) n‖nα‖ n=1 has upper asymptotic density 1, as claimed.

### 2.3 Badly approximable irrationals

In the special case of a badly approximable α Theorems 3 and 4 yield the value of the sums in (1) up to an error O(N log log N) resp. O(log N log log N). We now show how to modify the proof to remove the factor log log N from the error terms.

Proof of Theorem 1. We have ‖nα‖ ≥ c/N for all 1 ≤ n ≤ N with a suitably small constant 0 < c < 1/2 depending only on α, hence

∑ N 1 ∫ ∞ 1 = 2 |{1 ≤ n ≤ N : ‖nα‖ ≤ t}| dt. ‖nα‖c/Nt n=1

The contribution of the integral on [1/2, ∞) is negligible: ∫ ∞ ∫ ∞ 1 N t² |{1 ≤ n ≤ N : ‖nα‖ ≤ t}| dt ≤ t² dt = 2N. 1/2 1/2

To estimate the integral on [c/N, 1/2], we use the local discrepancy estimates [30, Theorem 2]

∑ K max (|{1 ≤ n ≤ N : {nα} ≤ t}| − tN) = {qkt} (ak+1(1 − {qkt}) + {qk+1t} − {qk−1t}) + O(1), 1≤N <qK+1 k=1 k even ∑ K min (|{1 ≤ n ≤ N : {nα} ≤ t}| − tN) = − {qkt} (ak+1(1 − {qkt}) + {qk+1t} − {qk−1t}) + O(1) 1≤N <qK+1 k=1 k odd

with universal implied constants, where {·} is the fractional part function. In the special case of a badly approximable α these estimates immediately show that for all 1 ≤ N < qK+1,

∑ K ∑ K ∑ K ||{1 ≤ n ≤ N : {nα} ≤ t}| − tN | ≪ {qkt} + 1 ≪ qkt + 1 + 1 ≪ log(tN) + 1. k=1 k=1 k=1 q k ≤1/t qk>1/t

∑ k In the last step we used the fact that j=1 q j≤ 3qk, and that there are ≪ log(B/A) + 1 convergent denominators qkthat fall in any given interval [A, B]. Since −α is also badly approximable, we can similarly estimate the number of 1 ≤ n ≤ N such that {−nα} ≤ t, that is, {nα} ≥ 1 − t. In particular,

|{1 ≤ n ≤ N : ‖nα‖ ≤ t}| = 2tN + O (log(tN) + 1) uniformly in 0 < t ≤ 1/2. (10)

We mention that (10) can also be easily deduced from an explicit formula for the local discrepancy due to T. S´os [32]. Hence

∫ 1/2 1 t² |{1 ≤ n ≤ N : ‖nα‖ ≤ t}| dt = 2N log N + O(N), c/N ∑ N and the claim n=1 1/‖nα‖ = 2N log N + O(N) follows. Summation by parts then yields ∑ N 2 n=1 1/(n‖nα‖) = (log N) + O(log N), as claimed.

## 3 Related Diophantine sums

### 3.1 Sums with fractional parts

Theorems 1, 2, 3, 4 have perfect analogues with the distance from the nearest integer function ‖ · ‖ replaced by the fractional part function {·}.

Theorem 5. Let c > 0 be an arbitrary constant. For any K ≥ 0 and qK≤ N < qK+1,

∑ N 1 ( 1/2 ) = N log N + O (1{K+1 odd}a K+1 + log sK+1)N. {nα} n=1 {nα}≥c/N

If in addition 4(caK+1) 1/2 q K≤ N and K + 1 is odd, then

∑ N 1 ≥ N log N + qK+1− O((log sK+1)N). {nα} n=1 {nα}≥c/N

The implied constants depend only on c. Further, for any K ≥ 0 and qK≤ N < qK+1,

∑ N 1 1 π² ∑ K ∑ 1 = (log N) 2 + a + 1 a k {K+1 odd} K+1 2 n{nα} 2 6 j n=1 k=1 1≤j≤N/qK k odd ( K+1 ) ∑ 1/2 + O a k log ak+ (log sK+1) log N k=1 k odd

### with a universal implied constant.

Proof. This is a straightforward modification of the proof of Theorems 3 and 4. The parity condi- tions follow from the fact that p2k/q2k< α < p2k+1/q2k+1for all k ≥ 0.

### The same holds for the sums

∑ N 1 ∑ N 1 and 1 − {nα} n(1 − {nα}) n=1 n=1 1−{nα}≥c/N

with “odd” replaced by “even”. Theorem 2 also remains true with ‖nα‖ replaced either by {nα}/2 or by (1 − {nα})/2. The proof is identical to that of Theorem 2; note that the Borel–Bernstein theorem holds without any monotonicity assumption on ϕ, so the parity conditions do not cause any difficulty. A straightforward modification of the proof of Theorem 1 similarly shows that for any badly approximable α,

∑ N 1 ∑ N 1 1 = N log N + O(N) and = (log N) 2 + O(log N), {nα} n{nα} 2 n=1 n=1

and the same holds with {nα} replaced by 1 − {nα}.

### 3.2 Shifted sums

Some of our methods apply to shifted Diophantine sums as well. Here we only focus on the case of a badly approximable α, for which we find the precise asymptotics. All previously known results on shifted Diophantine sums have a constant factor gap between the upper and the lower estimates [4, 5].

Theorem 6. Let α be a badly approximable irrational, and let β ∈ R. For any N ≥ 1,

∑ N 1 = 2N log N + O(N log log N) ‖nα + β‖ n=1 n6=n₀

with an implied constant depending only on α, where n₀ = n₀(α, β, N) ∈ [1, N] is an integer for which min1≤n≤N‖nα + β‖ = ‖n₀α + β‖. If in addition infn∈N(n log log n)‖nα + β‖ > 0, then

∑ N 1 ∑ N 1 = 2N log N + O(N log log N), = (log N) 2 + O(log N log log N) ‖nα + β‖ n‖nα + β‖ n=1 n=1

with implied constants depending only on α and β.

Proof. For any integers 1 ≤ n < n ′ ≤ N, we have ‖(nα + β) − (n ′ α + β)‖ ≥ 2c/N with a suitably small constant c > 0 depending only on α. In particular, for all 1 ≤ n ≤ N, n 6= n₀ we have ‖nα + β‖ ≥ c/N. One readily checks that formulas (3), (4), (5) and (7) in the proof of Theorem 3 remain true with an arbitrary shift β, hence

∑ N 1 = 2N log N + O(N log log N), ‖nα + β‖ n=1 n6=n₀

as claimed. Under the additional assumption infn∈N(n log log n)‖nα + β‖ > 0 the contribution of the n = n₀ ∑ N term is O(N log log N), thus n=1 1/‖nα+β‖ = 2N log N +O(N log log N), as claimed. Summation ∑ N 2 by parts then yields n=1 1/(n‖nα + β‖) = (log N) + O(log N log log N), as claimed.

Similarly, for any badly approximable α and any β ∈ R,

∑ N 1 = N log N + O(N log log N) {nα + β} n=1 ′ n6=n₀

with an implied constant depending only on α, where n ′0 = n ′0 (α, β, N) ∈ [1, N] is an integer for which min1≤n≤N{nα + β} = {n ′0 α + β}. If in addition infn∈N(n log log n){nα + β} > 0, then

∑ N 1 ∑ N 1 1 = N log N + O(N log log N), = (log N) 2 + O(log N log log N) {nα + β} n{nα + β} 2 n=1 n=1

with implied constants depending only on α and β. The same holds with {nα + β} replaced by 1 − {nα + β}.

### 3.3 A higher dimensional generalization

There are several natural higher dimensional generalizations of the sums in (1), which have been studied using Fourier analysis [1, 29], geometry of numbers [4] and lattices [19, 20]. In this setting, a vector α ∈ R d is called badly approximable if infn∈Zd\{0}‖n‖ d ∞· ‖n₁α₁ + · · · + ndαd‖ > 0, where ‖n‖∞= max1≤k≤d|nk|. Here we only comment on a result of Fregoli [19], who showed that for any badly approximable vector α ∈ R d,

∑ 1 N d log N ≪ ≪ N d log N. d ‖n₁α₁ + · · · + n α ‖d d n∈[−N,N] \{0}

His main result in fact yields the precise asymptotics of the previous sum, in particular giving an alternative proof of Theorem 1 based on lattices.

Theorem 7. Let α ∈ R d be a badly approximable vector. For any N ≥ 1,

∑ 1 = d2 d+1 N d log N + O(N d ), d ‖n₁α₁ + · · · + n α ‖d d n∈[−N,N] \{0} ∑ 1 d = d²2 d (log N) 2 + O(log N) d ‖n‖∞· ‖n₁α₁ + · · · + ndαd‖ n∈[−N,N] \{0}

with implied constants depending only on α.

Proof. The main result [19, Proposition 1.3] states that ( 2 ) |{n ∈ [−N, N] d \{0} : ‖n₁α₁ + · · · + ndαd‖ ≤ t}| = 2 d+1 tN d + O t d/(d+1) N d /(d+1)

uniformly in 0 < t ≤ 1/2. Using this instead of formula (10), the rest of the proof is identical to that of Theorem 1. Writing

|N|||
|---|---|---|
|d d ℓ=1|d ‖n‖ =ℓ|d d|

∑ 1 ∑ 1 ∑ 1 d =, d ‖n‖∞· ‖n₁α₁ + · · · + n α ‖ ℓ ‖n₁α₁ + · · · + n α ‖ n∈[−N,N] \{0} ∞

the second claim follows from summation by parts.

## Acknowledgments

The author is supported by the Austrian Science Fund (FWF) project M 3260-N.

## References

[1] J. Beck: Probabilistic Diophantine approximation, I. Kronecker sequences. Ann. of Math. 140 (1994), no. 2, 449–502.

[2] J. Beck: Probabilistic Diophantine Approximation. Randomness in Lattice Point Counting. Springer Monographs in Mathematics, Springer, Cham, 2014.

[3] J. Bell: Sums, series, and products in Diophantine approximation. arXiv:2302.05857.

[4] V. Beresnevich, A. Haynes and S. Velani: Sums of reciprocals of fractional parts and multiplicative Diophantine approximation. Mem. Amer. Math. Soc. 263 (2020), no. 1276.

[5] V. Beresnevich and N. Leong: Sums of reciprocals and the three distance theorem. arXiv:1712.03758.

[6] I. Berkes and B. Borda: On the discrepancy of random subsequences of {nα}. Acta Arith. 191 (2019), 383–415.

[7] I. Berkes and B. Borda: Random walks on the circle and Diophantine approximation. To appear in J. Lond. Math. Soc. https://doi.org/10.1112/jlms.12749. ∑ [8] I. Berkes and M. Weber: On the convergence of ckf (nkx). Mem. Amer. Math. Soc. 201 (2009), no. 943.

[9] B. Borda: Lattice points in algebraic cross-polytopes and simplices. Discrete Comput. Geom. 60 (2018), 145–169.

[10] B. Borda: On the distribution of Sudler products and Birkhoff sums for the irrational rotation. arXiv:2104.06716.

[11] B. Borda: On the theorem of Davenport and generalized Dedekind sums. J. Number Theory 172 (2017), 1–20.

[12] F. Chamizo and B. Martin: The convergence of certain Diophantine series. J. Number Theory 229 (2021), 179–198.

[13] S. Chow and N. Technau: Littlewood and Duffin–Schaeffer-type problems in Diophantine approximation. To appear in Mem. Amer. Math. Soc. arXiv:2010.09069.

[14] H. Diamond and J. Vaaler: Estimates for partial sums of continued fraction partial quotients. Pacific J. Math. 122 (1986), 73–82.

[15] D. Dolgopyat and B. Fayad: Deviations of ergodic sums for toral translations II. Boxes. Publ. Math. Inst. Hautes Etudes Sci. 132 (2020), 293–352. ´

[16] D. Dolgopyat and B. Fayad: Limit theorems for toral translations. Hyperbolic Dynamics, Fluctuations and Large Deviations 227–277. Proc. Sympos. Pure Math. 89. Amer. Math. Soc., Providence, RI, 2015.

[17] D. Dolgopyat and O. Sarig: Quenched and annealed temporal limit theorems for circle rotations. Ast´erisque 415 (2020), 57–83.

[18] P. Erd˝os: Some remarks on Diophantine approximations. J. Indian Math. Soc. 12 (1948), 67–74.

[19] R. Fregoli: Sums of reciprocals of fractional parts. Int. J. Number Theory 15 (2019), 789–797.

[20] R. Fregoli: Sums of reciprocals of fractional parts II. With an Appendix by M. Bj¨orklund, R. Fregoli and A. Gorodnik. arXiv:2304.02566. ∑ −t [21] S. Haber and C. Osgood: On the sum 〈nα〉 and numerical integration. Pacific J. Math. 31 (1969), 383–394.

[22] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: a series of cosecants. Bull. Calcutta Math. Soc. 20 (1930), 251–266.

[23] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled triangle. Proc. London Math. Soc. 20 (1921), 15–36.

[24] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled triangle. (Second memoir.) Abh. Math. Sem. Univ. Hamburg 1 (1922), 211–248.

[25] M. Iosifescu and C. Kraaikamp: Metrical Theory of Continued Fractions. Mathematics and its Applications, 547. Kluwer Academic Publishers, Dordrecht, 2002.

[26] A. Khinchin: Continued Fractions. University of Chicago Press, Chicago, Ill.-London, 1964. ∑N −s −t [27] A. Kruse: Estimates ofk=1k 〈kx〉. Acta Arith. 12 (1966/1967), 229–261.

[28] L. Kuipers and H. Niederreiter: Uniform Distribution of Sequences. Pure and Applied Mathematics. Wiley- Interscience, New York-London-Sydney, 1974.

[29] T. Lˆe and J. Vaaler: Sums of products of fractional parts. Proc. Lond. Math. Soc. 111 (2015), 561–590.

[30] L. Ro¸cadas and J. Schoißengeier: On the local discrepancy of (nα)-sequences. J. Number Theory 131 (2011), 1492–1497.

[31] M. Skriganov: On integer points in polygons. Ann. Inst. Fourier (Grenoble) 43 (1993), 313–323.

[32] V. T. S´os: On the discrepancy of the sequence {nα}. Topics in number theory (Proc. Colloq., Debrecen, 1974), pp. 359–367. Colloq. Math. Soc. J´anos Bolyai, Vol. 13, North-Holland, Amsterdam, 1976.

[33] M. Weber: Discrepancy of randomly sampled sequences of reals. Math. Nachr. 271 (2004), 105–110.

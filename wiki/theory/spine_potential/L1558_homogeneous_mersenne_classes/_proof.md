---
name: theory/spine_potential/L1558_homogeneous_mersenne_classes/_proof
desc: Cycle padding gives the exact homogeneous-join invariant; a distinct-prefix carry bound gives an explicit all-length finite anchor cutoff.
tags: []
sources: []
created: 2026-10-27T10:25:00Z
updated: 2026-10-27T10:25:00Z
---

# theory/spine_potential/L1558_homogeneous_mersenne_classes/_proof

***

## The homogeneous clock invariant

Let \(w,v\) join \(n_D,n_E\), with respective lengths \(t,s\) and
odd counts \(p,q\). The required clock ratio is
\[
 \frac{A_v}{A_w}=3^{q-p}2^{t-s}=2^{D-E}.
\]
Unique factorization implies \(p=q\), \(t-s=D-E\).
Append the same continuation from the common state to 1. If the
common state is already beyond a first visit to 1, include any remaining
step of its \(1,2\) cycle. Every visit to 1 from \(n_D\) has length and
odd count \((t_D+2a,P_D+a)\), \(a\geq0\), and similarly for \(E\).
The preceding equalities give \(I_D=I_E\).

Conversely, if \(I_D=I_E\), append sufficiently many full \(1,2\) cycles
to the two first visits to 1 to equalize their odd counts. Their length
difference is then \(D-E\), so the common endpoint 1 has the required
clock ratio. This proves the equivalence at all word lengths.

## The explicit premise and the cutoff

Take a convergent \(n_D\), \(D\geq2\). Its prefix through the first 1 is
pairwise distinct: an earlier repetition would be periodic before
hitting 1. Let \(A_t=3^{P_t}/2^t\), \(H_t=T^t(n_D)/A_t\).
The logarithmic carry consequence of
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
with minimum \(M=1\) gives
\[
 H_{t_D}\leq n_D\exp(K/3),\qquad
 K=\frac8{1-2^{-1/40}}<480.
\]
The last numerical inequality is equivalent to
\(2\cdot59^{40}>60^{40}\), checked as an exact integer inequality.
It is not an extra asymptotic premise.

Since \(T^{t_D}(n_D)=1\),
\[
 t_D=P_D\log_2 3+\log_2 H_{t_D}.
\]
The first \(D\) steps are odd and precede the first 1, so \(P_D\geq D\).
Also \(3^5<2^8\), and \(e^{160}<2^{240}\).
For the latter, the exponential series gives
\(e\leq 5/2+(1/6)\sum_{j\geq0}4^{-j}=49/18<11/4\),
whose square is below 8. Hence
\[
\begin{aligned}
 I_D
 &=t_D-2P_D-D\\
 &<240-(2-\log_2 3)P_D\\
 &<240-\frac25D.                              \tag{1}
\end{aligned}
\]
The case \(D=1\) is the already terminal source and is handled separately.

Fix a known convergent \(n_E\). A common future from any \(n_D\) to it
would itself prove convergence of \(n_D\). Apply the invariant and (1):
\[
 D<600-\frac52 I_E.                            \tag{2}
\]
No global convergence assumption was made. Thus a finite list of
convergent anchors has a finite union of homogeneous classes, even when
arbitrarily long words or arbitrarily many homogeneous intermediate
joins are allowed: \(I\) remains unchanged at every join.

The seven displayed thresholds are respectively
\(602.5,605,640,615,645,767.5,920\).
The retained exact program traces every Mersenne exponent from 1 through
1024, requires completion in its declared finite limit, computes
\(t_D,P_D,I_D\), and extracts equality with each anchor value.
It reproduces the table and covers every integer below every threshold.
Equation (2) excludes all other exponents. The all-length assertion is
therefore conditional on L6000, not merely a finite census.

## Unbounded classes and cofactor extensions

If every Mersenne converges, (1) makes \(I_D\) unbounded below; infinitely
many exponents have a value different from every earlier one. The finite
test through 1024 has 35 strict record minima, last at \(D=997\) with
\(t_D=9117\), \(P_D=5123\), \(I_D=-2126\). This tests the formulas,
not the universal convergence hypothesis.

One natural cofactor extension still reduces to the same class.
A centre-preserving donor \(m=2^{D-c}3^e-1\), \(D-c\geq0,e\geq0\),
has height ratio \(2^{-c}3^{9e}\). Strict payment forces \(c>e\).
The earlier positive Mersenne \(2^{D-c+e}-1\) reaches \(m\) by \(e\)
literal odd steps. The combined relative clock is \(2^{c-e}\), and its
exponent is less than \(D\). It therefore has the same \(I\), whenever
the original source converges. The case \(D-c+e=0\) would give donor
zero and is inadmissible. This does not classify arbitrary odd cofactors
or centre-changing mixed words.

The reciprocal premise is specific to distinct plus-three prefixes.
It is not invoked on repeated cycles or for the five map. The elementary
height consumer in L1556 remains independent of this premise.

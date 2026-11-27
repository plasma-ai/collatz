---
name: theory/models_computation/L11902_register_source_charges/_proof
desc: "Exact native divisibility, autocorrelation positivity and dilation dominance without changing the original endpoint."
tags: []
sources: []
created: 2026-10-30T04:59:36Z
updated: 2026-10-30T04:59:36Z
---

# theory/models_computation/L11902_register_source_charges/_proof

This proves the two family bounds in
[[theory/models_computation/L11902_register_source_charges/_index|L11902]].
Write r=9/8. A native realization means one positive ordinary integer
g_0 followed with all guards intact under8g_(t+1)=9g_t+e_t, with binary
digits e_t. Put f_t=g_(t+1)-g_t=(g_t+e_t)/8. Every f_t is a positive
integer and

$$
8f_{t+1}=9f_t+\delta_t,\qquad \delta_t=e_{t+1}-e_t.
$$

If Qc=0 for m consecutive rows, X_t=c(E)f_t obeys
8X_(t+1)=9X_t for t=0,...,m-1. Integrality and coprimality give
8^m | X_0. A sign certificate showing X_0!=0 therefore gives
|X_0|>=8^m. This is where one ordinary source, rather than a rational
orbit or a family of varying cylinders, is essential.

## Height-one positive filters near a complete period

Use the maximal-register word and cyclic autocorrelation from
[[theory/models_computation/L11901_binary_modular_kernel_obstructions/_index|L11901]].
The associated binary autocorrelation is

$$
C(a)=\sum_{j=0}^{p-1}e_j e_{j+a}
=\begin{cases}(p+1)/2,&a=0\pmod p,\\(p+1)/4,&a\ne0\pmod p.\end{cases}
$$

A run of ones has length at most d. Indeed, successive d-bit output
windows are the register states; d+1 successive ones would repeat the
all-ones state at consecutive times, contradicting its period p>1.
The candidate interval a=m+1,...,p-1 has length p-m-1>d, so it contains
an a with e_(a-1)=0. Set

$$
c_j=e_{a+j},\qquad 0\le j\le p-2.
$$

The omitted coefficient in the full p-term cyclic correlation is
e_(a+p-1)=e_(a-1)=0. For 0<=i<m, both i-a and i+1-a are nonzero
modulo p, so

$$
\sum_{j=0}^{p-2}c_j\delta_{i+j}
=C(i+1-a)-C(i-a)=0.
$$

Thus c is a nonnegative kernel vector of height one and weight(p+1)/2.
For every native realization X_0=sum c_j f_j is positive, so

$$
8^m\le \sum_j c_j f_j\le\sum_{j=0}^{n-1}f_j=g_n-g_0.
$$

Consequently no nonzero integer filter can satisfy the crude sup-norm
affordability test ||v||_infinity sum_j f_j<8^m on this word. This
conclusion concerns that envelope; it does not say that every v's exact
weighted sum sum|v_j|f_j is at least8^m.

For n=p-1 and m=(p-1)/2, the run-length condition holds for every d>=4
and every phase. The d=3 equality boundary cannot be silently included:
some phases have a full candidate interval consisting of ones.

## Exact affine correction and the original source

Define P_0=0 and P_(j+1)=9P_j+e_j8^j. For any integer filter c of
length n, set

$$
A_c=\sum_{j=0}^{n-1}c_j9^j8^{n-1-j},\qquad
B_c=\sum_{j=0}^{n-1}c_j(P_j+e_j8^j)8^{n-1-j}.
$$

Direct substitution gives

$$
8^n\sum_j c_jf_j=A_cg_0+B_c.
$$

For the positive filter, A_c>0 and the positive divisible entrance gives
the stated ceiling bound. For a signed filter, B_c retains its actual
sign; replacing it by an unsigned budget is a different estimate.

The strict-dual degree-12 asset of L11901 contains a signed kernel c
with height42, l1 norm2519, degree594 and last coefficient6. Exact
evaluation of these displayed formulas gives A_c>0 and B_c>0. Its
zero entrance would have the negative rational root -B_c/A_c. It
therefore charges every positive ordinary realization of this word,
although no nonnegative kernel vector exists. The ceiling bound has
794 binary digits; the least positive894-digit cylinder realizer has
2682 binary digits. This is a same-source calculation, not a claim that
either finite size estimate covers all binary words.

The periodic identity alone is insufficient for this purpose. For
q=9^p-8^p and K=sum_(j=0)^(p-1)e_j9^(p-1-j)8^j, a full native
prefix gives qg_0+K in8^(m+n)Z. Retaining only its positivity replaces
its positive integer multiplier by1. The resulting rational value
g*=(8^(m+n)-K)/q need not be ordinary or satisfy the native guards.
At the checked near-period fixtures it is positive but nonintegral and
the displayed positive-filter cost at g* is strictly below8^m. It does
not contradict the integral charge and cannot replace it.

## A source charge for every sufficiently large dilation

Fix the signed filter from the asset and orient it with c_594=6.
The dilated filter c^(L)(x)=c(x^L), padded to length596L, belongs to
the 298L-row kernel by L11901's block identity. Let J=594 and
H=sum_(j<J)|c_j|=2513.

For any binary native realization and u<v, positivity gives
g_v>=r^(v-u)g_u, while f_u<=(g_u+1)/8<=g_u/4 and f_v>=g_v/8.
Hence

$$
f_u\le 2r^{-(v-u)}f_v.
$$

The leading term of the dilated filter dominates whenever
6r^L>2H. Therefore, for all L>=58,

$$
\sum_{j=0}^{J}c_jf_{Lj}
\ge(6-2Hr^{-L})f_{LJ}>0.
$$

The integer inequality 6*9^58>5026*8^58 verifies the threshold;
it fails at57. Divisibility of the entrance gives a lower bound8^(298L).
On the other hand g_t+1<=r^t(g_0+1), because e_t<=1, and thus
f_t<=r^t(g_0+1)/8. Applying the triangle inequality yields

$$
g_0+1\ge
\frac{8^{298L+1}}{\sum_{j=0}^{594}|c_j|r^{Lj}}
\ge\frac8{2519}\left(\frac{8^{298}}{r^{594}}\right)^L.
$$

The base exceeds one. Consequently the symbolic dilated counterexamples
cannot occur as prefixes at arbitrarily large L from one fixed positive
ordinary source. This conclusion does not charge arbitrary non-dilated
words or a word placed at an uncontrolled later endpoint.

## Verification and controls

The proof is author-recorded. The evidence checks the dual and signed
filter directly, the exact original cylinders and affine identities at
L1,L2,L3, and the integer dominance threshold. It checks the positive
construction at both phases0 and p-1 for d3,d7,d8,d9, tests the candidate
interval at every phase, and retains the failing d3 boundary.

The full digit alphabet0,...,7 has actual positive sources. The checker
uses sources1 and137: their affordable kernel filters retain the original
positive affine root and are not rejected by the source-sign test. Binary
digits and the eventual coverage premise cannot be dropped. Bounded
3x-1 and5x+1 cycles are not positive strict-growth native paths, so no
unpaid transfer of this argument excludes those controls.

Neither the existence of these charged families nor their symbolic
non-absorption supplies a theorem covering every positive original.
The native necessary case E9 and the separate arbitrary-endpoint DEPTH
and matching FAST inputs to L529 remain open.

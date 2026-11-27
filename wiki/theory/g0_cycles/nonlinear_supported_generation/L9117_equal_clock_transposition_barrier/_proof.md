---
name: theory/g0_cycles/nonlinear_supported_generation/L9117_equal_clock_transposition_barrier/_proof
desc: "Equal-clock block transpositions cannot create a different integral unit-offset cycle."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9117_equal_clock_transposition_barrier/_proof

***

For a positive-letter word w=(a_1,...,a_l), write A=sum a_i,
s_i=a_1+...+a_i, X_w=2^A, Y_w=3^l,
C_w=sum_(i=0)^(l-1) 3^(l-1-i)*2^s_i, and D_w=X_w-Y_w.
Then T_w(x)=(Y_w*x+C_w)/X_w and
C_(uv)=Y_v*C_u+X_u*C_v. An ordinary positive cyclic source has
D_w>0 and D_w|C_w. Native offset k means the map (3x+k)/2^a;
its fixed point is k*C_w/D_w. A rational fixed word or an ordinary
open window does not supply an ordinary cyclic source.

Suppose w consists of m>=3 blocks u_i of common length h and exponent sum B.
Put X=2^B, Y=3^h and c_i=C_{u_i}. For each block,

    c_i/(XY) = sum_{j=0}^{h-1} 3^(-j-1) 2^(s_j-B) < 1/4,

since s_j<=B-1. The full conductor is D=X^m-Y^m. Swapping blocks distance d
apart changes the carry by

    +/- X^r Y^t (X^d-Y^d)(c_i-c_j),

where the displayed power product is coprime to D. The Euclidean algorithm
for differences of powers gives

    gcd(|X^m-Y^m|,|X^d-Y^d|)=|X^g-Y^g|,  g=gcd(m,d).

If both words are ordinary integral, then

    Q=|(X^m-Y^m)/(X^g-Y^g)| divides c_i-c_j.

But g<=m/2, m-g>=2, and the geometric sum yields

    Q >= X^(m-g)+Y^(m-g) >= X^2+Y^2 > XY/4 > |c_i-c_j|.

Hence c_i=c_j. A fixed-clock carry determines its word: for h>1 the first
exponent is v2(c-3^{h-1}); subtract the leading term, divide, and continue.
The final exponent follows from B. Thus the blocks are identical and the
transposition changes nothing.

For m=3 all permutations modulo rotation are identity or a transposition.
For m=4 the six cyclic orders are ABCD, ABDC, ACBD, ACDB, ADBC, ADCB, each
nonidentity order being a rotation of one transposition of ABCD. Therefore
these permutations also give no new ordinary integral cycle. The proof works
for native 3x-1 and negative ordinary cycles, whose offset is a unit; it does
not prove too much because it provides no source forcing. At offset k the
correct residual becomes Q/gcd(Q,k), which can be small.

This blocks the three-block transposition construction. No general
cyclotomic Fourier criterion is used as a premise. In particular m=3 coprimality cannot be extended
silently: X=32,Y=27,m=5 gives gcd(X-Y,(X^m-Y^m)/(X-Y))=5. Shared and ramified
factors need treatment in a general Fourier argument.

**Verification.** Author-recorded argument and exact author checks.
No independent verification or source-forced ordinary cover is asserted.

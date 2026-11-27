---
name: research/models_computation/source_sensitive_nonvanishing/run_dynamics
title: "Run transitions and affine repair limits"
desc: "The complete switch recurrence retains full nonunit endpoints; fixed-window estimates and finite-memory affine contraction do not supply a uniform source tool."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Run transitions and affine repair limits

***

These are exact limitations of specific repairs of the
[source-height attempt](height_compression.md). They leave growing-memory,
nonlinear and genuinely source-conditioned constructions open.

## Full switch recurrence

Put qy_(j+1)=py_j+R epsilon_j, p=243,q=128,R=115.
For a run beginning at c_k with digit e_k and length g_k, define
u_k=(y_(c_k)+e_k)/q^g_k. Consecutive runs satisfy

```text
q^g_(k+1) u_(k+1)=p^g_k u_k+delta_k,
delta_k=e_(k+1)-e_k in {-1,1}.
```

For m transitions let G=sum_(j=k)^(k+m-1)g_j and
H=sum_(j=k+1)^(k+m)g_j. Induction gives

```text
q^H u_(k+m)=p^G u_k
 +sum_(j=k)^(k+m-1)delta_j
    q^(sum_(v=k+1)^j g_v) p^(sum_(v=j+1)^(k+m-1)g_v).
```

The exponent on the final endpoint is the sum H, not its last run
length. At word010,y_0=1712768 and quotients13381,25403,48226, the
correct two-transition left side is790134784; using only the last
power of q would give6172928. The entire source and signs are retained.
An outgoing switch forces u_k odd, an incoming switch forces it prime
to3. Thus every interior quotient has gcd(u_k,6)=1. On an infinite
chain after the initial run, the whole quotient is its nonunit part.

For fixed m and run cap g0 all coefficient monomials are bounded, and
u_(k+m)=A u_k+B with A bounded above and away from zero and B bounded.
The primitive maximum is O_(m,g0)(u_k), while the full nonunit product
is u_k u_(k+m). Therefore M/P^(1+e)=O_(m,g0,e)(u_k^(-1-2e)) for e>0.
A hypothetical positive bounded-run survivor has u_k tending to infinity.
The fixed-window upper estimate becomes easier at late positions, and
cannot bound the source height. This is not a prohibition on every
Subspace Theorem or on a complete growing-term original-root estimate.

## Triple-window renormalization

For an integral F with F(S)epsilon in {a,a+1}, filtering gives
z=F(S)y+a and qz'=pz+R(F(S)epsilon-a). On the no000/no111 shift,
F=1+X+X^2,a=1 gives z=y+y'+y''+1 with binary output.
The Thue word t_n has t_(2n)=t_n,t_(2n+1)=1-t_n and no000/no111.
Its image satisfies delta_(2n)=t_(n+1),delta_(2n+1)=1-t_n.
Each four-letter image block beginning at an even position has opposite
ends, so image runs have length at most4. Eventual periodicity of t
with period P would force t_(2^k-P)=t_(2^k)=1 for every large k,
whereas t_(2^k-P)=k-s_2(P-1) modulo2 alternates. Its image is also
aperiodic because its even subsequence is a shift of t.
Thus this map does not force unbounded image runs.

All physical endpoints satisfy y=106 modulo115, so z=89 modulo115.
The corresponding native coordinate (36z-251)/115 has numerator78
modulo115 and exact denominator115. A theorem restricted to physical
GE cannot be applied there. Its leading source coefficient
1+lambda+lambda^2=106537/16384 is larger than1.

[[theory/models_computation/L10909_bounded_run_affine_codes/_index|L10909]]
classifies every finite-memory rational affine map on the full shift.
Only constants, shifts, consecutive triple sums and complements occur;
none has a positive leading coefficient below1. A positive map that
also preserves the physical coset must be a shift. Eliminating the
common growing coefficient between such maps gives bounded digit
identities, not a new useful original-source form.

The exact evidence checks135168 switch windows on8190 words, all
66644 binary block rules through memory5, and a128-letter native Thue
source with every transformed endpoint and denominator. These finite
checks do not construct an infinite ordinary source.

## Remaining source-conditioned options

A smaller source-conditioned language, unbounded memory or a nonlinear
source map lies outside the affine classification. The mixed-sign
Q64/Q2-64 and L10901 weighted spanning proposals retain their source-zero
line and complete lift prices. They are not refuted by this result.
The direct factor-four evaluation estimate L10900 also remains open.
A combined bound involving min(r,r_image+5) is stronger than T1 on the
original history; it requires both source domains and their full prices.

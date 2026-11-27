---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/kernel_prices
desc: "Complete weighted minima and symbolic rational-price tests isolate the actual ordinary multiplier and the still-open continuation."
tags: []
sources: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T12:47:57Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/kernel_prices

***

The [[theory/models_computation/L11901_binary_modular_kernel_obstructions/_index|modular register construction]] supplies the prescribed binary family and its forcing/mass obstruction. The [[theory/models_computation/L11905_periodic_modular_source_price/_index|periodic ordinary-source charge]] supplies its positive source floor. The [[theory/models_computation/L11903_cheap_informative_filter_reduction/_index|qualified stripping argument]] is used only under its cheap-family hypothesis.

Parameters: d=5, taps [0,2], word 1000010010110011111000110111010,
m=25, n=30, N=55. All 31 phases are checked. Each least positive ordinary
root is fixed before its increment weights are calculated; all 55 native
guards are replayed.

evidence/util/weighted.py verifies an integer unimodular LLL transformation of
[I | 2^60 Q^T]. The nonzero residual rows have rank m, so the zero rows
generate the entire saturated integer kernel, not just a sublattice of
the correct dimension. Its rank is five at every phase. Exact rational
Gram-Schmidt enumeration of a weighted Euclidean ball contains every
vector no dearer in weighted l1 than the current seed. All pruning and
integer interval decisions are exact. The same procedure computes the
coarse l1 minimum and the symbolic geometric-weight minimum. A minimizing
exact-weight vector is informative at every phase.

Results:

- The minimum l1 norm is 15 in every phase.
- The ratio of coarse minimum to exact weighted minimum lies between
  4.1428752487... and 4.5907932257....
- The smallest of all 31 fixed ordinary roots is
  137253761592816395179012503377567398582906118200.
- Every min_j f_j is already greater than 8^25. Consequently
  W(c)>=min_j f_j>8^25 for EVERY nonzero integer c, independently of
  its kernel equations. This is a complete dual exclusion on the
  declared ordinary instances and all their higher positive lifts.

At phase zero the source is
28187776151731690367604971208984564495079687057863, the exact minimum is
359246511870927041459370695450828266827742841929728, and the coarse
minimum is
1608737691049242592143640080733843198069104885730335. Exact minimizing
vectors, all roots, A coefficients and residue multipliers are retained
in evidence/assets/weighted.json. No tolerance enters the certified minimum.

Consequence: the weighted correction is real, but this finite instance
provides no affordable zero entrance or paid restart. No E9 or L529
conclusion follows.

## Symbolic weighted repair: the missing multiplier is genuine

Consider the maximal-register family

    d=6h+1, m=2^(6h)-1, n=2m, p=2m+1, N=3m.

Keep q=9^p-8^p and K_s=sum_(j<p)e_(s+j)9^(p-1-j)8^j. A positive
ordinary follower satisfies

    qG+K_s=8^N v,  v a positive integer,
    v == K_s*8^(-N) (mod q).

The smallest ordinary root uses the least positive representative of this
v class (zero is replaced by q). Replacing it by v=1 changes the source
unless that class is actually 1. This distinction remains load-bearing.

### Positivity and modular mass alone do not pay the exact bill

For every h>=2 and every phase, the positive rational v=1 lift admits
an informative integer kernel vector whose exact weighted bill is below
8^m. This statement concerns the relaxed rational source, not an ordinary
counterexample. It strengthens the observation that an l1-times-maximum
charge cannot simply be applied to exact weights.

Here is a symbolic proof; no large register or kernel is materialized.
Set

    L=(3m+1)/2, H=(2L+1)^2, P=L H.

Use the first L columns of Q. The (H+1)^L vectors in {0,...,H}^L
have at most (2LH+1)^m integer images. Since 2L=3m+1,

    (H+1)^L > H^L=(2L+1)^(3m+1) > (2LH+1)^m.

Thus a nonzero integer kernel vector exists with sup norm <=H and l1
norm <=P. For m>=4095, P<8^m. If the vector is divisible by 8x-9,
use exactly L11903's qualified stripping argument: l1 does not increase;
the quotient remains in the kernel because its first forcing is an
integer divisible by 8^m with absolute value below 8^m. Iteration gives
an informative vector c of length <=L and l1 norm <=P. Its exact weighted
price is then recomputed; stripping is not asserted to preserve that price.

Put G*=(8^N-K_s)/q. It is positive and its formal native states are
(9^t 8^(N-t)-K_(s+t))/q, 0<=t<=N. They need not be ordinary integers.
For this positive binary rational path, f_j<=(G*+1)r^j/8. In particular,

    W(c)/8^m
      < (2P/9) r^(-(m-1)/2) + P r^L/8^m = B_m,

using q>9^p/2. At m=4095,

    L=6143, H=150970369, P=927410976767, B_m<2^(-300).

Each summand decreases as m advances by two: the polynomial factor has
ratio

    ((3m+7)/(3m+1))*((3m+8)/(3m+2))^2,

followed respectively by factors 8/9 and r^3/64. The exact base and
monotonicity inequalities are checked in evidence/util/symbolic.py. Thus the
bound holds for every h>=2. The vector still obeys the inherited modular
mass/restart theorem for the register kernel; mass has not been discarded.

The failure point is exact. Ordinary integrality, not positivity or
modular forcing alone, has to exclude this cheap rational model. On an
ordinary source the real-small/divisible entrance is an integer and hence
zero; on the rational model its odd denominator cannot be omitted. The
general-h bound on the actual residue multiplier remains open. The retained
small-height ordinary computations are finite evidence only, not its proof.

In fact the [[theory/models_computation/L11902_register_source_charges/_index|nonnegative near-period source charge]] already proves that v=1
is nonordinary throughout this family: its positive entrance is at most
(r^(2m)-1)(G*+1), whose ratio to 8^m is less than
2/9+(81/512)^m<1/4 for m>=63. Native integer divisibility would contradict
that strict positive price. The shorter-width cube-fibre estimate above
is retained for its stronger quantitative use, not as a new way to
exclude v=1. For a general positive multiplier v it gives

    W(c;G_v)/8^m < v T_m+U_m,
    T_m=(2P/9)r^(-(m-1)/2),  U_m=P r^L/8^m.

Thus an ordinary multiplier in the region v T_m+U_m<1 would supply a
paid informative vector at width L, with its actual root and continuation
still to discharge. The available multiplier range grows exponentially
in m, while coefficient size is polynomial. The complementary actual
multiplier bound or a terminating graph on this cheap region is the
unproved input. No rational example refutes an ordinary-source assertion.

### Source-sized restart rule

The family retains the ordinary source floor

    log_8(G+1) >= (3-2 log_8 9)m-log_8 9.

The coefficient of m is positive, greater than 0.88. Thus a depth allowance
growing with log G can dominate its guaranteed h restart updates, where
h=log2(m+1)/6. This is not a counterexample to the proposed source-sized
precision. For polynomial-height vectors, v2(A_c)=O(m), so the explicit
native-guard exposure delay also has source-sized order on this family.
No theorem supplies the necessary terminating horizon on an arbitrary
ordinary G. Neither this consistency check nor the finite lifetime panel
proves that rule.

## Cyclic norm and the actual multiplier

An elementary cyclic norm gives a coprimality condition and a magnitude
bound for the structured multiplier.
Let p=2^d-1, E(x)=sum_(j<p)e_j x^j for a maximal-register word, and
work in Z[x]/(x^p-1). Direct binary autocorrelation gives

    E(x)E(x^-1)=((p+1)/4)(1+J(x)),
    J(x)=1+x+...+x^(p-1).

At x=r modulo q=9^p-8^p, r^p=1 and r-1 is a unit, so J(r)=0.
Consequently E(r) is a unit modulo q. In particular every actual residue
multiplier v is coprime to q. This only excludes nonunits; it supplies
no lower bound stronger than v>=1.

For N retained periodic digits put m=N-p+1. The exact multiplier obeys

    8^m v == F(r) (mod q),   F(x)=x^-1 E(x^-1).

The circulant norm of 8^m v-F is therefore divisible by q. At the complex
p-th roots of unity, F(1)=(p+1)/2=k and every other F value has modulus
sqrt(p+1)/2. These facts follow from the same autocorrelation identity;
they use no external theorem. The resulting magnitude route only yields

    q <= (8^m v-k)(8^m v+C)^(p-1),

when 8^m v>k and C>=sqrt(p+1)/2 is an upper bound. For the near-period
family, already at v=1, 8^m-k>9 and 8^m+C>9. Thus the displayed upper
bound exceeds 9^p>q. This replacement of exact norm divisibility by a
norm magnitude bound cannot exclude even v=1, let alone force the needed
exponentially growing multiplier. It does NOT refute an exact ideal or
arithmetic use of the norm, and v=1 is still not being asserted ordinary.

evidence/util/cyclic_norm.py checks every autocorrelation, residue identity and
actual ordinary multiplier at all phases of d=5,N=55 and d=7,N=189.
The least multipliers are respectively

    1090612402189834125396159754,
    333878905013712257091106536985409232149908125436741496700829639479649412631545991627119818585445301881479671901988633950.

They occur at phases 9 and 120. The d=7 actual sources all satisfy
G>=8^63, paying the modular mass lower bound at that finite case. The
norm magnitude inequality admits v=1 in both cases.
The symbolic argument does not materialize a large register family. The general-h actual multiplier lower
bound, as distinct from a positivity floor, remains open.

The [[theory/models_computation/L13111_source_selected_informative_kernel/_index|source-selected kernel bound]] pays an informative scale under the needed native-prefix hypothesis. It does not replace the actual multiplier at this prescribed scale or establish native termination.

The full cyclic coefficient ring is Z[x]/(x^p-1), whose quotient by
9-8x is Z/(9^p-8^p). A primitive cyclotomic ring has only the factor
Phi_p(9,8) when p is composite. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/symbolic_domains|exact ring distinction]] preserves all divisor factors before a proposed ideal estimate is used.
Norm magnitude admitting v=1 does not rule out such a stronger estimate.

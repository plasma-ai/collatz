---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts
desc: Balanced value modules, mechanical pair certificates and bounded unequal weights repair restricted cut failures while leaving strictness at denominator one open.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:39:33Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts

[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/_index|evidence/]]: Exact checks of balanced modules, mechanical pair certificates, bounded coefficients and literal controls, with reconstructible inputs.

***

The target remains exclusion of every nontrivial positive integer
literal-unit cycle. Balanced cuts retain the same actual vertex in
both incident rows. Unequal coefficients and support across the whole
source are allowed. The construction here proves nonvanishing and a
coefficient bound on words containing exponents one and two, but its
selected value is exactly 2/q. At q=1 that is the non-strict boundary
two. The target is not proved. All new results are author-recorded,
tier 0, without a strictly weaker-keystone ruling.

## Complete implication and its open links

1. Keep one positive closed source with 2^e_i*y_(i+1)=3*y_i+1.
   Put E=sum e_i, D=2^E-3^K>0 and y_i=n_i/D=z_i/q, with
   g=gcd_i n_i=gcd(n_0,D), q=D/g and gcd_i z_i=1. A nontrivial
   ordinary cycle has all values above one and q=1.
2. For an integer vector c with sum c_i=0, put N=sum c_i*n_i.
   Write C for the absolute value stripped of all factors two and
   three. The cut has subunit core exactly when 0<C(N)<D. Such a
   cut contradicts integer closure. Sorted values v_1<...<v_K give

       sum c_i*v_i=-sum_(j<K)(sum_(i<=j)c_i)*(v_(j+1)-v_j).

   Prefix coefficients take this negative sign; tail coefficients
   take a positive sign. The identity alone gives no strict estimate.
3. [[theory/g0_cycles/L2596_balanced_cut_value_module/_index|L2596
   identifies the balanced value module]] as (b/q)Z, where
   b=gcd_i(z_i-z_0)=gcd_i(z_i+q). Its minimum core is C(b)/q.
   For delta=gcd_i(e_i-1), b divides 2*(2^delta-1), with v_2(b)=1.
   Delta one or two gives minimum 1/q; general C(b)<q for q>1
   is open here.
4. [[theory/g0_cycles/L2597_mechanical_word_pair_certificate/_index|L2597
   supplies a strict pair for primitive lower mechanical words]] of
   exponents one and two. It excludes integer closure on that exact
   family. General pair supply is false, and simple quartets fail
   on the all-rank witness below.
5. Literal-unit Bezout gives a nonzero balanced form on at most four
   vertices. For words containing exponents one and two it has value
   2/q. [[theory/g0_cycles/L2598_bounded_balanced_cut_coefficients/_index|L2598
   bounds its coefficients by 6*2^max(e_i)]] when support may grow
   across the source. The bound is independent of length and denominator.
6. **[GAP 1]** Supply strict size from positive literal-unit closure
   and actual cyclic order on every hypothetical ordinary source.
   Step 5 has core exactly one at q=1. Adding zero-valued row
   combinations preserves this equality; a strict estimate must
   change the value-selection argument or exclude the source.
7. **[GAP 2]** Cover words with no exponent two. An exponent-three
   row still gives a sparse value 2/q or 6/q, but the bounded theorem
   does not cover that class. Every closed source wholly above one
   has exponent one and a larger exponent, not necessarily exponent two.
8. The integer consumer is proved. A supplier quantified only over
   hypothetical nontrivial ordinary cycles has target-level strength.
   The [[research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling|affine
   coupling and compatible-zero route]] and complete endpoint
   comparison remain parallel open routes.

## Literal-unit nonvanishing construction

Choose e_i=1 and e_j=h>1. Put

    R_k(X)=2^e_k*X_(k+1)-3*X_k,
    U=X_(i+1)-X_i,       L=2^h-2,
    J=(2^h-3)*R_i+R_j.

J is balanced and J(y)=L, the constant used by
[[theory/g0_cycles/L2595_literal_unit_cut_completion/_index|L2595's
conditional completion]]. With P=n_(i+1)-n_i=(n_i+D)/2,
P/g is positive, even and prime to q. Consequently

    gcd(P,L*D)=g*t,       t=gcd(P/g,L).

Bezout gives a*P+beta*L*D=g*t, so F=a*U+beta*J=t/q is balanced,
strictly positive and supported on at most four vertices. Its core
is C(t)/q. If h=2, t=2; if h=3, t is two or six. Strictness in
either class is equivalent to q>1. For general h, nonsmooth factors
of 2^(h-1)-1 may remain.

This selector solves its own zero alternative. Exponent-class
floor/ceiling rounding in the balanced row kernel removes coefficient
blowup for h=2. Every correction preserves the exact value, including
the equality at q=1; the proof and algorithm are in L2598.

## Failures, repairs and finite evidence

The word (1,1,1,4) has D=q=47 and raw numerators
(65,121,205,331), all above D. Its balanced gcd is 14, giving minimum
core 7/47 instead of the unrestricted 1/47. Unrestricted Bezout is
not a balanced rank-cut theorem. Automatic nonvanishing is not limited
to pairs: the ordered cut 2*y_2-y_0-y_1=224/47 is positive and has
core 7/47.

The first 29 odd exponents from ordinary seed 3073 give
D=q=1738366812781. The minimum over all pair numerator cores is
1776337912429>D. There are 619 strict distinct-support simple
quartets up to overall sign, no zero quartets, and minimum numerator
core one. This repairs that word, not all words.

[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185's
all-rank obstruction]] has K=15601, E=24727, all values above one
and a denominator of 24712 bits. It defeats balanced simple
four-value detectors at arbitrary ranks, with repetitions, and has
a retained six-value repair. Its cyclic factor counts at lengths
1,2,4,8,12 are 5,15,51,301,3722. A general high-complexity
quartet assertion includes this counterexample unless narrowed.

The sparse unequal-weight repair on that word uses {0,1,3,4}; its
largest coefficient has 24726 bits. The grouped construction removes
that growth by spreading support. Every entry below has exact value
2/q; none is asserted to be optimal.

| Source | K | Sparse maximum bits | Grouped maximum coefficient | Bound 6H | Grouped support |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary prefix from 573 | 29 | 45 | 13 | 96 | 26 |
| Ordinary prefix from 903 | 29 | 47 | 15 | 192 | 23 |
| Ordinary prefix from 3073 | 29 | 46 | 8 | 48 | 21 |
| Ordinary prefix from 2043 | 46 | 79 | 27 | 384 | 35 |
| All-rank obstruction | 15601 | 24726 | 20 | 192 | 11157 |
| Offset five through 187, unit normalization | 17 | 7 | 14 | 192 | 15 |
| Offset 59 through 217, unit normalization | 6 | 5 | 6 | 48 | 6 |

Independent nearest rounding instead gives the proved bound 1+3*K*H.
On L2185 its maximum is 66 and support 11116. Exponent grouping
removes K by bounding each class's total rounding error by one half.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/_index|exact
checker]] reconstructs these vectors, accepts eight controls, tests
2734 words from a deterministic census (117 wholly above one), and
checks all 2846 eligible mechanical cells with K<=150. The census
does not prove a general shifted-gcd inequality. L2185's absence
claim belongs to its own full checker, not this repair table.

## Transport, controls and remaining work

Equal forward corridors multiply a difference by 3^r/2^s and
preserve its core. More generally, a nonzero multiplier in Z[1/6]
cannot lower a single difference's core. Transporting P/D and Q/D
through lengths r>=t and exponent sums s,u, with v=max(s,u), gives

    (3^t/(2^v*D)) * [3^(r-t)*2^(v-s)*P-2^(v-u)*Q].

The bracket may vanish or acquire extra smooth divisibility. Bounding
its nonzero core below D is a missing estimate. No variable-length
S-unit theorem with the required direction and term-count dependence
has been established here or consumed.

For ordinary 3x+1, positive multiplier three and literal forcing one
give D>0. Every nonzero integer cut has integer core at least one:
the exclusion consumer is sound, while its universal supplier is open.
Offset five through 19 gives sparse normalized value 6/5, clearing
to six. Offset five through 187 and offset 59 through 217 give 2/5
and 2/59, both clearing to two. At forcing d, J=d*L; dropping that
scale would incorrectly exclude these controls.

The 3x-1 cycles through five and seventeen have negative forcing and
D<0 for their positive values. The 5x+1 cycles through thirteen and
seventeen use multiplier five and smooth primes {2,5}; the
multiplier-three arguments do not transfer unchanged. The trivial
+1 word (2) has K=1,D=1 and no exponent-one row or nonconstant
balanced module. All eight controls survive.

The failed inference was that the successful small quartet repair
covered a general complexity branch. The all-rank witness refutes
that inference at its simple-coefficient scope. Unequal weights and
the literal constant provide a tested replacement, and grouped
rounding removes its coefficient blowup on the stated class. Its
whole-source support is outside the fixed-window hypotheses of
L2182 and the specified moment projections of L2905. Conversely,
a finite coefficient alphabet does not itself give strictness.

The continuation is the source-conditioned size attack using actual
cyclic order, with the denominator-one equality and missing-exponent
coverage explicit. The bounded selector survives the hard rational
tests and supplies a concrete tool for that attack; further
value-preserving rounding cannot by itself solve its open inequality.

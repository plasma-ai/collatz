---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning
desc: |
  Order separation and real minimum pinning leave nonclosing survivors
  on arbitrarily large even deep cells. Periodic parity extension
  detects closure; a strict one-period gap is equivalent to stopping-time
  agreement. Expanding segments obstruct a class of pointwise arithmetic
  heights, and a pair-energy relaxation has both signs. The uniform
  integer exclusion remains open.
tags: []
sources: []
created: 2026-10-21T05:27:47Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/arithmetic_height|arithmetic_height]]: Actual expanding segments rule out eventual pointwise nonincrease
for positive-logarithmic heights with arbitrary joint corrections
from finitely many polynomial valuations and congruences. An exact
pair-energy identity survives, but its minimum-and-spacing relaxation
has both signs even with the first moment and parity order retained.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/_index|evidence/]]: Exact literal-word witnesses for separation survival and failed real
pinning, with minimum parity decoding, return-defect indices,
repetitions and sign/affine controls. Finite checks certify neither
a uniform stopping-time assertion nor a positive-cycle exclusion.
Frozen arithmetic signatures and two pair-energy counterexamples
test the proposed height and whole-set suppliers.

***

The target is every nontrivial positive integer cycle of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
including every repeated parity word. This is a direct arithmetic
alternative to a signed count estimate. Its completed arguments are
by Plasma AI at author standing. They identify exact limitations of
the proposed suppliers and an exact parity interface; they do not
exclude the entire exceptional set.

## Exact object and the separation test

For a binary word `w=b_0...b_(A-1)` of weight `K>=1`, put

\[
 \Delta=2^A-3^K,\quad D=|\Delta|,\quad
 S_i=S(\operatorname{rot}^i w),\quad
 S(w)=\sum_{i:b_i=1}2^i3^{\sum_{j>i}b_j}.
                                                               \tag{1}
\]

Let `c_6(z)` be the positive integer obtained from a nonzero
integer `z` by taking its absolute value and removing every factor
of two and three. Zero differences are omitted from the test.
The exact rotation identity is

\[
 2S_{i+1}=3^{b_i}S_i+b_i\Delta.                       \tag{2}
\]

Since `D` is prime to six, `D|S_0` implies `D|S_i` for every
rotation. It then divides every nonzero `c_6(S_i-S_j)`. Hence

\[
 0<c_6(S_i-S_j)<D\quad\Longrightarrow\quad D\nmid S_0. \tag{3}
\]

Call a word a **separation survivor** when every nonzero pair
difference has `c_6(S_i-S_j)>=D`. Every closing word survives.
This criterion works for either sign of `Delta`; positivity enters
the minimum argument separately.

For `Delta>0`, the numbers `x_i=S_i/D` form a positive rational
branch cycle. They have the indicated parities in the rationals with
odd denominator, by (2) and `S_i=b_i mod 2`. Rotate to its minimum
`x=x_0`. Multiplication of the step ratios gives

\[
 \frac{2^A}{3^K}
 =\prod_{i:b_i=1}\left(1+\frac1{3x_i}\right)
 \le\left(1+\frac1{3x}\right)^K.
                                                               \tag{4}
\]

Thus, with

\[
 R(A,K)=\frac1{2^{A/K}-3},\qquad M(A,K)=\lfloor R(A,K)\rfloor,
                                                               \tag{5}
\]

every rational cycle minimum satisfies `x<=R`, and an integer
minimum satisfies `m<=M`. The unrounded inequality uses no
integrality. Rounding is legitimate for an integer candidate; it
does not turn (4) into a proof that a rational minimum is integral.
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573 (tier 0) has the bound for an integer minimum on cells of both signs, and what it gives for the number of closing words of a cell]]:
with `D=abs(2^A-3^K)`, `M=floor(1/abs(2^(A/K)-3))` and `H` that
number, `H<=A*M`, `3*D*M<=K*max(2^A,3^K)`, and `H<=2*A*K/3` on every
cell with `D>=2^(A-1)` other than `(1,1)`.
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011 (tier 0, unreviewed) sharpens the integer bound on cells of both signs]]:
with `rho_minus=sum_(j=0..K-1)3^(K-1-j)*2^floor(j*A/K)` and
`Q=floor(rho_minus/D)`, the least element is odd and at most `Q`,
`Q<=M`, and `H<=A*ceil(Q/2)`.

## Exact survivors of separation and the floor bound

At `(A,K)=(65,41)`,

\[
 D=420491770248316829,\qquad M=1192.                  \tag{6}
\]

For example, take the following literal word, already at its
minimum rotation:

```text
11101101111111011011100111011110111010110100010110111100001011000
```

Its exact minimum numerator and smallest nonzero pair core are

\[
 S_0=74650683266434865003,\qquad
 \min_{S_i\ne S_j}c_6(S_i-S_j)=446440350140695469>D.   \tag{7}
\]

The latter minimum is attained at indices `4,1`. All 65 rotation
carries and all 2080 unordered pairs are checked by the retained
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/_index|exact
evidence]]. One has `177<S_0/D<178<1192`, and
`gcd(S_0,D)=1`, so it is a nonclosing separation survivor below
even the integer floor bound. The same evidence retains two further
literal words:

| Minimum numerator | Smallest nonzero pair core | Reduced denominator |
| --- | --- | --- |
| `68625462095371960547` | `539421514575158417` | `420491770248316829` |
| `69247275634710808723` | `493181750950592899` | `22131145802542991` |

Their minima lie respectively in `(163,164)` and `(164,165)`.
Their words and the minimizing pairs are in the evidence asset;
these are exact witnesses, not an estimate of a survivor frequency.

This failure persists on the even deep strip. For every positive
integer `r`, set

\[
 \Phi_r=\frac{2^{65r}-3^{41r}}{2^{65}-3^{41}}
       =\sum_{j=0}^{r-1}2^{65j}3^{41(r-1-j)}.
                                                               \tag{8}
\]

Composition gives `S(w^r)=Phi_r S(w)`. Every rotation numerator
is scaled by `Phi_r`, with the original 65 positions repeated.
The factor `Phi_r` is prime to six. Therefore all nonzero pair
cores and the conductor scale by the same factor, while the
rational minimum, its reduced denominator, and `M` stay fixed.
Equal rotation carries from repetitions create zero differences,
which (3) correctly omits. Nonclosure is preserved too.

The exact inequality `88D>=2^65` holds. Put `t=D/2^65`.
For `r>=88`, Bernoulli's inequality gives
`(1-t)^(-r)>=(1+rt)>=2`, so
`2^(65r)-3^(41r)>=2^(65r-1)`. Also
`4/7<41/65<log_3 2`. Every even `r>=88` thus gives a witness
on an even deep-strip cell, with arbitrarily large length.

These witnesses refute the proposed implication that separation
survival and the real or rounded minimum upper bound eliminate
every nontrivial rational word. They do not refute an integer
minimum argument: their minima are nonintegral. A repair must use
additional integer information; stronger constants in (4) alone
cannot reject an actual rational orbit satisfying the exact product.

## Keeping the integer address

Let `r_l(w)` be the least nonnegative integer whose first `l`
parities equal the first `l` letters of the periodic word `www...`.
This keeps the literal binary orientation. It is not an interval
relaxation of the branch maps. The
[[theory/g0_cycles/L895_minimum_parity_decoder/_index|minimum parity
decoder L895]] proves, for a word rotated to its positive minimum,

\[
 L=A+\lceil\log_2 K\rceil,\qquad
 r_L(w)\le M(A,K)\quad\Longleftrightarrow\quad D\mid S(w).
                                                               \tag{9}
\]

When (9) holds, `r_L(w)=S(w)/D`. Its proof bounds both `S(w)`
and `D M` by `K2^A/3` and uses
`D r_L(w)=S(w) mod 2^L`. Thus a congruence becomes equality.
All parameters, small `K`, and repeated words are included.

More precisely, an integer candidate `1<=n<=M` matching one
period has the exact return defect

\[
 q=T^A(n)-n=\frac{S(w)-Dn}{2^A},\qquad |q|<K/3.       \tag{10}
\]

A nonzero defect is rejected at bit index `A+v_2(q)`, strictly
before `L`; a zero defect survives forever. There is no independent
one-half retention factor or contracting zero-defect term.

One period alone does not suffice. The literal 54-step word from
`47` ending at `46`, retained in the evidence, has `K=34`,
`D=1337216809815415`, `S=44834791551842521`, and is rotated to
its rational minimum. It has

\[
 33<S/D<34<47\le M(54,34)=146,\qquad r_{54}=47.
                                                               \tag{11}
\]

Its defect is `q=-1`, so bit index 54 rejects it. Its pair core
`323575750149245<D` also rejects it by (3). This witness refutes
the unrestricted one-period floor shortcut, not that shortcut
restricted to separation survivors.

Equation (9) is a complete test for the exceptional complement,
but it supplies no proof that the test is always negative. Since
every closing word survives (3), proving `r_L>M` for every
nontrivial minimum-rotated separation survivor is equivalent to
excluding the nontrivial positive cycles. Renaming this strict
gap as a pinning estimate does not produce a weaker premise.

## First coefficient crossing is a stronger open supplier

A different proposed repair would prove the strict one-period
gap `r_A(w)>x` for every rational cycle minimum `x>1`.
[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_index|L896]]
identifies its exact strength: it is equivalent to coefficient
stopping-time agreement for every positive integer `n>=2`.
The implication to L526 is complete, but this stopping-time
assertion is not established here. In particular, the bounded
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]
does not discharge it.

The first-crossing qualification is essential. The literal orbit
segment from `7` of length eight ends at `8`, with five odd steps,
so `3^5<2^8` while the endpoint is larger than the start. Its first
coefficient crossing is at step seven and ends at `5`. This is
an exact counterexample to replacing a first crossing by an
arbitrary positive-conductor prefix; it is not a counterexample
to coefficient stopping-time agreement.

Definitions 1.1–1.2 and hypothesis `(CST)` in
[[../library/rozier_terracol_2026_paradoxical_behavior/_index|Rozier–Terracol,
arXiv:2502.00948v5]] supply the terminology. Their primary
definitions were read; no unverified source proof, heuristic,
finite search range, or full Collatz claim is consumed. L896's
equivalence has its own elementary proof.

## Reduced-denominator attempt and its missing implication

Let `g=gcd(S_0,D)`, `e=D/g`, and `y_i=S_i/g`. Equation (2)
shows that `g` is the same at every rotation, and gives the
primitive integer affine cycle

\[
 y_{i+1}=\frac{3^{b_i}y_i+b_i e}{2},\qquad
 \gcd(y_i,e)=1.                                      \tag{12}
\]

Here `T_e(n)=n/2` for even `n` and `T_e(n)=(3n+e)/2` for odd `n`.
The factors `g,e` are prime to six. The last one of a word contributes
the only summand of its carry not divisible by three, so every
`y_i` is also prime to three. Separation survival becomes
`c_6(y_i-y_j)>=e` for every nonzero pair. The minimum bound is
`y_min<=eR`. A possible stronger supplier would bound
`y_min<=e^2` for every positive separation survivor: at `e=1`
this would force the trivial minimum.

No such inequality is proved. A packing argument using only the
pair cores cannot supply it: translating every point by `h e`
preserves their differences and their coprimality with `e`, while
raising the minimum without bound. The fixed affine recurrence
(12) is exactly what that translation destroys. Thus separation
alone has no control of the origin needed by the proposed bound;
the missing step is a consequence of the full affine recurrence,
not a pigeonhole consequence of pair separation.

The separation qualification cannot be dropped either. Literal
primitive `3x+5` cycles have minima `187` and `347`, both above
`5^2`; their smallest pair cores are one, so they fail separation.
The `3x+29` cycles of length 65 and weight 41 with minima `3811`
and `7055` likewise exceed `29^2` and have pair cores five and
seven. These checked cycles rule out the cofactor-blind version
but do not refute the proposed bound on separation survivors.
The positive `3x-1` cycles through `5` and `17`, obtained by negating
the retained negative `3x+1` cycles, have reduced denominator one
and survive separation. Their minima refute a sign-blind version.
The surviving positive, cofactor-sensitive bound remains an
unproved suggestion, not a retained sufficient theorem.

An eventual pointwise height decrease cannot be obtained from the
separable correction

\[
 H_e(n)=\log(n/e)+F(v_2(n))+G(v_2(n+e)),               \tag{13}
\]

even allowing arbitrary real functions `F,G` on the nonnegative
integers, chosen separately for each fixed positive `e` prime to
six. Here the proposed requirement
is `H_e(T_e(n))<=H_e(n)` for every sufficiently large positive
integer `n` prime to `3e`. Such a requirement, with an additional
strictness condition on each cycle, would have provided a height
argument for the minimum bound. The nonincrease requirement already
fails.

For each large `b`, choose `c_b` from `{6e-1,6e+1}` so that
`n_b=c_b 2^b-e` is not divisible by three. Both choices are odd
and prime to `e`, and one has the required nonzero residue modulo
three. Thus `n_b` and `2n_b` are prime to `3e`, and tend to
infinity. At the odd input `n_b`,

\[
 T_e(n_b)=3c_b2^{b-1}-e,\quad
 v_2(n_b+e)=b,\quad v_2(T_e(n_b)+e)=b-1.
\]

The orbit points `n_b` and `T_e(n_b)` are odd when `b>=2`.
Nonincrease in (13) would force

\[
 G(b)-G(b-1)\ge
 \log\frac{3c_b2^{b-1}-e}{c_b2^b-e}>\log(3/2).       \tag{14}
\]

Hence `G(b)` would be unbounded above. But the even input `2n_b`
maps to `n_b`, has `v_2(2n_b)=1` and
`v_2(2n_b+e)=0`. Its nonincrease inequality would give the uniform
upper bound

\[
 G(b)\le\log 2+F(1)-F(0)+G(0),                       \tag{15}
\]

a contradiction. This defeats this particular pointwise height
construction, including arbitrary tuning of its two valuation
functions. It does not defeat a height using more orbit information
or a cycle-averaged argument. A replacement of that kind needs its
own contracting statement; it does not follow from (13).

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/arithmetic_height|joint
arithmetic-height test]] permits an arbitrary correction depending on
finitely many polynomial valuations and congruences. It still cannot
give eventual pointwise nonincrease: actual growing integer segments
have two endpoint signatures that stay fixed while their growth tends
to infinity. The result does not restrict a genuinely cycle-specific
inequality. The same page derives a whole-set pair-energy identity;
two exact integer sets defeat either sign of its minimum-and-spacing
relaxation even with the first moment and sorted parity pattern kept.

## Editable argument and decision

The held part is the sufficient separation test (3), the product pin
(4), the full-address decoder (9), and the stopping-time comparison
in L896. Their statements preserve minimum rotation, sign,
integrality, every parameter, and repetitions. The literal
survivors (7) show that the real floor-bound supplier fails even
after restricting to arbitrarily large even deep cells.

The attempted repairs have distinct failure points. Real pinning
does not introduce integer information. Complete parity pinning
identifies closure but does not exclude the zero-defect candidate.
The one-period strict gap is a known open stopping-time premise.
The proposed reduced-denominator packing bound lacks an argument
using the affine recurrence; ordinary pair separation cannot give
its absolute minimum bound. The attempted separable height repair
has incompatible odd-step and even-predecessor inequalities
(14)–(15). Arbitrary joint finite arithmetic corrections are excluded
by the expanding-segment construction. The pair-energy attempt keeps
all pair distances, but its attempted sign bound fails without full
support invariance. Restoring that condition leaves a necessary
identity with no proved contradiction. Finite tests of the remaining
open statements would not remove any of these gaps.

No new strict minimum or signed count estimate is established.
The hardest exclusion link has not moved. A continuation needs an
integer arithmetic mechanism that treats the zero return defect,
or a proved affine-recurrence inequality for the reduced denominator,
with a reason it is more tractable than the target. Neither an
additional period of address decoding nor a larger finite census
provides that mechanism. This decides the real-pinning supplier
and the proposed packing proof; it is not a failure theorem for
every possible order-separation or minimum method.

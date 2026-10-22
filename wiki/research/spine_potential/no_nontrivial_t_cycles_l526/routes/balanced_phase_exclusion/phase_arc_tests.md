---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/phase_arc_tests
desc: |
  Two scoped failures of local phase estimates: explicit full-order
  positive Fourier peaks in the deep region, and an avoiding repeated
  profile for which every scalar interval separator fails. Exact binary
  orientations and signed aggregation remain necessary for the live route.
tags: []
sources: []
created: 2026-10-20T21:43:11Z
updated: 2026-10-20T21:43:11Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/phase_arc_tests

***

These author-recorded arguments test two proposed suppliers for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/centered_pairs|centered
pair law]]. They refute the specified local assertions, not the full
signed estimate and not every phase-sensitive method. The count consumer
still requires the complete mixture and all its frequencies.

## Full-order positive peaks

The first proposed mechanism was to use the center in (14) to make
resonant mixed-pair products point away from the positive real axis.
The following family refutes that mechanism even in the deep region,
at a character of full additive order, and with a positive proportion
of mixed pairs.

For `n>=1`, take

\[
 A=24n,\quad K=14n,\quad D=2^{24n}-3^{14n},\quad
 \kappa=(0^{3n},1^{4n},2^{5n}).                          \tag{17}
\]

Exactly one third of the pairs are mixed. Every associated word is
`0^(6n) v 1^(10n)`, where `v` consists of `4n` independently oriented
mixed pairs. Since `3^15<2^24`,

\[
 D>\tfrac23\,2^{24n}>2^{A-1},\qquad K/A=7/12>4/7.
\]

Choose `h=3^(-10n) mod D`. This is a unit, so the corresponding
character has additive order exactly `D`. Direct block composition,
using `2^(24n)=3^(14n) mod D`, gives

\[
 hS(w)\equiv 2^{6n}S(v)+2^{14n}-3^{4n}\pmod D.           \tag{18}
\]

For the all-mixed profile of `v`, the minimum and maximum carries are
`2^(8n)-3^(4n)` and twice that value. This follows by summing
`4^i 3^(4n-1-i)` and taking each mixed carry to be one or two.
Thus the right side of (18), as an ordinary integer, lies between

\[
 L_n=2^{14n+1}-(2^{6n}+1)3^{4n},\qquad
 U_n=3\,2^{14n}-(2^{6n+1}+1)3^{4n}.                      \tag{19}
\]

It satisfies `0<L_n<=U_n<3*2^(14n)<D`. For the lower bound, use
`3^(4n)<2^(8n)` to get `L_n>2^(14n)-2^(8n)>0`.
The final upper bound follows from the displayed lower bound on `D`.

All terms in the conditional Fourier average therefore lie close to
one on the same side of the circle. The elementary bound
`cos(2 pi t)>=1-20t^2` gives

\[
 \operatorname{Re}\Phi_\kappa(h)
   \ge1-20(U_n/D)^2
   >1-405\,2^{-20n}>999/1000.                           \tag{20}
\]

This uses `2 pi^2<20`; alternatively any larger explicit quadratic
constant gives the same obstruction. The real part tends to one as
`A` grows. A uniform negative sign on resonant profiles, or a uniform
exponential pointwise decay for every conditional profile, is false.
Removing characters of small additive order does not repair it.

For `n=1`, the exact values are

\[
 D=11994247,\quad h=9610185,\quad
 L_1=27503,\quad U_1=38703.
\]

The character in (20) is for the actual unshifted carry. No translated
target, negative conductor or affine-offset mutation is used.

At the same time, (19) proves that this particular profile has no
closing word: a unit multiple of its carry never vanishes. A large
positive Fourier value is compatible with exact zero avoidance because
the other frequencies cancel it. This is why (20) is an obstruction to
the proposed local sign rule, not to the signed sum itself.

## A scalar interval certificate

The positive arc in (19) suggests a different supplier: retain the
center, rotate the conditional sum by a frequency, and put its entire
support in an interval avoiding zero. Write

\[
 \|z\|_D=\min_{q\in\mathbb Z}|z-qD|.
\]

For a profile with center `E` and mixed increments `d_i`, a sufficient
certificate is an integer `h` satisfying

\[
 M(h):=\|hE\|_D-\sum_{i\in I}\|hd_i\|_D>0.             \tag{21}
\]

Indeed choose least absolute representatives of the increments. Every
signed sum lies in the real interval centered at a representative of
`hE`, with radius the sum in (21); that interval misses `D Z`.
A zero original carry would still be zero after multiplication by `h`,
so `h` need not be a unit for this sufficient test. Other choices of
representatives can only enlarge the increment radius.

The universal assertion that every avoiding profile has a certificate
(21) is false, including on the positive deep-conductor strip.

## A relaxed center that defeats every frequency

Consider the four-pair profile `p=(2,1,1,1)`. It has

\[
 A_0=8,\quad K_0=5,\quad Q=256,\quad B=243,\quad D_0=13,
 \qquad E_0=675,\quad (d_1,d_2,d_3)=(36,48,64).
\]

The relation

\[
 E_0-d_3=611=47D_0                                     \tag{22}
\]

uses coefficients `(0,0,1)` on the mixed increments. Those coefficients
are allowed by the interval relaxation, but not by a word, which must
choose `-1` or `+1` at all three positions.

For any `r>=1`, let the profile be `p^r`, so
`A=8r`, `K=5r`, and `D_r=256^r-243^r`. Its block dilations are

\[
 \lambda_j=256^j243^{r-1-j},\quad 0\le j<r.
\]

Consequently

\[
 E_r-\sum_{j=0}^{r-1}\lambda_j64=47D_r.                 \tag{23}
\]

For every integer `h`, the triangle inequality for distance to `D_r Z`
now gives

\[
 \|hE_r\|_{D_r}
 \le\sum_j\|h\lambda_j64\|_{D_r}
 \le\sum_{j=0}^{r-1}\sum_{d\in\{36,48,64\}}
                \|h\lambda_jd\|_{D_r}.
\]

Thus `M(h)<=0` for every frequency, including all units. This is an
exact all-frequency proof, not a search that failed to find a
certificate. Since `2*243^14<256^14`, every `r>=14` is in the deep
region. Its ratio `K/A=5/8` is in the nontrivial-cycle strip.

The auxiliary integral orbit

\[
 47\xrightarrow{(9y+25)/4}112
   \xrightarrow{3y/4}84
   \xrightarrow{3y/4}63
   \xrightarrow{(3y-1)/4}47
\]

explains (22). The two `3y/4` steps insert forbidden zero orientations.
This is not a Collatz cycle and is not used as one. It identifies exactly
the extra configurations admitted by the convex interval argument.

## The same profiles actually avoid zero

Every original binary block with profile `p` has map
`x -> (243x+s)/256`, with `283<=s<=431`, as follows from
`2s=E_0+3D_0+sum sigma_i d_i`. If a concatenation of `r` such blocks
closed, its starting value, and the value at each block boundary, would
lie in

\[
 [283/13,431/13].                                      \tag{24}
\]

To prove this, apply the affine composition formula. The positive block
dilations sum to `D_r/13`, so the fixed point is a convex combination
of `s_j/13`. The same argument applies at each block rotation.

For an integer cycle, a block starts with two odd steps, hence
`x=3 mod 4`. The only integers with that congruence in (24) are
`23,27,31`. Their actual eight-step pair profiles are

| Start | Actual pair profile |
| ---: | --- |
| 23 | (2,1,0,1) |
| 27 | (2,1,2,2) |
| 31 | (2,2,1,1) |

None is `p`. Prefix integrality in the balanced sketch makes an integral
closing quotient follow its actual parities, so this rules out every
closing binary word with profile `p^r`, for all `r>=1`. In particular
the profiles refuting (21) really avoid zero. The exclusion of this
family is a by-product of testing the interval supplier, not a solution
of the unrestricted cycle problem.

## Post-mortem and remaining interface

The center does not force individual resonances to have a favorable
sign. Equation (18) exhibits actual full-order positive peaks, and
(19) shows that their cancellation must happen across frequencies.
Retrying the sign claim with a large-order restriction changes nothing.
A usable replacement must estimate a signed aggregate, or account for
these structured profiles by another proved argument.

Single interval separation does use the center, but it relaxes binary
orientations to coefficients in an interval. Equations (22)-(23) show
that this loses decisive information even in the deep positive regime.
More precise norm constants or a different scalar frequency cannot
repair that exact loss. Several intervals, conditioning on selected
orientations, or a nonlinear phase certificate are not covered by the
obstruction; each still needs a construction and a full loss bound.

No such universal construction is supplied here. The current held
composition is the exact conditional pair law and the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|repetition
consumer]]. The hardest remaining link is a signed estimate for (3)
with the specified constants and range, keeping the discrete
orientations through the weighted mixture. The recurrence (16) is
available for that attack but has no proved contracting functional.
Calling its evaluation a norm estimate would not fill the gap.

The route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|exact
finite evidence]] derives the displayed witnesses, tests both signs and
the original translation and trivial-cycle controls, and checks the
finite trajectories used in (24). The all-`n` and all-`r` assertions
rest on the proofs here, not on a finite scan.

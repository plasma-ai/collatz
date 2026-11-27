---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area
desc: Full binary/ternary residual area has a strict unit-sensitive initial value; exact coarea and monotonicity failures isolate first-loss propagation.
tags: []
sources: []
created: 2026-10-27T20:20:00Z
updated: 2026-10-28T02:23:43Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/_index|cyclic_intervals/]]: Cyclic interval residuals exclude ordinary noncentral loss; unit profile cuts supply a tested continuation beyond the open central and zero branches.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/evidence/_index|evidence/]]: Exact reconstruction of residual areas, deciding sign witnesses and literal controls, with three explicitly bounded propagation probes.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/_index|first_loss/]]: Exact dependence alternatives and constant-forcing controls identify the first-loss gap; primitive common-profile exclusion is refuted and full-prefix repair remains open.

***

The target is exclusion of every nontrivial positive integer closed
source with rows 2^e_i*y_(i+1)=3*y_i+1. The construction retains the same
vertex in both incident rows and the complete increasing order of the source.

The
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_index|initial-area lemma]]
proves strictness at one scale. The unresolved sufficient link is preservation
of that strictness under refinement. Integer rank profiles eventually absorb,
so this would contradict a hypothetical ordinary cycle. The integer-restricted
first-loss exclusion is target-equivalent; the stronger rational-domain
propagation statement below is sufficient, with no claim that it is a weaker
keystone. All arguments and finite tests here are author-recorded.

[[theory/g0_cycles/L2601_rank_gap_radix_terminal/_index|L2601 supplies the exact rank-gap radix coordinates and terminal absorption]].
The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/_index|Perron-cut analysis]]
gives the weighted budget and its two failed scalar sign suppliers. L2182
concerns finite-window additive potentials and L2905 specified linear
edge-moment projections; neither classifies this nonlinear functional.

## Full forcing descent

Let y be the distinct odd rational values of one connected closed source,
with common reduced denominator q prime to six. Let sigma give their actual
increasing order, let L be a positive odd lower bound, and define
(P v)_sigma(j)=sum_(k<=j) v_k. The notation rho_d denotes the least
nonnegative integer residue of a rational modulo d. The unit application uses
m=3, c=1 and L=3; each literal control uses its stated multiplier, forcing
and lower bound.

For multiplier m and forcing c, define

    (A v)_i = 2^e_i v_(i+1) - m v_i,
    h0_sigma(j) = L + 2j,
    y = h0 + 2 P a,
    B = A P,     u = (c*1-A*h0)/2.

For d prime to q put

    r_d = rho_d(a),  b_d = (a-r_d)/d,
    s_d = P b_d,     f_d = B b_d = (u-B r_d)/d.

Then h_(2d)=h0+2P*r_d and

    k_(2d) = (A*h_(2d)-c*1)/(2d) = -f_d.

For p=2 or 3 and tau=rho_p(b_d),

    b_(pd) = (b_d-tau)/p,
    f_(pd) = (f_d-B*tau)/p.                         (1)

These are exact full-vector identities, not approximations to a constant
forcing. Both prime orders commute. The same actual vertex is used in both
rows through A; P retains every shared threshold.

**Integrality of f_d does not require an integral source.** It
holds at every admissible d by the residue construction. For the literal-unit
rational source (19,31,49)/5, a=(2,1,4)/5 at d=1 and

    f_1=(0,1,-1),

although a is not integral. What integrality supplies is a finite terminal
integer digit expansion, not integral intermediate forcing.

For a nonnegative integer a, at d<=max(a)<2d the vector b_d=n is zero/one.
But s_d=P*n is a sum of all cuts with n_j=1, not necessarily a single cut.
The offset-five 17-cycle at d=128 has n supported at its last two ranks,
so s has value 1 at orbit phase 8, value 2 at phase 10, and zero elsewhere.
Its forcing is supported at phases 7,8,9,10 with values 2,-3,4,-6.
The smaller offset-five cycle (19,31,49) at d=8 has

    n=(1,0,1), s=(1,1,2), f=(-1,1,2).

Thus even ||f||_infinity=2 does not force a single cut. There is no claimed
ordinary-unit countercycle: these refute the generic deduction from binary
terminal digits, not a separately proved ordinary-unit-specific restriction.

## 2. Scalar and quotient first tests

For positive forcing and r=2^(E/K)>m, the positive Perron functional gives

    Phi(f_d)=(r-m)*Phi(P b_d).

On every surviving nonzero profile the right side is positive. This holds
also on the positive offset clearings; it supplies no literal-unit exclusion.
Mixed signs in the full f vector occur both on surviving rational unit sources
and on surviving integer controls. No universal vector-sign rule was proved;
the phase-resolved sign tables are retained rather than interpreted as a
classification.

The phrase “Phi(f) modulo the order of [1]” is not by itself a defined
cokernel invariant: Phi has generally irrational weights and does not
annihilate A Z^K modulo that integer. Its natural integer repair gives the
same denominator class. Since P is unimodular,

    d [f_d] = [u],     2 [u] = c [1]  in Z^K/A Z^K.

For m=3, multiplication by two and three is invertible in this group. In the
unit case [f_d] has order q. For an integer offset-c clearing, c[1]=0.
Equivalently the integer left vector

    ell_i=2^S_i * 3^(K-1-i)

satisfies ell^T A=D e_0^T, giving the same cyclic quotient modulo D. There
is no new strict charge. At q=1 this quotient is exactly the zero class that
the target asks us to exclude by other information.

**Post-mortem:** the full ledger is useful bookkeeping, but summing it or
projecting to these scalars loses the remaining rank constraint. Retain
cross-cut interaction instead of treating its terminal forcing as a new unit.

## Positive diagonal coarea cost

Let chi_j be the upper-rank indicator and C_j=A*chi_j. A candidate repair is
Q(f)=sum_i v_i f_i^2 with v_i>0, allowing the weights to depend on the whole
source. It would need a justified sign on cross terms if costs of separate
cuts are to bound the cost of their sum.

There is an exact obstruction. Let z be the maximum phase and p its
predecessor. On any nontrivial positive unit source above one, e_p=1 and
e_z>=2. For the all-ones cut chi_0 and the maximum-only cut chi_top,

    <A*chi_0, A*chi_top>_v
      = -2 v_p - 3(2^e_z-3) v_z < 0.                (2)

This uses the full two-incidence rows, and no choice of positive diagonal
source weights changes its sign. In particular the square cost of their
sum is strictly less than the sum of the two square costs.

On word (1,1,3) the cut columns are

    C0=(-1,-1,5), C1=(2,-1,-3), C2=(0,2,-3).

For C0+C2=(-1,1,2), the ordinary squared norm is 6 whereas the separate
norms are 27 and 13; the cross contribution is -34. The rowwise products
are (0,-2,-15), which verifies the weighted assertion directly.

**Standing:** the nonnegative-interaction/superadditive-coarea proposal is
false. This is not an obstruction to all quadratic functionals, mixed row
metrics, sign-aware interactions, or nonlinear source-conditioned cuts.

**Repair:** use the area spanned by the two whole residuals. It retains all
signed interactions rather than charging each cut separately.

## Full mixed-residual Gram area

At each d define

    F_(p,d)=B*(b_d-rho_p(b_d))/p = f_(pd), p=2,3,
    J_d=||F_(2,d)||^2 ||F_(3,d)||^2 - <F_(2,d),F_(3,d)>^2.

J_d is a nonnegative integer, the sum of all squared two-row minors. It
vanishes exactly when the two full residuals are linearly dependent. Since
B is invertible, the zero test is also dependence of the two full rank-gap
quotients. This equivalence is important: the determinant alone introduces
no extra arithmetic. Any strict supplier must still use the actual unit rows.

**Proved initial supplier:** for every nontrivial positive rational unit source
with all modulus-12 rank floors passing, J_1>0. The proof in
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_proof|the initial-area proof]] does not assume nonintegrality. In brief:

- The true minimum N has exponent one, is 3 modulo 4, and is nonzero modulo 3.
  Therefore n_0=rho_6(a_0) is 2 or 4.
- A zero binary quotient contradicts this; a zero ternary quotient forces
  N=7, whose actual unit orbit drops below 7.
- Nonzero dependence forces a=(1-beta)rho_2(a)+beta*rho_3(a), beta>1.
  Every gap coefficient is 0,1,2beta,beta,1+beta. Coefficients beta and
  1+beta require beta>=4 and beta=4 modulo 6.
- The minimum is 3+2beta or 3+4beta. In the first case its next rank must
  either be divisible by three or map below the minimum. In the second,
  1<beta<4 is impossible by even gap lengths, beta=4 gives the actual
  dropping orbit 19->29->11, and beta>4 forces a positive two-cycle with
  equation 2^e(3+4beta)=16+18beta, e>=2, which has no positive beta.

This is a strict unit-sensitive construction test, beyond the unweighted
crossing count. It uses actual shared vertices, rank intervals, and the
literal unit in the small-orbit and minimum inequalities.

The offset-five control (19,31,49) has F_(2,1)=(0,2,2), F_(3,1)=(0,1,1),
so J_1=0. It lands exactly in beta=4, N=19; the ordinary-unit dropping orbit
is unavailable at forcing five. The normalized rational unit version fails
its modulus-12 floors and therefore does not contradict the initial lemma.

## Propagation and the exact open link

For every nonnegative integer a, sufficiently large d makes both F vectors
zero. Indeed F_(3,d)=0 already once every a_j<3d, and both vanish once every
a_j<2d. All rank floors of an integer source continue to pass. Consequently
any hypothetical ordinary countercycle has J_1>0 but a first dyadic d>=2
with J_d=0.

The missing sufficient statement is:

    For a nontrivial positive literal-unit closed source, if the full
    rank floors at modulus 24d pass and J_d>0, then J_(2d)>0.             (P)

Proving (P), or excluding just the first such loss on integer sources, would
contradict terminal absorption and prove L526. The integer-restricted
first-loss exclusion is target-equivalent. The stronger rational-domain (P)
is only a proposed sufficient statement, not a claimed weaker keystone.

### Failed monotonicity repair

The stronger rule that d^4*J_d always increases is false; its reverse is
also false. Both deciding inputs are literal-unit rational cycles and all
six floor systems used in the comparisons pass.

| Source word provenance | d | J_d | J_(2d) | (2d)^4 J_(2d)-d^4 J_d |
|---|---:|---:|---:|---:|
| first 29 ordinary exponents from 573 | 1 | 4194927 | 5195659 | 78935617 |
| first 29 ordinary exponents from 899 | 16 | 408069 | 23994 | -1583677440 |

Both closed rational sources have q=1738366812781. The exact words are
regenerated exactly from those seed and length pairs by the retained checker. There is no floating-point
sign decision. Positivity propagation is weaker and is not refuted by these
strictly positive values.

Positive forcing and multiplier three alone cannot prove (P): on the
17-state offset-five integer cycle, J_32=15924 and J_64=0, with all floors
passing. The literal forcing one must appear again in a propagation proof.

### Exact predecessor normal form

Let n=rho_12(b_d), z=(b_d-n)/12. Surviving modulus-24d floors give z>=0.
The old and new pairs are exactly

    F_(2,d)   = B*(6z+floor(n/2)),
    F_(3,d)   = B*(4z+floor(n/3)),
    F_(2,2d)  = B*(3z+floor(n/4)),
    F_(3,2d)  = B*(2z+floor(n/6)).                 (3)

The floors here act on the twelve integer digits n_j in 0,...,11. Thus
there is an explicit finite digit interface for a first loss, with the
unbounded vector z and the actual lower profile still retained.

If either new vector vanishes, nonnegativity in (3) forces z=0; hence
b_d, a and y are integral. This branch cannot be refuted by testing only
q>1 examples: it is precisely the unresolved ordinary branch. If neither
vanishes, dependence with ratio lambda>0 gives

    (3-2lambda)z
      = lambda*floor(n/6)-floor(n/4).

This exposes a one-parameter rank profile, except for the equal-coefficient
case. If lambda=3/2, then 2*floor(n/4)=3*floor(n/6), so both integer
floors are zero and every n_j lies in 0,...,3. This is the explicit flat
child case. The normal form and its zero-vector implication are checked
at every retained scale in `evidence/util/area.py`.

Even integral full residuals and the rank cone cannot propagate positivity
by themselves. For word (1,1,3), take z=(2,1,4)/5 and n=(2,3,0).
Then a=12z+n=(34,27,48)/5, with every modulus-24 rank floor passing.
The old residual pair is (1,4,-4),(2,3,-7), independent; the new pair is
(0,3,-3),(0,2,-2), dependent. All four residuals are integral. The actual
values are (83,147,253)/5, and their row forcing is (9,13,-19), not one.
This is a counterexample only to induction from bare radix/rank data;
it is not a counterexample to (P).

What is missing is a consequence of B*a=u, with the actual lower
residues retained, that excludes these terminal/collinear configurations.

The initial proof cannot simply be reapplied to b_d. Its physical base
profile is h_(2d), not 3+2j, and its forcing is f_d=-k_(2d), not the
literal unit. That is the exact broken step of the attempted induction.
No uniform first-loss inequality or rank restriction was proved.

**Post-mortem and continuation:** the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/_index|first-loss analysis]]
retains the exact terminal identity and classifies the nonzero branches.
[[theory/g0_cycles/L2603_mixed_residual_dependence/_index|L2603]] bounds the
denominator away from dependence ratio 3/2 and identifies that ratio with
three equal minimal profiles. The terminal scalar still adds no inequality,
and the bound does not exclude q=1. Two closed integer offset controls refute
a repair using positive constant forcing and unit congruences, including one
with minimum above its forcing. Primitive common-profile exclusion is refuted by
[[theory/g0_cycles/L2605_primitive_central_exclusion/_index|L2605]].
The stronger
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/_index|full-prefix and cyclic-interval repair]]
remains open at unit first-loss exclusion. A future proof must add an ordinary-unit constraint, not infer it from
the q>1 sample. The first-loss zero branch and noncentral q=1 branch also
remain open; no different frame's tool is currently established as necessary.

## Controls and integrality

- 3x-1 through 5 and 17: the unit sign changes the minimum's residue condition
  and the affine inequalities. Their integer profiles absorb; the through-5
  initial area is already zero.
- 5x+1 through 13 and 17: the minimum may have exponent two, and the factor
  three in the proof is absent. Both absorb. Source-selected ternary residues
  are used in the checks; no invertibility of A_5 modulo three is assumed.
- Trivial 3x+1: y=1 violates the nontrivial lower-bound premise. With lower
  bound one its rank excess and every area are zero.
- Offset five through 19: the exact initial-zero witness above isolates literal
  forcing one. Offset five through 187 has a positive-to-zero area transition.
- Offset 59 through 217: all integer floors pass and its area reaches zero;
  its constant forcing cannot be substituted for one.

At every stage the same actual integer h_i is used in its incoming and
outgoing rows. For the source, ordinary integrality is what terminates all
rank-gap quotients; the integral intermediate residual is not enough.
Neither independent edge moments nor independent modular lifts supplies the
shared source equation. The Gram zero criterion itself loses A by
invertibility; the actual unit proof must therefore be stated explicitly,
as it is in the initial lemma, and is still missing for later scales.

## Reproduction and scope

The [evidence entry point](evidence/main.py) reconstructs every deciding
source from literal rows. It checks the exact forcing updates, the twelve-digit
normal form, the control transitions, both normalized-area sign witnesses,
and the nonconstant-forcing counterexample. It also replays the bounded
word, structured-family and low-denominator tests described in its
[coverage page](evidence/_index.md). These finite domains do not establish
universal propagation. The initial lemma has its separate written proof.

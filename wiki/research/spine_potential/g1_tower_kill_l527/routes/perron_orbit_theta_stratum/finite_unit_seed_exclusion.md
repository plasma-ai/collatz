---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_unit_seed_exclusion
title: "Finite-unit seed exclusion and its surviving word class"
desc: |
  Combined author sketch for primitive-matrix transcendence,
  the cascade tower, arbitrary bounded paired-dyadic gaps, and
  near-critical linear runs. Exact normalization reaches beyond
  position lacunarity; logarithmic-depth words expose the remaining gap.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Finite-unit seed exclusion and its surviving word class

## Target and standing

The target is TIF*: no DIV*/TENDING word has a nonnegative integer
seed, in the exact vocabulary of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]].
The implications below exclude explicit strata, not the full horn.
L821–L824 have whole-conclusion independent reviews and separate
passing grades at their exact stated scopes. L823's outside-statement
polynomial boundary was corrected under the grade's explicit condition
and accepted before L821 and L824. The later residual approximation
attempts below remain author-recorded; their height and nonvanishing
suppliers are open.

For a word with infinitely many positive one-runs and zero-gaps, write

```text
w=1^d_0 0^g_0 1^d_1 0^g_1 ...,
r_0=0,   r_(j+1)=r_j+d_j+g_j,    A_j=sum_(i<j)d_i,
X_j=2^r_(j+1)/3^A_(j+1),         Y_j=2^(r_j+d_j)/3^A_(j+1).
```

Words beginning with zeros are restored by the rational affine
finite-prefix identity. The arithmetic statements do not require
DIV* or TENDING except where their hypotheses explicitly say so.
Eventually constant words are outside this positive-run presentation.

## The held argument and its consumers

The literal identity is
`-nu=1+sum(X_j-Y_j)`. All signed summands have distinct increasing
2-adic valuations. A tail left after deletion of any finite set
therefore cannot vanish. This is exactly the nondegeneracy needed by
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], applied to one distinguished moving tail and
a fixed finite set of units. The source statement is checked and
its proof read; its Subspace Theorem input is explicit.

Two height estimates give different interfaces:

| Arithmetic input | Consequence under the stated seed assumption |
| --- | --- |
| The rational prefix through r_k has height at most 3^r_k. | If the seed has degree D, every fixed J has limsup r_(k+J)/r_k≤D log_2(3), by L823. |
| For a rational seed, normalizing the tail by 3^A_k/2^r_k cancels the full power-of-two denominator. | If Xhat_(r_k)→∞, every fixed J has limsup [r_(k+J)−r_k+d_(k+J)]/log_2(1+Xhat_(r_k))≤1, by L824. |

Here `Xhat_n=(3^O_n+C_n)/2^n` is exactly L601's symbolic
height. The second estimate is proved under a rationality
assumption; it is not an unconditional height estimate for an
arbitrary 2-adic number.

These estimates compose as follows:

- [[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|L821]]:
  Perron growth of literal run starts supplies L823's hypothesis
  for every stated primitive-matrix schedule. Its seed is transcendental.
- [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]]:
  all paired-dyadic words W_(D,g) with bounded positive gaps satisfy
  r_(j+2)/r_j→2, even for arbitrary aperiodic gap choices.
  Their seeds are transcendental.
- [[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822]]:
  the literal cascade has a three-run position ratio tending to
  125/76>log_2(3), and also has a direct three-unit proof.
  Its seed is irrational. Its candidate membership assertions
  are not premises of that proof.
- [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]]:
  for d_j=j+6 and arbitrary choices
  `g_j=floor((log_2(3)-1)d_j)-epsilon_j`, epsilon_j in {1,2},
  normalized two-run clusters exceed the symbolic height.
  The seed is irrational. DIV*, TENDING and strict subcriticality
  are proved directly for every choice sequence.

L821 does not consume the unresolved analytic coset-cover premise.
L822–L824 do not consume L699 or a finite Mahler representation.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence|conditional
coset argument]], the general AF import and the formal Mahler
obstructions retain their separate scopes.

## The surviving class and the failed universal inference

The fixed-cluster method does not complete TIF*. For example take

```text
d_j=floor(log_2(j+1))+6,
g_j=floor((log_2(3)-1)d_j)-epsilon_j,   epsilon_j in {1,2}.
```

L824 proves directly that every such word is DIV*, TENDING and
strictly subcritical. At run starts its symbolic logarithmic height
is between j and 3j+2. Every fixed cluster has endpoint distance
O_J(log j), so its normalized ratio tends to zero. Its position
ratios also tend to one.

Thus “TENDING forces a sufficient fixed-cluster margin” is false.
Increasing one fixed J, applying the same theorem at more indices,
or substituting a larger finite census cannot repair that inference.
The example is a counterexample to this proposed combinatorial
bridge, not an integer-realizable counterexample to L527. Its seed
values remain undetermined by these two criteria.

The exact remaining task for this approach is arithmetic exclusion
of rational nonnegative seeds within the DIV*/TENDING words
satisfying all these bounds. Other existing family exclusions may
intersect that class; no assertion that every member is untouched
by all other methods is made.

## Interval construction and remaining obligations

The changed input is the fixed-denominator normalization. It permits
local approximations to be compared with log Xhat at their starting
point instead of the full prefix length. A next attempt should use
intervals containing an increasing number of runs while keeping
their arithmetic description short.

For orientation, a finite word v of length ell, o ones and carry C_v
has the rational periodic seed

```text
nu(v^infinity) = -C_v/(3^o-2^ell).
```

Its numerator and denominator have O(ell) binary height. If the tail
at a moving start begins with v^M, its 2-adic value agrees with this
rational number modulo 2^(M ell). Under a rational original seed,
the moved seed has a fixed denominator and height controlled by
Xhat. Unless it equals the periodic seed, clearing the two odd
denominators gives the elementary proposed comparison

```text
M ell <= log_2(1+Xhat at the start) + O(ell) + O_nu(1).
```

The equality case must be treated as an actually periodic tail,
using uniqueness of the parity seed; it cannot simply be discarded.
This is an opening for an interval construction, not a proof that
long repetitions occur on every surviving word.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_interval_compression|interval
calculation]] carries this attempt further, at author standing:

- Combining M runs of one depth into a single rational aggregate
  transfers almost all its height to numerator primes outside
  {2,3}. Theorem 4's near-unit parameters require more than three
  times that height in error precision; the available ratio has
  upper limit at most one. Enlarging S by any fixed set cannot
  make that proposed uniform compression valid.
- Keeping endpoint exponents or gap counts loses order information.
  Swapping adjacent short and long gaps changes the carry at
  precision d+G, far below the required moving-height scale.
- A periodic approximant proves irrationality when infinitely
  many whole depth plateaus have constant gap choice. Choices
  on the other plateaus are arbitrary. This is a labelled partial,
  not the full arbitrary-choice family.

The order-sensitive
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive
interval construction]] uses the prefix-count polynomial
`H_b(z)=sum_(i<M) 2^(sum_(t<i)b_t) z^i` at
`q=2^(d+G)/3^d`. Its normalized integer kernel supplies one
row of formal order M, degree about 5M/8 and logarithmic
coefficient height O(M). Clearing the literal integer form
prices denominator valuation loss without assuming Q(0) odd.
Together with the moving-height bound, this leaves a quantitative
nonvanishing selection problem. Exact wider-degree rows repair
the retained finite failure of the minimum-degree basis, but
no uniform selector is proved.

In the separate chronological coordinates,
[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]]
supplies a nonzero evaluated pair for every word with a limiting
logarithmic growth rate. Every choice in the logarithmic-depth
family has rate zero, so it admits rows with contact N, coefficient
height at most 2^(5N/6) and weighted price at most 2^(2N/3).
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/_index|remaining
literal-line problem]] asks for a row not satisfying
P(2)+nu Q(2)=0 at the same price. Nonzero evaluation alone does
not close the rational or positive-integer seed exclusion.

The leading coefficient at 3, actual preceding-run arithmetic and
the real sign provide explicit sufficient nonvanishing tests.
Properness alone does not supply the sign, and linear contact
does not force a rational approximant's whole continuation to
retain the dyadic quotients. These failed shortcuts have exact
controls. An equality classification or a second evaluated row
still requires proof within the simultaneous height bound.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape/_index|relative
real-error criterion]] supplies a sufficient sign inequality and
prices common monomial and evaluated-zero factors. Its proposed
absolute denominator lower bound fails on a completely classified
one-jump kernel; that family nevertheless has a height-one row
passing the relative test. Thus the failed absolute supplier is
replaced by relative selection, which is still open. No new
whole-family exclusion follows from these interface repairs.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/_index|leading-profile
construction]] also defeats the proposed universal top-coefficient
test with valuation below depth, even when its integer image ideal
is nonzero. Its binomial crossing words admit a different periodic
row with explicit height, literal error and nonvanishing, so the
same construction supplies a restricted exclusion. It also proves
that a fixed rational seed's moved denominator eventually loses
its entire 3-part, making preceding-run congruences available in
the 3-integral rational ring. Uniform coverage by an arithmetic
row or a small rational model remains open.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/_index|integer-selection
alternative]] separates that coverage problem from a full-span
height problem. A short integer family spanning the whole coefficient
kernel would supply two independent evaluated pairs whenever that
evaluation space is two-dimensional. Otherwise every row represents
one reduced rational function of degree below M-L-v and contact M-v.
The high-leading-valuation witnesses can lie in the two-dimensional
case; they do not force a rational exception of the second kind.
Uniform short spanning at the prescribed degree is false by the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|conductor
lower bound]], even for a pair spanning the evaluated image.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/_index|nonconstant
residual successor]] repairs all two-run periodic models of period
p=M-L at sublinear extra degree and proves a general short formal-pair
bound with degree slack. Actual evaluated independence still
requires a binary-specific argument; its analogue for general
integer coefficient sequences is false. The one-direction
rational exceptions at that longer window remain. The literal
rational-denominator, one-run-shift and common-leading-power modulus
costs are explicit.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces|combined
literal certificate]] composes conditional exits with one
affordable integer-form budget. In particular, strict relative escape
produces a bounded approximant, whereas L766 forces a hypothetical
rational seed's moved values to grow. This gives signed-rational
non-equality for certified rows. L766 also excludes the full
one-direction branch at its own height-adapted window. Supply of
certified affordable rows, the near-balanced two-direction branch,
and transfer between these window lengths remain open.
The exact-depth condition of L761 permits the weaker relative bound
2^d eta/(1+eta) tending to infinity, with no extra row-height charge.
L763 supplies a priced row after recentering a one-defect periodic
window; arbitrary binary windows need not belong to that class.
L767-L768 also price structured denominators at the shorter window:
boundedly many narrow exponent bands or a tight factor-degree distribution,
with logarithmic coefficient height o(Md), give signed-rational exclusion.
The narrow-band supplier cannot cover every window unconditionally by
L769; the dense factor class and a uniform arithmetic cover remain open.

The all-word extension has an exact
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/_index|variable-depth
contact and height interface]]. Its odd-step refinement produces a
dyadic matrix without assuming equal depths or neglecting intervening
bounded-depth runs. It proves a positive height margin for explicitly
balanced windows, with their starting height priced. A
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|literal
control]] disproves universal supply of that stronger hypothesis;
a second disproves a universal upper zero-gap slope using a distant
shielding anchor. Both retain positive actual contact margins.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
construction]] supplies another all-word integer matrix, a sharper
correlated global-height identity and exact rectangular counts.
[[theory/g1_tower/L849_chronological_height_supplier/_index|L849]]
supplies cofinally affordable rows for every DIV* word, with a
weighted height saving of at least N/400.
[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]]
also pays a nonzero evaluated pair when the growth rate has a limit,
including every logarithmic-depth choice sequence. Literal
nonvanishing remains open even there; nonlimiting profiles retain
an additional evaluated-pair supplier obligation.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces|combined
supplier]] now separates signed width from simultaneous selection.
The fixed-denominator and exact-depth interface permits
log^+(1/eta)=o(k); a Bernstein cone meets this width bound, but its
contact feasibility and integer price remain unproved. L756 pays
signed renewal contact after O(M/d) slack without supplying that
cone. L771 restricts certificate growth by transporting one pair;
its saturation argument, applied in chronological weight coordinates,
preserves the weighted price and can improve the normalized
lower-jet certificate. A useful pair and unbounded certificate
are still missing. None of these implications changes membership,
the rational-height convention, or the full-word scope.

No uniform height, denominator and nonvanishing package is proved.
The next investigation attacks those three interfaces
together; another fixed cluster or the same one-aggregate
near-unit application cannot do so. A generic “growing-dimensional
Subspace Theorem” remains the unresolved hypothesis of the
[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/_index|S-unit
alignment route]], not an available input. If compression fails,
the next sketch must retain its explicit failure and introduce
different arithmetic information; a description of the surviving
class alone is not progress toward its exclusion.

## A finite-state alternative and its source boundary

An alternative proposal was to represent the allowed inverse blocks by
a finite transducer and test their output expansions for eventual zeros.
The path-set result in Hare–Vávra, *Self-similar sets and self-similar
measures in the p-adics*, does not supply that construction here.
Condition (C), on printed page 248, requires slopes of the form
`±p^k`, k≥1, rational p-integral translations, and a finite
nondegenerate collection of maps. Proposition 1.1 and the announced
transducer construction assume that condition. The definitions and
statements on pages 247–253 of the [published paper](https://ems.press/content/serial-article-files/48830)
were inspected; its proofs are not consumed.

For one Collatz block `1^d 0^g`, d,g≥1, the exact inverse map from
the final seed y to the initial seed is

```text
f_(d,g)(y) = (2^(d+g)/3^d)y - (3^d-2^d)/3^d.
```

This follows by summing the one-run carry. At p=2 its slope has
the odd factor 3^(-d), so even a fixed finite collection of these
maps fails the required slope condition. Conjugating by one
invertible affine map preserves each slope. A finite concatenation
containing D>0 ones has slope `2^L/3^D`, which also cannot be ±2^k.
Thus neither a common affine coordinate nor finite blocking makes
this particular source theorem applicable.

The failure is the source interface, not rationality or 2-adic
contraction of the maps. It does not rule out a different transducer
construction. A position-dependent coordinate would introduce extra
arithmetic state whose uniform finiteness needs proof. Reopening
requires a theorem allowing these odd unit factors with a usable
state bound, or a direct construction controlling that state.
Dimension or almost-everywhere statements alone do not exclude a
specific nonnegative integer seed.

## Evidence and review boundary

L821's existing 16384-bit checks compare literal words, carries
and signed carriers, including singular and bounded-gap controls.
L822's evidence checks the exact cascade telescope and three-run
geometry; L824's checks exact rounding, normalization, rational
denominators and suffix scores. These finite checks warrant no
infinite approximation statement or verification tier.

The [[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/_index|L823/L821
record]], [[theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/verify/_index|L822
record]] and [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/_index|L824
record]] retain their distinct whole-conclusion examinations, exact
subjects, source use and qualifications. L822's acceptance does not include
DIV*/TENDING membership. L824's family membership and logarithmic-depth
boundary were examined separately. These records give no warrant to an
unproved uniform supplier in the residual approximation sketch.

---
name: research/wall/foundations/no_affine_linearization_l66/leads/renormalization_direction_cocycle
desc: |
  Open lead, scoped to the remark2_repair consumer: L337's twin sequences
  (rho, D) have one companion-matrix transport along the
  Gauss/Stern-Brocot ladder, a candidate direction transverse to
  shift-time in the category L66 does not price. The first exact
  restriction probe shows the bare transport is algebraically a coboundary
  with collapsing projective directions; its axis values are nevertheless
  unbounded, excluding bounded real primitives on any compact carrier
  holding the rung periodic data.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/foundations/no_affine_linearization_l66/leads/renormalization_direction_cocycle

[[research/wall/foundations/no_affine_linearization_l66/leads/_index|..]]

[[research/wall/foundations/no_affine_linearization_l66/leads/renormalization_direction_cocycle/evidence/_index|evidence/]]: Exact first probe of the renormalization-direction reading: the
standard words and companion transfers at L261's ten certified
rungs, all nine Wronskians, the distinction between the singular
axis chart and genuine projective separation, the unconditional
last-term bound with its Christoffel-free rate, sign covariance,
endpoint alternation, and the nested slope brackets at log_2 3.

***

**Status: open.**

**Scope.** This entry is scoped to exactly one consumer: the
[[research/wall/foundations/no_affine_linearization_l66/doors/remark2_repair/_index|remark2_repair
door]]'s clause (2) -- a second genuinely independent expanding
direction, carried together with clause (3)'s retained +1-cocycle.
It does not touch the CF-lane consumer killed at
[[research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle/_index|critical_hecke_mahler_cocycle]],
whose obstruction and reopening condition concern
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]'s open legs (rung
supply and intercept timing, not coefficient size) and are not
re-litigated here: that grave never evaluated this L66-repair
consumer.

**The observation and its exact transport.**
[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]]'s package
carries twin cocycles: rho with its concatenation law, and the
mediant denominator D with the identical covariance
D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v) -- two 1-cocycles with the same
twist. Along the standard-word ladder both satisfy
v_j = c_j v_{j-1} + d_j v_{j-2}. The precise first-order state is
therefore the adjacent frame F_j = (v_j, v_{j-1}), with

    F_j = F_{j-1} R_j,
    R_j = ((c_j, 1), (d_j, 0)),
    det R_j = -d_j.

Read this companion transport over the RENORMALIZATION dynamics --
the Gauss/Stern-Brocot movement in word slope along the continued
fraction of log_2 3 -- rather than over shift-time. That direction
is a candidate second direction transverse to shift-time, and it is
neither abelian nor algebraic-endomorphism-shaped: the category
[[theory/wall/foundations/L66_no_affine_linearization/_index|L66]] does
not price.

**What the first restriction probe decides.** The ladder Wronskian

    rho_j D_{j-1} - rho_{j-1} D_j
      = (-1)^j 2^{p_j + p_{j-1} - 2}

is det F_j, the Casoratian of two solutions of the same second-order
transport. Its nonvanishing certifies exactly adjacent-frame linear
independence. It does not certify a nonzero cohomology class: on the
bare ladder ray, B_1 = I and B_j = R_2 ... R_j give
R_j = B_{j-1}^{-1} B_j, so the restricted matrix cocycle is
algebraically a coboundary. The exact ten-rung probe also separates
two notions obscured by the raw formula. The axis chart
|rho_j/D_j - rho_{j-1}/D_{j-1}| grows strictly, because that chart
becomes singular as D approaches the near-critical line; the
normalized projective wedge shrinks strictly, with exact finite
comparisons placing it at scale 1/(q_j q_{j-1}). Thus the ladder
exhibits projective slaving, not uniform transversality, on the
certified inventory. This is evidence at ten rungs, not an
all-rung asymptotic.

The scalar normalization makes the distinction exact.  Put
g_D(w)=D(w)/2^{E(w)}=1-lambda(w) and
g_rho(w)=rho(w)/2^{E(w)}, where
lambda(w)=3^{|w|}/2^{E(w)}.  Then g_D is the scalar
lambda-coboundary of the constant transfer 1.  In contrast,
g_rho is not a scalar coboundary on the full word monoid: the
one-letter words of exponent e=1 and e=2 would force the
constant transfer to be respectively -1 and +1.  Normalizing
both columns also removes the apparent exponential size of the
Wronskian:

    g_rho(s_j) g_D(s_(j-1)) - g_rho(s_(j-1)) g_D(s_j)
      = (-1)^j/4.

This distinguishes the two scalar cocycles but still does not produce
a class on the carrier the door needs; whether g_rho survives
after restriction to a specified compact renormalization carrier and
regularity class remains open.

There is also an all-rung bound, and its load-bearing half needs no
imported convention. Every letter of every standard word lies in
{1, 2} by induction on s_j = s_{j-1}^{a_j} s_{j-2}, and every term of
rho is positive, so the last term alone gives rho_j >= 2^{p_j - 2}.
With the convergent error |p_j - q_j log_2 3| < 1/q_{j+1} and the
mean-value bound on |2^{p_j} - 3^{q_j}| this yields

    |rho_j/D_j| > q_{j+1}/8,

unconditionally. Sharpening the same estimate with the prefix
discrepancy |E_i - i p_j/q_j| < 1 of a cyclic Christoffel word
improves the rate by a factor q_j/4, to

    |rho_j/D_j| > q_j q_{j+1}/32,
    |D_j/rho_j| < 32/(q_j q_{j+1}),

and that sharper form -- only the rate, never the conclusion --
inherits [[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]]'s
recorded standard-word/Christoffel convention, to verify at corpus
grade before load-bearing use.

Either rate suffices for the consequence. The projective lines
converge to [1:0] while the signed axis endpoints are unbounded. On
any compact carrier containing all rung periodic points, the
coboundary equation forces a real-valued primitive at those points
to equal rho_j/D_j, so no bounded, continuous, or Holder real-valued
primitive can meet that calibration. This is a conditional survival
result, not the requested object construction.

The escape is narrower than it looks, and naming it precisely
constrains the carrier. Compactifying the coefficient fiber to the
projective line does erase the mark -- but only because it
identifies the two ends. Since rho_j > 0 and
sign(D_j) = sign(p_j - q_j log_2 3) alternates, the axis endpoints
run to -infinity on even rungs and +infinity on odd ones, reaching
[1:0] from opposite sides in strict alternation. So any
order-respecting compactification retains the marked section, and
what the eventual carrier must not do is forget the ORDER on the
Archimedean boundary -- which is precisely the datum
[[research/wall/foundations/no_affine_linearization_l66/leads/sarithmetic_affine_home/_index|sarithmetic_affine_home]]
fact 3 records as the sign's home. The two leads describe one
object from two sides: this card supplies the quantitative witness,
that card the structure surviving it.

The +1 sign-site is the marked rho section, not the transfer
matrices: the twin sends rho to -rho while leaving D and every R_j
unchanged. It flips the oriented Wronskian, but |det F_j| is
sign-blind. Any carrier must retain that marked section rather than
only the companion matrices.

**Candidacy, not construction.** What the repair specification
demands is one compact object carrying the golden-mean/C dynamics,
the second independent expanding direction, and the retained
cocycle, plus a rigidity mechanism pointwise on a countable dense
set. Nothing here builds that object; this entry records the one
concrete transport presently available for testing the
second-direction clause. Its projective collapse is the slaved-fiber
risk the eventual carrier must beat. The adjacent
[[research/wall/foundations/no_affine_linearization_l66/leads/sarithmetic_affine_home/_index|sarithmetic_affine_home]]
lead leaves the clause explicitly open (independence of the second
expanding direction along any candidate subspace is unproved).

**Bridge obligation.** Not an equivalence -- an object-construction
candidacy against an existing door specification. On the ray the
algebraic class is zero, so "non-coboundary" has content only after
the compact carrier and the allowed primitives are named. For a
regularity class reg the relevant object is
H^1_reg = Z^1_reg / delta(C^0_reg), not a quotient of regular
cochains by algebraic cochains. The all-rung bound excludes a
regular primitive only for a compact carrier that contains the rung
periodic data and retains an ordinary real/normed coefficient fiber.
The constructed object must verify those calibration hypotheses (or
name a different coefficient category), make the marked +1-cocycle
nonzero there, AND come with a rigidity mechanism pointwise on a
countable dense set; absent that, the companion transport is
scaffolding only.

The calibration is not a diffuse requirement. The rungs are indexed
by slopes p_j/q_j converging to log_2 3, with consecutive slopes
bracketing it at width 1/(q_j q_{j+1}), so on any carrier whose
Gauss direction carries a continuous slope coordinate the rung
periodic points accumulate on the single fiber over log_2 3 -- and
that is where the forced primitive blows up. A carrier evading the
bounded-class obstruction therefore cannot do so by rearranging the
rungs: it must omit periodic points cofinally, drop the continuous
slope coordinate, or leave the real-valued fiber. That
slope-coordinate clause is a named hypothesis, natural for a
renormalization carrier but an assumption nonetheless.

**Upgrade condition.** State precisely what compact object would
carry both the shift-time expansion and the Gauss-shift expansion
with the marked rho section retained -- the door's clauses jointly,
not severally -- and name the primitive regularity. The bare-ray
question is settled: the Wronskian is determinant bookkeeping for
an algebraically trivial transfer, and the affine calibration is
unbounded along all rungs. The remaining first question is whether a
joint carrier contains those periodic points in a coefficient
category where this bounded-class obstruction is load-bearing rather
than collapsed at projective infinity. Kill condition: failure of
genuine independence or survival of only the sign-blind companion
matrices on every candidate carrier -- L66(3)'s slaved fiber is the
failure to beat -- recorded on the door.

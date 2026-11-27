---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/balanced_forks
title: "Balanced forks and complete primitive height"
desc: "Genuine raw forks on original pd histories, exact non-scalar finite improvement, all-H2 occurrence comparison, and the unresolved same-index height estimate."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-31T22:10:48Z
---

# Balanced forks and complete primitive height

***

A balanced fork combines two even-z and two odd-z values after a common
raw word. Its cancellation changes the projective direction of the full
pair; scaling one pair cannot do that. The following formulas and finite
witnesses retain one fixed positive seed and divide the complete gcd.
These are author-recorded arguments, without independent examination.
L4372 is stale through [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].

## A finite improvement over both constituent pairs

For shortcut seed x_0=27, z_0=28, take globally pd starts
(5,6,7,21) and gamma=(-12,12,1,-1). The initial full pair is
(747711,-20935908), with zero evaluation. After one common odd step
the values are (108,162,243,891); the next raw shifted value is 648.
At that first failure the full pair is (193346109,22126932), its gcd
is 81, and its primitive pair is (2386989,273172). Its precision is
26, height 2660161, and exact dyadic ratio is 67108864/2660161.
The two constituent pair ratios are 256/13 and 33554432/2451647.
The fork's ratio divided by the larger is 3407872/2660161>1.
This is a convergent finite orbit, not a height law.

The same raw pair can be rematched exactly in the canonical quotient
coordinates by multiplying each coefficient by its endpoint's ternary
level and retaining the residue constant. The coefficient vectors at
shifts zero, one, two are (-36,36,3,-27), (-36,36,9,-27), and
(-36,108,3,-27). These change with the shift: this is not a fixed
normalized vector, nor evidence that its residue correction vanishes.

## Positive source from deep pd descents

L4372 proves cofinal genuine forks with arbitrarily long pure-odd common
words in the unbounded-pd-depth branch of H2. Its positive source is
alpha beta(c_b-c_a)/(2g). A two-plus-two asymmetric version has source
3alpha beta(c_a-c_b)/(4g); equal depth separations would instead give
zero source. None of these formulas bounds primitive height.

## All-H2 adjacent-pair occurrence comparison

The following complete author derivation is retained as a provisional
comparison. It includes bounded pd depths, unlike the positive-source
formula above. It carries no independent verification or height theorem.

Let d be the least depth occurring cofinally among original pd times.
After a finite prefix all pd depths are at least d. Infinitely many
consecutive pd pairs must drop from depth d+1 to d, and each such pair
is adjacent in ordinary time. Otherwise the pd depth would eventually
be constant d: any later larger depth followed by a recurring d would
require another such downward step. A constant-depth pd tail is
impossible on the assumed divergent positive orbit:

- If d>=2, the score-drop bound permits a gap of at most two; a
  one-step gap decreases depth by one, and a two-step gap decreases
  it by two inside the odd run (to zero when d=2).
- If d=1, the only possible constant-depth pattern has gap two and
  raw parity 10 forever. The two-step map z -> (3z+2)/4 is bounded.
- If d=0, the sharper score drop at an even-x step is at most two,
  so the pd gap must be one. This would be an all-even positive
  integer tail, which is impossible.

Thus there are infinitely many adjacent original pd pairs t,t+1 with
depths d+1,d, including when all pd depths are bounded. Write
e_t=z_(t+d). These are distinct ordinary integers equal to two modulo
four. Repeated residue-class pigeonholing gives an auxiliary 2-adic
accumulation point of these VALUES. For any prescribed lower contact
order, choose chronological pair starts a<b<c with

    r=v_2(e_a-e_b)>=2,
    s=v_2(e_b-e_c)>=r+2,
    v_2(e_a-e_c)=r.

Both r and s can be made arbitrarily large. For completeness, choose
a late a in a sufficiently deep infinite residue class but different
from its accumulation point, then choose b in a deeper infinite class
and c deeper still. Their finite contact orders give the displayed
equalities. The auxiliary accumulation point is not substituted for
the fixed positive starting seed.

At cuts (a,b,b+1,c+1), the common raw word 1^d ends at values

    (e_a,e_b,(3/2)e_b,(3/2)e_c).

Use (BF) with delta_E=e_a-e_b and
delta_O=(3/2)(e_b-e_c). Its first two coefficients have valuation
s-r-1>=1 and the last two are odd. In particular the coefficient at
the latest original cut N=c+1 is odd. In the complete source A_0,
its term is odd, whereas every earlier-cut term contains an extra
power of two. Therefore A_0 is odd and nonzero. The initial balanced
form is a GENUINE multiple of Z-z_0 without any further source
assumption.

The same latest-cut argument leaves the source coefficient odd at
every raw shifted image. At the first failure d+1, the raw value has
valuation s-1. The full numerical content is odd, so the exact
primitive precision is

    nu=N+d+s.

This author derivation gives a cofinal nonzero and genuine raw-fork supplier on EVERY
hypothetical divergent H2 history. It does not assert a bound on
primitive height, nor occurrence of clean ideal phase columns. The
adjacent pair set may have density zero and meet the shadow-event
set. It therefore does not remove the bounded-depth full-phase
coverage obstruction in L4371. It does supersede the need to
leave raw-fork occurrence restricted to the unbounded-depth case.
L4372 additionally gives a positive real source formula and
arbitrarily long common pure-odd words in that subcase; these are
different quantitative inputs, not a stronger all-H2 occurrence claim.

An exact comparison fixture is retained on seed 27:
pair starts (6,43,60), d=1, contacts (r,s)=(2,4), cuts
(6,43,44,61), coefficients (14,-14,9,-9). All three adjacent pairs
are globally pd. The initial multiplier is the odd integer
5137283683615131549. The first-failure primitive pair is

    (-17627429117992617681,-22940818760074150180),
    full content 729, precision 66=N+d+s,
    primitive odd evaluation factor 7.

The evidence driver retains these checks and the ratio-improvement witness. The nontrivial odd factor seven is kept;
the actual precision is not replaced by log_2 of the whole evaluation.

## The quantitative question

The occurrence derivation does not put its adjacent pairs outside the
shadow exception set. It is a raw fixed-seed construction, not a proof
of full ideal phase coverage. The remaining estimate must choose moving
contacts and control both primitive coefficients on the same nonzero
image of precision N+d+s. The primitive odd factor can be nontrivial,
as the exact factor seven in the fixture shows.

The deep-descents construction has first-failure endpoints
(u-1,u,u+1,v+1) when the odd-run exits are u and v. They are independent
of the chosen common-word length. Thus padding at fixed exits preserves
the full pair and surplus, rather than adding a new precision budget.
Moving exits and non-scalar combinations are the live height variables.

The signed cycles fail distinct-state divergence; the quinary branch
changes the ratios to 5/2 and 25/4 and the first-failure factor to two.
Occurrence alone supplies no exclusion of those controls. Actual integer
histories, rather than refreshed finite realizers, are essential to all
complete prefix and contact statements.

[[theory/g2_divergence/L4372_deep_pd_genuine_balanced_forks/_index|L4372 supplies the unbounded-depth positive-source theorem]]; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/pd_phase_completion|the phase analysis records the complementary completion route and its limitations]].

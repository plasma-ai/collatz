---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/even_carry_corridor
desc: |
  On every Div-and-CT germ the U-clock identity U_N 2^N = U_0 3^{O_N} Q_N
  forces the even-carry residual Q to infinity, while the unconditional
  cap Q_N^2 <= 2E_N+1 pins its rate below (1/2) log2(2N+1):
  divergence-with-CT lives in that corridor, log Q growth localizes at
  dips, and band values read Q as quasi-monotone integers -- the center
  gate's object from a third lane. The band-landing surrogate is false
  (recorded); the dip-localized form is what the evidence sustains.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T10:25:06Z
updated: 2026-10-07T21:13:44Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/even_carry_corridor

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_carry_corridor/evidence/_index|evidence/]]: Exit-determining leg for the corridor: U-clock identity and cap
checks on real orbits, exact dip-localization checks on the
mechanical CT word to N=4096, synthetic CT germs, and two mutation
controls (x=2 repetition breaks the cap; all-odd control grows U
with Q=1); main.py propagates (exit 0 = green).

***

**Status: open lead (tier 0 throughout).** L683 (tier 0) with L325(e)
(tier 1) leaves no divergent orbit cofinally tame (the composition is
recorded on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]]),
so on that chain the Div-and-CT configuration squeezed below is empty;
the corridor stands as a description of the even-carry residual on CT
germs and finite CT words, not as a live DIV-face obligation.

## The corridor

Work in the U-clock, `U = x + 1` along the shortcut orbit. Odd steps are
carry-free there (`U' = (3/2) U`); every even step gives
`U' = (U/2)(1 + 1/U)`, and collecting the carry factors `1 + 1/U` gives
the exact identity

    U_N * 2^N = U_0 * 3^{O_N} * Q_N ,

with `Q_N` a monotone nondecreasing rational that tends to infinity on
every Div-and-CT germ — the divergence input consumed here is
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](a)
(proved, tier 1 read live) together with the tame pin. Against that,
an unconditional elementary cap (the corridor's other wall): because the
carry factors ride distinct positive integer values consumed twice,

    Q_N^2 <= 2 E_N + 1 <= 2N + 1 ,

so `log2 Q_N <= (1/2) log2(2N + 1)`. Divergence-with-CT is thereby
squeezed into a corridor: the even-carry residual must diverge, but no
faster than half a log. The separating instrument the G2' front needs is
exactly a read of the band-wide value residual sharp enough to
distinguish "`log Q -> infinity` at rate `<= (1/2) log N`" from
impossibility.

## Dip localization (and the recorded false surrogate)

The growth of `log Q` localizes at dips: each completed dip contributes
a block increment `q_block` with the exact bounds
`1/(3v) <= q_block - 1 <= 2/v` at dip value `v`. This dip-localized
form is what the evidence sustains — 1512/1512 exact dip checks on the
mechanical CT word to `N = 4096`, with `log2 Q` rising 0.0997 to 4.2829
across dyadic checkpoints, and 927/927 endpoint identity/cap checks on
real orbits. The crude surrogate "`log Q` is comparable to the sum of
`1/U` over band landings" is FALSE — the probe measures mismatch ratios
from 18.4 up to 5.5e5 — and is recorded here so nobody re-walks it: the
growth sits at dips, not at band landings.

## The H2 slot and the third lane

Band values are quasi-monotone integer reads of `Q`, and pinning the H2
slot to the 2-adic digit ledger at pd anchors lands on the same object
the center gate owns — reached here from a third, carry-native lane
(compare
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/center_gate_descent_transfer/_index|center_gate_descent_transfer]],
whose descent/dock machinery approaches that object from the transport
side). This entry is input material for the residual-separation work,
not a route in itself.

## Evidence

`evidence/main.py` (exit 0 = green, under a minute) runs the exact
bounded battery: endpoint identity and cap checks on real orbits,
dip-localization checks on the mechanical CT word, synthetic CT germs,
and two mutation controls that must break — an `x = 2` repetition
violates the cap `Q^2 <= 2E + 1`, and an all-odd control grows `U` with
`Q = 1` (isolating the even-step carry as the sole `Q`-source). All
checks are content-coupled in-flight assertions naming their site on
failure.

## Lens

`Q` IS the +1: odd steps are carry-free in the U-clock, so the entire
divergence funding at band times is even-step +1 carry — the sign-site
is the identity's `Q`-factor itself, windowed by construction. Twin:
the carry channel swaps parity and the twin CT cell is empty —
twin-consistent. Ghost: the cap's proof consumes distinct positive
integer values twice, which the ghost ray does not supply.

## What would sharpen this

Consumption by the G2' front's residual instrument: a band-value read
sharp enough to separate the corridor's two walls. The open technical
edge is a dip-rate law — the exact bounds above convert "how often do
dips complete at value v" into `log Q` growth, so any dip census
feeds the corridor directly.

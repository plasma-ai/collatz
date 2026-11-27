---
name: theory/g0_cycles/L10335_initial_three_ascent_energy
desc: "Open initial energy estimate sufficient for the full three-ascent residue bound."
tags: []
sources: []
id: L10335
statement: |
  For every a,b>=1 and e,f>=2, let c0=max(1,2a-b+1),
  P=3^(a+b+2), M=2^(b+c0+e+f),
  C=3^(b+1)(2^(e-1)-1)+(2^(f-1)-1)2^(b+e),
  v the least positive residue of -C/P modulo M, and w=(P*v+C)/M.
  Then [(3/2)^(b+c0-2a)/v^2]^5*w^3<=1.
status: open
depends_on: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10335_initial_three_ascent_energy

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open, with no verification tier.

The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|exact final-run contraction]]
proves that this initial estimate implies L10318: every relevant
$c\ge c_0$ has $J_c\le J_{c_0}$ and $R_c^5\le J_c$ because
$w_c\ge1$. No converse is proved. The equivalent valuation formulation
of L10318 does not require this stronger initial estimate.

The full finite box $1\le a\le64$, $1\le b\le256$, $2\le e,f\le16$
contains 3,686,400 initial states and has no failure. Its maximum is
$646866/41426511213649$ at
$(a,b,c_0;e,f;v,w)=(1,2,1;2,2;23,44)$.
The universal initial estimate does not follow from this box.

The [[theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_index|first-run induction and fixed positive-monomial repair]]
fail at their exact stated scope. The large-residue theorem proves
this estimate whenever $v\ge2^{b+e+f-4}$ and shows that every positive
first-run lift lands in that safe region.

## Roadmap

Resolve the small-residue initial states, or use the weaker equivalent
tail-valuation statement of L10318. A finite adversarial test of 320,000
actual sources with $a\le10000$ and odd $v\le63$ produces six relevant
initial states, all with $a\le2$ and all passing; it supplies no
uniform bound on the remaining first-run length.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.

---
name: research/g0_cycles/nonaffine_words/source_selection/forcing
desc: "Aligned clock rigidity, rewired projection tests and exact forcing correction delimit literal descent."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_selection/forcing

***

A literal target must close as an ordinary cycle, be nonconstant, and
decrease original primitive (K,maximum). The
[[theory/g0_cycles/L11691_aligned_residue_clock_rigidity/_index|aligned projection rigidity]] proves that preserving every phase modulo 3^p and keeping the clock
differences below 2*3^(p-1) forces the original cycle. It does not
rule out rewiring or a shorter period with a larger maximum.

To test rewiring, take the unique odd representatives of C_i/D modulo
q in [1,2q), and retain only actual integer Collatz edges between those
vertices. Every nonconstant directed cycle shorter than K would qualify
as a lower-rank target. On the small-weight word, q=3^p for p=1..9
gives 2^p vertices and only the cycle {1}. The retained aligned-edge
counts are 9126,6279,4037,4260,5046,4740,4284,4550,4468. A partial
transport graph has not supplied a return equation. This failure is
limited to these moduli and input; arbitrary source-dependent rewiring
remains open. The same construction preserves all specified control
cycles once its representative interval contains them.

The [[theory/g0_cycles/L11692_mean_forcing_ordinary_implication/_index|variable-forcing countermodel]] has high, distinct positive odd integral phases and exactly the
prescribed clocks. It also has bounded forcing defects and mean forcing
one. It is not an ordinary cycle: the individual forcing values differ
from one, with some negative. The phase numerators C_i still belong to
the original rational cycle, not to this rounded record.

Trying to correct the rounded record u at the same itinerary is exact
linear algebra. If s_i=2^a_i u_(i+1)-3u_i and v_i=u_i+2h_i is to
have forcing one, then

    2^a_i h_(i+1)-3h_i=(1-s_i)/2.

The cyclic coefficient matrix has determinant of absolute value D.
Its unique rational solution is h_i=(r_i-u_i)/2. It is integral
exactly when the original rational phases are odd integers, namely full
ordinary admission. Grouping that same literal itinerary into variable
blocks preserves uniqueness and the full determinant. A changed
itinerary is outside this observation and still owes its own return
equation and rank decrease.

The next strictness theorem must therefore use the pointwise +1 rows,
or construct a genuinely new closing itinerary. Neither bounded errors
nor an average positive forcing can be substituted for those rows.

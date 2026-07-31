---
name: g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import
desc: |
  Open lead: the mod-2 parity program's periodic-core kill reaches
  this claim's ground as ONE importable arithmetic statement --
  all-pattern PP-COS-ESC from an order lower bound at the REDUCED
  conductors M_pi; dominant case ord_{M_pi}(2^S) > 2^Delta *
  M_pi^{Delta/S}. The displayed inequality is FALSE as stated at
  exact census classes (41 of 115 through period 22, order-hopeless
  classes among them); the surviving pose is the two-clause
  factor-aware re-pose on this claim's routes ladder.
tags: []
sources: []
status: open
created: 2026-07-31T02:20:00Z
updated: 2026-07-31T02:20:00Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

***

**Status: open. Tier 0 (author-recorded).** The reduction below — that
the import yields all-pattern PP-COS-ESC — is a candidate proof
awaiting adversarial audit, carried with its evidence by the
[[spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead on L528's ladder; the import itself is an **open obligation** —
missing mathematics in the designed-lead form, a gap statement, never
a result.

**The target.** PP-COS-ESC: no canonical all-odd tail in the gap-one
depth-{1,2} corner grammar is eventually periodic with any
supercritical depth pattern — the periodic-pattern kill for every
primitive supercritical pattern at once. For a period
`π = (d_0, …, d_{L-1}) ∈ {1,2}^L` put `Δ = Σ d_i`, `S = L + Δ`,
`B = 2^S`, `C_π` the affine numerator (`C_0 = 0`,
`C_{i+1} = 3^{d_i} C_i + 2^{s_{i+1}}`, `s_i = Σ_{j<i} (1 + d_j)`), and

    M_π = |3^Δ - 2^S| / gcd(C_π, |3^Δ - 2^S|).

**The import.** For every primitive supercritical `π` and every
`r < r_0(π)` (the explicit integer tail threshold beyond which the
count side loses automatically, because `Δ/S < 1`):

    min_k  2^{k·Δ} · ceil(M_π·3^r / B^k)  <  ord_{M_π·3^r}(2^S).

Its dominant case (`r = 0`, optimal `k`) is the single inequality

    ord_{M_π}(2^S)  >  2^Δ · M_π^{Δ/S},        Δ/S ≤ 2/3,

equivalently `[(Z/M_π)^* : ⟨2^S⟩] = O(M_π^{1/3})` up to the factor
`2^Δ`, at the **reduced** conductor `M_π`. Together with the finite
`r`-reduction on the L528 lead, this import yields all-pattern
PP-COS-ESC. It enters the proof at exactly one point: replacing the
half-interval `-1`-involution of the constant-2 kill (and the
one-digit count of its first-pattern successor) by a
multiplicative-order lower bound at the composite conductors
`3^Δ - 2^S`.

**The display is false as stated.** The exact census over all
reduced-conductor classes of primitive supercritical patterns through
period 22 — 115 classes — decides the displayed dominant-case
inequality by exact integer arithmetic: **41 classes fail on exact
`r`-windows**, with count-over-order deficits ranging 1.7× to 56.3×
(census generator and full table:
[[g2_divergence/L568_coset_minimum_reduction/routes/factor_aware_two_clause_repose/_index|factor_aware_two_clause_repose]],
`evidence/census_orders.py`). The failing windows obey a frozen-window
law — each failing class fails exactly on `[onset, ~Δ/log₂ 3]`, the
onset controlled by `(1 + σ + a)` — exact on all 41 failing classes.
So the import as displayed is not an open conjecture to be proved: it
is refuted at named finite classes, and every viable descendant is a
re-pose that concedes the failing windows.

**Order-hopeless classes.** At 15 census classes the count side
satisfies `count_0 ≥ λ(M_π)` (Carmichael function of the reduced
conductor). Since every element order divides `λ(M_π)`, **no order
lower bound of any strength can close these classes** — they are
decidable only by exact decision or by a shape-aware count that sees
more than the subgroup order. Any re-pose must route these classes
around its arithmetic clause.

**The forced-order mechanism.** The small orders on the
`gcd(Δ, S) > 1` sub-family are not accidents: every primitive prime
`p` of the cyclotomic part `Φ_e(3^a, 2^b)` has `e | p − 1` and
`e | d | S`, so `2^S` kills the `e`-part of the order at every prime
of that factor simultaneously (exponent-share collapse). At the
`d = 3` conductor the per-prime order health is essentially perfect —
2 is a primitive root at two of the three primes — yet the subgroup
index is still `95040 = 432 (forced) × 220 (lcm collapse)`. No pure
per-factor order statement recovers the display at all `r < r_0`: the
count side cannot descend to factor moduli, the order side only loses
by descending, and the collapse forces the small orders. This is the
four-part obstruction that makes the two-clause re-pose the unique
surviving shape.

**The even-(11,17) tower datum.** The family `(D, S) = (22, 34)·m`
(conductors `3^{22m} − 2^{34m}`) fails the display at every computed
member `m = 1..6` on `Θ(Δ)`-long `r`-windows — but exact,
certificate-audited computations at the next two members break the
pattern: at `m = 7` the complete factorization (74-digit conductor)
gives `log₂ ord − D = 36.9`, and the display has **no failing `r`**
in `0 ≤ r < 292`; at `m = 8`, `log₂ ord − D = 23.3` with no failing
`r` in `0 ≤ r < 328` (Pocklington certificate tree re-verified by a
dependency-free checker; probe and certificates under the re-pose
route's `evidence/`). No known infinite falsification family exists:
on every family computed so far the failure set is finite and
windowed — exactly the shape the two-clause re-pose prices.

**Audit flag for the carrying lead's twin paragraph.** The
[[spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead's twin bullet states the twin's deposit "can change
`gcd(C_π, F)`". The bare deposit flip does not realize this: it gives
`C^− = −C_π` exactly, so `gcd(C_π, F)` is unchanged; any gcd change
must come from re-anchoring the window, not from the flip. The twin
paragraph makes no twin claim (nothing transports), so nothing
downstream breaks — but that bullet needs its own audit before
anything is built on it.

**Why the reduced conductor.** The reduction to the *full* conductor
`|3^Δ - 2^S|` is false — the primitive supercritical pattern
`(1,1,2,2,2,2,2,2)` cancels a factor 7
(`49350364/588665 = 7050052/84095`) — so every statement must be
posed at `M_π`, not at `3^Δ - 2^S`.

**Why the exponent matters.** `Δ/S = (1+p)/(2+p)` where `p` is the
pattern's depth-two density; supercriticality is `p > p*`, and at
`p = p*` the value is exactly `1/log_2 3`. So the exponent is confined
to `[1/log_2 3, 2/3]` for every supercritical pattern — the demand is
a `(conductor)^{2/3}` order lower bound, not the `(conductor)/2^L`
that a one-digit count would need. That is the difference between an
out-of-reach ask and a target for effective S-unit / coset-minimum
machinery.

**Where it binds.** Least-representative bounds alone do not discharge
it when `-1` is absent from `⟨2^S⟩` (the first such pattern is
`(1,2,2,2,2)`, `M_π = 3299` prime, `ord = 1649` odd). The statement
needed is an order lower bound / index upper bound, not a
minimum-representative bound.

**The ⟨3⟩-coset clause, priced.** The reduced numerator of the digit
stream lies in the single ⟨3⟩-coset `(C_π/(2G))⟨3⟩` of `(Z/M_π)^*`
(orbit-invariant, since `2^S ≡ 3^Δ mod 3^Δ - 2^S`), and a
coset-restricted count is available as a sharpener — but it buys only
the **top of the r-tail** at residual classes, never `r = 0`: at the
period-11 residual class `ord_M(3) = ord_M(2^S) = 146768` exactly
(the two subgroups coincide) and the coset-restricted count kills
only `r = 14, 15` there, provably never `r = 0`, where the count is
at least `2^Δ · ord_M(2^S)`. The dominant case of the import is
genuinely `r = 0` — exactly where the coset cannot help.

**The algebraic-factor sub-family.** When `gcd(Δ, S) > 1` the
conductor factors algebraically — e.g.
`3^27 - 2^42 = (3^9 - 2^14)(3^18 + 3^9·2^14 + 2^28) = 3299 · (…)` —
and algebraic factors force structurally small orders (at that
conductor the subgroup index is 190,080). The import **as stated will
systematically fail** on this sub-family and needs an
algebraic-factor-aware refinement — per-factor orders, or the whole
statement posed at the factor level. This is a named residual case of
the import, not a defect of the reduction.

**The mapped landscape.** Through period 14 the criterion side fails
(exact decision needed, and every such case is decided dead on the
L528 lead) at exactly the reduced-conductor classes 46075 (period 6),
7153 (period 7), 84095 and 588665 (period 8), 88519643 (period 11),
14201190425 and 2840238085 (period 12), 572410702499 (period 13),
57646027 and 328331719 (period 14; both cancellation reductions,
`gcd` 131 and 23) — always with large subgroup index. At period 15
the criterion collapses (1830 of 1935 patterns residual, four
conductor classes, including the entire minimal supercritical layer
`K = 11` at index 1248 and the `gcd(Δ, S) = 3` conductor above at
index 190,080): from period 15 on the import is genuinely
*necessary*, not merely convenient — the per-pattern finite check
stands, but the exact-decision cost at these conductors is beyond any
single sweep. The hard cases concentrate on the critical density —
the residual layers are the near-critical ones, the same place the
band/entropy instrument leaves open at `c = c_*`.

**Scope.** This is a periodic-core boundary statement. Even a full
proof of all-pattern PP-COS-ESC would not price L260/L261's aperiodic
bulk and would not be L528.

**What would sharpen this.** The display itself is refuted (above);
what must exist instead is the two-clause factor-aware re-pose — an
arithmetic tail clause for `r ≥ R(π)` plus a certified finite-window
decision for `r < R(π)` — posed, calibrated, and carried with its
open arithmetic content on
[[g2_divergence/L568_coset_minimum_reduction/routes/factor_aware_two_clause_repose/_index|factor_aware_two_clause_repose]].
The lattice reformulation of the dominant case and its exact limits
are recorded on
[[g2_divergence/L568_coset_minimum_reduction/leads/relation_desert_reformulation/_index|relation_desert_reformulation]].
What a landed re-pose delivers is unchanged: all-pattern PP-COS-ESC,
closing the periodic-core boundary of the mod-2 parity program —
with the order-hopeless classes routed to decisions or a shape-aware
count, never to an order bound.

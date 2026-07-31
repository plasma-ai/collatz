---
name: g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import
desc: |
  Open lead: the mod-2 parity program's periodic-core kill reaches
  this claim's ground as ONE importable arithmetic statement --
  all-pattern PP-COS-ESC follows from a multiplicative-order lower
  bound at the REDUCED conductors M_pi = |3^Delta-2^S|/gcd(C_pi,
  |3^Delta-2^S|); dominant case ord_{M_pi}(2^S) > 2^Delta *
  M_pi^{Delta/S}, Delta/S <= 2/3. The import is an OPEN obligation;
  the gcd(Delta,S) > 1 algebraic-factor sub-family defeats it as
  stated and needs a factor-aware pose.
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

**What would sharpen this.** What must exist: the displayed order
lower bound, uniform over primitive supercritical `π`, at the reduced
conductors — with the `gcd(Δ, S) > 1` sub-family handled per
algebraic factor. What it delivers: all-pattern PP-COS-ESC, closing
the periodic-core boundary of the mod-2 parity program in one stroke.
First construction step: pose the bound per algebraic factor of
`3^Δ - 2^S` on the `gcd(Δ, S) > 1` sub-family, and calibrate the
claim's effective S-unit / coset-minimum machinery against the
decided hard classes above, whose orders and indices are exact data.

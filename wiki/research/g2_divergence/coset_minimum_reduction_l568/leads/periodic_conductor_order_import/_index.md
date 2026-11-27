---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import
desc: |
  Open lead: the mod-2 parity program's periodic-core kill reaches
  this claim's ground as ONE importable statement -- all-pattern
  PP-COS-ESC follows from a multiplicative-order lower bound at the
  REDUCED conductors M_pi. The repaired import is FALSE
  universally: the exact census through period 22 kills 41 of 115
  reduced-conductor classes (15 order-hopeless). Every surviving
  pose concedes the failing windows (the per-(pi, r) disjunction
  here; the factor-aware re-pose on the routes ladder).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T02:20:00Z
updated: 2026-11-25T07:28:20Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/evidence/_index|evidence/]]: One stdlib exact-integer gate, main.py: the display-repair
inequality 2^(Delta*S) > M_pi^L over every primitive supercritical
pattern of periods 2..12 (the power form is unsatisfiable); the
14-row calibration table re-certified from scratch
(factorizations, orders, indices, minima, phase flags); the
min_k = 2^Delta*ceil(M/2^S) closed form on every row; the 46075
datum |V_1| = 719, |V_2| = 10 by direct enumeration and the
m-dual, agreeing. ~0.4 s; exit 0 = green.

***

**Status: open. Tier 0 (author-recorded).** The reduction below — that
the import yields all-pattern PP-COS-ESC — is a candidate proof
awaiting adversarial audit, carried with its evidence by the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead on L528's ladder; the import itself is an **open obligation** —
missing mathematics stated as a gap, never a result. Everything on this page is tier 0: candidate proofs
awaiting adversarial audit, or exact-integer computational evidence
(re-runnable; committed outputs carry no weight).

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

Its dominant case (`r = 0`) is the single inequality

    ord_{M_π}(2^S)  >  2^Δ · ceil(M_π / 2^S),

the closed form of the minimum because `k = 1` is optimal: for
`k ≥ 2` the value is at least `2^{kΔ} ≥ 2^{2Δ}`, while `k = 1` gives
`2^Δ·⌈M_π/2^S⌉` with `M_π/2^S < 3^Δ/2^S = 2^{S(θ·log_2 3 - 1)} ≤
2^{0.0567·S}` and `2^{0.0567·S} < 2^Δ` since `Δ ≥ L ≥ S/3`. When
`M_π < 2^S` (the generic case) the demand is exactly
`ord_{M_π}(2^S) > 2^Δ`. In index form:

    [(Z/M_π)^* : ⟨2^S⟩]  <  φ(M_π) / (2^Δ · ⌈M_π/2^S⌉),

an `O(M_π^{1/3})`-scale index ask at the **reduced** conductor `M_π`.
Together with the finite `r`-reduction on the L528 lead, this import
yields all-pattern PP-COS-ESC. It enters the proof at exactly one
point: replacing the half-interval `-1`-involution of the constant-2
kill (and the one-digit count of its first-pattern successor) by a
multiplicative-order lower bound at the composite conductors
`3^Δ - 2^S`.

**Why the display is this one and not the power form.** The
natural-looking dominant case

    ord_{M_π}(2^S)  >  2^Δ · M_π^{Δ/S},        Δ/S ≤ 2/3

— the k-tuned count `2^Δ·q^{Δ/S}` of the L528 lead's (T2) quoted as a
demand — is **unsatisfiable at every primitive supercritical
pattern** and must not be posed. *Proof.* Every `d_i ≥ 1` gives
`Δ ≥ L`, hence `S/L = (L+Δ)/L ≥ 2`. Now

    2^Δ · M^{Δ/S} > M   ⟺   2^{ΔS} > M^L   ⟺   2^{ΔS/L} > M,

and `2^{ΔS/L} ≥ 2^{2Δ} = 4^Δ > 3^Δ > 3^Δ - 2^S = F ≥ M_π`. So the
power form's right side exceeds `M_π > φ(M_π) ≥ ord_{M_π}(2^S)`
whenever `M_π > 1`. ∎ The error mechanism: (T2)'s factor `2^Δ` is
rounding slack for the single choice `k = ⌈log_2 q / S⌉`; multiplying
that slack by the quantity it is slack for (`M^{Δ/S} ≈ 2^Δ` when
`M ≈ 2^S`) demands about `4^Δ` where the criterion needs about
`2^Δ`. Machine-checked: over all 61,003 primitive supercritical
patterns of periods 2–20 with `M_π > 1` the power form's right side
exceeds `M_π` every time, zero exceptions, by two independent
enumerators and a third independent census.
The gate below re-proves the inequality exactly through period 12.

**The repaired display is false as stated.** The exact census over all
reduced-conductor classes of primitive supercritical patterns through
period 22 — 115 classes — decides the displayed import (the exact
`min_k` count against `ord_{M_π·3^r}(2^S)`, every `r < r_0`) by exact
integer arithmetic: **41 classes fail on exact
`r`-windows**, the 41st being the degenerate period-1 class `(2)` with
`M_π = 1` (census generator and full table:
[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/_index|factor_aware_two_clause_repose]],
`evidence/census_orders.py`). Recomputed from the census definitions,
the largest count-over-order ratio on a failing class's window runs
from 1.07× (572410702499, period 13) to about 2.97×10^4 (432733752511
and 2163668762555, period 20). Each of the 40 nondegenerate failing
classes fails on one contiguous `r`-interval, starting at `r = 0` or
at a positive onset at most `1 + σ + a` (`σ = v_3(S)`,
`a = v_3(ord_{M_π}(2^S))`); the right ends do not track `Δ/log₂ 3`
(`r = 1` at 7153, `10` at 46075, `33` at 2163668762555, against
`Δ/log₂ 3 ≈ 7.6, 6.9, 22.7`). So the import as displayed is not an
open conjecture to be proved: it is refuted at named finite classes,
and every viable descendant is a re-pose that concedes the failing
windows.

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
windowed — exactly the shape the two-clause re-pose addresses.

**The twin fence.** When the twin's deposit is the bare flip, it gives
`C^− = −C_π` exactly and leaves `gcd(C_π, F)` unchanged. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead states the twin fence (same reduced conductor, coset constant
flipped to `−c`, `−1 ∈ ⟨3⟩` failing at every tracked conductor); any
gcd change must come from re-anchoring the window, not from the flip.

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

**The ⟨3⟩-coset clause, and what it yields.** The reduced numerator of the digit
stream lies in the single ⟨3⟩-coset `(C_π/(2G))⟨3⟩` of `(Z/M_π)^*`
(orbit-invariant, since `2^S ≡ 3^Δ mod 3^Δ - 2^S`), and a
coset-restricted count is available as a sharpener — but it reaches only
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
algebraic-factor-aware refinement — the projection capacity below is
that refinement's exact form. This is a named residual case of the
import, not a defect of the reduction.

**Obstruction: products of local orders are false.** Any refinement
that multiplies per-factor orders is exactly refuted. At the
`gcd(Δ, S) = 3` full conductor `M = 3227550973883 = 61·3037·3299·5281`
(`B = 2^42`) the prime-factor orders of `B` are 10, 506, 1649, 440:
their product is `3,671,333,600`, while the actual global order is
their lcm,

    ord_M(B) = lcm(10, 506, 1649, 440) = 16,687,880

— the product overcounts the single diagonal CRT orbit by the exact
factor 220 (still 22 after the sign-sensitive cancellation of 61, at
`M = 52910671703`). The overcount is not cosmetic: the coarse window
bound there is `134,217,728`, so comparison against the false product
passes the criterion while comparison against the true orbit size
fails it. The correct operation on orbit sizes is an lcm —
`ord_M(x)` is the lcm of the local orders — and the correct operation
on windows is the exact projection capacity below, not a product of
local counts.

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
band/entropy instrument leaves open at `c = c_*`. The landscape stays
finite but does not empty: at period 20 the union of the coarse
`r = 0` criterion and full-denominator phase cover still leaves 140
of 21,640 patterns undecided at `r = 0`, and the worst period-20 row
has `ord_M(B) = 2,316,845` against coarse count `68,719,476,736`
(`M = 432733752511`). No infinite enemy family is exhibited by any of
it: for a fixed odd prime `p ∤ 6` the relation `p | 3^Δ - 2^S` is
periodic in `(Δ, S)`, so congruence lattices give infinitely many
exponent pairs carrying the same small factor — but an actual enemy
family would have to prove *simultaneously* that (1) the relevant
small factors survive `gcd(C_π, F)` for an infinite family of
patterns and (2) every admissible algebraic projection has capacity
at least its local order. That simultaneous
noncancellation/capacity lemma is the precise missing infinitude
lemma — "small primes recur" alone refutes nothing, and the same
goes for prime-power (Wieferich-type) lift failures, which attack one
atom only. No infinitude conclusion follows from the finite sweep.

## The exact refinement: projection capacity (candidate proof awaiting adversarial audit)

Fix `π` and `r < r_0(π)` and write `q = M_π·3^r`; let
`Q_π ⊂ [0, B)` be the allowed digit set and
`V_k(q) = { n ∈ (0, q) :` the first `k` base-`B` digits of `-n/q` lie
in `Q_π }` (the L528 lead's window sets; counts over **all**
`n ∈ (0, q)`, no coprimality filter). Put `h = gcd(Δ, S)`,
`x = 3^{Δ/h}`, `y = 2^{S/h}`; then

    F = x^h - y^h = Π_{e | h} Φ_e(x, y),

and the cyclotomic factors need not be pairwise coprime. To avoid
pretending that they are, factor `M_π` into prime powers and assign
each `p^a ‖ M_π` canonically to the least `e | h` with
`p | Φ_e(x, y)`; together with the tail atom `3^r` these are the
**surviving atoms** — they record exactly which factors the
sign-sensitive cancellation `G = gcd(C_π, F)` removed, with no
coprimality pretense between the unreduced algebraic factors. Let
`𝒟_{π,r}` be the products of surviving atoms exceeding 1 (so
`q ∈ 𝒟_{π,r}` at the nondegenerate rows).

For `D ∈ 𝒟_{π,r}` define the **projection capacity**

    P_{π,r}(D, k)  =  #{ n mod D : n ∈ V_k(q) },

a finite exact integer with the direct formula: writing `A_k` for the
allowed words `a = a_0 + a_1·B + … + a_{k-1}·B^{k-1}` (`a_j ∈ Q_π`),
`N = B^k`, `r_a = (-q·a) mod N`,

    P_{π,r}(D, k)  =  | ∪_{a ∈ A_k} { (r_a + t·N) mod D : 0 < r_a + t·N < q } |,

since the `k`-digit condition on `n` is exactly `n ≡ -q·a (mod B^k)`.
The formula accounts for both losses that a naive CRT split suppresses:
collisions between allowed words, and collisions among the
arithmetic-progression fibers after projection.

**Claim PC (candidate proof awaiting adversarial audit).** At a fixed
`(π, r)`: if there are `D ∈ 𝒟_{π,r}` and `k ≥ 1` with

    P_{π,r}(D, k)  <  ord_D(2^S),

then no absorbed all-allowed orbit exists at `(π, r)`.

*Proof.* The orbit of a reduced absorbed numerator `n` modulo `q` is
`{ B^{-j}·n mod q : j ≥ 0 }`, and every member lies in `V_k(q)`.
Since `n` is a unit modulo `q`, its projection modulo every `D | q`
is a unit, so the projected orbit has exactly `ord_D(B)` members, all
inside the set counted by `P_{π,r}(D, k)` — contradiction. ∎

The consistent all-pattern refinement is therefore: **for every `π`
and every `r < r_0(π)` there exist `D ∈ 𝒟_{π,r}` and `k ≥ 1` with
`P_{π,r}(D, k) < ord_D(2^S)`**; together with the L528 lead's finite
tail (T4) this yields all-pattern PP-COS-ESC — the factor split
enters only at the projection. At `D = q`,
`P_{π,r}(q, k) = |V_k(q)| ≤ 2^{kΔ}·⌈q/B^k⌉`, so the corrected size
demand above is a sufficient certificate for the refinement; the
converse is false — exact word and fiber collisions can make the
capacity criterion true where the coarse count fails. The
formulation is exact but is not by itself a tractability reduction:
computing the capacity at `D = q` is essentially the finite
exact-decision problem. The useful missing theorem is a
non-tautological upper bound for the capacity at a **proper**
algebraic factor.

**Calibration datum (the `h = 1` floor).** No refinement can be
logically identical to the coarse cardinality inequality at `h = 1`
and true on every required hard row. At the criterion-failure class
`M = 46075` (`π = (1,2,2,2,2,2)`, `Δ = 11`, `S = 17`, `h = 1`,
`r = 0`) the exact integers are

    min_k 2^{kΔ}·⌈M/B^k⌉ = 2048  >  ord_M(B) = 720,   yet
    |V_1(M)| = 719 < 720          (and |V_2(M)| = 10):

the coarse bound fails while the exact one-digit count already
succeeds by one. The consistent relation between old and new is the
inequality `|V_k| ≤ 2^{kΔ}·⌈q/B^k⌉`, never equality; the gate below
recomputes 2048/720/719/10 exactly.

## Where the capacity criterion bites (exact measurements)

**At a proper factor, on the hard family.** At the period-20 residual
row `π = 12122212222221222122` (`Δ = 35`, `S = 55`,
`F = 3^35 - 2^55 = 14002748080035739`, `G = 139`,
`M_π = 100739194820401 = 241·1871·223412591`) the coarse criterion
fails at `r = 0`:

    min_k 2^{kΔ}·⌈M_π/2^{kS}⌉ = 2^35 = 34,359,738,368  >  ord_{M_π}(2^S) = 9,115,233,672,

one of period 20's exact-decision pairs. Exact counts:
`|V_1(q)| = 96,071,931`, `|V_2(q)| = 84`. The capacity criterion at
`k = 2` fires at four of the six proper divisors:

| `D` | `P(D,2)` | `ord_D(2^S)` | fires? |
|---:|---:|---:|:--|
| 241 | 70 | 24 | no |
| 1871 | 82 | 17 | no |
| 450911 = 241·1871 | 84 | 408 | **yes** |
| 223412591 (prime) | 84 | 22,341,259 | **yes** |
| 241·223412591 | 84 | 536,190,216 | **yes** |
| 1871·223412591 | 84 | 379,801,403 | **yes** |

At `r = 1` (`q = 302217584461203`, `|V_2| = 277`) nine of the
fourteen proper divisors fire, including the prime `223412591`
(`277 < 22,341,259`) and the small composite `450911` (`276 < 408`).
Two consequences: the factor-aware refinement is **not vacuous on the
hard family** — it kills, at a proper factor, a pair the coarse count
cannot touch — and the missing theorem is **loose, not sharp**: the
observed margin at the large prime factor is five orders of
magnitude, so any upper bound of roughly the heuristic size
`P(D,k) ≲ q·2^{-kL}` (the expected number of `k`-digit-restricted
words whose fiber lands in `(0,q)`) would discharge these rows with
room to spare. The ask is *any* non-tautological estimate, not a
sharp one.

**Which atoms can carry it.** `P_{π,r}(D,k)` is the image of a set of
size `|V_k(q)|` in `Z/D`, hence `≈ min(|V_k(q)|, D)` up to birthday
collisions (measured on the row above: `P(241,2) = 70`,
`P(1871,2) = 82`, and `P(D,2) = 84 = |V_2|` for every larger `D`).
Since the criterion needs `ord_D(2^S) > P_{π,r}(D,k)`, a small atom
can never carry it — here `ord_241(2^S) = 24` and
`ord_1871(2^S) = 17`, both below `P`, and it indeed fails there. And
the **resonant prime provably cannot carry it**: the phase-cover
failure at this row comes from `1871 ≡ 1 (mod 55)`, i.e.
`S | ord_1871(2)`, and the resonance itself caps the local order —
`ord_1871(2^S) = ord_1871(2)/55 ≤ (1871-1)/55 = 34` — so the
criterion fails at exactly that prime while firing at the large
prime `223412591 ≢ 1 (mod S)`. The missing estimate must therefore
be posed at **at least one surviving atom of size at least about
`q·2^{-kL}` with local order above that**; a statement quantified
over *all* atoms would be false.

**The m-dual second formulation.** Exactly, with `A_k` the allowed
`k`-digit words,

    |V_k(q)|  =  #{ m ≥ 1 : ⌊m·2^{kS}/q⌋ ∈ A_k },

each qualifying `n ∈ V_k(q)` corresponding to the unique `m` with
`n = m·2^{kS} - q·⌊m·2^{kS}/q⌋` (the correspondence covers the
`q > 2^{kS}` rows natively, and the forced top separator bit bounds
`m ≲ q/2`). The dual is the natural stdlib kernel for the gate below,
and it measures the row the fixed-`k` word enumerators exclude:
`M = 572410702499` (the period-13 residual class) has
`|V_1| = 69,874,136` and `|V_2| = 8,478` — heuristic ratios
`|V_k|/(q·2^{-kL})` of 1.0000 (0.999997) and 0.994 — with `k = 2` margin
`ord_M(2^S)/|V_2| ≈ 2.1×10^5`.

**At the full conductor the margins are largest.** At `D = q`,
`k = 2`, the measured exact count `|V_2(q)|` lies below `ord_q(2^S)`
at every one of the fourteen measured hard rows — smallest margin
43×, largest ~10^8× — whereas the coarse bound achieves the
comparison at only three of them, and the row those enumerators
exclude is settled by the dual with margin 2.1×10^5 as above. The
proper-factor and full-conductor readings are not competing
statements: `D = q` has the largest margins and the simplest object
(the right target for a counting theorem), while a proper factor is
what one reaches for when the conductor has a large atom with a
large local order — the shape the algebraic-factor sub-family asks
for. Both are instances of Claim PC; neither needs an order lower
bound.

## The machinery gap (source audit)

With `t = ord_M(2^S)` and `m = S·t`, `M | 2^m - 1` gives, with no
structure used, only `t ≥ log_2(M+1)/S` — constant scale for `t`
when `log M ≍ L` and `S ≍ L`. The corrected demand asks

    log t  >  Δ·log 2 + log⌈M/2^S⌉,

i.e. `exp(Ω(L))`: that is the exact exponent shortfall. The
factor-aware refinement changes the desired input — an upper bound
for `P_{π,r}(D,k)` below a local order, with the
arithmetic-progression fibers retained — and no source below supplies
such a structured window-projection estimate.

- **Bugeaud–Corvaja–Zannier**, *An upper bound for the G.C.D. of
  `a^n - 1` and `b^n - 1`*, Math. Z. 243 (2003)
  (copy read):
  for fixed multiplicatively independent integers `a, b ≥ 2` and
  every `ε > 0`, `gcd(a^n - 1, b^n - 1) < exp(εn)` for all
  sufficiently large `n`. Their Remark 5 says their method does not
  compute the threshold; the retained
  [[../library/bugeaud_corvaja_zannier_2003_gcd_upper_bound/evidence/verify/theorem_remark_5_source_fidelity/_index|source-fidelity review]]
  accepts this method-relative qualification only. Fixed bases, one common
  exponent: it does not directly cover `(3^Δ - 2^S)/G | 2^m - 1` with the three
  exponents `Δ, S, m` varying independently.
- **Corvaja–Zannier**, *A lower bound for the height of a rational
  function at S-unit points*, Monatsh. Math. 144 (2005)
  (copy read):
  the cited statement is **Corollary 1 — the height form, for
  multiplicatively independent pairs in a finitely generated subgroup
  `Γ ⊂ G_m^2(Q̄)`**, where `Q̄` denotes the algebraic closure of `Q`.
  The retained
  [[../library/corvaja_zannier_2005_height_sunit_points/evidence/verify/corollary_1_source_fidelity/_index|source-fidelity review]]
  reports this domain correction; its overall result remains INCOMPLETE
  because explicit definition closure was not established in the selected
  pages. The claimed absence of exceptional translates for independent
  pairs is unverified consumer reasoning, not a clause of Corollary 1. This is
  the nearest matching shape; what it yields here is the reachable substatement
  below, nothing stronger.
- **Stewart**, *On divisors of Lucas and Lehmer numbers*, Acta Math.
  211 (2013); read as arXiv:1008.1274v1 (6 Aug 2010)
  ([[../library/stewart_2013_divisors_lucas_lehmer/theorem_1|Theorem 1, display (7), preprint p. 3]]):
  claims checked (author-recorded); source proof not verified.
  For complex `α,β` with `(α+β)^2` and `αβ` nonzero integers and `α/β`
  not a root of unity, the theorem bounds `P(Φ_n(α,β))` from below by
  `n·exp(log n/(104 log log n))` for positive integers `n > C`, with
  `C > 0` effectively computable in terms of `ω(αβ)` and the
  discriminant of `Q(α/β)`. No coprimality condition is imposed.
  The canonical statement records the bound and notation conventions.
  The parameter hypotheses and effective-threshold range still require checking
  for an application. This supplies one large prime divisor of a cyclotomic
  face as the index grows. It does not bound `ord_M(2^S)`:
  divisibility of `Φ_e(3^{Δ/h}, 2^{S/h})` controls the order of the
  *ratio* `3^{Δ/h}/2^{S/h}` modulo a prime, not the order of `2^S`,
  and `e ≤ h ≤ S = O(L)`, far below the demand's exponential scale.
- **Erdős–Murty** (*On the order of a (mod p)*, CRM Proc. 19, 1999),
  **Kurlberg** (arXiv:math/0202053;
  [[../library/kurlberg_2003_order_unimodular_matrices_modulo_integers/_index|its
  source card, which records the read of the statements used here]]),
  **Kurlberg–Pomerance** (arXiv:1108.5209;
  [[../library/kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order/_index|its
  source card, which records the read of Theorem 1 and its hypothesis]]),
  each under its own hypothesis (Kurlberg read on
  arXiv:math/0202053v1, §§ 1, 2.1, 2.3 and 4; Kurlberg–Pomerance on
  arXiv:1108.5209v1, § 1 and its footnote 1; Erdős–Murty's paper not
  read, its two bounds taken from Kurlberg's § 1). Erdős–Murty: with no
  hypothesis, `ord_p(b) ≥ p^{1/2} exp((log p)^δ)` for some `δ > 0` and
  almost all primes `p`, for `b ≠ 0, ±1`; and `ord_p(b) > p/f(p)` for
  almost all `p`, for any increasing `f` tending to infinity, under
  what Kurlberg calls GRH, which his § 2.1 defines for the whole paper
  as the Riemann hypothesis for the Dedekind zeta function of every
  number field. Kurlberg's Theorem 1: for `b ≠ 0, ±1`,
  `ord_N(b) ≫ N^{1-ε}` on a density-one set of moduli `N`, under that
  same hypothesis. Kurlberg–Pomerance's Theorem 1: `T_g(x)`, the sum of
  `ord_n(g)` over `n ≤ x` prime to `g` divided by `x`, is
  `(x/log x) exp((B + o(1)) log log x / log log log x)` with an
  explicit constant `B`, uniformly for `1 < |g| ≤ log x`, under the
  Riemann hypothesis for the Dedekind zeta functions of the Kummer
  fields `Q(e^{2πi/n}, g^{1/n})`, `n > 1` (footnote 1); its upper bound
  holds with no hypothesis. The Riemann hypothesis for Dirichlet
  `L`-functions, a theorem
  ([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
  Lean proof, which reaches only the abelian layers of these Kummer
  families]]), gives neither hypothesis, since both include Kummer
  fields that are not abelian over `Q`; Erdős–Murty's own statement of
  its hypothesis was not read, and nothing here derives their
  conditional bound from the Dirichlet case. For the varying base `2^S`
  some layers are abelian (for every `n` dividing `2S` the field lies
  in a cyclotomic field), but every odd prime `ℓ` not dividing `S`
  gives the layer `Q(ζ_ℓ, 2^{1/ℓ})`, which is not abelian. All three quantify
  almost-all or average behavior. The reduced conductors
  `(3^Δ - 2^S)/gcd(C_π, 3^Δ - 2^S)` form a thin, sign-dependent
  structured family — a density-zero exceptional set may contain
  every member — and the base `2^S` varies with the pattern:
  almost-all does not discharge a universal per-pattern quantifier.

**The reachable substatement (candidate derivation, audit owed).**
Put `u = 3^Δ·2^{-S}` and `v = 2^m`: the pairs lie in the fixed
finitely generated subgroup generated by 2 and 3, and `u, v` are
multiplicatively independent (`u^a·v^b = 1` forces `a·Δ = 0` from the
3-adic exponent, hence `a = b = 0`). Away from the primes 2 and 3, a
common divisor `M` of `F` and `2^m - 1` contributes at least `log M`
to the generalized gcd, so the height form gives, for every fixed
`ε > 0`, `log M ≤ ε·max{O(L), m·log 2}`; taking `ε` arbitrarily
small along any sequence with `L → ∞` and `log M ≥ c·L > 0` forces
`m/L` — hence `t = m/S` — past every constant:

    ord_M(2^S) → ∞    (ineffective, no rate),

under the explicit noncancellation hypothesis `log M ≥ c·L`. Its
ineffectivity is that of the Subspace Theorem, on which Corvaja and
Zannier's height bound rests
([[../library/corvaja_zannier_2005_height_sunit_points/_index|their
card, which records the Subspace Theorem as the bound's source]]), not
that of a possible exceptional zero of an `L`-function, so the
Riemann hypothesis for Dirichlet `L`-functions, a theorem, leaves it
ineffective. This is vastly weaker than the demand, says nothing
about projection capacities, and the passage from the cited height theorem is
candidate-grade with a fresh-context audit owed; it is not used as
support for Claim PC. Its shape — an order statement along a
*sequence of conductors* — matches the per-conductor pose below.

## Calibration data (exact, machine-certified)

The decided hard classes as exact data — the block the import must be
calibrated against. `B = 2^S`; `h = gcd(Δ, S)`; `ord = ord_M(B)` at
`r = 0`, certified by power-check and prime-divisor minimality;
`index = φ(M)/ord`; `coarse = min_k 2^{kΔ}·⌈M/B^k⌉`, flag T iff it
lies below `ord` (the corrected criterion fires); `phase` is the
all-`r` phase-cover flag (finite check, `r ≤ 1 + v_3(S)` decides
every `r`). Every row is killed at `r = 0` either by the corrected
coarse bound at `k = 1` or by an exact `k = 2` capacity certificate
at a named divisor.

| `M` | `h` | `G` | factorization | `ord` | index | coarse | phase |
|---:|---:|---:|:---|---:|---:|:---|:---:|
| 7153 | 1 | 1 | 23·311 | 1705 | 4 | 4096 (F) | T |
| 46075 | 1 | 1 | 5^2·19·97 | 720 | 48 | 2048 (F) | T |
| 84095 | 2 | 7 | 5·11^2·139 | 690 | 88 | 16384 (F) | F |
| 588665 | 2 | 1 | 5·7·11^2·139 | 690 | 528 | 16384 (F) | F |
| 57646027 | 2 | 131 | 23·311·8059 | 2289815 | 24 | 16777216 (F) | T |
| 88519643 | 1 | 1 | 193·458651 | 146768 | 600 | 524288 (F) | F |
| 328331719 | 2 | 23 | 131·311·8059 | 2706145 | 120 | 16777216 (F) | T |
| 2840238085 | 2 | 5 | 5·19·97·308219 | 11095848 | 192 | 4194304 (T) | T |
| 14201190425 | 2 | 1 | 5^2·19·97·308219 | 55479240 | 192 | 4194304 (T) | T |
| 52910671703 | 3 | 61 | 3037·3299·5281 | 16687880 | 3168 | 134217728 (F) | F |
| 342842572777 | 1 | 1 | 313249·1094473 | 274712472 | 1248 | 67108864 (T) | T |
| 572410702499 | 1 | 1 | 37·47·167·1971023 | 1782322578 | 304 | 100663296 (T) | F |
| 3227550973883 | 3 | 1 | 61·3037·3299·5281 | 16687880 | 190080 | 134217728 (F) | F |
| 51038191320467 | 1 | 1 | 13·71·55295981929 | 21992720085 | 2112 | 1610612736 (T) | F |

The exhaustive extension (every primitive supercritical pattern,
exact integers; per-period counts of patterns killed by the coarse
`r = 0` criterion, by full-denominator phase cover at `r = 0`, by the
all-`r` phase profile, and by their `r = 0` union):

| `L` | patterns | `h>1` | reduced `M` classes | coarse `r=0` | phase `r=0` | phase all-`r` | union `r=0` | worst ord/coarse |
|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 15 | 1935 | 450 | 5 | 1485 | 1740 | 1740 | 1755 | 16687880/134217728 (M=3227550973883) |
| 16 | 2480 | 1904 | 15 | 128 | 320 | 304 | 320 | 4185333/268435456 (M=43674433145) |
| 17 | 3213 | 0 | 6 | 3213 | 3213 | 2975 | 3213 | 113103980344/1073741824 (M=65153643739321) |
| 18 | 12564 | 3978 | 11 | 11754 | 12564 | 12564 | 12564 | 41812400/8589934592 (M=34813271082845) |
| 19 | 16663 | 0 | 8 | 16663 | 16359 | 15694 | 16663 | 2458298596208/274877906944 (M=114065838278035153) |
| 20 | 21640 | 20480 | 15 | 16700 | 6140 | 6140 | 21500 | 2316845/68719476736 (M=432733752511) |

## The sharpened obligation

The obligation is not one order bound holding at every pattern. With
the phase-cover lemma filed as (T7) on the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead, the honest all-pattern obligation is a **disjunction per
`(π, r)`**, `r < r_0(π)`, with `q = M_π·3^r`:

    [PH]  { f_i mod g_r } = Z/g_r,   g_r = gcd(S, ord_q(2)),
              f_i = s_{i+1} - 1 the forced separator positions
              — a divisibility-and-covering condition, no size input;
      OR
    [T3]  min_k 2^{kΔ}·⌈q/B^k⌉  <  ord_q(2^S)
              — the corrected size demand;
      OR
    [PC]  ∃ D ∈ 𝒟_{π,r}, k ≥ 1 :  P_{π,r}(D,k) < ord_D(2^S)
              — the projection capacity, which subsumes [T3].

All-pattern PP-COS-ESC follows from the disjunction holding at every
`(π, r < r_0)`, together with (T4) for the tail. The import as a
single order bound is *sufficient* — it forces [T3] everywhere — but
**not necessary**.

**Phase cover carries three quarters of the ground with no size
fact.** Cyclic classes decided by [PH] alone: 70,081 of 92,671 in
periods 15–26 (75.6%); 47,590/47,614 at period 27; 170,251/171,066
at 28; 202,661/223,260 at 29; 1,013,024/1,020,033 at 31. The
exponential order lower bound — the part beyond the surveyed
frontier — is needed only on [PH]'s residual.

**The residual, named exactly.** [PH] fails in exactly three modes:

1. **`g_r > L`** — i.e. `S | ord_q(2)`, or `(S/2) | ord_q(2)` when
   `S > 2L`: covering `Z/g` with `L` values needs `L ≥ g`, and
   `g | S ≤ 3L` leaves only `g ∈ {S, S/2}` above `L` — so this mode
   is *impossible for [PH]*, not merely unlucky. It is the dominant
   mode: 775/775 failures at `L = 20`, 5,609/5,609 at 24,
   3,385/3,454 at 22, 4,725/8,956 at 26; both values occur — `g = S`
   carries most of it, `g = S/2` carries 17 classes at `L = 22` and
   4,613 at `L = 26`.
2. **`3 | g_r`** (possible only when `3 | S`): `f_i mod 3` changes
   only at depth-1 blocks, of which a supercritical pattern has few.
3. `g_r ≤ L` with a genuinely missed residue: rare (5 at `L = 21`,
   126 at 28).

The counts are binned by the *first-failing* `g_r`; under
stabilized-`g` accounting the `g > L` mode absorbs the overlap
classes (at period 16: 136/136). **Therefore an order fact at the
reduced conductors is needed only for the sub-family in which a large
divisor of `S` divides `ord_{M_π·3^r}(2)` for some `r < r_0(π)`.** On
that sub-family `ord_q(2^S) = ord_q(2)/g` with `g ∈ {S, S/2}`, so the
corrected [T3] demand reads `ord_q(2) > g·2^Δ·⌈q/B⌉` — the same
exponential scale up to a factor `O(L)`.

**The residual is Kummer-fingerprinted.** Feeding mode 1 requires,
for each prime power `ℓ^e ‖ S` (resp. `‖ S/2`), some prime
`p | M_π·3^r` with `ℓ^e | ord_p(2)` — hence `p ≡ 1 (mod ℓ^e)`.
Whenever `ℓ ∤ Δ`, every such resonant prime carries an asymmetric
constraint (elementary, from `3^Δ = 2^S` in `F_p^*`; the Kummer
obstruction filed beside (T7) on the L528 ladder): `3` is an
`ℓ^e`-th power residue mod `p` — `3` sits `ℓ`-adically deep — while
`ℓ^e | ord_p(2)` forces `v_ℓ(ind 2) ≤ v_ℓ(p-1) - e` — `2` sits
`ℓ`-adically shallow; in particular `2` is not an `ℓ`-th power
residue mod `p` when `v_ℓ(p-1) = e`. Verified on the residual's live
row (period 20, `S = 55`, `Δ = 35`, conductor factor 1871):
`1871 ≡ 1 (mod 11)`, `ℓ = 11 ∤ 35`, `3^170 ≡ 1 (mod 1871)` while
`2^170 ≢ 1 (mod 1871)` — the resonance prime is exactly Kummer-split
for 3 and non-split for 2 (the `ℓ = 5` leg is exempt there:
`5 | Δ = 35` — the fingerprint rides only the `ℓ ∤ Δ` legs, and it is
silent on `ℓ | gcd(Δ, S)`, the algebraic-factor sub-family's own
terrain). So the primes that feed the `g = S` mode live in Chebotarev
classes of density `~1/(ℓ^{2e-1}(ℓ-1))` rather than `1/φ(ℓ^e)` — one
full factor `ℓ^e` thinner — and any attempt to *build* an enemy
family for the order import must manufacture primes in these thin
classes. Any future density statement about how often the residual
occurs has a principled sieve target; the residual is structurally
expensive to feed. A fence-shaped fact beside the import, not a kill.
These class densities come from Chebotarev's density theorem and need
no hypothesis. A count of the classes with a square-root error term,
the kind a uniform statement of how often the residual occurs would use,
comes from the Riemann hypothesis for the Dedekind zeta functions of
the Kummer fields that cut the classes out (Serre's effective
Chebotarev theorem, as
[[../library/kurlberg_2003_order_unimodular_matrices_modulo_integers/theorem_5|Kurlberg's
Theorem 5 in § 2.3 states it]], assumes it for the field itself). For
an odd `ℓ` the condition that 3 is an `ℓ^e`-th power residue modulo
`p ≡ 1 (mod ℓ^e)` is splitting in
`Q(ζ_{ℓ^e}, 3^{1/ℓ^e})`, which contains `Q(ζ_ℓ, 3^{1/ℓ})` and is not
abelian over `Q`; its zeta function has factors that are not
Dirichlet `L`-functions, and the Riemann hypothesis for Dirichlet
`L`-functions, a theorem, does not give that hypothesis (a deduction
of this page, not independently reviewed).

**The fingerprint, qualified (tier 0; three survey-read
corrections, each checkable).** (1) Two exemptions to "hence
`p ≡ 1 (mod ℓ^e)`": a self-feeder prime with `ℓ² | q` supplies an
`ℓ`-leg from its own square (LTE-heritable along the `r`-tower;
witness: `3^7 + 2^11 = 4235 = 5·7·11²`, so `v_11 = 2`), and the
tail atom `p = 3` of `q = M_π·3^r` feeds `ℓ = 2` legs at `r ≥ 1`.
The fingerprint rides only the `ℓ ∤ Δ`, `p ∤ 3ℓ` legs; these two
channels bypass it. (2) The thin-class density estimate above inherits the
conditioning correction recorded beside Lemma P1 on the L528 ladder
(the criterion lead): among prime factors of the conductor the
resonance rate is `~1/φ(ℓ^e)` per `ln ln`, one factor `ℓ^e` fatter
than the class density suggests — the fence is real but the rarity
it yields is linear, not quadratic, in the class thinning. (3) The
enemy-family clause is not hypothetical: resonant `h = 1` members
are constructible by stacking P1-class feeder primes with CRT along
the residue lattice — least such conductors carrying feeders whose
fed legs survive the reduced-order demand exist within the
computable range (measured exemplars: `(Δ, S) = (279, 440)` with
feeder 683; `(2697, 4070)` with feeders 683 and 491). Scarcity of
resonance is therefore no safety for the import: on the resonant
sub-family the whole demand rests on the global order recovering
([T3]/[PC]), and the sharpest cheap probe is a certified
`ord_{M_π}(2)` computation on the least constructed members. A
two-sided companion fact, same shelf: a parity/quadratic-residue
law depresses `v₂(ord_p(2))` on half the feeder cells while
thinning the feeders themselves — it cuts both ways and decides
neither door alone.

**Two consequences for what to hunt.**

- *A second, structurally different target.* Besides the size demand,
  an all-pattern kill can be assembled from a **divisibility**
  statement: "`S ∤ ord_{M_π·3^r}(2)` (and the `3 | g` mode is
  covered)" suffices, via [PH]. Divisibility of a multiplicative
  order by a fixed small integer is a different class of question
  from an exponential size lower bound, and the machinery audit's
  verdict above (published tools are logarithmic-strength for *size*)
  does not automatically apply to it. Whether any published result
  gives `ℓ^a ∤ ord_M(2)` for the structured conductors
  `(3^Δ - 2^S)/G` is an open literature question, recorded here as a
  survey item — no claim is made that such a result exists.
- *The demand is per conductor, not per pattern.* The distinct
  reduced conductors per period are few (5–60 in periods 15–31): all
  patterns of one `K`-layer share `F = 3^Δ - 2^S` and differ only
  through `G = gcd(C_π, F)`. Any order statement therefore has to
  hold for a *sequence of conductors* indexed by `(Δ, S, G)`, not for
  a per-pattern family — which is also the shape in which the
  ineffective Corvaja–Zannier consequence above (`ord → ∞` under
  `log M ≥ cL`) is available.

**Scope.** This is a periodic-core boundary statement. Even a full
proof of all-pattern PP-COS-ESC — a complete discharge of the
disjunction — would not touch L260/L261's aperiodic bulk, would not
discharge L321, and would not be L528.

**What would sharpen this.** The universal import is refuted (above);
what must exist instead is a pose that concedes the failing windows —
the two-clause factor-aware re-pose — an arithmetic tail clause for
`r ≥ R(π)` plus a certified finite-window decision for `r < R(π)` —
posed, calibrated, and carried with its open arithmetic content on
[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/_index|factor_aware_two_clause_repose]],
beside this page's per-(π, r) disjunction. The lattice reformulation
of the dominant case and its exact limits are recorded on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/_index|relation_desert_reformulation]].
What a completed re-pose delivers is unchanged: all-pattern PP-COS-ESC,
closing the periodic-core boundary of the mod-2 parity program —
with the order-hopeless classes routed to decisions or a shape-aware
count, never to an order bound.

## Evidence

`evidence/main.py` (standard library, exact integers, ~0.4 s, exit 0
= green): **(1)** the display repair — `2^{ΔS} > M_π^L`, hence the
power form's right side exceeds `M_π > φ(M_π) ≥ ord`, proved
exhaustively over every primitive supercritical pattern of periods
2–12 with `M_π > 1` (689 patterns); **(2)** the 14-row calibration
table re-certified from scratch — pattern geometry, factorizations by
multiply-back plus deterministic Miller–Rabin, orders by power-check
plus prime-divisor minimality, indices, coarse minima with criterion
flags, all-`r` phase flags; **(3)** the closed form
`min_k 2^{kΔ}·⌈M/B^k⌉ = 2^Δ·⌈M/2^S⌉` on every row; **(4)** the 46075
calibration datum — `coarse 2048 > ord 720 > |V_1| = 719`,
`|V_2| = 10` — with each count computed two ways (direct word
enumeration and the m-dual), agreeing exactly. The wider sweeps
quoted above (the 61,003-pattern defect sweep, the period-15–31
phase census, the period-20 capacity tables) exceed this bounded
gate and are re-runnable from their stated definitions; their
totals are recorded as computational evidence, not as re-run
outputs.

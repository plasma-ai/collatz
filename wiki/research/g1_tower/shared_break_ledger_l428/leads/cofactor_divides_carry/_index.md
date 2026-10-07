---
name: research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry
desc: |
  The cofactor divides the carry: gcd(m, m') | 2^g − 1 at every
  anchor hop — one substitution from THEOREM U, with the general
  window form gcd | c' inside L381's proof (cite, never re-mint).
  Freezing a mantissa m costs gap g >= log2(m+1); gap-1 hops have
  coprime mantissas; a constant mantissa at gap 1 is the trivial
  cycle. The priced replacement for the false anchor-stream reading
  of L378's zero law.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T15:05:00Z
updated: 2026-10-07T20:31:39Z
---

# research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry

[[research/g1_tower/shared_break_ledger_l428/leads/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence/_index|evidence/]]: Exact-integer check of the cofactor law on 77,245 anchor hops:
the identity s·(b·2^{d'+g} − a·3^d) = 2^g − 1, s = gcd(m, m'), the
divisibility s | 2^g − 1 (attained at s = 31 = 2^5 − 1), the
trivial-cycle arithmetic core, and two mutation controls that fire.

***

**Status: open.**

**The law.** Consecutive anchors on a positive `T`-orbit: depths `d, d'`,
gap `g >= 1`, mantissas `m, m'` (odd). Write `m'/m = b/a` in lowest terms
(`a, b` odd, coprime) and set `s := m/a = m'/b = gcd(m, m')`. Substituting
into THEOREM U ([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]],
`m'·2^{d'+g} = 3^d·m + (2^g − 1)`) and dividing by `s`:

```
s · ( b·2^{d'+g} − a·3^d ) = 2^g − 1 ,   hence   gcd(m, m') | 2^g − 1 < 2^g.
```

**Not a mint — the general form is L381's.** The window ledger
`2^ν·m_B = 3^O·m_A + c'` of
[[theory/g1_tower/L381_u2_collar/_index|L381]] yields the same one-liner
`gcd(m_A, m_B) | c'`, and that divisibility is stated inside L381's proof
(the integrality-gcd collar clause; the row text names the cofactor
collapse). This lead records the anchor-hop specialization (`ν = d'+g`,
`O = d`, `c' = 2^g − 1`) and its consequences for the ledger, citing L381
rather than minting.

**Consequences.**

- **Freezing costs gap.** `m' = m` forces `m | 2^g − 1`, hence
  `g >= log2(m+1)`. The two known frozen hops sit exactly on the bound's
  solution set — `3 → 1`: `d=2, g=3, m=m'=1`, `2^4 − 3^2 = 7 = 2^3 − 1`;
  `23 → 5`: `d=3, g=4, m=m'=3`, `3·(2^5 − 3^3) = 15 = 2^4 − 1`.
- **Gap 1 forces coprimality.** `g = 1` gives `s | 1`: consecutive anchor
  mantissas are coprime at every gap-1 hop — in particular everywhere on the
  located `g ≡ 1` surviving face of the tower demand.
- **A constant mantissa in a gap-1 stretch is the trivial cycle.** `m' = m`
  and `g = 1` force `m = 1` and `2^{d'+1} = 3^d + 1`; since
  `v_2(3^d + 1) ∈ {1, 2}` (mod 8, never more), the only positive solution is
  `d = d' = 1`, i.e. `x = 1`. No Catalan input needed.
- **Composed with the even-step budget**
  ([[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](c)): at a pd anchor
  with positive clearance (`Q > 0`, where L578(b)'s witness window exists)
  on a divergent tail above 6, `g <= E < (3/5)(log2 x_e + 1)`, so
  `gcd(m, m') < 2^{3/5}·x_e^{3/5}` — shared mantissa content is bounded by a
  fractional power of the value at the even exit; the multi-hop form is
  [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]].

**Where it points.** This is the priced replacement for the removed handle:
"L378 makes the anchor stream perpetually fresh" is false
(the [[research/g1_tower/shared_break_ledger_l428/leads/record_margin_separation/_index|record-margin
lead]]'s neighbors on this ladder carry the repaired headline; L378's zero
law is deep-points-only, witnesses `3 → 1`, `23 → 5`). What would upgrade
it: spending the coprimality constraint inside an adaptive-coset argument on
the `g ≡ 1` face — the mantissa sequence there is pairwise coprime at
consecutive steps while depths grow, a constraint the covariance lane can
condition on.

**The window form's size reading — the churn price.** Chaining THEOREM U
across a window of `r` hops gives `m_{k+r}·2^A = 3^D·m_k + C_r` with the
compounded carry
`C_r = Σ_{i<r} 3^{(depths after i)}·2^{(exponents before i)}·(2^{g_{k+i}} − 1)`,
and the same one-liner yields `gcd(m_k, m_{k+r}) | C_r`. Two facts the
divisibility alone does not spend:

- **`C_r` is mantissa-free and schedule-local in size**: every term is a
  product of window depths, gaps, and Mersenne carries, so
  `log2 C_r = O(Σ window depths and gaps)` — it does not carry `log m`.
  (The presentation `c' = 2^ν m_B − 3^O m_A` looks height-heavy; the sum
  form shows the heights cancel.)
- **`C_r > 0` always on the plus lane** — every term positive, the +1's
  one-sided carry ([[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]'s
  datum) — so the divisor is never the zero integer and the law has no
  degenerate fiber.

**Consequence (large-prime non-recurrence).** Any prime of `m_k` exceeding
the window's schedule budget divides no `m_{k+r}` within that window:
financed spikes on schedule-cheap windows are built from mantissa material
that is fresh or small. This extends the anchor-hop freshness above to all
`r` with an explicit, mantissa-free price, and it reads exactly the churn
face of [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]] — the
stream must churn its mantissas or pay gaps. Exact spot evidence: the
telescope identity, the divisibility, `C_r > 0`, and
`bitlength(C_r) <= D·log2 3 + A + 8` hold with zero failures over 8,683
windows (`r <= 8`, 65 seeds including 908577341), with the
drop-one-carry-term mutation refuted.

**The consumer obligation, stated exactly.** To convert this price into a
tower-horn kill one must prove the spike-window budget lemma: under the
tower demand, financed spikes recur within windows whose schedule budget is
`o(the prime mass their mantissas must carry)`. That lemma is genuinely
open and informative in either direction — its failure would itself be the
sharp stone "the demand can be financed forever on schedule-cheap prime
mass." It is demand-rate ground and belongs with the demand_rate_law
door.

**The saturation fence (sharpening; exact, with a written proof).** The
law's bound is exactly attained on an unbounded family: for every `t ≥ 0`,
the hop `(d, g, d') = (1, 2, 2)` with `m = 3(5 + 32t)`, `m' = 3(1 + 6t)`
has `gcd(m, m') = 2^g − 1 = 3` — the full carry, at every height
(Euclidean argument in `evidence/saturation_proof.md`, checked on all
100,001 members through `t = 100000`; in the classified suffix, 18,650 of
20,001 pairs are consecutive pd anchors with positive clearance `Q = 2`).
And on financed windows generally there is no generic daylight between the
carry and the recurring prime mass: over 5,272,477 exact windows
(831,829 hops, 50,002 seeds; telescope, positivity, divisibility,
size-bound, and first-attainer checks all green, three mutation controls
fired), the bit-length margin `bits(C_r) − bits(p_max)` on the 25,073
recurring-prime financed windows has minimum, median, and 75th percentile
all 0 (maximum 11). Consequence for every consumer: unbounded height and
pd financing alone cannot force actual-carry daylight — the spike-window
budget lemma above must obtain its separation from the tower demand's
large-spike/schedule-cheap condition, never from the divisibility law or
ordinary financed-event statistics.

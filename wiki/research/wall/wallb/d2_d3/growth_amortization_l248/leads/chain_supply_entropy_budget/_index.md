---
name: research/wall/wallb/d2_d3/growth_amortization_l248/leads/chain_supply_entropy_budget
desc: |
  A quantified supply obstruction against the correction corridor's
  chain half: the horizon hop's bitlen law bitlen(hop x) = L3*d +
  O(1) (exact, machine-checked) plus an entropy count of hop-word
  densities heuristically predicts a Theta(log bitlen) cap for
  both-ends-shallow chains at every shrink schedule — corrections
  in the corridor grow faster.
  Heuristic barrier, NOT a kill: the independence assumption is
  unproved. Also exposes ~10x constructor headroom that does not
  close the corridor.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T16:35:11Z
updated: 2026-10-07T20:58:03Z
---

# research/wall/wallb/d2_d3/growth_amortization_l248/leads/chain_supply_entropy_budget

[[research/wall/wallb/d2_d3/growth_amortization_l248/leads/_index|..]]

[[research/wall/wallb/d2_d3/growth_amortization_l248/leads/chain_supply_entropy_budget/evidence/_index|evidence/]]: Probe for the chain-supply entropy budget: the exact bitlen law
residuals along 12 consecutive horizon hops from a 401-bit shallow
start, the flat-hop cost 1 - H2(1/L3), the critical shrink factor
lambda* by bisection, the affordability function g, and the
committed constructor's distance from the ceiling. A computation
record for a heuristic lead — it prints its constants and exits 0;
it gates no claim.

***

**What it is aimed at.** L248's `correction_corridor` door requires chain
length to dominate the target correction on the chain's actual start size.
Since every correction in its named band is `omega(log bitlen(x_1))`, even
closing one such target needs both-ends-shallow chains longer than that scale;
closing the whole band requires correspondingly stronger, target-uniform
control. L248's A'' fence records that nothing of this kind is committed:
the c = 1 inventory is finite (r <= 16), and H_Fa gives no proved relation
between r and the required start size. This lead commits something: a
supply budget that says such chains should **not** exist, at any shrink
schedule. It is a heuristic barrier, not a kill — but it is a quantified one, and it
redirects the door toward the atom half.

**The exact structural law it rides.** A horizon hop from `x` runs
`k = bitlen(x) - 1` shortcut steps. If `d` of them are odd steps then
`log2 hop(x) = log2 x + d L3 - k`, and since `k = bitlen(x) - 1 ~ log2 x` the
two `log2 x` terms cancel:

```
bitlen(hop(x)) = L3 * d + O(1).                                    (*)
```

**The next bitlen is set by the odd-step COUNT alone.** This is exact
bookkeeping, not a model: it is the same `+1`-free accounting the wall's MARF
slope rows already use, applied to the horizon schedule. Checked directly — 12
consecutive hops from a 401-bit `x == 2 mod 4` start, `max |bitlen(hop x) - L3 d|
= 1.80` bits (`evidence/main.py`, key `law_star_max_abs_residual`).

**What (\*) costs.** A hop that shrinks bitlen by factor `lambda` needs odd-step
density `d/k = lambda / L3`. The typical density `1/2` gives
`lambda = L3/2 = 0.79248`; staying flat needs `d/k = 1/L3 = 0.63093`, a large
deviation. Among the `2^b` starts at bitlen `b`, the share with hop-word density
`p` is about `2^(-k(1 - H2(p)))`, so one flat hop costs

```
1 - H2(1/L3) = 0.050044 bits per bit of bitlen,
```

i.e. **at any bitlen you can afford about `1/0.050044 = 19.98` consecutive
near-flat hops and no more** — an absolute constant, independent of scale. That
alone is worth recording: flatness does not scale.

**The budget, over all schedules.** Chaining `r` hops at shrink factor `lambda`
costs `sum_{i<r} (1 - H2(lambda/L3)) b lambda^i <= b (1 - H2(lambda/L3))/(1 - lambda)`
against a supply of `2^b`, so the schedule is affordable iff

```
g(lambda) = (1 - H2(lambda / L3)) / (1 - lambda)  <=  1.
```

`g(L3/2) = 0` and `g -> infinity` as `lambda -> 1`, so there is a critical

```
lambda* = 0.9653844,     1/lambda* = 1.0358568,
```

and the longest affordable chain from bitlen `b` down to a floor `beta` is
`log(b/beta) / log(1/lambda*)`. **That is `Theta(log b)` at the optimum, not
`omega(log b)`.** Every correction in the corridor's named band grows faster
than `log bitlen`; the heuristic budget predicts only
`Theta(log bitlen)` no matter how the schedule is chosen. Trading
shrink for length is exactly a zero-sum exchange at `lambda*`.

**How far the finite exhibits sit from the predicted ceiling.** L247/L559's
backward exhibits have start bitlens `85, 131, 199, 445, 1372, 6193, 28836` at
`r = 1, 2, 3, 5, 8, 12, 16`, an observed per-stage growth of `1.4896` (mean;
every displayed interval lies in `(7/5, 8/5)`, as L248's E6 check asserts).
These seven points establish no constructor asymptotic. In the heuristic model
they correspond to `lambda = 0.649..0.687`, far inside `lambda* = 0.9654`, and
the predicted ceiling permits about **`r = 166`** at bitlen 28836, chaining
down to the r = 1 exhibit's 85 bits (`log(28836/85) / log(1/lambda*) = 165.4`
hops), where the fixture delivers 16 — roughly a **10x model headroom**.

**Why the 10x does not close the corridor, and why that is the point.** The
corridor band is `C(x) = omega(log log x) AND o(log x)`, and
the model predicts `r = Theta(log bitlen x) = Theta(log log x)`. A 10x better constant multiplies
`r` by 10 and leaves it `Theta(log log x)`, which still loses to any
`C(x) = omega(log log x)`. So the honest reading is:

- **the chain half is not merely unachieved, the count runs against it** — the
  heuristic supply budget forbids the growth rate the corridor needs, at every
  schedule;
- **the constant is nonetheless badly suboptimal**, which is a separate, cheaper
  win if anyone wants stronger finite exhibits (longer `r` at the same bitlen
  strengthens every quantitative `delta <= osc(gamma)/r` ceiling on L247/L248
  and L559's exhibit table);
- **effort on closing the corridor belongs on the atom half** — a reader of
  beyond-budget orbit data, the wall program's hunted value-reading object.

**Standing and fences.** `(*)` is exact bookkeeping and machine-checked. The entropy
count is a **heuristic supply model**: it treats successive hop-words as
independent and reads an entropy count as a supply estimate. Neither the
independence nor the counting is proved here, and the deterministic
backward constructor is not a random search — it may exploit structure the
count does not see. **Nothing in this lead is a proof, and it must not be cited
as one; it is a quantified obstruction that tells the door where not to direct
effort.**
Turning it into a theorem would need a genuine large-deviation statement for
hop-word densities along horizon orbits; no such statement is filed. L247's
`margin_events` door meets a related limit on its own brick: there, word-density
counts alone cannot exclude the open margin classes, and the needed input is
value-side.

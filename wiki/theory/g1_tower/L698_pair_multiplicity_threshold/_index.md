---
name: theory/g1_tower/L698_pair_multiplicity_threshold
desc: |
  L698 (the multiplicity threshold): repeating each geometric run k
  times reaches the bridge's sub-critical region exactly for k>=2,
  equivalently 3^k>2^(k+1); the single-run ladder is super-critical.
  This identifies doubled pairing as the minimal geometric device that
  reaches the digit-forcing door's bar. Author-recorded tier 0.
tags: []
sources: []
id: L698
statement: |
  PROPOSITION K (PAIR-MULTIPLICITY THRESHOLD). Use the shortcut map
  convention `T(x)=(3x+1)/2` for odd `x`, `T(x)=x/2` for even `x`,
  with parity recorded before each step. For integers `D,g,k >= 1`,
  define the parity word

      W^(k)_{D,g} = product_{m>=0} (1^(D 2^m) 0^g)^k.

  For an all-one window of length `d` starting at time `t`, with
  `O_t` earlier ones and `C_t` the compounded `+1` carry, put
  `Lambda_t=3^(O_t)+C_t` and use the bridge deficit
  `delta(t,d)=floor(log_2 Lambda_t)-t-d`. Then

      W^(k)_{D,g} is sub-critical, limsup(-delta)<infinity,
      if and only if 3^k>2^(k+1), if and only if k>=2.

  More precisely, for `k>=2`, `delta` tends to `+infinity` on every
  cofinal all-one window. For `k=1`, the real series
  `S_t=sum_{j<t} omega_j 2^j 3^(-O_{j+1})` is bounded and
  `delta(t,d)` tends to `-infinity` along the maximal one-runs, so
  `limsup(-delta)=+infinity`: the single-run geometric ladder is
  super-critical in the exact deficit sense, not merely in the
  carry-free proxy. Thus multiplicity two is the minimal geometric
  schedule that meets the digit-forcing door's sub-critical bar.

  The bridge lead's THEOREM R2 banks every super-critical word, so the
  `k=1` side is banked once this proposition shows it super-critical;
  that lead-resident fact is cited as context, not consumed as support
  for this proposition. The sign-site is the
  `+1` carry `C_t` (equivalently `S_t`) in the exact deficit; this row
  classifies schedule geography and asserts no packet nonvanishing.
  This is an author-recorded tier-0 statement on its own chain and
  makes no novelty or priority assertion. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-07-31T23:25:09Z
updated: 2026-10-07T20:43:43Z
---

# theory/g1_tower/L698_pair_multiplicity_threshold

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L698_pair_multiplicity_threshold/_proof|_proof]]: Proof of L698: the first-anchor deficit coefficient, the exact
power threshold, and the bounded seed-series upgrade making the
single-run ladder super-critical in the full deficit.

[[theory/g1_tower/L698_pair_multiplicity_threshold/evidence/_index|evidence/]]: Exact-integer support for L698: the threshold table k=1..64,
single-run and doubled-run deficit witnesses, and a rebuilt
multiplicity mutation naming the failed sub-criticality predicate.

***

## Significance

This is the minimality clause extracted from the digit-forcing door's
doubled-pair package.  It explains why the class of
[[theory/g1_tower/L696_doubling_ladder_mahler_class/_index|L696]] uses two copies
of each run: one copy lies on the super-critical side, whereas two are the
first multiplicity on the door's required sub-critical side.

THEOREM R2 of the tier-0 bridge lead
[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]]
banks every super-critical word and does not name the single-run class; that
class is banked once this proposition shows it super-critical. This informs
the relevance of this row and is not a dependency of its proof.

## How to verify

The proof is `_proof.md`. From this claim directory, run

```sh
python evidence/main.py evidence/output/report.json
```

The finite driver checks `1<=k<=64` and exact deficit witnesses on its
stated grid; it does not replace the quantified proof.

## Current standing

**Candidate proof awaiting adversarial audit**, author-recorded at tier 0 on
the digit-forcing door's own chain. No novelty or priority claim is made. On
2026-10-07 the statement's THEOREM R2 gloss was corrected from "records that
the `k=1` super-critical side is already banked" to "banks every
super-critical word, so the `k=1` side is banked once this proposition shows
it super-critical" (the bridge lead
[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]]'s
THEOREM R2, which banks super-critical words in general and does not name the
single-run ladder). Prior-art relations for the whole W/P1/K/NT package are
recorded in
[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]]'s prior-art
section; growth-threshold comparisons of the `3^k`-versus-`2^(k+1)` flavor are
ubiquitous in the cycle literature, with no located match for the
exact-deficit statement -- a shape-level relation only.

## Roadmap

- [x] Statement, proof, and deterministic evidence extracted from the filed
  PROPOSITION K package.
- [ ] Independent fresh-context adversarial verification, prioritizing the
  bounded-`S_t` step on the `k=1` side.

**Next:**

1. Re-derive both implications of the exact deficit classification in the
   staged verification pass.
2. Use the row only at the tier then held when describing the door's minimal
   sub-critical family.

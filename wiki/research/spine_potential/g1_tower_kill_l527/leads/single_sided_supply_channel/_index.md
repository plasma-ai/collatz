---
name: research/spine_potential/g1_tower_kill_l527/leads/single_sided_supply_channel
desc: |
  Structural narrowing of the rank-1 door's injection (b): L610's bank
  escape, conditional on repaired L591, kills its two-sided face from
  divergence alone (bounded-bank pairs stop, after an explicit count);
  the sole surviving channel — a low landing from a high source —
  carries the kappa = 1 share-of-bit-length floor as its cost. Not a
  density law; the frequency question is the open object — answered
  negatively for the display currency on finite-prefix realizations by
  L614's corollaries (restated in that reading after a refuted-as-stated
  verdict), pointing to the integrality lead.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T06:40:00Z
updated: 2026-10-07T22:13:25Z
---

# research/spine_potential/g1_tower_kill_l527/leads/single_sided_supply_channel

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Status: open (structural narrowing of the rank-1 door's injection (b);
tier 0, author-recorded). It consumes
[[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]] and nothing else new.**
On 2026-10-07 §3's floor was restricted to L610 (5.3)'s range
`d <= 10^100`, and §1 and §5 were brought to L610's explicit L591
conditional, L613's scope, L597's narrowed wall and L614's filed verdict.

**What it is.** Not a density law. It is the structural narrowing of
injection (b) that L610 forces, plus the honest measurement of how far the
surviving channel is from carrying the injection. Recorded so the next
attempt on this lane starts in the right place instead of re-deriving the
elimination.

## 1. Bank escape (corollary of L610 §4; divergence only, no H1)

On a divergent positive shortcut-T orbit, for every `M >= 1` the number of
anchor hops with BOTH endpoint mantissas `<= M` is at most
`ceil(M/2) * Psi_0(M)` — finite and explicit:

| `M` | cap on bounded-bank hops, ever |
|---|---|
| 3 | `6.85e16` |
| 31 | `1.91e18` |
| `10^3` | `1.28e20` |
| `10^6` | `2.73e23` |
| `10^12` | `5.80e29` |

Hence `max(m_i, m_{i+1}) -> infinity` along the hop sequence: beyond some
index every hop has an endpoint mantissa above `M`. Two things are worth
stating precisely about this.

- **It strengthens the corpus's nearest statement on both axes.**
  [[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|L595]](5) reaches
  "eventually always, `max(log2 m_n, log2 m_{n+1})` grows" only along **pd
  anchors** and only **under H1**; L595(4) is divergence-only but is still
  restricted to pd anchors carrying `delta_n >= delta*(M)`. The statement above
  is about **every** consecutive-anchor hop, consumes the infinite tail
  **only** through L29(i), and carries an explicit count. Like L595's
  engine it rests on the L591 import: L610 states (4.1) as an explicit
  conditional on repaired L591(A.4)/(C.2)/(C.3).
- **The count is effective; the onset index is not.** L610 caps how many
  bounded-bank hops there can be; it says nothing about where they sit. That
  asymmetry is the whole reason this is not yet a supply law.
- *Seam, closed:* L29(i) is stated for the charter map `C`; anchors live on
  the shortcut map `T` (L376/L379). The C→T value-transfer lemma (on
  [[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]]'s card) writes the
  bridge down — subsequence at strictly increasing indices, two-way
  divergence transfer, pairwise distinctness — so the consumption is a
  proved step, not a convention.

## 2. What this eliminates from injection (b)

The door's injection (b)
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]])
asks for a recurrence/density law forcing low-bank recurrence inside
`H_0^M(Q)` on divergent H1 orbits. §1 closes the two-sided face of that
supply completely: bounded-bank **pairs** do not recur — they stop, after an
explicitly bounded number of occurrences. So the supply cannot come from
hops whose source and landing are both low.

**The only surviving channel is single-sided: a low landing (`m' <= M`) from
a high source (`m` large).** That is exactly the corner L580(d) and L595(6)
both record as fully open, and it is where the next pose on this lane must
sit.

## 3. What the surviving channel already costs (L610 §5)

Every single-sided low landing is expensive in source bank size. Past the
explicit threshold `d >= 10^15 (lambda' + 1) log(6ed)` and within (5.3)'s
range `d <= 10^100`, L610 (5.3) gives, in bits,

    log2 m >= d / (1.66e12 * log(6ed)),

and since `log2 x < d + log2 m` for the source anchor `x = 2^d m - 1`,

    log2 m / log2 x  >=  1 / (1.66e12 * log(6ed) + 1).            (3.1)

So a low landing forces a **non-vanishing mantissa share** of the source
anchor's bit length: the source cannot be almost-all bank. Certified exactly
at `(lambda', d)` over `M' in {1, 10^3, 10^12}` and
`d in {10^20, 10^40, 10^100}`. The threshold form itself — every
`lambda' >= log 2` and every `d` from `10^15 (lambda' + 1) log(6ed)` up to
`10^100`, not only the grid — reduces to the single true-real inequality
`1/kappa_b - 1/(1.66*10^12) >= 1/(10^15 log 2)`,
`kappa_b = (1 + eps) K log2/log3`, certified by bracket
(`3.26*10^{-15} >= 1.45*10^{-15}`, with `d/log(6ed)` increasing carrying it
past the threshold). The bound `eps < 1.4*10^{-8}` inside `kappa_b` is
L610's certificate for `d <= 10^100` only; `eps(d)` grows with `log d`
beyond it, so (3.1) is not asserted past `10^100`.

## 4. Honest assessment — this is a fragment, not the law

(3.1) is a bank/mantissa **split** law, not a frequency law, and its constant
is astronomical: the share floor is about `1/(1.7e12 log log x)`. Composing
it with the door's exit accounting will not pay an additive global exit price
at that size — the door's no-go 1 (pairwise-Diophantine, height-degrading)
applies to (3.1) exactly as it applies to every linear-forms floor. What
(3.1) does give is a **shape**: the surviving channel has a cost, and the cost
is a share of bit length rather than a magnitude, which is the first
supply-side quantity on this lane that is not immediately killed by the
height-degradation no-go.

Two honest negatives to carry with it:

- (3.1) says nothing about how OFTEN low landings occur, so it is not yet
  injection (b). The recurrence question is untouched.
- The obstruction class on this ladder still binds
  ([[research/spine_potential/g1_tower_kill_l527/leads/post_tape_universality/_index|post_tape_universality]]):
  any candidate must consume the infinite tail (divergence, or H1's
  eventually-always quantifier) or be per-orbit ineffective. §1 consumes it
  through L29(i); (3.1) is a per-hop size law and consumes nothing, so (3.1)
  alone can never clear the class.

## 5. Where the next pose on this lane should sit

1. **The frequency question for single-sided low landings**, quantified by (3.1):
   does the share floor, summed over the low landings inside one `H_0^M(Q)`
   window, exceed what L578's height budgets allow? This is the one
   composition that (3.1) makes newly askable, and it is a counting question,
   not a Diophantine one.
2. **Not** a bad-set/coset-density mechanism on the conductor class — the
   First-probe verdict on
   [[research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/_index|the
   coset_minimum_duality route]] kills the counting clause there class-wide.
   Any density mechanism must come from the hop stream itself, not from the
   sampler's low representatives.
3. **Not** an exit payment read from clearance size alone over all local
   hops ([[theory/g1_tower/L597_saturated_flat_family/_index|L597]]'s wall,
   which its card narrows to that class: its former class-wide coset clause
   is refuted, so no wider CGN/coset-cost wall is consumed here), and not a
   finite-window positional bar (post-tape universality).

The census currency's answer to item 1 is given on
[[theory/g1_tower/L613_pair_uniform_census_rate/_index|L613]]: a square-root
window bank-record rate (conditional on the repaired L580(b)/L611/L612
carriers), and no argument whose only input is a pair-multiplicity bound
forces a faster rate; L613 scopes its onset/rarity no-go to the finite
extremal word and claims no infinite-sequence version — the frequency law
needs a currency that is not a multiplicity bound.

The display currency's answer to item 1 is
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]], and it is
negative on finite-prefix realizations only — its COROLLARIES 1 and 2 were
found refuted as first stated on their finite-prefix-to-integer transfer
and are restated in the finite-prefix reading, while its clauses (a)-(e)
survived: an explicit word carries DIV\* and H1 — by L601 the
complete positional content of the horn — while every realization's bank
rises at every hop, with finite-prefix realizations above every floor, so
no composition consuming only positional data plus DIV\*, H1 and the
displayed L577/L578/L598/L600/L610/L612/L613 statements, with its landing
index and floor fixed by the word's data, can force a low landing on those
realizations (COROLLARY 1); and consuming the infinite tail only as
positional truth of the word is insufficient for bank-level conclusions on
finite-prefix realizations (COROLLARY 2, read against L600's trichotomy).
Neither corollary claims anything about an integer orbit that itself
carries DIV\* and H1. The exits from that class are reading the tail on
the orbit itself (for this word, the integrality of `ν(w)`), a
seed-dependent landing index or floor (seed-bitlength non-uniformity), or
an additive global currency outside the displays; the integrality
address's finite-window no-go and routing live on
[[research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/_index|the
integrality-sole-address lead]].

No novelty is claimed; the components are classical and named as such.

---
name: g1_tower/L594_exit_regime_r1_r2/_proof
title: Proof
desc: |
  Proof of L594: R-1 by one substitution (g = 1 into the carry) on
  the cofactor law's one-line derivation from THEOREM U; R-2 by the
  witness bracket m′ < m from the near-critical landing
  2^{d′−1} < 3^d ≤ 2^{d′}, the eventual constancy of a non-increasing
  positive-integer tail, and L579(iv).
tags: []
sources: []
created: 2026-07-30T02:55:00Z
updated: 2026-07-30T02:55:00Z
---

# Proof

Setting: L577's anchor vocabulary; THEOREM U
([[g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1, fenced to
hop identities): consecutive anchors on a positive `T`-orbit have depths
`d, d'`, gap `g = v_2(3^d·m − 1) >= 1`, odd mantissas `m, m'`, and

    m'·2^{d'+g} = 3^d·m + (2^g − 1).

## R-1 (cofactor vacuity at g = 1)

The cofactor law is one substitution from THEOREM U (the
`cofactor_divides_carry` lead on
[[g1_tower/L428_shared_break_ledger/_index|L428]]'s ladder, cited as
machinery, never re-minted): write `m'/m = b/a` in lowest terms (`a, b`
odd, coprime) and `s := m/a = m'/b = gcd(m, m')`; substituting and
dividing by `s`,

    s · ( b·2^{d'+g} − a·3^d ) = 2^g − 1,   hence   s | 2^g − 1.

At `g = 1` the Mersenne carry is `2^1 − 1 = 1`, so `s | 1`: consecutive
mantissas across a gap-1 hop are coprime. Vacuity is immediate: any
per-window or per-stretch hypothesis of the form `gcd(m, m') | 2^g − 1`
(or any consequence of it) holds identically on gap-1 hops, so adjoining
it restricts nothing on the near-critical regime — in particular the
rank-1 door's refuting witness families have `g = 1` on every window and
satisfy every such hypothesis verbatim, so a cofactor-conditioned local
law is refuted by the same witnesses as the unconditioned one. ∎

The census fact riding the statement (zero violations on 1,888,645 anchor
hops; the wild sub-corpus's `gcd > 1` hops all at `g >= 2`; the firing
`gcd | 2^g + 1` control) is computational evidence, not part of this
proof; `evidence/main.py` reproduces its full-corpus counts.

## R-2 (divergent-side self-termination)

*The witness bracket.* On the door's refuting witness families the hop is
near-critical: `g = 1` and the landing depth is `d' = ⌈d·log2 3⌉`, i.e.
`2^{d'−1} < 3^d <= 2^{d'}`. THEOREM U at `g = 1` reads
`m'·2^{d'+1} = 3^d·m + 1`, so

    m' = (3^d·m + 1)/2^{d'+1} <= (2^{d'}·m + 1)/2^{d'+1} < m,
    m  = (m'·2^{d'+1} − 1)/3^d < m'·2^{d'+1}/2^{d'−1} = 4·m',

the exact per-hop bracket `m_1 < m_0 < 4·m_1`: the bank strictly
decreases, by less than two bits per hop.

*The tail.* Suppose some orbit had an infinite tail of near-critical
regime hops (`g_n = 1` and `m_{n+1} <= m_n` from index `N` on — the
regime's own definition needs only non-increase, which the witness
families satisfy strictly). The mantissas form a non-increasing sequence
of positive integers, hence are eventually constant-bounded: `m_n <= m_N`
for all `n >= N`, while `g_n <= 1`. That is a bounded-`(g, m)` anchor
tail, which [[g1_tower/L579_bounded_recycling_exclusion/_index|L579]](iv)
excludes on every divergent positive `T`-orbit (divergence consumed
there at L29(i) and nowhere else). So a divergent orbit leaves the
near-critical gap-1 non-increasing-bank regime infinitely often. ∎

*The fence, carried.* L579(iv) yields exits infinitely often and nothing
more: no exit density is claimed, and arbitrarily long finite
near-critical stretches remain possible on divergent orbits.

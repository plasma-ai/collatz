---
name: theory/g1_tower/L598_nonincreasing_bank_trio/_proof
desc: |
  Proof of L598's NBT: the six-step argument — eventually-constant
  tail, the frozen-hop law with the frozen gap floor, the linear form
  small to a degree governed by the landing depth, L328 at (A_n, d_n),
  the D0 = 99 crossover with persistence certificate, and bounded
  values against divergence (L29(i)) plus anchor infinitude (L577's
  run law).
tags: []
sources: []
created: 2026-07-30T02:32:00Z
updated: 2026-10-07T20:21:10Z
---

# theory/g1_tower/L598_nonincreasing_bank_trio/_proof

[[theory/g1_tower/L598_nonincreasing_bank_trio/_index|..]]

***

## NBT — the tail exclusion

*No divergent positive T-orbit has an infinite anchor tail on which
`m_{n+1} <= m_n`. Equivalently: on every divergent positive T-orbit the
bank strictly rises infinitely often.*

Proof. (1) A non-increasing tail of positive integers is eventually
constant: `m_n = m` for all `n >= J'`. (2) THEOREM U at a frozen hop gives
`m·k_n = 2^{g_n} − 1` with `k_n := 2^{A_n} − 3^{d_n}`, `A_n := d_{n+1} +
g_n`; so `k_n >= 1`, `m | 2^{g_n} − 1`, `2^{g_n} >= m + 1` (the frozen gap
floor on this claim's card), and `A_n >= g_n + 1`. (3) `k_n < 2^{g_n} =
2^{A_n − d_{n+1}}`, so `u := k_n/2^{A_n} < 2^{−d_{n+1}} <= 1/2` and
`0 < A_n − d_n·L3 = −log2(1 − u) <= 2u/ln 2 < 3·2^{−d_{n+1}}` — the
linear form is small to a degree governed by the LANDING depth, because
the frozen bank contributes no height. (4)
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1; all
integers `p`, all `q >= 1`) at `(p, q) = (A_n, d_n)` gives
`1/(360·d_n^{14.3}) < 3·2^{−d_{n+1}}/d_n`, i.e. `2^{d_{n+1}} <
1080·d_n^{13.3}` — exact tenth-power form `2^{10·d_{n+1}} <
1080^{10}·d_n^{133}`. (5) With `D0 = 99` the least depth where
`2^{10d} >= 1080^{10}·d^{133}` (holds at 99, fails at 98; persistence by
`(1 + 1/d)^{133} < 1024` from `100^{133} < 1024·99^{133}`), the frozen
recursion forces `d_{n+1} < d_n` at `d_n >= D0` and traps `d_{n+1} < D0`
at `d_n < D0`, so depths are eventually `< 99` permanently. (6) Then
anchor values are bounded by `2^{99}·m`, against divergence (L29(i),
values → ∞) and anchor infinitude (L577's run law: anchors are
infinite). ∎

NBT-F is steps (2)–(4) read per-hop (no divergence, no tail); NBT-Q's
items (1)–(4) carry their arguments in the statement itself — bank units,
minimality of `E`, backward induction over maximal frozen blocks with `E`
nondecreasing, and the exact iterates `E(99), E²(99), E³(99), E⁴(99)`.

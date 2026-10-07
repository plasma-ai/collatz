---
name: theory/g1_tower/L595_pd_pair_three_log_exclusion/_proof
desc: |
  Proof of L595: the per-anchor witness identity, the coefficient
  caps, the fiber-condition identity making the linear form the
  telescope error, the exponential smallness of the error in depth,
  the pairwise collision engine against the imported three-log bound
  (L328 on the u = 1 face), and the H1 corollary consuming TENDING
  at L577(E) exactly.
tags: []
sources: []
created: 2026-07-30T02:32:00Z
updated: 2026-10-07T20:08:24Z
---

# theory/g1_tower/L595_pd_pair_three_log_exclusion/_proof

[[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|..]]

***

## Derivation (each step's carrying row; the full chain)

1. **[witness identity]** At any positive-clearance pd anchor the
   earliest attaining witness of the clearance's closed maximum is the
   next pd anchor — four lines from L577(B)'s positional criterion (the
   earliest attainer is pd by maximality; an earlier pd anchor would
   attain earlier by the criterion run backwards; no anchor lies inside
   the odd run). Recorded as a scope note on
   [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]]'s card. Hence
   Q_n = 3δ_{n+1} − 2τ_n (L578(b)'s accounting identity) and the
   L578(c)/(d) budgets price the consecutive-pd window.
2. **[L578(a)]** Q_n ≤ 5δ_n at pd anchors; with 1: 3δ_{n+1} ≤ 5δ_n + 2τ_n.
3. **[L578(d)]** τ_n < 90·t_n + 80 on divergent orbits past the floor
   (L578(d) is read at O_n ≥ 1; at O_n = 0 its direct (b)-form gives
   τ_n = E_n < (3/5)·t_n, inside the same cap).
4. **[bounded bank]** t_n < δ_n·L3 + log2 M + 1 and t_n ≥ δ_n·L3
   (x_{e_n} = 3^{δ_n}m_n − 1, 3^δ − 1 ≥ 3^δ/2).
5. **[caps]** B_n ≤ (5/3)(δ_n + τ_n) < 240·δ_n + 150·log2 M + 284.
6. **[the fiber-condition identity — L381 LEMMA LOCK + the hop product;
   the lead on L381's ladder]** Λ_n := O^w_n·ln3 − ν_n·ln2 − ln u_n =
   −ε_n·ln2 with ε_n = log2 Φ_n > 0 (c'_n odd > 0), so Λ_n ≠ 0.
7. **[L579(vi) + L379's f-bracket]** ε_n < (1/ln2)·H_n/X_n.
8. **[L578(c) + tail-halving]** H_n ≤ E_n < (3/5)·t_n and
   X_n > 2^{0.4·t_n − 1}, so ε_n < 1.74·t_n·2^{−0.4·t_n}.
9. **[the import; or L328 at u = 1]** ε_n > (e·B_n)^{−C_M}.
10. **[collision]** 2^{0.4·t_n} < 1.74·t_n·(e·B_n)^{C_M} is impossible
    once δ_n ≥ δ*(M) (linear beats logarithmic; single crossing per the
    statement's remark). ∎

The H1 corollary: Q_n → ∞ along pd anchors (L577(E)) makes every late pd
anchor positive-clearance and δ_n ≥ Q_n/5 → ∞ (L578(a)); for each fixed M,
eventually δ_n ≥ δ*(M), so the engine bars both pair mantissas ≤ M at
every late pd anchor — the sub-stream {n : m_n > M} has gaps ≤ 2, and the
pair-max max(log2 m_n, log2 m_{n+1}) → ∞ qualitatively. (An explicit lower
RATE would need the inverse of the monotone δ*(M) with a named positive
constant and an explicit onset; none is stated, and deriving it is the owed
work recorded on the card.)

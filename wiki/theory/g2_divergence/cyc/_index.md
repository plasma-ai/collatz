---
name: theory/g2_divergence/cyc
desc: |
  The cycle face of B: the repaired best-approximation pin and its
  firing map over the number m of cycle minima, the both-signs block
  duty and the reductions at the m = 92 corner cell -- word-class
  exclusions and reductions that remove no wedge cell.
tags: []
sources: []
created: 2026-07-23T22:20:00Z
updated: 2026-10-07T20:19:43Z
---

# theory/g2_divergence/cyc

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235_theorem_ba_repaired_pin/]]: L235 (Theorem BA repaired pin): all-upper-block exclusion for
3n+1 cycles, parametric in the verified floor X -- an m-min cycle
in the band 91 <= m <= 515619 above X with every min-to-min block
form upper forces K >= m*q_{n*(X,m)}. Fires at (92, 2^71-1), does
not fire at m = 93 (ratio 0.7852). Content: the strong
best-approximation theorem (proved self-contained) and the
degenerate CF-head convention. Word-class exclusion only. Proved;
map: shortcut C.

[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/_index|L236_corner_both_signs_duty/]]: L236 (corner both-signs duty): every cyclic composition with
m >= 2 blocks summing to the m = 92 wedge-corner exponent pair
(K, A) = (q_43, p_43) has block forms of BOTH signs
(eps43 < 1/(q_42 + q_43), margin 23.35x, via Theorem BA).
Unconditional at the cell: certified CF arithmetic only -- no
floor, no ceiling, no window. The m >= 2 fence is load-bearing
and sharp (the 3n-1 twin realizes single-block all-lower words at
the mirror corner cells). Proved; map: shortcut C.

[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237_exact_firing_map/]]: L237 (exact firing map): the all-upper-block exclusion of L235 as
a function of the verified floor X is a step function -- Fire(X, m)
iff X >= X_fire(m) = ceil(m*s_{n_req(m)-1}/ln2), strictly
increasing in m; certified integer table m = 91..140 with closed
form and direct mechanism agreeing at both sides of every
threshold. At X_0 = 2^71-1 the band-head fire set is {91, 92}; at
the corner-closing price X* the set is {91..97} -- five new rows.
Word-class pricing only. Proved; map: shortcut C.

[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239_corner_reduction_theorem/]]: L239 (corner reduction theorem): Theorem E* -- the m = 92 corner
cell (K, A) = (q_43, p_43) carries an m = 92 cycle IFF a finite
word-realization statement holds, in four equivalent forms, at the
elementary Cor-5 ceiling x_c = 92/Lambda(q') ~ 2^79.77; slack
log2 92 = 6.5236 bits, rigidity threshold p' + 7; near-returns
|j| <= 91 with 2^t | j, t >= 7 forcing j = 0. Transcendence-free
end to end. Reduction only: zero wedge points removed. Twin gate
satisfied. Proved; map: shortcut C.

[[theory/g2_divergence/cyc/L240_one_bit_window_form/_index|L240_one_bit_window_form/]]: L240 (one-bit window form): Corollary C1* -- the wedge-hybrid
window W* = (X_0*, X*] added to L239's Theorem E* drops the m = 92
corner slack to ONE bit (certified Lambda(q') * X* = 1.53392 in
(1, 2), 164 digits; threshold p' + 1); near-return trichotomy:
in-window agreement >= p' forces C^{p'}(n) = n - j, j in
{-1, 0, +1}, j = 0 iff exact cycle, j = -+1 only at agreement
exactly p'. Conditional on C2 + C7 + C8 + Thm 21'; NOT
transcendence-free. Proved; map: shortcut C.

***

The cyc family holds the cycle face of the divergence decomposition
B = B_div ∪ B_cyc: the repaired best-approximation pin (L235) and
its firing map (L237), which exclude only the all-upper word class;
the duty of blocks of both signs at the m = 92 corner cell (L236);
the transcendence-free corner reduction (L239); and the one-bit
window form (L240), which, conditional on C2 + C7 + C8 +
Theorem 21', reduces the corner's analytic slack to a single bit.
None of them removes a wedge cell.

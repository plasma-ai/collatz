---
name: spine_potential/L527_g1_tower_kill/leads/post_tape_universality/_proof
desc: |
  Proofs for the post-tape universality lead: THEOREM 1 (the 2-adic
  isometry of q -> (9^q-1)/8 composed with parity-cylinder lifting
  and the explicit Mersenne prefix), LEMMAS A-C (bank direction,
  depth profile, 3-adic writes positional), and THEOREM 2 (access
  zeroing with asymptotic window stability).
tags: []
sources: []
created: 2026-07-30T02:42:00Z
updated: 2026-07-30T02:42:00Z
---

# spine_potential/L527_g1_tower_kill/leads/post_tape_universality/_proof

[[spine_potential/L527_g1_tower_kill/leads/post_tape_universality/_index|..]]

***

Setting and notation as on the statement page.

**THEOREM 1.** *Proof.* `v_2(9^h − 1) = 3 + v_2(h)` (lifting the
exponent at 2, `9 ≡ 1 mod 4`; `v_2(9 − 1) = 3`), so
`f(q) = (9^q − 1)/8` satisfies `v_2(f(q) − f(q')) = v_2(q − q')`:
`f(q) − f(q') = 9^{q'}·(9^{q−q'} − 1)/8` with `9^{q'}` odd, so
`v_2(f(q) − f(q')) = v_2(9^{q−q'} − 1) − 3 = v_2(q − q')`. A 2-adic
isometry is injective mod every `2^H`, hence a permutation of `Z/2^H`,
and `f(q) ≡ q mod 2` (isometry against `q' = 0`, `f(0) = 0`). The
parity-vector map `x mod 2^H ↦ (parity of T^j x)_{j<H}` is a bijection
on `Z/2^H` (classical: Terras/Everett; Lagarias's 2-adic conjugacy), so
`w` has a unique residue `R(w)`, odd because `w_0 = 1`; take the odd `q`
with `f(q) ≡ R(w) (mod 2^H)`. In `u = x + 1` coordinates an odd shortcut
step is `u ↦ 3u/2`, so `T^j(2^{2q} − 1) = 3^j 2^{2q−j} − 1` for
`0 ≤ j ≤ 2q` and all those inputs are odd (`u_j = 3^j 2^{2q−j}` is even
exactly for `j < 2q`); `T^{2q}(n) = 9^q − 1` has `v_2 = 3` for odd `q`,
so exactly three halvings land on `f(q)` at time `2q + 3`. Finally
`n = 2^{2q} − 1` has bitlength `2q`, so `η_k(n) = 1` for `k < 2q` and
`0` for `k ≥ 2q`. ∎

**LEMMA A.** *Proof.* The equivalence is
`m' 2^{d'+g} = 3^d m + 2^g − 1 ≤ 2^{d'+g} m` rearranged. If
`2^{d'+g} > 3^d` then the integer `2^{d'+g} − 3^d ≥ 1`, so the left side
of `(2^{d'+g} − 3^d)m ≥ 2^g − 1` is `≥ m`, and `m ≥ 2^g − 1` suffices.
If `2^{d'+g} < 3^d` the left side is negative, hence `< 2^g − 1` always
— so `m' > m` with no hypothesis on `m`. Equality of the powers is
impossible for `d ≥ 1` (3 divides one side only). ∎

**LEMMA B.** *Proof.* For odd `x`, `T(x) + 1 = (3x + 3)/2 = 3(x+1)/2`,
so `v_2(T(x)+1) = v_2(x+1) − 1`. Iterating from an odd point with
`v_2(x+1) = r ≥ 1` gives odd values for exactly `r` steps, then an even
value; at even points `v_2(x+1) = 0`. So `k ↦ v_2(x_k+1)` equals the
remaining-odd-run length at `k`, a function of the parity word; `D3`,
pd, and clearance are built from it and from the time index. ∎

**LEMMA C.** *Proof.* The cylinder identity at the window start gives
`m_i` as stated. Since `9^q = 3^{2q}`, we have `9^q ≡ 0 (mod 3^k)`
whenever `2q ≥ k`, giving
`8y = 9^q − 1 ≡ −1 (mod 3^k)`, i.e. `y ≡ −8^{−1} (mod 3^k)`, one fixed
residue for all `q` with `2q ≥ k`. The displayed `m_i` formula then
determines `v_3(m_i)` from the window word (which fixes `O_{r_i}`,
`C_{r_i}`, `r_i`, `d_i`) together with that fixed residue class of `y`.
∎

**THEOREM 2.** *Proof.* (1) is THEOREM 1 applied to `q = q_0 + t·2^H`,
legitimate because `f(q) mod 2^H` depends only on `q mod 2^H` (the
isometry) and `q` stays odd. (2) is the bitlength count
(`bitlength(n) = 2q`, window starts at `2q + 3`). (3)
`y = (9^q − 1)/8 → ∞` with `t`, and each `m_i` in the window is `y`
times a fixed positive rational plus a bounded word-determined
correction (the cylinder identity), so `m_i → ∞`; for all large `t`
LEMMA A's hypothesis `m ≥ 2^g − 1` holds at every window hop (the `g`s
are fixed by the word), and LEMMAS A–C give every listed quantity its
positional value, constant in `t` once the hypothesis holds. ∎

**COROLLARY.** *Proof.* Any true implication of the displayed form
applies to THEOREM 2's realizations, whose window data take exactly the
conditioned positional values while `I_J = 0` — a contradiction unless
the window's positional data are unrealizable, which THEOREM 2 rules
out for every word (and the non-vacuity witness exhibits a nonempty
type-B block realized post-tape). The three named non-positional input
classes are exactly what the construction does not control: the
infinite tail (the family is convergent as far as anything here
shows), the seed's own bitlength (the construction *sets* it), and
orbit-vs-seed archimedean comparisons. ∎

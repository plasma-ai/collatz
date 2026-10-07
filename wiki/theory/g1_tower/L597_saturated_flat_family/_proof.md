---
name: theory/g1_tower/L597_saturated_flat_family/_proof
desc: |
  Proof of L597: the construction's verification — integrality and
  parity of every slot, the exact THEOREM U identity by
  substitution, gap and landing-depth exactness, gcd saturation from
  gcd(a, b) = 1, score preservation, the reset-entry identity, and
  m' < m from the certificate 2^5 > 3^3.
tags: []
sources: []
created: 2026-07-30T02:32:00Z
updated: 2026-10-07T20:44:09Z
---

# theory/g1_tower/L597_saturated_flat_family/_proof

[[theory/g1_tower/L597_saturated_flat_family/_index|..]]

***

**The slots are well defined.** Exactly one `g in {2,3,4}` has
`d + g = 0 (mod 3)` (the set is a complete residue system mod 3);
`5d + 2g = 2(d + g) = 0 (mod 3)`, so `d' = (5d + 2g)/3` is a positive
integer, and `A = d' + g = (5d + 5g)/3 = 5(d+g)/3` is an integer. Of the
two representatives of `2^{-A} mod 3^d` in `[1, 2·3^d)`, exactly one is
odd (`3^d` is odd), fixing `b`; `2^A·b = 1 (mod 3^d)` makes
`a = (2^A b - 1)/3^d` a positive integer, odd (`2^A b - 1` is odd and
`3^d` is odd). Hence `m = s·a` and `m' = s·b` are odd, with
`s = 2^g - 1`.

**The exact identity (bullet 2).** By substitution:
`3^d·m + (2^g - 1) = s·(3^d·a) + s = s·(2^A·b - 1) + s = s·2^A·b =
2^{d'+g}·(s·b) = m'·2^{d'+g}` — THEOREM U's hop identity
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], cited, never
re-derived) with source depth `d`, gap `g`, landing depth `d'`, all slots
displayed.

**Genuine anchor hop, gap and landing exact (the display's replay
clause).** `x = 2^d·m - 1` has `v_2(x+1) = d` exactly (`m` odd). By the
run law, `d` odd steps take `x` to `3^d·m - 1`, and
`3^d·m - 1 = m'·2^{d'+g} - 2^g = 2^g·(2^{d'}·m' - 1)` with
`2^{d'}·m' - 1` odd (`d' >= 1`), so the gap is `v_2(3^d·m - 1) = g`
exactly: `g` halvings land on `2^{d'}·m' - 1`, whose depth is
`v_2 = d'` exactly (`m'` odd). The evidence replays the actual orbit at
every `d`.

**Saturation (bullet 1).** Any common divisor of `a` and `b` divides
`2^A·b - 3^d·a = 1`, so `gcd(a, b) = 1` and
`gcd(m, m') = s·gcd(a, b) = s = 2^g - 1` — the cofactor law
`gcd(m, m') | 2^g - 1` (L428's machinery) attained with equality.

**Flatness (bullet 3).** `5d + 2g - 3d' = 5d + 2g - (5d + 2g) = 0` by
the choice of `d'`. Across the hop the score `3·v_2(x+1) - 2k` changes
by `3d' - 3d - 2(d + g) = 3d' - 5d - 2g = 0`: preserved.

**Reset entry (bullet 4).** `3d' - 2g = (5d + 2g) - 2g = 5d`, unbounded
with `d`.

**`m' < m` (bullet 5).** `m' < m` iff `b < a`. Since
`A = 5(d + g)/3 >= 5(d + 2)/3` and `2^{5d/3} >= 3^d` (the certificate
`2^5 > 3^3`, raised to the power `d`), `2^A >= 2^{10/3}·2^{5d/3} >
8·3^d`, so `a = (2^A·b - 1)/3^d > (8·3^d·b - 1)/3^d >= 8b - 1 > b`.

**The payment consequence.** `(2^g - 1)/gcd(m, m') = s/s = 1` and, since
`m' < m`, `max(1, m'/m) = 1`: both factors of any
cofactor-novelty-shaped payment are exactly one, at local reset entry
`5d`.

**The recorded counterfamily (the narrowed wall clause).** For
`D >= 2`, `9` is invertible mod `2^D`, so some `t` in `[0, 2^D)` has
`9t + 3 = 2^{D-1} (mod 2^D)`, that is `v_2(9t + 3) = D - 1` exactly.
With `d = 1` and `m = 24t + 7` (odd), `x = 2m - 1 = 48t + 13` has
`v_2(x+1) = 1`, and its one odd step gives
`3m - 1 = 72t + 20 = 4·(18t + 5)` with `18t + 5` odd, so the gap is
exactly `g = 2` and the hop lands on `18t + 5 = 2^{d'}·m' - 1`. Then
`2^{d'}·m' = 18t + 6 = 2·(9t + 3)`, so the landing depth is `d' = D`
exactly and `m' = (18t + 6)/2^D` is odd. A common divisor of `m` and
`m'` divides `m'·2^{D+2} - 3m = 4·(18t + 6) - 3·(24t + 7) = 3` (THEOREM
U's hop identity), and `m = 24t + 7 = 1 (mod 3)`, so
`gcd(m, m') = 1` and the novelty factor is
`(2^g - 1)/gcd(m, m') = 3`, at local reset entry
`3d' - 2g = 3D - 4`, unbounded in `D`. At `D = 2`, `9t + 3 = 2 (mod 4)`
gives `t = 3`, so `m = 79`, `18t + 6 = 60` and `m' = 15`.

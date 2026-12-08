---
name: theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence
desc: |
  Pure-Python exact integer/rational verification suite for L13729 checking
  the poly(m) two-tag/four-tag nonoverlap and cap floors, all 184/184
  killed-Laplacian det A rooted-path identities for m = 2, 3, 4, Ford
  Lyndon checks for m = 5..10, and exact arithmetic of the Ford 29 and
  Split 26 drift margins.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence

[[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_index|..]]

[[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs exact integer, `Fraction`,
and 60-digit `mpmath.iv` checks to verify:

1. Clause (a): mutual suffix-prefix nonoverlap of the $p = 7$ and $p = 8$
   four-tag sets, exact two-tag `00011, 00101` cap-residue certification at
   $m = 8$ (proving $H_0 > 981 > 768 = 3 M$ at every cut), and exact
   all-cut check of Ford's sequence for $m = 5..8$.
2. Clause (b): exact Lyndon-predicate obstruction at $m = 26$, divisor $13$
   (`P = 001, Y = 0011`), exact $P$-free interval ceiling $2^p - 1$, and
   60-digit verification of $(3/4) H_2(1/3) = 0.688721875540...$ and
   $\rho = 1.380277569097... < \sqrt{2}$ ($\rho^4 = \rho^3 + 1$).
3. Clause (c): exhaustive exact `Fraction` verification of the
   killed-Laplacian identity $\det A$ across all **`2 + 18 + 164 = 184`**
   simple $\ell$-label paths for $m = 2, 3, 4$ against brute-force
   enumeration of all circular order-$m$ binary de Bruijn cycles.
4. Clause (d): exact integer drift-margin verification for Ford 29
   (`((3**35)**65536).bit_length() == 3635524`,
   `2415919167 - 543930057 = 1871989110 > 1610612736 = 3 M`) and Split 26
   (`369098814 - 148901149 = 220197665 > 201326592 = 3 M` light,
   `369098809 - 148901149 = 220197660 > 201326592 = 3 M` heavy).

## What the run cannot show

To keep default verification under 5 seconds, [main.py](main.py) verifies all
`184/184` killed-Laplacian identities, small-order Ford/two-tag live replays,
and exact Ford 29 / Split 26 drift-margin arithmetic. The full bit-for-bit
product-tree residue replays for Ford 29 ($M = 2^{29}$, $\approx 477\text{s}$
in C/`gmpy2`) and Split 26 both sides ($M = 2^{26}$, $\approx 132\text{s}$
in C/`gmpy2`) were independently verified separately.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence/main.py
```

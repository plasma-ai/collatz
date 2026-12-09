---
name: theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence
desc: |
  Exact integer, Fraction, gmpy2, and 60-digit mpmath.iv verification suite
  for L13729 checking all-word H_0 > 3 M for m = 1..7, exact two-tag cap
  residues for m = 8..21, exact four-tag margins for m = 22..255, lossless
  all-cut Ford checks for m = 1..8, table-free local rule single cycles for
  m = 6..9, all 240/240 killed-Laplacian det A simple-path identities across
  all roots for m = 2, 3, 4, structural Clause (b) checks, and exact drift
  margins plus optional full C/gmpy2 product-tree replay for Ford 29 and
  Split 26.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence

[[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_index|..]]

[[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence/main.py|main.py]]: Exact integer, rational, `gmpy2`, and 60-digit `mpmath.iv` verification driver for `L13729`, including optional `--split26` and `--ford29` full C/`gmpy2` live product-tree replays.

***

The verification driver [main.py](main.py) runs exact integer, `Fraction`,
`gmpy2`, and 60-digit `mpmath.iv` checks to verify:

1. **Clause (a2)–(a3):**
   - Exhaustive additive prefix-residue branch-and-bound DFS certifying
     $H_0 > 3 M$ for **all** length-$M$ binary words (hence every circular
     order-$m$ binary de Bruijn cycle) at $1 \le m \le 7$
     (`1, 3, 5, 15, 127, 3402, 2364812` visited nodes, `0` survivors).
   - Lossless exact all-cut replay of Ford's sequence for $m = 1..8$ via
     exact prefix/suffix carry concatenation modulo $2^{E}$ (matching exact
     all-cut minima `17, 39, 98, 210, 488, 1116, 2361` for $m = 1..7$ and
     $H_0 > 3 M$ at all $256$ cuts for $m = 8$).
   - Mutual suffix-prefix nonoverlap of the four-tag families ($p = 7..11$)
     and exact four-tag margin certification for all $22 \le m \le 255$
     (minimum margin `1,447,737` at $m = 23$, `1,983,222` at $m = 22$).
   - Live exact two-tag (`00011, 00101`) cap-residue certification for all
     $8 \le m \le 21$ (default mode; $8 \le m \le 16$ with `--quick`),
     verifying all 14 exact `(N, W, min_floor, strict_floor)` entries
     (from $981 > 768$ at $m = 8$ through $16{,}257{,}525 > 6{,}291{,}456$
     at $m = 21$).
   - Live verification that the Clause (a3) table-free local successor rule
     generates a single circular order-$m$ cycle with exact oscillation $m$
     for $m = 6, 7, 8, 9$.
2. **Clause (b):** Exact Lyndon-predicate obstruction at $m = 26$, divisor
   $13$ (`P = 001, Y = 0011`), exact $P$-free interval ceiling DP ($2^p - 1$),
   Ford normal blocks $V_i$ and exact max gaps $|G_i|$ at $m = 15, 16, 17$
   (`105, 48, 119`), the $m = 128$ isolated-zero refutation, exact heavy-side
   6-tag root descendant and no-extra-child checks at $m = 83, 90, 97$
   ($m = 83$ with `--quick`), and 60-digit interval verification of
   $3\alpha - 3/2 = 3.254887502163...$, $(3/4) H_2(1/3) = 0.688721875540...$,
   and $\rho = 1.380277569097... < \sqrt{2}$ ($\rho^4 = \rho^3 + 1$).
3. **Clause (c):** Exhaustive exact `Fraction` verification of the
   killed-Laplacian identity $\det A$ across all **`2 + 18 + 220 = 240`**
   simple $\ell$-label paths over all roots $r \in \{0, 1\}^\ell$ and all
   lengths $1 \le n \le 2^\ell - 1$ for $m = 2, 3, 4$ against brute-force
   enumeration of all circular order-$m$ binary de Bruijn cycles.
4. **Clause (d):** Exact `Fraction` certification of the Split 26 drift
   ceiling (`148,901,149`) and integer certification of the Ford 29 drift
   ceiling (`((3**35)**65536).bit_length() == 3635524`, `543,930,057`) plus
   exact margin inequalities; optional `--split26` and `--ford29` flags run
   the full self-contained C/`gmpy2` live product-tree anchor replays.

## What the default run does and does not replay

To keep default verification under 5 seconds, [main.py](main.py) replays all
finite cases of Clause (a2) ($1 \le m \le 255$), all `240/240` killed-Laplacian
identities, Clause (b) structural checks, and the exact Ford 29 / Split 26
drift ceilings and margins. Pass `--split26` ($\approx 7.5$ min) and/or
`--ford29` ($\approx 20$ min) to run the full bit-for-bit C/`gmpy2`
product-tree anchor replays for Clause (d).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence/main.py
```

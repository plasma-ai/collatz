---
name: wall/chains/L216_direction_b_confinement/evidence
desc: |
  Machine evidence for L216: Lemmas O, P, U on all 422 primary
  chains, the exact D46/D48 window arithmetic, and in full mode the
  319310-word extended sweep -- the parity-sharpened blocked floor,
  the two window-lattice cells, the Dbar identity, the 113-class
  census, and the zero-undercut consistency sweep.
tags: []
sources: []
created: 2026-07-23T20:39:16Z
updated: 2026-07-23T20:39:16Z
---

# wall/chains/L216_direction_b_confinement/evidence

[[wall/chains/L216_direction_b_confinement/_index|..]]

[[wall/chains/L216_direction_b_confinement/evidence/main.py|main.py]]: Exact
integer enumeration: Lemmas O, P, U on all 422 primary chains
(r <= 4, E <= 20, both signs), the D46/D48 window arithmetic, and
in full mode the 319310-word extended sweep -- the sharpened
blocked floor on all 2370 blocked +1 partner chains, the two
window-lattice minima, the Dbar identity on all 11 bar-attaining
-1 classes, the 113-class census, and zero mu-undercuts.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green)
checks, in order: Lemma O (rho odd) and Lemma P (last-letter parity =
sign) on all 422 primary chains (r <= 4, E <= 20, both signs); Lemma
U's bound rho <= 2^{E-r} bar_3(r) on the same chains; the D46/D48
window arithmetic exactly -- -2^6 == 17 and -2^8 == 68 mod 81, the
residue-17 lattice missing [128, 179) and 554 the lone (even)
residue-68 member of [512, 635); and in full mode the extended sweep
over 319310 words (r = 2, 3: E <= 40; r = 4: E <= 45) -- the
parity-sharpened blocked floor rho* >= 2^{E+1} on all 2370 blocked +1
chains, mu_-(4, 6) = 179 and mu_-(4, 8) = 635, the Dbar identity on
all 11 in-cap bar-attaining -1 classes, the census closing every one
of the 113 in-cap realized -1 classes by exactly one mechanism, and
zero blocked mu-undercuts anywhere in caps. Fences are stated on the
page: r = 5 is checked nowhere; enumeration instantiates the uncapped
theorems, it does not extend them.

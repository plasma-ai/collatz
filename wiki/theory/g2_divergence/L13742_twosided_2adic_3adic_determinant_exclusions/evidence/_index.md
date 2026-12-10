---
name: theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/evidence
desc: |
  Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for
  L13742 covering stage return and inverse laws, regular three-cut triples and
  native cycle controls, all 9 stride-determinant 2-adic/3-adic valuation pairs
  for p = 2, 3, 4 and n = 4, 6, 8, doubling/iterated-squaring two-cut gains,
  computable Sturmian nested cells through J = 64, and exhaustive closed-cone
  lattice checks.
tags: []
sources: []
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/evidence

[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|..]]

[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/evidence/main.py|main.py]]: Verification driver for L13742.

***

The verification driver [main.py](main.py) runs exact integer, `Fraction`, and
256-bit `flint.arb` ball arithmetic (with zero bare `assert`s and zero
uncertified floats) to verify:

1. **Stage laws and 256-bit `flint.arb` constant enclosures:** builds
   $W_e = 10(110)^e 1^e 0$ bit-by-bit for $e = 4, \dots, 35$, checking
   $(a_e, I_e, l_e)$, the shifted transition law, the exact inverse first term
   $(16/3)(8/9)^e$, $\gcd(I_e, 6) = 1$, $S_e > 3$, $1 < I_e / a_e < 7$, and
   present domination $3 a_{s_j + h} - 2 h \le 3$; certifies
   $14 - (27/2)\log_2(27/16) = 3.809018720793...$,
   $\kappa_2 = 1.703883847586...$, $\kappa_3 = 1.175311969160...$,
   $\kappa_4 = 0.395110923347...$, $F_5(1/2) = -0.3156661610...$, and
   $3 + (\log_2 3)/2 - 2\alpha > 0$.
2. **Clause (a) — Regular three-cut exclusion ($n = 2, 3, 4, 6, 8$; `--quick`:
   $n = 2, 3, 4$):** constructs $F_n(E)$ and compresses to exact three-cut
   triples $(c_0, c_1, c_2)$ on $(X_D, X_{D+1}, X_{D+2})$, verifying ternary
   valuations $(1, 2 + v_3(4 D + 5), 1)$ before dividing by $3$, positivity of
   both original-source entries, exact scaling identity, nonvanishing of all
   proper nonempty $3$-adic subsums on both raw and normalized intercepts,
   divisibility across $q \in \{1, 5, 29, 3, -1, 2, 0\}$ and both cylinder
   lifts, exact gain floors $(10, 31, 59, 140, 251)$, alternating-perturbation
   valuation $3 D + 6 n + 4$, one-defect valuation $3 D + 4 + 4 n^2 + 3 n$, and
   transplanted-modulus failure on all five native cycle controls
   $(5, -1), (17, -1), (23, 5), (187, 5), (3811, 29)$.
3. **Clause (b) — Stride determinants and full-support linear form:** evaluates
   all $9$ exact $2$-adic/$3$-adic determinant valuation pairs for
   $(p, n) \in \{2, 3, 4\} \times \{4, 6, 8\}$ (`--quick`: $n \in \{4, 6\}$) on
   the canonical jitter profiles $(0, 1)$, $(0, 1, 0)$, $(0, 1, 1, 0)$ by
   fraction-free Bareiss elimination, certifying $\mathcal{D}_n > 0$,
   $18 n K_n < P_D$, every filtered entry bound, and exact valuation pairs
   matching the proved bounds; also verifies the $p = 5$ negative-margin
   diagnostic and constructs a period-$2$ four-cut full-support positive linear
   form with local multipliers coprime to $6$ via equation (10).
4. **Clause (c) — Two-cut growth, computable Sturmian cells, and closed-cone
   lattice optimum:** verifies doubling $e_i = 2^i$ gains $(45, 83, 157, 305, 598, 1184)$
   at depths $16$ to $512$ and iterated squaring $e_i = 2^{2^i}$ at $i = 2, 3$;
   reconstructs the nested computable Sturmian cells through $J = 64$
   (`--quick`: through $J = 32$), matching $[66121/262144, 33061/131072]$; and
   exhaustively checks the HNF closed-cone optimizer against brute force for
   all $2 \le M < 48$ and $0 \le R < M$ plus the short-prefix boundary witness
   $T = N = A = 1, B = 0$.

## What the run cannot show

Finite computations verify exact finite instances, algebraic identities, and
numerical constant enclosures; the asymptotic exclusions for all sufficiently
large $n$ (Clauses (a)–(b)), Lebesgue-almost-every Sturmian phase (Clause
(c2)), and the infinite-tape two-cut converse (Clause (c3)) rest on the
analytic proofs on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/evidence/main.py
```

Expected runtime: under ten seconds in full mode; under three seconds with
`--quick`.

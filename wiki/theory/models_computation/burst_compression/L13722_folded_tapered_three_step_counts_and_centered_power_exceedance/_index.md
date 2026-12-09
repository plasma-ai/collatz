---
name: theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance
desc: |
  Unconditional integer counting records, architecture barriers, and
  power-law centered exceedance for the three-step binary macro
  language {110, 101}^infty (L9960): zero-import sub-0.32 record
  N(X) << X^(31984/100000), six-digit folded-superdigit tapered record
  N(X) << X^(277809/10^6) (via Schlickewei 1977) vs zero-import
  architecture floor >= 2775/10000, exact physical additive energy
  E_k(l) = (2^k + 2)^l and projection floor > 11/40, zero-import
  power-law centered exceedance ||theta (9/8)^n|| > B_D + eps n^(-C_*)
  (C_* = 0.090063868375... < 1/11, eps = 0.000007913314...), and
  uncountability bracket [36/145, 496309/10^6] with dim_H > 5/6.
tags: []
sources: []
id: L13722
statement: |
  Let N(X) be the number of positive integers x <= X whose complete
  forward shortcut Collatz parity word stays in {110, 101}^infty
  (the target language of open card L9960). Set lambda = 9/8, r = 8/9,
  f = log lambda, w = log(64/9), ell = log_8 9,
  P(x) = prod_(j >= 0) (1 - x^(2^j)) (P(r) = 0.004427485744...), and
  B_D = (9 - P(r)) / 144 = 0.062469253571... .
  (a) ZERO-IMPORT SUB-0.32 COUNTING RECORD: wholly zero-import (via
  explicit Pade forms to (1 - z)^T, a 38-box dyadic cover, a self-
  contained Newman Tauberian proof of theta(x) ~ x, and a degree-7
  Hermite majorant),
    N(X) << X^(31984/100000).
  (b) SIX-DIGIT FOLDED-SUPERDIGIT TAPERED RECORD AND ARCHITECTURE
  BARRIER:
  (i) Using published Schlickewei (1977, Arch. Math. 29, 267-270;
  journal-only, no local library card) with L = 6 int64-exact folded
  superdigits, degree-48 Fourier majorants, and four tapered terminal
  chunks with unequal weights (35, 33, 32, 30)/130,
    N(X) << X^(277809/10^6).
  (ii) Wholly zero-import: in a terminal block of length n covered
  uniformly with kept weight 1/q (q > 1) by projections obeying
  ell u + v <= k (k > 0), n/k <= (ell^q - 1)/(ell^q - ell). Across any
  number of ordinary middle blocks, one tapered terminal block with
  arbitrary chunks and weights, any finite superdigit length L >= 1,
  and any finite nonnegative trigonometric majorants, the disjoint
  folded-majorant / Holder counting exponent is strictly greater than
  2775/10000.
  (c) EXACT PHYSICAL ADDITIVE ENERGY AND PROJECTION FLOOR: wholly
  zero-import, for every length l >= 1 and real k >= 1, both modular
  (mod 8^l) and integer k-th additive energies of {U(s) : s in {0, 1}^l}
  equal E_k(l) = (2^k + 2)^l. The variational floor of the real-order
  two-group projection model under pricing c in {1, ell} is
  sigma(c) = p_c / (3 (2 - c)) ((2 - c)(1 + H_2(p_c)) = 2 p_c),
  satisfying sigma(1) = 0.276488... > 11/40 (and sigma(ell) = 0.284880...).
  Moreover, for every odd q and depth D >= 1,
  E_(h mod 8^D) |hat(mu)(q h)| >= (cot(pi/16)/8)^D > (5/8)^D.
  (d) ZERO-IMPORT POWER-LAW CENTERED EXCEEDANCE AND UNCOUNTABILITY
  BRACKET: wholly zero-import, put C_* = 3 f / (2 w) = 0.090063868375... < 1/11,
  c = 1 / (400 lambda^2), and eps = (P(r)/300)(c/2)^(C_*) = 0.000007913314... .
  (i) For every real theta > 0,
    ||theta (9/8)^n|| > B_D + eps n^(-C_*)
  (and in particular > B_D + n^(-1/11)) for infinitely many n.
  (ii) There exists an explicit computable symbolic tape (built from the
  explicit 4,096-bit word W of the proof) obeying the full arithmetic
  repeat bound l <= j/20 + 2 K (K = 4096) with exponential centered
  excess O((8/9)^(n/8192)), paired with the converse that no tape
  obeying (log 8 / f) l <= j + O(1) can sustain excess O(r^(beta n))
  for any beta > 6 / (log 8 / f - 2).
  (iii) The uncountability radius of E(c) = {theta > 0 : sup_n ||theta (9/8)^n|| <= c}
  lies in [36/145, 496309/10^6], with closed-set Hausdorff dimension
  dim_H >= 0.837483894236... > 5/6 at 496309/10^6 (and strict-supremum
  dim_H > 5/6 at 496310/10^6).
  Open card L9960 (emptiness of positive integer followers) and a fixed
  centered margin c_* > B_D remain open.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L9971]
created: 2026-12-08T14:46:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_proof|_proof]]: Complete proof of L13722: zero-import sub-0.32 counting record via
shared-ratio peeling, beta-integral Pade forms, Newman Tauberian
theta(x) ~ x, and 38-box cover; L = 6 folded-superdigit tapered
record via Schlickewei (1977); sharp taper limit and >= 2775/10000
architecture barrier; exact physical additive energy E_k(l) =
(2^k + 2)^l and projection floor > 11/40; zero-import Hankel
determinant power-law centered exceedance > B_D + eps n^(-C_*); and
six-step grouped uncountability bracket [36/145, 496309/10^6].

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence/_index|evidence/]]: Exact rational, int64-exact, and 110-dps mpmath interval verification
for L13722: full 38-box / 4096-cell Pade cover and Hermite majorant
(< 0.31984), full L = 6 degree-48 folded-superdigit convolution and
five folded norm bounds (< 0.277809), full dyadic subdivision for the
> 2775/10000 architecture barrier, exact additive energy E_k(l) =
(2^k + 2)^l and sigma(1) > 11/40, certified tail-bounded P(8/9),
Hankel divisibility, 4096-bit word W, 36/145 split check, and full
2-period 8^5-step band discrepancy scan for dim_H > 5/6.

***

**Delivers the unconditional zero-import sub-`0.32` counting record
`N(X) << X^(31984/100000)` for `{110, 101}^infty` (`L9960`), pushes the
folded-superdigit tapered record to `N(X) << X^(277809/10^6)` while
proving an architecture floor `> 2775/10000`, determines the exact
physical additive energy `E_k(l) = (2^k + 2)^l`, proves zero-import
power-law centered exceedance `||theta (9/8)^n|| > B_D + eps n^(-C_*)`
(`C_* < 1/11`), and tightens the uncountability bracket to
`[36/145, 496309/10^6]` with `dim_H > 5/6`.**

## Statement

Let `N(X)` count positive integers `x <= X` whose forward shortcut
parity word lies in `{110, 101}^infty`, and set `lambda = 9/8`,
`r = 8/9`, `P(r) = prod_(j >= 0) (1 - r^(2^j)) = 0.004427485744...`,
and `B_D = (9 - P(r)) / 144 = 0.062469253571...`.

- **(a) Zero-import sub-`0.32` record.** Wholly zero-import,
  `N(X) << X^(31984/100000)`.
- **(b) Six-digit folded-superdigit tapered record and architecture
  barrier.** Using published Schlickewei (1977) with `L = 6` folded
  superdigits and four tapered terminal chunks,
  `N(X) << X^(277809/10^6)`. Wholly zero-import, the uniform-`q` taper
  ceiling for `q > 1` and `k > 0` is `n/k <= (ell^q - 1)/(ell^q - ell)`
  (`ell = log_8 9`), and across any number of ordinary middle blocks,
  one tapered terminal block, any finite `L >= 1`, and any finite
  nonnegative trigonometric majorants, the disjoint
  folded-majorant/Holder exponent is strictly greater than `2775/10000`.
- **(c) Exact physical additive energy and projection floor.** Wholly
  zero-import, both modular (`mod 8^l`) and integer `k`-th additive
  energies of `{U(s) : s in {0, 1}^l}` equal `E_k(l) = (2^k + 2)^l`
  for all real `k >= 1`, the real-order two-group projection floor is
  `sigma(c) = p_c / (3 (2 - c))` (`sigma(1) = 0.276488... > 11/40`,
  `sigma(ell) = 0.284880...`), and
  `E_(h mod 8^D) |hat(mu)(q h)| >= (cot(pi/16)/8)^D > (5/8)^D`.
- **(d) Power-law centered exceedance and uncountability bracket.**
  Wholly zero-import, with `C_* = 3 log(9/8) / (2 log(64/9)) = 0.090063868375... < 1/11`,
  `c = 1 / (400 lambda^2)`, and
  `eps = (P(r)/300)(c/2)^(C_*) = 0.000007913314...`, every real
  `theta > 0` satisfies `||theta (9/8)^n|| > B_D + eps n^(-C_*)`
  infinitely often. An explicit computable tape obeying `l <= j/20 + 2 K`
  has excess `O((8/9)^(n/8192))`, paired with the converse
  `beta <= 6 / (A - 2)`. The uncountability radius of `E(c)` lies in
  `[36/145, 496309/10^6]` with `dim_H >= 0.837483894236... > 5/6` at
  `496309/10^6` (and strict-supremum `dim_H > 5/6` at `496310/10^6`).

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) eliminates an entire `3 m`-wide bad interval of middle
blocks without any Subspace Theorem by combining shared-ratio peeling,
explicit beta-integral Pade approximants to `(1 - z)^T`, a 38-box
dyadic cover of `[0, 1]^2`, and a self-contained Newman Tauberian
proof of `theta(x) ~ x`, breaking below `0.32` to `0.31984`.

Clause (b) pushes the Subspace-Theorem folded-superdigit method to
`L = 6` (`int64`-exact via channel-norm bounds) and unequal terminal
weights to hit `0.277809`, while simultaneously proving that the
disjoint tapered-terminal folded-majorant/Holder architecture hits an
intrinsic wall above `0.2775` (within `0.00031` of the achieved record).

Clause (c) computes the exact physical additive energy `(2^k + 2)^l`
and shows that real-order two-group projection models cannot beat
`11/40 = 0.275` even under grid pricing `c = 1`.

Clause (d) proves power-law exceedance above the Dubickas/Thue-Morse
threshold `B_D` with exponent `C_* < 1/11` via an integer Hankel
determinant obstruction (`D_M^(d-1) | Delta_d` versus bottom-to-top
Hadamard elimination, lifting the explicit coefficient by
`5.269650469093...`x), maps the exact symbolic repeat barrier, and
tightens the uncountability bracket to `[36/145, 496309/10^6]`.

## What it does not give

- **No full resolution of `L9960`.** Proving `N(X) = O(1)` (or empty
  positive integer set) remains open.
- **No exponent below `0.2775` inside the tapered folded-majorant
  framework.** Clause (b)(ii) proves this architecture cannot cross
  `2775/10000`.
- **No fixed positive centered margin `c_* > B_D`.** The Hankel proof
  requires block length `M` growing with `n`.

## What was on file and what is new

[[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971]]
excluded repeated and complementary macro blocks (including Thue–Morse),
while
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
records the open three-step binary macro exclusion. This card delivers
the sub-`0.32` zero-import count `0.31984`, the `0.277809` six-digit
tapered count paired with its `0.2775` architecture barrier, the exact
physical additive energy `(2^k + 2)^l`, power-law centered exceedance
above `B_D` (`C_* < 1/11`), and the `[36/145, 496309/10^6]` bracket.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/models_computation/burst_compression/_index|The burst_compression chapter frames exclusions and counting bounds for three-step macro languages]].

**Dependency roles.**

- [[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971]]
  supplies the base macro-language conventions and positive-source
  recurrence setting.
- **Explicit journal-only disclosure (Clause (b)(i)):** The `0.277809`
  tapered-terminal separation invokes published **Schlickewei (1977,
  *Arch. Math.* 29, 267–270)** (*The $p$-adic Thue–Siegel–Roth–Schmidt
  theorem*), which has no local `library/` card yet (subsumed by the
  claims-checked quantitative finite-place Subspace Theorem in
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse-Schlickewei (2002)]]).
- Clauses (a), (b)(ii), (c), and (d) are wholly zero-import elementary.

**Comparison-only references.**
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
is cited as the open target language only.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence/main.py
```

Both default (full certificate replay, ~6 seconds) and `--quick` runs
complete under ten seconds.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Break past the `0.2775` disjoint tapered-terminal architecture
      barrier by coupling blocks across projections

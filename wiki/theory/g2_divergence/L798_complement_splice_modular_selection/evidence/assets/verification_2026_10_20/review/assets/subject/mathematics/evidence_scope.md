# Finite evidence scope

[cut]

The driver uses exact integers in every verdict. It checks all flip
choices through the first three eligible stages, further deterministic
choices on longer prefixes, the full unshifted kernel equations at every
completed selected window, both endpoint mutations and the wrong sign,
the copied-tail geometry, and the placement predicates on finite prefixes.
The proof, not those finite checks, establishes the infinite statement.


[cut]

**Evidence.** `evidence/resolve_battery.py` section B: for 14 words (the two
Thue–Morse codes, paperfolding, three periodic controls, eight seeded-PRNG
words) the seed is computed three independent ways — parity-vector inversion
on honest integers (knowing nothing of deposits), the I.1 ledger from the
code, and the closed form from `ξ` alone — and agrees mod `2^k`,
`k ∈ {96, 288, 576}`; likewise at `(D,m) ∈ {(3,1),(2,2),(4,3)}` mod `2^240`.
Exact rational controls: `ν(μ(0^∞)) = −287/115`, `ν(μ(1^∞)) = −251/115`,
`ε ≡ 0` (not pair-balanced) gives `−5`, and the `3x−1` twin's zero code gives
`+5` by the twin parity inversion. Mutations rejected: pair-balance broken
(doubling instead of complementing) and wrong `α` each break the identity.
Section C: the injectivity valuation `2 + 7n_0` at `n_0 ∈ {0,3,17}` and on a
dense-disagreement pair.


[cut]

`sum_modulus_selection.py`, under the steady-drift lead's `evidence/` and
pinned in its `main.py`, is stdlib-only and exact (integers and Fractions;
about two minutes). It checks: SM0 for every admissible `z` below `10^5`;
the congruence `N_Q = 128^(2r) Q(1) (mod 115)`, the parity of `Q(1)`, and
the 2-adic order `v_2(N_Q F_2 - N_P) >= 7(3r+1)` against the true value
`F_2 mod 2^575` on the full integer kernel bases of five source families
(PB4's `xi*`, Thue-Morse, a fixed seeded pseudorandom prefix, Fibonacci,
paperfolding) at `r = 1..24` (1620 vectors); failure of the forced relation
for every admissible `z` below 4000 on the 1020 basis vectors with `115 !|
Q(1)`; Lemma J on the same families over `F_5` and `F_23` at all 268 jump
levels `r* <= 40` (full rank, all-ones outside the row space, integer
witness), the implication of Lemma J1 at all 400 levels, and the
exhaustive `r <= 4` census (2, 6, 22, 66 trapped windows of 8, 64, 512,
4096; each has a low-complexity truncation; none is trapped modulo 115
without being trapped over `Q`); LLL-reduced spanning certificates at `r =
4, 8, 16, 24` with heights `1` to `5` and the resulting (SE) bounds (about
`2^10`, `2^28`, `2^67`, `2^106`), required to exceed `10^6` from `r = 16`
on; and controls: `all_plus` trapped at every level with the exact rational
forcing identity `243 N_Q = 115 N_P` satisfied, `alternating` untrapped,
modulus 113 breaking the congruence, and a corrupted kernel vector breaking
the order check; and the three end-defect skew witnesses of section 6
(`r = 9, 12, 16`, fixed seeds): full rank, untrapped, the `r` height-one
shifts in the kernel, the `q_0 = 0` sublattice of rank `r`, and
`lambda_(r+1) >= g_0 = 27, 234, 6208` with `g_0` dividing
`|det circ(pi)| / 2^(r-1)`; and four interior-defect windows (`r = 14, 18`,
defect at position `floor(3r/2)`, fixed seeds): full, untrapped, with an
LLL basis of height at most `2`, so `lambda_(r+1) <= 2`. CM's minor spanning
sets are checked on the twenty inputs at `r=4,8,16,24`, including exact
determinant divisibility, kernel membership, rank and Hadamard's bound.
The three SH comparisons use integer powers and integer square roots.
EF28's displayed integer certificate, inverse-column denominator, and
full, untrapped reduction modulo 5 are checked exactly. [cut]


[cut]

The jump-level height table of section 10 is checked by this page's own
driver (python-flint proposes the reduced bases, exact integer arithmetic
certifies them; a few seconds). Its retained input
`evidence/assets/jump_height_table.json` contains the exact source prefixes
and one modular witness with its height at every row. The driver recomputes
the complete level list and spanning bounds, checks every saved witness,
and rejects a mutated witness:


[cut]

These are finite checks of the algebra and of the lemma's predictions. The
proofs are the text above; no finite run establishes the conditional
theorem's hypothesis or any unbounded exclusion.


[cut]

**The jump-level height table.** `evidence/main.py` beside this page
certifies, at all 268 reference jump levels `r* <= 40` of the five source
families of section 9 (over `F_5` and `F_23`), a basis of `Lambda_r`
proposed by LLL and checked exactly (kernel membership, rank `r + 1`, equal
Gram determinant). The largest spanning height is 8 (Thue–Morse), so
`lambda_(r+1)(Lambda_r) <= 8` at every one of these levels; the least modular
witness found among reduced rows and their pairwise sums has height at most
6. On the pseudorandom family, at `r = 20, 30, 36` and `40`, the least-height
reduced rows with `115` not dividing `Q(1)` have height at most 2 and at
least 16 nonzero coefficients; on Thue–Morse a reduced row is an
anti-agreement run `1 + z^k`. At the three end-defect controls and at
EF28 the certified basis has height exactly `g_0`, so there
`lambda_(r+1)(Lambda_r) = g_0` (27, 234, 6208 and 13306782); the four
interior-defect controls have spanning height 1. Completing EF28 by the
Thue–Morse tail `a_n = (-1)^popcount(n-85)` (`n >= 85`), outside the 268
rows, makes `r = 28` no `F_5` jump level, and the jump levels `r = 23, ..., 27`
inherit certified heights 25, 57, 249, 2435 and 3584407, all far below
`2^(5r)`. All 43 jump rows of this declared completion are retained beside
the 268 reference rows. The driver also preserves the 400 Lemma J1
implications, the full/untrapped defect checks, and EF28's primitive
inverse-column and folded-kernel identities, including its exact-SP norm
comparison. The table decides nothing infinite: an LLL height is an upper bound
on `lambda_(r+1)`, and no row bears on the asymptotic law.


[cut]

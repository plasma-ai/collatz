---
name: theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction
desc: |
  Couples L13583 (beta_0 = 9273/10000) with L13595 to upgrade L976's
  tame-set finiteness to the quantitative power-saving count
  #T_(r,W)(n) = O_(n,r)(2^(0.9273 W)), proves the excess floor
  max_(k <= N) E(k) >= (10000/9273) log_2 N - O_n(1) = 1.0783996... log_2 N
  and L528 <=> PF-H2-minus(9273/10000), and establishes a zero-import
  greedy adaptive word w^(beta) for every beta in (0, 1) satisfying NT,
  H2_1, and sum 2^(-beta H(t)) < infinity.
tags: []
sources: []
id: L13626
statement: |
  Let T(x) = (3x + 1)/2 for odd x >= 1 and T(x) = x/2 for even x >= 2
  be the shortcut Collatz map, and put beta_0 = 9273/10000. For n >= 1,
  write x_k = T^k(n), O_r(N) = #{t : r <= t < r + N, x_t odd},
  O(k) = O_0(k), E(k) = O(k) log_2 3 - k, and tame sets
  T_(r,W)(n) = {N >= 1 : O_r(N) log_2 3 - N <= W}. Predicates Div,
  H2_V, NT, and L528 are as in L13595.
  (a) QUANTITATIVE POWER-SAVING TAME-SET COUNT: on every divergent
  positive T-orbit n >= 1, there is a constant C_n > 0 (not effective)
  such that for every r >= 0 and every real W,
  #T_(r,W)(n) <= C_n 2^(beta_0 (W - r + O(r) log_2 3)) = O_(n,r)(2^(0.9273 W)).
  (b) SHARPENED EXCESS FLOOR AND PF-H2-MINUS(9273/10000) EQUIVALENCE: on
  every divergent positive T-orbit n >= 1, sum_(k >= 0) 2^(-s E(k)) < infinity
  for all s > beta_0, and
  max_(0 <= k <= N) E(k) >= (1/beta_0) log_2 N - O_n(1) =
  (10000/9273) log_2 N - O_n(1) = 1.0783996... log_2 N - O_n(1).
  Moreover, L528 is equivalent to PF-H2-minus(9273/10000): no n >= 1 and
  V >= 0 satisfy Div(n) and H2_V(n) and NT(n) and
  (forall s > 9273/10000, sum_(k >= 0) x_k^(-s) < infinity).
  (c) ZERO-IMPORT ADAPTIVE-WORD OBSTRUCTION: for every real beta in
  (0, 1), the explicit greedy (d, g)-word w^(beta) with g_j = 1 and
  d_j in {1, 2} defined by d_j = 2 if R_j <= (2/beta) log_2(j + 2) and
  d_j = 1 otherwise (where R_j = sum_(i < j) (d_i log_2 3 - (d_i + 1)))
  satisfies simultaneously: (i) NT(w^(beta)), with bit-level excess
  H(t) > (2/beta) log_2(j + 2) - 1 for all large j; (ii) H2_1(w^(beta)),
  with every anchor present-dominated of depth in {1, 2} and clearance
  <= 4, and depth 1 occurring infinitely often; and
  (iii) sum_(t >= 0) 2^(-beta H(t)) < infinity. Hence no occupation
  exponent beta in (0, 1) alone (nor any ledger-only consequence of
  sum x_k^(-beta) < infinity) can close PF-H2-minus without non-ledger
  arithmetic.
  Clauses (a) and (b) use L13583 and L13595 (inheriting L13583's
  non-effective constant). Clause (c) is completely self-contained.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13583, L13595]
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_proof|_proof]]: Proof of L13626: exact step-product coupling of L13583 with L13595
base-invariance for #T_(r,W)(n) = O(2^(0.9273 W)), excess floor
10000/9273 log_2 N and L528 <=> PF-H2-minus(9273/10000), and zero-import
inductive strip proof for the greedy adaptive word w^(beta).

[[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/evidence/_index|evidence/]]: Certified 256-bit flint.arb verification for L13626: 10000/9273 =
1.0783996... excess slope and full simulation of the greedy adaptive
word w^(beta) for beta in {9273/10000, 1/2, 1/5} verifying invariants,
bit-level H(t), pd clearance <= 4, infinite d_j = 1, and convergent tail
sum.

***

**Couples `L13583` (`beta_0 = 9273/10000`) with `L13595` to upgrade
tame-set finiteness to the quantitative power-saving count
`#T_(r,W)(n) = O_(n,r)(2^(0.9273 W))`, proves the excess floor
`max_(k <= N) E(k) >= (10000/9273) log_2 N - O_n(1)` and
`L528 <=> PF-H2-minus(9273/10000)`, and constructs an explicit
zero-import greedy adaptive word `w^(beta)` showing that no occupation
exponent `beta in (0, 1)` alone can close `PF-H2-minus`.**

## Statement

Put `beta_0 = 9273/10000` and `E(k) = O(k) log_2 3 - k`, with tame sets
`T_(r,W)(n) = {N >= 1 : O_r(N) log_2 3 - N <= W}` and predicates `Div`,
`H2_V`, `NT`, `L528` as in
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]].

- **(a) Quantitative power-saving tame-set count.** On every divergent
  positive `T`-orbit `n >= 1`, there is a constant `C_n > 0` (not
  effective) such that for every `r >= 0` and `W in R`,
  `#T_(r,W)(n) <= C_n 2^(beta_0 (W - r + O(r) log_2 3)) = O_(n,r)(2^(0.9273 W))`.
- **(b) Sharpened excess floor and `PF-H2-minus(9273/10000)`.** On every
  divergent positive `T`-orbit `n >= 1`, `sum_(k >= 0) 2^(-s E(k)) < infinity`
  for all `s > beta_0`, and
  `max_(0 <= k <= N) E(k) >= (10000/9273) log_2 N - O_n(1) = 1.0783996... log_2 N - O_n(1)`.
  Moreover, `L528` is equivalent to `PF-H2-minus(9273/10000)`: no
  `n >= 1, V >= 0` satisfy `Div(n) and H2_V(n) and NT(n) and (forall s > 9273/10000, sum x_k^(-s) < infinity)`.
- **(c) Zero-import adaptive-word obstruction.** For every real
  `beta in (0, 1)`, the explicit greedy `(d, g)`-word `w^(beta)` with
  `g_j = 1` and `d_j in {1, 2}` (`d_j = 2` if `R_j <= (2/beta) log_2(j + 2)`,
  else `d_j = 1`) satisfies `NT(w^(beta))`, `H2_1(w^(beta))` (every
  anchor pd of depth in `{1, 2}`, clearance `<= 4`, infinite `d_j = 1`),
  and `sum_(t >= 0) 2^(-beta H(t)) < infinity`.

The complete proof is on [the proof page](_proof.md).

## What it says

Clauses (a) and (b) feed the unconditional occupation exponent
`beta_0 = 9273/10000` of
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
into the face-freeze framework of
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]]:
tame sets `T_(r,W)(n)` are not merely finite (as under `L976` / `L683`),
they grow at most as `O(2^(0.9273 W))`; the running log-excess `E(k)`
must reach `(10000/9273) log_2 N - O_n(1) = 1.0783996... log_2 N - O_n(1)`
(strictly above `L683`'s `1.000 log_2 N`); and `L528` reduces to
`PF-H2-minus(9273/10000)` without even invoking `L683`.

Clause (c) proves the exact structural complement: even if an improved
occupation exponent `beta` were pushed arbitrarily close to `0`, the
explicit greedy binary word `w^(beta)` with `d_j in {1, 2}` and `g_j = 1`
still passes `NT`, `H2_1`, and `sum 2^(-beta H(t)) < infinity`
simultaneously. Therefore, closing `PF-H2-minus` and `L528` cannot come
from occupation-exponent improvements or ledger inequalities alone; it
must use genuine integer arithmetic beyond the parity-word ledger.

## What it does not give

- **No settlement of `L528` or `PF-H2-minus`.** Clause (b) sharpens the
  conditions any counterexample must obey, while clause (c) proves that
  ledger-only consequences of those conditions are satisfied by concrete
  parity words.
- **Non-effective constants in clauses (a)–(b).** Both inherit
  `L13583`'s non-effective occupation constant `C`.

## What was on file and what is new

[[theory/spine_potential/L976_floor_no_cofinal_tameness/_index|L976]]
and
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]]
established finiteness of `T_(r,W)(n)` and `L528 <=> PF-H2-minus` under
`L683` (`FLOOR`). This card supplies a quantitative `O(2^(0.9273 W))`
count, pushes the excess slope from `1` to `10000/9273 = 1.0783996...`,
establishes `L528 <=> PF-H2-minus(9273/10000)` from `L13583` + `L13595`
(without `L683`), and proves the exact `beta in (0, 1)` adaptive-word
obstruction.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/spine_potential/_index|The spine_potential chapter frames face-freeze reductions of L528, tame-set counts, and parity-word obstructions]].

**Dependency roles.**

- [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 (tier 0), clauses (b) and (d), supplies the unconditional occupation bound `A(V) <= C V^(9273/10000)` and reciprocal-sum convergence for `s > 9273/10000`]],
  used in clauses (a) and (b).
- [[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595 (tier 0), clauses (a) and (b), supplies `Div and (F) => NT`, base-invariance of `T_(r,W)(n)`, and `L528` equivalences]],
  used in clauses (a) and (b). Clause (c) is self-contained.

**Comparison-only references.**
[[theory/spine_potential/L976_floor_no_cofinal_tameness/_index|L976]]
and
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
provide the earlier qualitative benchmark; no proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/evidence/main.py
```

Both default (`5000`+ blocks) and `--quick` (`1500`+ blocks) runs
complete in under three seconds in certified 256-bit `flint.arb`
arithmetic, verifying `10000/9273`, the strip constants `Delta_1, Delta_2`,
and the greedy adaptive word `w^(beta)` for `beta in {9273/10000, 1/2, 1/5}`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Combine `PF-H2-minus(9273/10000)` with non-ledger Diophantine or
      2-adic arithmetic to exclude `w^(beta)`-like parity words from
      integer orbits

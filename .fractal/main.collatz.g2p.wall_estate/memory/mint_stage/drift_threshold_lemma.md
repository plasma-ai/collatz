---
name: mint_stage/drift_threshold_lemma
desc: |
  CONVERGE 21.2 mint-grade candidate: the drift-threshold lemma (T1-T6) — the normalized companion drift eta_j is word-determined, every margin event needs |eta_j| > 1, the word envelope zeta_j, gap-0 words event-free by theorem, the Case A/B split of the door obligation. Statement, proof, verification record, pricing. Body verbatim from tmp/converge/promote/; frontmatter added at staging.
created: 2026-07-30T01:57:04Z
updated: 2026-07-30T02:02:54Z
---

21.2

# mint_stage/drift_threshold_lemma

**Tier 0 throughout** (author-recorded; this pass earns no tier, and this leaf
holds no mint ids). Mint-grade: the statement below is new theorem content, so
per the node's fences it radios to the parent (`--node=main.collatz.g2p`) with
this artifact staged, rather than minting an id here.

- **Proposed tracked home (statement + proof):** a new claim row on the wall
  ladder beside L247, home
  `math/wall/wallb/d2_d3/L247_shallow_chain_kill/` — the natural page is a new
  `L<mint>_drift_threshold/` directory under that claim's own lane, since the
  object (the companion drift of a `4^l`-bumped head against the deep/shallow
  cut) is L247's own and is consumed only by its `margin_events` door.
- **Proposed tracked home (door edit):** the sharpened obligation and the
  two-case split go on the door page
  `.../L247_shallow_chain_kill/doors/margin_events/_index.md` under
  `math/wall/wallb/d2_d3` (see `door_edit_margin_events.md` beside this file).
- **Runnable check:** `promote/evidence/main.py` in this directory — proposed
  home `evidence/main.py` under the new claim. Self-contained (no imports from
  scratch, no input files); exits 0 after printing its coverage.

## Statement

Let `h` be a legal odd head with `h` a unit mod 3, let `l >= 1` be a bump
level, and let `x_j` be the backward odd itinerary of `h` under the steered
backstep `3 x_{j+1} = 2^(a_j+1) x_j - 1`, where `a_j` is the least `a >= 0`
with `x_j 2^a` congruent to 2 or 8 mod 9. Let `y_j` be the same itinerary
started from `h * 4^l`. Put

    beta_j = bitlen(x_j),   B_j = 3 * 2^(beta_j - 2),   m_j = x_j - B_j,
    e_j = bitlen(y_j) - bitlen(x_j),   eta_j = (y_j - 2^(e_j) x_j) / 2^(e_j).

Then, with `deep` meaning `m <= 0` (the doubling-invariant cut) and a *margin
event at epoch j* meaning `deep(x_j) != deep(y_j)`:

1. **(drift law)** `eta_0 = 0` and
   `eta_{j+1} = (2^(a_j+1) eta_j + 1 - 2^(-e_{j+1})) / 3`. In particular
   `eta_j` is a function of the gap word `a_0..a_{j-1}` and the bit-length
   differences `e_1..e_j` alone — the head does not appear.
2. **(companion margin)** `m(y_j) = 2^(e_j) (m_j + eta_j)`, exactly.
3. **(exact event criterion)** A margin event occurs at epoch `j` if and only
   if `-eta_j < m_j <= 0` (when `eta_j > 0`) or `0 < m_j <= -eta_j` (when
   `eta_j < 0`).
4. **(drift threshold)** `m_j` is a unit mod 3, hence `|m_j| >= 1`; therefore a
   margin event at epoch `j` requires `|eta_j| > 1`.
5. **(word envelope)** `eta_j < zeta_j` where
   `zeta_j = sum_{k=0}^{j-1} 2^(k + G_k) / 3^(k+1)` and
   `G_k = a_{j-k} + ... + a_{j-1}`. `zeta_j` depends on the gap word alone.
   Consequently a margin event at epoch `j` requires `zeta_j > 1`.
6. **(gap-0 words are event-free)** If `a_i = 0` for every `i < j` then
   `zeta_j = 1 - (2/3)^j < 1`, so no margin event occurs at any epoch `<= j`,
   at any head, for any bump level. More generally, if `eta_j < 1` then
   `eta_{j+1} < (2^(a_j+1) + 1)/3`, which is at most 1 exactly when
   `a_j = 0`: the drift can cross the event threshold only at an epoch whose
   steering gap is at least 1.

Sign consequence, stated with its hypothesis (the unconditional form is
refuted): if `e_i >= 1` for every `i <= j` then `eta_j > 0` for `j >= 1`, so by
(3) every margin event at such an epoch has base deep and companion shallow.

## Proof

**(1)** Both itineraries satisfy the backstep exactly:
`3 x_{j+1} = 2^(a_j+1) x_j - 1` and `3 y_{j+1} = 2^(b_j+1) y_j - 1`, where
`b_j` is the companion's gap. Write `y_j = 2^(e_j) x_j + delta_j`. Then

    3 y_{j+1} = 2^(b_j+1+e_j) x_j + 2^(b_j+1) delta_j - 1,
    3 * 2^(e_j + b_j - a_j) x_{j+1} = 2^(b_j+1+e_j) x_j - 2^(e_j+b_j-a_j),

so with `e_{j+1} := e_j + b_j - a_j` (which is `bitlen(y_{j+1}) -
bitlen(x_{j+1})`, since `beta_{i+1} = beta_i + a_i - drop_i` on both sides and
the drops agree while the branches agree),

    3 delta_{j+1} = 2^(b_j+1) delta_j + 2^(e_{j+1}) - 1.

Dividing by `3 * 2^(e_{j+1})` and using `2^(b_j+1+e_j) = 2^(e_{j+1}+a_j+1)`
gives the stated recurrence. `delta_0 = 0` because `y_0 = 2^(2l) x_0` exactly.

**(2)** `3 * 2^(bitlen(y_j)-2) = 2^(e_j) * 3 * 2^(beta_j-2) = 2^(e_j) B_j`, so
`m(y_j) = y_j - 2^(e_j) B_j = 2^(e_j)(x_j - B_j) + delta_j
= 2^(e_j)(m_j + eta_j)`.

**(3)** By the cut, `deep(x_j)` iff `m_j <= 0` and `deep(y_j)` iff
`m(y_j) <= 0`, which by (2) is `m_j + eta_j <= 0`. Exactly one of the two holds
iff `m_j` lies strictly between `-eta_j` and 0 on the appropriate side, which is
the stated interval condition.

**(4)** `B_j` is divisible by 3 and `x_j` is a unit mod 3 (the backstep's
steering is chosen precisely so that `(2 x_j 2^{a_j} - 1)/3` is again a unit mod
3), so `m_j` is a unit mod 3 and in particular nonzero. By (3) an event forces
`|m_j| < |eta_j|`, hence `|eta_j| > 1`.

**(5)** `1 - 2^(-e) < 1` for every integer `e`, so (1) gives
`eta_{j+1} < (2^(a_j+1) eta_j + 1)/3`. Define `zeta_0 = 0`,
`zeta_{j+1} = (2^(a_j+1) zeta_j + 1)/3`; then `eta_j < zeta_j` for `j >= 1` by
induction. Unrolling, `zeta_j = sum_{k=0}^{j-1} 2^(A_j - A_{j-k})/3^(k+1)` with
`A_j = sum_{i<j}(a_i+1)`, and `A_j - A_{j-k} = k + G_k`, giving the closed
form. Combining with (4) gives `zeta_j > 1`.

**(6)** With every `a_i = 0`, `G_k = 0` and
`zeta_j = sum_{k=0}^{j-1}(2/3)^(k+1) = 1 - (2/3)^j < 1`; apply (4). For the
crossing statement, `eta_j < 1` and (1) give
`eta_{j+1} < (2^(a_j+1) + 1)/3`, and `(2^(a+1)+1)/3 <= 1` iff `2^(a+1) <= 2`
iff `a = 0`.

## Verification performed

    python3 evidence/main.py
    DRIFT-THRESHOLD LEMMA CHECK PASSED
    T1/T2 events of record (head, l, epoch, eta): [(137, 2, 6, '561/512'),
      (11072, 2, 10, '16689/16384'), (896807, 2, 14, '263105/262144')]
    T1-T3 asserted on 5459 unit heads through 13 bits, both bump levels,
      window 3*bitlen; events fired: 243
    T4 gap-0 words: zeta_j = 1-(2/3)^j < 1 for j = 1..40
    T4 crossing sups by gap: {0: '1', 1: '5/3', 2: '3', 3: '17/3'}

Exit code 0. Statements (1)-(5) are asserted at *every* epoch of every trace,
and 243 genuine margin events were exercised, each satisfying `|eta| > 1` and
`|m| < |eta|` and `eta < zeta`. All arithmetic is exact
(`int` / `fractions.Fraction`).

## Wall-custody pricing

The instrument prices the wall separators as the custody fence requires.
L260 (tier 2, schedule rigidity) and L261 (tier 2, the certified CF ladder) are
the terrain the *previous* route needed and this one does not: statements
(1)-(6) consume no continued-fraction data and no irrationality measure, so
L328 (tier 1) is not consumed at all. That is the substantive content of the
Case-A reduction below — it removes the branch that required a sharper measure.
L321 (tier 1, the twin-strip separator) prices the sign consumption: the `+1`
of `3n+1` enters (1) as the `+1` in the numerator of the drift recurrence, and
on the `3n-1` twin that term becomes `-1`, changing `eta`'s fixed point from
`+1` to `-1` and inverting statement (6) — so the lemma is sign-consuming, not
sign-blind. L34 (tier 1, the constant-stride ghost) has no state satisfying the
steered `+1` backstep relation, so the ghost has no `eta` at all; the lemma
therefore consumes exact `2`/`3` backstep arithmetic that the ghost lacks. No
divergence-only conclusion is drawn: this is a chain-existence statement inside
L247's F-a fence.

## Consequence for the door (staged separately)

By (3), (4) and (5), any margin event splits into:

* **Case A — gap-poor word (`zeta_j < 2`).** Then `|m_j| = 1` is forced, and
  `eta_j > 0` gives `m_j = -1`, i.e. `x_j = 3*2^(beta_j-2) - 1` exactly.
  Substituted into the door's event-center identity
  `2^(A_j) x_0 - (c_j + 3^j B_j) = 3^j m_j`, the head satisfies the exact
  divisibility `2^(A_j) | c_j + 3^j (3*2^(beta_j-2) - 1)`, with `A_j` and
  `c_j` word-determined and the quotient required to reproduce the assumed
  gap word. This is an exact 2-adic consistency check per `(word, beta_j)`, not
  an approximation problem.
* **Case B — gap-rich word (`zeta_j >= 2`).** The gap tail must carry excess:
  `sum_k (2/3)^(k+1) 2^(G_k) >= 2` where the gap-free value of that sum is
  below 1. This is a condition on the same object L260/L261 price.

Case A is a genuine reduction (archimedean approximation to exact
divisibility). Case B is at present a restatement whose tractability is not
established, so the split is filed as a **case decomposition** with only Case A
called a reduction.

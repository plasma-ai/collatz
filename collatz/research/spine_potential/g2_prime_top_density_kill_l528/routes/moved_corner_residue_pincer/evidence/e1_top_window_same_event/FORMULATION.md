---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e1_top_window_same_event/FORMULATION
title: The repaired same-event statement — formulation
desc: |
  Formulation of the repaired same-event leg: the five-way
  equivalence tying A1's top-window boundary R_j = q_j - 1 to the
  exact wrap Gamma_j + 2^{-rho_j} in Z_{>0}, the lattice lemma
  making the strict tied event impossible at every prefix, and the
  one-block countermodel (d,g) = (2,1) refuting the bare-existential
  sentence. Candidate proofs, tier 0; exact integer/Fraction
  arithmetic.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# The repaired same-event statement — formulation

***

Exact integer / `Fraction` arithmetic; no floating point in any
decision path.

## Claim under test (derived from A1 alone)

At every prefix `j`, with `q_j = 3^{D_j}`, `M_j = 2^{N_j}`,
`R_j = rep_{q_j}(c_j 2^{-N_j})`, the following are equivalent:

1. `R_j = q_j - 1` (A1's top-window boundary);
2. `3^{D_j} | c_j + 2^{N_j}`;
3. `g_j := Gamma_j + 2^{-rho_j} = (c_j + 2^{N_j})/3^{D_j} ∈ Z_{>0}`;
4. `|Gamma_j - g_j| = 2^{-rho_j}` exactly;
5. `n_min(j) = 2^{N_j} - g_j`.

And for the cylinder-tied integer `g_top = M_j - n_min(j)` the STRICT
event `|Gamma_j - g_top| < 2^{-rho_j}` is impossible at every prefix
(`(g_top - Gamma_j)/2^{-rho_j} = q_j - R_j >= 1` by A1). The earlier
bare-existential sentence (`|Gamma_j - g| < 2^{-rho_j}` for an
arbitrary `g ∈ Z_{>0}`) is refuted by the exact one-block countermodel
`(d,g) = (2,1)`.

Proofs (candidate, tier 0). Lattice lemma:
`(g_top - Gamma_j)/2^{-rho_j} = ((M_j - n_min(j))q_j - c_j)/M_j =
(M_j q_j - R_j M_j)/M_j = q_j - R_j ∈ {1, ..., q_j - 1}` using only A1
and `1 <= R_j <= q_j - 1`. Equivalence: (1)⇔(2) from
`R_j ≡ c_j M_j^{-1} (mod q_j)` (so `R_j = q_j - 1` iff
`c_j ≡ -M_j (mod q_j)`); (2)⇔(3) is the definition of `g_j`;
(3)⇒(4)(5): with `R_j = q_j - 1`, A1 gives
`n_min(j) = ((q_j - 1)M_j - c_j)/q_j = M_j - g_j`, and
`g_j - Gamma_j = 2^{-rho_j}` by construction; the lattice lemma gives
the converse (integral `g_j` forces `g_top = g_j` and
`q_j - R_j = 1`). Countermodel: `(d,g) = (2,1)` has
`(q, M, c, R, n_min) = (9, 8, 5, 4, 3)`; A1 exact (`4·8 = 9·3 + 5`),
no reading of the top boundary holds (`R = 4 ≠ 8`), yet
`|5/9 - 1| = 4/9 < 8/9` fires with the unrelated `g = 1`. Note
`c_j + 2^{N_j}` is precisely (U+)'s constant term, so the top-window
boundary is exactly where (U+)'s constant is divisible by the
conductor — why this is the RATE/SIGN-RIG meeting point.

`same_event_census.py` checks the equivalence and the strict-event
impossibility on 7,380 + 4,368 + 1,884 prefixes over three alphabets
(`1<=d,g<=3` len<=4; `1<=d,g<=4` len<=3; `1<=d<=6, g<=2` len<=3),
printing the witnesses (`(1,2)` with `g = 3`; `(1,4)` with `g = 11`;
`(1,1),(1,4)` with `g = 15`). Mutation control: replacing the tied
`g = Gamma + 2^{-rho}` by the bare `Gamma` must break the equivalence
on the first witness (`Gamma_j` is never an integer — `3 ∤ c_j`).

## The rigidity corollary

`gamma_rigidity.py`: on a corner word (NT + convergent ledger) the
top-window boundary recurs infinitely often only if
`Gamma_inf ∈ Z_{>0}` — an integer sequence with a limit is eventually
constant. Calibrated on four separator words (`CA`-, `CB`-,
`CACB`-periodic, the doubled 152-bit minimizer code): zero top-window
events at any prefix; `Gamma_inf` at distance `0.17`–`0.45` from the
nearest integer.

Re-run (both exit 0 = green, seconds):

```sh
python3 same_event_census.py
python3 gamma_rigidity.py
```

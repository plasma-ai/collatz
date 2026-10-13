---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes
desc: |
  Open claim (candidate proof awaiting adversarial audit): at every
  convergent level satisfying L372's master condition Cond+(j), no
  rotation of the standard necklace with a SINGLE signed defect of ANY
  magnitude below an explicit linear bound has D_j dividing rho.
  Magnitude 1 is L372's area-1 shell theorem, reproved without its
  Regime W; magnitude 2 is the metric area-2 shell's single-seam
  component. Every mu >= 2 word is letter-invalid: formal-shell
  content, no cycle-exclusion consequence.
tags: []
sources: []
id: L587
statement: |
  Let alpha = log_2 3 with continued-fraction convergents p_j/q_j,
  D_j = 2^{p_j} - 3^{q_j}, and s_j the standard word at (q_j, p_j)
  (s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2}), with prefix
  heights E_0 = 0, E_s = e_0 + ... + e_{s-1}, E_{q_j} = p_j;
  rho(w) = SUM_{m<|w|} 3^{|w|-1-m} 2^{E_m}, read in Z[1/2] (D_j is
  odd; on the cut just after a global minimum of the cyclic height
  walk, and on every letter-valid word, this is ordinary integer
  divisibility, and it is rotation-invariant). The single-seam move
  of magnitude mu >= 1 at absolute cyclic seam s in {1..q_j}
  (s = q_j the wrap) sends (e_{s-1}, e_s) to
  (e_{s-1} + delta, e_s - delta), |delta| = mu, subscripts cyclic.
  CLAIM: write Q_j = log_3 q_{j+1}; at every convergent level j at
  which L372's master condition Cond+(j):
  q_j - q_{j-1} >= 3.2 Q_j + 12 holds (by L372 that is j = 5 and
  every j >= 7), for every rotation of s_j, every absolute seam s,
  both signs of delta, and every magnitude
  mu <= mu_max(j) := (q_j - q_{j-1} - 2 Q_j - 7)/(2 log_3 2), the
  moved formal word w satisfies D_j does not divide rho(w).
  Additionally, at the Cond+-failing levels j in {3, 4, 6} and
  mu = 2 only: the conclusion holds at j = 4 and j = 6 by
  exhaustive exact scan, and at j = 3 the formal statement is FALSE
  (exactly one canonical formal hit, letter-invalid), so only the
  letter-valid clause holds there, vacuously; mu >= 3 is not
  claimed at those three levels. Consequently no integer cycle of
  x -> (3x + c)/2^e, c = +-1, on either sign of the integers has a
  parity word in the single-seam shell at any such magnitude —
  vacuously for mu >= 2, where every moved word is letter-invalid
  (the letters of s_j are 1 and 2, so a +-mu move with mu >= 2
  drives a letter to <= 0); the mu = 1 case is L372 clause (i),
  reproved here without its Regime W. The sharp magnitude constant
  is not claimed. [map: exact (3x+c)/2^e steps]
status: open
depends_on: [L328, L372]
created: 2026-07-29T19:48:53Z
updated: 2026-10-07T20:13:46Z
---

# theory/g0_cycles/L587_single_seam_shell_all_magnitudes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_proof|_proof]]: Proof dossier for L587, the single-seam shell at every magnitude (candidate proof awaiting adversarial audit) -- consumes L372's (4)/(S)/(V)/theta facts and L328 at their ledger strength, takes no L576 input, and assigns itself no tier.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/_index|evidence/]]: Machine evidence for L587, multi-probe shape: an aggregating
main.py over cover/ (the all-magnitudes two-shift cover at
j = 5, 7, 8, plus the L372 imports and the two-step identity
from L372 alone) and mag2_census/ (the exhaustive magnitude-2
census at j = 3..8 with direct raw controls, the j = 3 formal
counterexample, and the twin/loophole fixtures). Exact integer
arithmetic, standard library only; exit 0 = both probes green.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/verification_record|verification_record]]: Non-author adversarial disposition for the repaired L587 dossier
(batch subject 2, frozen on 2026-07-31) — refuted-as-stated narrowly on
two dossier surfaces, with the divisibility exclusion and both
repairs the earlier batch licensed surviving by name; the repair shapes are
recorded and NOT executed here. No tier is asserted.

***

**Open; the dossier below is a candidate proof awaiting independent
adversarial audit — the audit is the open act, and the tier move is the
auditor's. Author-recorded; no tier asserted.**

## Proposed statement

Let `alpha = log_2 3` with continued-fraction convergents `p_j/q_j`, let
`D_j = 2^{p_j} - 3^{q_j}`, and let `s_j` be the standard word at `(q_j, p_j)`
(`s_0 = (1)`, `s_1 = (2)`, `s_j = s_{j-1}^{a_j} s_{j-2}`), with prefix heights
`E_0 = 0`, `E_s = e_0 + ... + e_{s-1}`, `E_q = p_j`. For an absolute cyclic seam
`s in {1, ..., q_j}` (`s = q_j` is the wrap) and an integer `delta` with
`|delta| = mu >= 1`, the single-seam move of magnitude `mu` is

```
(e_{s-1}, e_s)  |-->  (e_{s-1} + delta, e_s - delta),   subscripts cyclic.
```

Prefix heights of the moved word can be negative at one index, so `rho` and
divisibility are read in `Z[1/2]`; because `D_j` is odd this is unambiguous, it
is rotation-invariant, and it agrees with ordinary integer divisibility on the
representative cut just after a global minimum of the cyclic height walk (and on
every letter-valid word).

**Claim.** Write `Q_j = log_3 q_{j+1}`. At every convergent level `j` at which
L372's master condition

```
Cond+(j):   q_j - q_{j-1} >= 3.2 Q_j + 12
```

holds -- by L372 (tier 0, author-recorded) that is `j = 5` and every `j >= 7`
(`7 <= j <= 13` numerically, every `j >= 14` from L328) -- for every rotation
of `s_j`, every absolute seam `s` (wrap included), both signs of `delta`, and
every magnitude `mu` with

```
mu <= mu_max(j) := (q_j - q_{j-1} - 2 Q_j - 7) / (2 log_3 2) ,
```

the moved formal word `w` satisfies `D_j` does not divide `rho(w)`.
Additionally, at the three Cond+-failing levels `j in {3, 4, 6}` and `mu = 2`
only: the same conclusion holds at `j = 4` and `j = 6` by exhaustive exact
scan, and at `j = 3` the formal statement is **false** (exactly one canonical
formal hit, letter-invalid), so only the letter-valid clause holds there,
vacuously. For `mu >= 3` those three levels are not claimed. (Corroboration,
not scope: at `mu = 1, 2` the cover's overlap requirement (OV) is implied by
`Cond+(j)` outright; the retained cover driver checks `Cond+(j)` and the
certificates only at `j = 5, 7, 8`, and no retained engine checks the overlap
at any higher level.)

The bound above is what `_proof.md` section 5's inequality chain proves; with
`Q_5 = 3.61`, `Q_7 = 5.92`, `Q_8 = 8.79` it reads `mu_max` = 11.7, 185.6 and
265.0 at `j = 5, 7, 8` (so `mu <= 11`, `185`, `265`). The cover probe closes
every configuration on a sparse magnitude ladder topping at `mu = 16`
(`j = 5`), `192` (`j = 7`) and `256` (`j = 8`); the first-cycle verifier's
independent leg closed every magnitude up to `floor(mu_max(j))` (466,572
configurations) and found zero hits at every intermediate magnitude up to those
ladder tops -- so the proved bound is close at `j = 7, 8` and slightly
pessimistic at `j = 5`. The sharp constant is NOT established and is not
claimed.
Consequently no integer cycle of `x -> (3x + c)/2^e`, `c = +-1`, on either sign
of the integers has a parity word in the single-seam shell of any such
magnitude.

**Scope honesty, stated in the claim.** For `mu = 1` this is L372 clause (i)
(already filed, tier 0); the content here is a proof of it that never uses
L372's Regime W. For `mu >= 2` every moved word is **letter-invalid** -- the
letters of `s_j` are 1 and 2, so a `+-mu` move drives a letter to `<= 0` --
hence the cycle corollary above is **vacuous for `mu >= 2`**: the exclusion
removes no candidate word, no cell and no integer. Its value is closing the
formal shell demanded by the `two_defect_frontier` door, and repricing the
metric-area ladder.

## Mechanism

At an interior seam exactly one summand of `rho` moves (at the wrap the same
displayed quantity decides divisibility up to a unit mod `D_j`; `_proof.md`
Lemma 1), so

```
Delta rho = 3^{q-1-s} 2^{E_s} (2^delta - 1)
          = eps (2^mu - 1) 2^{V} 3^{q-1-s},
    eps = sign(delta),   V = E_s - mu[delta < 0]
```

Multiplying by the unit `D_{j-1}` and applying L372's Wronskian identity (4)
`rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j + p_{j-1} - 2}` collapses the
divisibility question to two monomials, and the level conductor enters only as
the odd multiple `(2^mu - 1) D_{j-1}`. Two normalizations `t in {0, 1}`
(multiplication by `(2^{p_j}/3^{q_j})^t = 1 (mod D_j)`) followed by removal of
the common `2`- and `3`-content leave an integer `C_t` with
`D_j | rho <=> D_j | C_t`; a parity (W2) or mod-3 (W3) witness gives `C_t != 0`
and the size bounds give `|C_t| < |D_j|`.
`V` may be negative (at `j = 5`, `s = 1`, `delta = -4`: `E_1 = 2`, so
`V = -2`); the normalization's removal of common 2-content consumes the
exact `V`, and the size legs consume L372's height fence
`V >= s alpha - 1.1 - mu[delta < 0]` (V*), never a fixed lower bound.

The magnitude enters only through `mu log_3 2 <= K + log_3 2` for
`K = log_3(2^mu - 1)` (from `2^mu <= 2(2^mu - 1)`) in the size budget,
which is where `mu_max(j)` comes from.

## Dependencies

`L328` (tier 1) and `L372` (author-recorded, tier 0) only, read live:

- [[theory/g0_cycles/L372_area1_shell/_index|L372]] (4) (the one-step Wronskian)
  and `gcd(D_{j-1}, D_j) = 1`;
- L372's size facts (S) and the balanced-path corollary (V) -- the two unit-sign
  instances of (V) pin `|E_s - s alpha| <= 1.1`, and `E_{q_j} = p_j` with
  `|theta_j| < 1/12` covers the wrap seam;
- L372's `Cond+(j)`, established there numerically for `j = 5, 7..13` and for
  every `j >= 14` from
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s effective
  irrationality measure.

**No L576 input.** The two-step identity at `a_j = 1` (L576's Lemma W2S) is not
needed: the one-step collapse is valid at every level because
`gcd(D_{j-1}, D_j) = 1` unconditionally. Where a two-step form is convenient it
follows in three lines from L372 (4) plus L372's concatenation identity --
`rho_j D_{j-2} - rho_{j-2} D_j = 3^{q_{j-2}} (rho_{j-1} D_{j-2} - rho_{j-2}
D_{j-1}) = (-1)^{j-1} 3^{q_{j-2}} 2^{p_{j-1}+p_{j-2}-2}`, whence
`gcd(D_j, D_{j-2}) = 1` since `3` does not divide `D_j`.

## Levels outside Cond+

`Cond+(j)` fails exactly at `j in {3, 4, 6}` among `j >= 3` (L372 `_proof.md`
section 5: its weaker `Cond(j)` fails there, "these are the only failures
anywhere", and `Cond+(j)` holds at `j = 5` and every `j >= 7`). Those levels
are finite (`q_j <= 53`) and close by exhaustive exact scan at `mu = 2`, with
**one exception that must be stated**: at `j = 3` the *formal* magnitude-2
family contains exactly one canonical hit (four redundant presentations),
letter-invalid. So the formal
statement is false at `j = 3` and sharp at its lower endpoint; only the
letter-valid clause holds there, vacuously.

## Standing

Open; candidate proof, author-recorded, no tier. Independent verification
(the first cycle, whose harness and report are retained at
`evidence/verify/`) returned
**refuted-as-stated on three statement-surface witnesses** — the `V >= -1`
parenthetical (false at j = 5, s = 1, delta = -4, where V = -2), the proof's
wrap `nu = 0` sentence (false for every odd mu, where c = 0 forces nu = -1),
and the `0.631 mu <= K + 0.631` decimal line (false at (j, mu) = (9, 10000) by
exact integer comparison) — while the exclusion conclusion itself survived
the verifier's independent counterexample search (466,572 configurations at
j = 5, 7, 8; exact agreement at the mandatory j = 3, 4, 6 mu = 2 counts;
all 922 wrap rows). All three surfaces are repaired in place. The wrap
`nu = -1` branch's size estimate — the one proof obligation those repairs left
open — is written into section 5's wrap block at candidate ((W0)/(W1)/(WM):
both wrap terms below `B_0/9` under the stated `mu_max(j)` budget, W2
parity witness, no new hypothesis). The second batch cycle returned
refuted-as-stated on three dossier surfaces (repaired in place; see the
Roadmap), with no counterexample, and closed the wrap estimate. The third
cycle, on the repaired dossier, returned refuted-as-stated narrowly on two
record surfaces (keeper currentness; the `j = 22` sentence), with no
counterexample; its disjoint integer-only leg reproduced all 922 wrap rows
(the 464 odd-wrap rows against the exact W0/W1 bound); see
[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/verification_record|verification_record]].
Since the third cycle, the `j = 22` sentence has been qualified to what the
retained cover driver checks, and the exhaustive-runs sentence corrected to the
cover's sparse magnitude ladder; the keeper-currentness repair remains owed.
Since the third cycle, the proof's H-low bound has also been corrected from
`(mu[delta<0] - 0.83)/alpha` to `(mu[delta<0] - 0.81)/alpha`, as (V*)
with `theta' < 1/12` gives `-0.9 + 1/12 > -0.82`; the end bound
`q' + K + 1.2` is unchanged (`_proof.md` section 5, H-low).
Proof: `_proof.md`. Exact
evidence: `evidence/main.py` (aggregator over two probes:
`evidence/cover/` — the all-magnitudes two-shift cover at j = 5, 7, 8 —
and `evidence/mag2_census/` — the exhaustive magnitude-2 census at
j = 3..8 with direct raw controls, the j = 3 formal counterexample, and
the twin/loophole fixtures).

## Roadmap

- [x] Exact collapse (Lemma 1/2), rotation transport (Lemma 3), normalization
  and certificate (Lemmas 4/5), the two-interval cover with the general
  magnitude budget (section 5), the Cond+-failing levels scoped (section 6).
- [x] Machine leg green: cover exhaustive at j = 5, 7, 8 over the magnitude
  ladder; magnitude-2 census exhaustive at j = 3..8 with controls.
- [x] Independent adversarial audit of the dossier (the first cycle): three
  statement-surface refutations, repaired in place; the exclusion mechanism
  survived counterexample search. Keeper harness:
  `evidence/verify/` (the reviewer's three-leg harness with flipping
  controls).
- [x] The wrap `nu = -1` branch's size estimate — discharged at candidate
  by the section-5 wrap block ((W0)/(W1)/(WM): both wrap terms below
  `B_0/9` under the stated `mu_max(j)` budget, W2 parity witness, no new
  hypothesis); the verifier's 922-row exact scan is corroboration,
  not the warrant. Entered the second batch verification with the
  dossier.
- [x] Second batch adversarial cycle run: verdict refuted-as-stated on
  three dossier surfaces — the open/discharged wrap-status contradiction
  between this card and the frozen keeper index, the stated green rerun
  deleting the committed census output index, and a fixed-precision
  Decimal route under an exact-arithmetic label — with NO counterexample
  to the central divisibility exclusion (the disjoint exact census
  reproduced every finite statement count and the wrap estimate closed).
  All three surfaces repaired in place: keeper index brought current,
  the census rerun made index-preserving, the cover docstring made
  honest about its Decimal seeds.
- [x] Regrade of the repaired dossier ran as a third independent cycle
  (frozen on 2026-07-31; see the verification record):
  refuted-as-stated narrowly on two dossier record surfaces
  (keeper currentness; the j = 22 sentence), with the divisibility
  exclusion, both repairs the second cycle licensed, and the full
  population surviving by name — no counterexample; not a survival of
  the dossier as stated, so it is not a candidate for kernel
  formalization.
- [ ] Execute the recorded repair shapes at the owner's pen: make the
  keeper tree explicitly historical and pin-scoped, add a page-coupled
  current-repair leg, and delete/qualify the j = 22 sentence or
  preserve its actual exact engine (the j = 22 sentence has since been
  qualified; the keeper repairs remain).
- [ ] The sharp magnitude constant mu_max(j) (NOT claimed; the proved bound
  stands at (q_j - q_{j-1} - 2Q_j - 7)/(2 log_3 2)).

**Next** (ranked by what each buys toward L526, not by ease):

1. Nothing on this claim advances L526 directly — every mu >= 2 word is
   letter-invalid, so the claim's value is the formal shell and the repricing
   of the area ladder. The live shell frontier is the r = 2 straddle class
   (see the s_unit_ascent_path map's leads); pose there, not here.
2. The audit above remains owed.

---
name: spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition
desc: |
  The bridge's archimedean deficit transferred to L528's coordinates
  (delta_j = floor(rho_j + log2(1+Gamma_j)) - d_{j+1} at L647 block
  boundaries; R2's kill restated in the frame), and the pd-shadow dichotomy
  it opens: THEOREMs A-D (bounded runs or bounded depth-<=V pd gaps imply
  archimedean immunity; the channel fires only across Omega(rho)-sparse pd
  gaps), THEOREM S (the sparse stratum also holds immune words), the witness
  table with exactly three non-empty cells, and the RULING: on corner words
  the channel's kill set is exactly the super-critical ones, so every route
  through the partition carries a non-archimedean obligation
  (Phi_j -> infinity) on a non-empty word class. All candidate/tier 0.
tags: []
sources: []
status: open
created: 2026-07-31T21:33:32Z
updated: 2026-07-31T22:16:15Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence/_index|evidence/]]: Exact stdlib-only drivers for the band-deficit transfer and the pd-shadow
dichotomy. pd_shadow_driver.py is the dichotomy's battery: THEOREM A's
forward pd shadow cap on 40 random block words, on actual T-orbits of the
integers 3..399, on the bounded-run family and on the sparse witness;
THEOREM B's hat_delta escape and N1(1) vacuity on random bounded-run corner
words at max run 3, 5 and 8; THEOREM C on a 600-block family member with its
1050-bit least prefix realizer run forward under T and its pd inventory read
from the actual orbit; THEOREM D's gap threshold at every super-critical
window of the staged sparse witness (measured gaps 12, 27, 51, 93, 168
against thresholds 1.5, 13.5, 34.5, 73.5, 144.0), together with the witness's
NT, ledger and H2_3 certificates; and THEOREM E's exact z = x+1 block
recursion on 120 anchors of an actual realizer prefix. Five mutation controls
rebuild the object and each breaks a named predicate: the +1 deposit deleted
from the z recursion, the cap slope 2/3 lowered to 1/2, the cap started from
non-pd times, THEOREM B without its bounded-run hypothesis, and the sparse
witness's filler shortened below the (3/2) shadow threshold.
band_deficit_driver.py is the transfer's battery, adopted from the 138.1
ATTACK: 510 exhaustive binary codes, 3,586 block-prefixes, 67,319
exit-determining checks and 3/3 mutation controls, comparing the block carry
against a letter-stepped carry, certifying A1 and Phi at each prefix, running
each least prefix realizer forward under T with a parity-word match, and
confirming eventual N1 vacuity. sparse_subcritical_driver.py is THEOREM S's
battery: the sparse sub-critical witness (insertion runs R_i = 8..36 into
(2,1) filler grown until floor(rho) >= 2 R_i; 362 blocks, word length 1246)
checked for its NT and ledger certificates, H2_3 cofinality, hat_delta >= 1
at every window past J0 = 24 with insertion margins 8..99 strictly growing,
N1(1) vacuity insertions included, THEOREM A, a depth-<=3 pd time per stage
filler, straddling depth-<=3 pd gaps 14..74 against thresholds
(3/2)(R_i - 3), the transfer identity by a bit_length and a 200-digit
Decimal route independently, and a realization block on the actual 1243-bit
least prefix realizer (parity and depth equality positionwise, identical pd
inventory, MASTER, the closed-form block map anchor-by-anchor with strict
growth, A1 exact, Phi strictly increasing); three mutation controls rebuild
the object and each breaks a named predicate: the 2R growth margin starved
to R/2, runs capped at V = 3, and the +1 deposit deleted from the carry.
Each driver takes its output-report path as an argument and is
exit-determining in the content sense; all three state that their scope is
finite identity and prefix checks only, with no L528 conclusion.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: TRANSFER, THEOREM A–D,
THEOREM S, the RULING with its sharpening, and the witness table's properties
are *Candidate proof awaiting adversarial audit* (own chain); the tables of §7
are *Computational evidence* with their stated finite scope; the
expected-count law of §8 is a *heuristic*. No clause is asserted at any
verification tier and none is promoted by its author.

**Dependency disclosure, stated at the standing actually consumed.** The kill
half of the TRANSFER consumes bridge `digit_forcing_alignment_bridge`'s
N1(1)(2)(3), N1′ and R2 at their live **tier-0** standing. L647's row is ledger
tier 1, but the sub-objects used — the storage identity A1
(`Phi_j = n_min(j) + Gamma_j`) and the nesting mechanisms (a)/(b) — are labelled
**tier-0 candidate inside that row's own hypotheses bank**, and are consumed at
that standing, not at the row's. L527/L528 are used only for their statements as
pinned in `math/lemmas.md`. No clause here implies L528 or the Collatz
conjecture.

**Fence.** Every statement is about words `w ∈ {0,1}^ℕ`, their pd scores and
their realizers, or about explicitly computed integers. Cylinder cardinality is
never used as a kill (`break_ledger_rate`'s pre-kill); a class-wide
virtual-height estimate is never invoked (`reanchor_realizer_pinch`, LEMMA R —
it is the exclusion under another name and is false class-wide). The enemy
family is a *word* family: no member is asserted to have a positive-integer
realizer, and asserting one would be asserting an L528 counterexample.

**Provenance.** §2 and §7's first bullet are the 138.1 ATTACK product
(`THEOREM.md`, sections 1–4), verified at CONVERGE with two corrections carried
in below: the kill content of the partition's parts 1–2 is THEOREM R2 restated
in this coordinate, not new, and the dependency line above replaces a disclosure
that cited L647 at its row tier. §3–§6's RULING, §7's second bullet and §8 are
the 138.1 CONVERGE product. §7's third bullet with the table, and §6's
sharpening, are the 138.1 RESOLVE product, written after re-verifying THEOREM
A–D and both drivers against the live pages.

## 1. Notation

Positive shortcut map `T(x) = (3x+1)/2` for odd `x`, `x/2` for even; plus lane
only (L647's SCOPE — on the twin the deposit stream is not positive). For a word,
`d_k` is the length of the run of ones starting at `k` (zero at a zero),
`a_k = 3d_k − 2k`, and `k` is **pd** iff `a_k ≥ a_j` for all `j ≥ k`; on a
realized orbit `d_k = v₂(T^k(n)+1)`, so this is L527's `D3` reading. Block words
are L647's `(d_j, g_j)`, with `D_j = Σ_{i≤j} d_i`, `N_j = Σ_{i≤j}(d_i+g_i)`,
`ρ_j = D_j log₂3 − N_j`, carry
`c_{j+1} = 3^{d_{j+1}}c_j + 2^{N_j}(3^{d_{j+1}} − 2^{d_{j+1}})`, `c_0 = 0`,
`Γ_j = c_j/3^{D_j}`, `Λ_j = 3^{D_j} + c_j`. **Corner word** = NT + convergent
ledger + `H2_V`-word, exactly as L647 defines it. A word has the **L528 shape at
`V`** when infinitely many pd times have depth `≤ V` — on a realized divergent
orbit precisely what L528 forbids.

## 2. TRANSFER (the deficit in L647's coordinates)

At the boundary after `j` blocks the next all-one window is `[N_j, N_j+d_{j+1})`,
and there `O_t = D_j`, `C_t = c_j`, `Λ_t = Λ_j` — the two carries are the same
object (`c ← 3c + 2^k` at the odd step at elapsed time `k`). Hence bridge N1's
window scalars are, exactly,

    δ_j = ⌊log₂Λ_j⌋ − N_j − d_{j+1} = ⌊ρ_j + log₂(1+Γ_j)⌋ − d_{j+1} ,
    δ̂_j = ⌊D_j log₂3⌋ − N_j − d_{j+1} = ⌊ρ_j⌋ − d_{j+1} ,
    Γ_{j+1} − Γ_j = 2^{-ρ_j}(1 − (2/3)^{d_{j+1}}) > 0 .

*Proof.* `Λ_j = 3^{D_j}(1+Γ_j)` and `N_j ∈ ℤ`, so
`⌊log₂Λ_j⌋ − N_j = ⌊ρ_j + log₂(1+Γ_j)⌋`; the carry-free form is the same
computation at `c_j = 0`; dividing the carry recursion by `3^{D_{j+1}}` gives the
increment. No floor is replaced by an asymptotic. ∎

With `Δ_j = −δ_j`, corner words split exhaustively (`Δ_j` is an integer sequence)
into **super-critical** (`limsup_j Δ_j = +∞`) and **sub-critical**
(`sup_j Δ_j < ∞`). On the super-critical side THEOREM R2 applies verbatim in this
coordinate: `β(N_j+d_{j+1}) ≥ Δ_j − 3 → ∞` along the subsequence (N1(2), whose
`L ≥ 2` hypothesis is discharged because at `d_{j+1} = 1` the identity gives
`Δ_j ≤ 1 − ⌊ρ_j⌋` and NT sends `ρ_j → ∞`), so no positive integer realizes the
word, and L647's mechanism (a) with strict `Φ`-monotonicity then gives
`Φ_j → ∞`. On the sub-critical side the same instrument yields only a bounded
floor, and wherever `δ̂_j ≥ 1` N1(3) makes it vacuous: the bound is below `1/2`.

**The kill content of this section is R2's, in a new coordinate.** What the
transfer adds is the identity above, the exhaustive corner-word partition in
`(ρ, Γ, d)`, and the `Φ_j → ∞` consequence.

### Sign-site

The `+1` is spent twice: as the positive deposit `2^{N_j}(3^{d_{j+1}} −
2^{d_{j+1}})` in the carry recursion, and as the realized valuation
`2^{d_{j+1}} | T^{N_j}(m)+1` that feeds N1. Deleting it removes the deposit and
falsifies the divisibility, so the transfer is not twin-transportable; the
evidence rebuilds the carry with the deposits deleted and the stepped comparison
fails (mutation, §9).

## 3. THEOREM A (the forward pd shadow cap)

**`k` pd and `m > k` ⟹ `d_m ≤ d_k + (2/3)(m − k)`.**

*Proof.* `a_k ≥ a_m` is `3d_k − 2k ≥ 3d_m − 2m`. ∎

Unconditional and import-free: L527's definitions only, no realizer, no even-step
bank, no FORCED PACKAGE. The mechanism is not new — it is the score-maximality
inequality of `reanchor_realizer_pinch`'s LEMMA L1/L2 read *forward* from a pd
time rather than backward into a pd window. The corpus's other linear depth cap
(`d_{j+1} ≤ ρ_j + log₂((n+1)P_∞)`, slope `log₂(3/2) < 2/3`) is sharper but rides
tier-0 compositions and needs a realizer.

## 4. THEOREM B (bounded runs ⟹ archimedean immunity)

**A corner word with `d_j ≤ M` for all large `j` has `δ̂_j → +∞`, hence
`δ_j → +∞` and is sub-critical; and for all large `j` N1's unconditional bound
is below `2`, so it forces not one binary digit.**

*Proof.* `δ̂_j = ⌊ρ_j⌋ − d_{j+1} ≥ ⌊ρ_j⌋ − M → ∞` by NT; `δ_j ≥ δ̂_j` since
`Γ_j ≥ 0`; the last clause is N1(3). ∎

So **super-criticality requires unbounded runs** — indeed runs outrunning the
banked surplus `⌊ρ_j⌋`. Any bounded-run corner word is immune, whatever its
complexity: the full binary family `(2+ε_j, 1)` of §7 is the case `M = 3`,
`g_j = 1`, and its aperiodicity is beside the point.

## 5. THEOREM C (bounded pd gaps ⟹ immunity)

**Let `w` be a corner word in the L528 shape at `V` whose depth-`≤V` pd times
`k_1 < k_2 < …` have gaps `≤ G`. Then `d_m ≤ V + (2/3)G` for all `m ≥ k_1`, so
by THEOREM B `w` is sub-critical and eventually N1-vacuous.**

*Proof.* For `m ≥ k_1` take the largest `k_i ≤ m`; cofinality gives
`m − k_i ≤ G`, and THEOREM A gives `d_m ≤ V + (2/3)G`. ∎

L528's hypothesis is *cofinal*, not dense, so it does not by itself bound runs;
bounded gaps between the bounded-depth pd times does, and immunity follows.

## 6. THEOREM D and the RULING

**THEOREM D.** If `Δ_j ≥ 2` (what N1(2) needs) then every depth-`≤V` pd time
`k ≤ N_j` satisfies `N_j − k ≥ (3/2)(⌊ρ_j⌋ + 2 − V)`.

*Proof.* `N_j` is a run start with `d_{N_j} = d_{j+1}`; `Δ_j ≥ 2` gives
`d_{j+1} ≥ ⌊ρ_j⌋ + 2`; THEOREM A at `k` gives `d_{j+1} ≤ V + (2/3)(N_j − k)`. ∎

**RULING.** *No instrument of the N1/R2 family — one whose only input beyond the
alignment congruences is the sign of the deficit scalar — can close L528.* By
N1′ every such argument is a statement about that sign and is vacuous wherever
`δ̂ ≥ 1`; L528's shape contains the bounded-gap substratum, where THEOREM C
forces `δ̂_j → +∞`. A closure of L528 must therefore either rule the bounded-gap
substratum realizer-free by a non-archimedean argument — on the family of §7 that
obligation is exactly `Φ_j → ∞` — or prove both that no L528 enemy is bounded-gap
(a statement about pd geometry, not about the deficit) and that the surviving
sparse enemies are all super-critical, since by THEOREM D sparsity is necessary
for the channel to fire and never sufficient.

This is the G2′ analogue of COROLLARY N1′ and is only as strong as the bridge
package it consumes. It closes a lane; it does not wall the kill. **Scope
fence:** the partition and this pricing are word-level statements about
*corner words* — an enemy word outside the corner class (NT, the convergent
ledger, or `H2_V` failing) is outside this ruling's fence, and nothing here
prices it; the ruling closes the archimedean lane on the corner class, where
the N1/R2 instrument operates, not on every conceivable enemy word.

**Sharpening (via THEOREM S below).** The second branch's second conjunct —
"the surviving sparse enemies are all super-critical" — is **false at the word
level**: by THEOREM S the sparse stratum contains sub-critical words, on which
every instrument of the family is eventually vacuous, and whose exclusion is
by THEOREM S again exactly the non-archimedean obligation `Φ → ∞`. So the
hybrid route — non-archimedean on the bounded-gap substratum, archimedean on
the sparse — is dead; the channel's kill set inside L528's shape is exactly
the super-critical words, a proper subset of the sparse stratum and disjoint
from the bounded-gap stratum; **every route through this partition carries a
non-archimedean obligation on a non-empty word class**. The pd-geometry
question ("is every L528 enemy orbit bounded-gap?") is thereby demoted, not
answered: the channel is dead on both answers, and the question only
redistributes the non-archimedean obligation between strata.

## 7. The witness table

**Immune stratum.** For every binary code `ε`, the block word
`(d_j, g_j) = (2 + ε_j, 1)` has every run length in `{2,3}`; satisfies L647's
`H2_2` at every index (`3d_{j+1} ≤ 9 < 12 = 2g_j + 5·2`); has
`ρ_j = D_j log₂(3/2) − j ≥ j log₂(9/8) → ∞` and
`Σ_j 2^{-ρ_j} ≤ Σ_j (8/9)^j < ∞`; hence is a corner word, and by THEOREM B has
`δ̂_j → +∞`. Its score obeys `a_k ≤ 9 − 2k → −∞`, so every tail maximum is
attained, pd times are cofinal, and all of them have depth `≤ 3`: the family sits
in the L528 shape at `V = 3` and is immune. It contains an explicit aperiodic
member of maximal factor complexity (concatenate all binary words in
length/lexicographic order, so every length-`k` factor occurs and
`p_ε(k) = 2^k`), so the immunity is not periodic-core debris — periodic codes
being already excluded by the fixed-profile sign law (L260).

A positive integer realizes such a word iff `Φ_j` is bounded (L647's mechanisms
(a)/(b), consumed at their tier-0 candidate standing), and any realizer diverges
by the exact block map `x ↦ (3^d x + 3^d − 2^d)/2^{d+1}` whose coefficient is
`9/8` or `27/16`, with cofinal pd times of depth `≤ 3` — an L528 counterexample.
So L528 restricted to this family is exactly `∀ε: Φ_j(W_ε) → ∞`, open.

**Killed stratum (the sparse witness).** Corner words in the L528 shape at
`V = 3` that *are* super-critical exist: stages of `(2,1)` filler — each raising
`ρ` by `log₂(9/8)` and carrying depth 2 — closed by one record block `(d_i, 1)`
with `d_i = ⌊ρ⌋ + 8 + 2i` measured at the record position, the filler grown until
`3k ≥ (3/2)d_i + 12` so that its first run start escapes the record's score
shadow (THEOREM A read backwards as a design constraint). The built instance:
155 blocks, word length 698, maximum depth 113, five record windows with
`−δ = 5, 8, 9, 11, 14`; `⌊ρ⌋` climbing `0 → 48 → 162` with tail
`Σ 2^{-ρ_j} = 2.9·10^{-14}`; `H2_3` at 149 of 154 indices, failing only at the
record blocks (cofinal is all a corner word asks); a depth-`≤3` pd time inside
every stage's filler; and measured pd-gaps `12, 27, 51, 93, 168` at the five
super-critical windows against THEOREM D's thresholds
`1.5, 13.5, 34.5, 73.5, 144.0`.

**Sparse sub-critical (THEOREM S — the fourth cell is non-empty too).** Fix
`V = 3` and any integer sequence `R_i ≥ 4`, `R_i → ∞`. Build: a burn-in of 8
filler blocks `(2,1)`; then per stage `i` a stretch of `F_i` filler blocks
`(2,1)` with `F_i` minimal subject to both `F_i ≥ (3/2)R_i` and `⌊ρ⌋ ≥ 2R_i`
at the stretch's end, closed by one insertion block `(R_i, 1)` — CONVERGE's
sparse-witness design loop with the margin inverted: the filler is grown until
the surplus outruns twice the coming run. Then: (a) corner word (every block
multiplies `2^ρ` by `≥ 9/8` exactly, so NT with certificate
`3^{D_j}8^j ≥ 2^{N_j}9^j` and a convergent ledger; `H2_3` at every
filler-successor index — cofinal); (b) in the L528 shape at `V = 3`: every
filler run start in the first half of a stretch is pd with depth 2 (its score
`6 − 2k` dominates later filler starts outright and each insertion start `s_l`
because `s_l − k ≥ (9/4)R_l > (3/2)(R_l − 2)` by the stretch lengths);
(c) sparse: by THEOREM A every depth-`≤3` pd time `k < s_i` has
`s_i − k ≥ (3/2)(R_i − 3)`, so the straddling depth-`≤3` pd gaps are
`≥ (3/2)(R_i − 3) → ∞`; (d) sub-critical: `δ̂ = ⌊ρ⌋ − R_i ≥ R_i` at the
insertion windows by construction and `⌊ρ_j⌋ − 2 → ∞` at filler windows, so
`δ̂_j → +∞` and N1(3) makes the instrument eventually vacuous everywhere;
(e) a positive integer realizes the word iff `Φ_j` is bounded (A1 +
mechanisms (a)/(b), tier-0 standing), and a realizer's orbit diverges (block
map coefficient `≥ 9/8`) with cofinal depth-`≤3` pd times — an L528 enemy at
`V = 3`. The built instance (`R_i = 4(i+1)`, 8 stages): 362 blocks, word
length 1246, max depth 36, `⌊ρ⌋` at the insertions
`16, 24, 34, 47, 64, 84, 108, 135`, insertion margins
`δ̂ = 8, 12, 18, 27, 40, 56, 76, 99` (all `≥ R_i`, strictly growing),
straddling depth-`≤3` pd gaps `14, 24, 34, 44, 54, 64, 74` against thresholds
`7.5, 13.5, …, 43.5`, and 581 depth-`≤3` pd times; its 1243-bit least prefix
realizer runs forward under `T` onto the word with `log₂Φ ≈ 1242` at the
horizon — unbounded-looking, as an unrealized word demands.

The table is what makes the RULING sharp and its sharpening exact — for
corner words in L528's shape at `V`, by gap geometry of the depth-`≤V` pd
times against the deficit sign:

| | sub-critical (immune) | super-critical (killed by N1/R2) |
|---|---|---|
| **bounded-gap** | NON-EMPTY — the `(2+ε_j,1)` family | **EMPTY** — THEOREM C |
| **sparse** | NON-EMPTY — THEOREM S | NON-EMPTY — the staged witness |

The channel is vacuous on three cells' worth of ground and lethal on exactly
one: the shape alone neither forces nor forbids it, and no partition of the
shape by pd geometry hands the whole job to the archimedean instrument.

## 8. The residual, in the `z = x+1` coordinate

An odd step is `z ↦ (3/2)z` and an even step `z ↦ (z+1)/2` (THEOREM N2's
coordinate), so on the family a block is **exactly**

    z_{j+1} = ((3/2)^{d_j} z_j + 1)/2 ,   z_j = x_{N_j} + 1 ,   v₂(z_j) = d_j ,

and admissibility is the single congruence condition `v₂(z_j) ∈ {2,3}` at every
anchor. The residual obligation is therefore automaton-shaped: no positive
integer's `z`-orbit follows an admissible path forever. Verified exactly on 120
anchors of an actual realizer prefix; deleting the `+1` deposit takes the
recursion off the orbit at once (mutation, §9).

Two fences stay live. Counting admissible paths against seed supply is
`break_ledger_rate`'s pre-killed move; the expected count `X·(3/16)^J` of
`J`-block realizers below `X` is recorded as a **heuristic** and is not progress.
And a class-wide virtual-height estimate is not retried.

The residual's digit form — the exact deposit ledger, the carry-annihilation
criterion, the genre pricing, and the first digit-forcing classes on this
family — is developed on the sibling lead
[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/_index|confinement_digit_ledger]].

## 9. Evidence

`evidence/pd_shadow_driver.py` (this lead's driver, stdlib only, exact
`int`/`Fraction`, output path as argument, exit-determining): 395 checks,
5/5 mutation controls rejected —

    PD SHADOW DRIVER PASS: 395 exit-determining checks, 5/5 mutations rejected
      bounded-run stratum: max depth 3, max bounded-depth pd gap 3, final (delta,hat) [275, 273]
      sparse witness: 155 blocks, max depth 113, -delta margins [5, 8, 9, 11, 14]

Mutations, each rebuilding the object and breaking a *named* predicate: deleting
the `+1` deposit from the `z` recursion; the cap slope `2/3 → 1/2`; the cap
started from non-pd times; THEOREM B without its bounded-run hypothesis; the
sparse witness's filler shortened below the `(3/2)` threshold.

`evidence/band_deficit_driver.py` (the TRANSFER's driver, adopted from the 138.1
ATTACK): 510 exhaustive codes, 3,586 block-prefixes, 67,319 exit-determining
checks, 3/3 mutations rejected, two runs byte-identical at SHA-256
`c979ba0476fa50f34e29eeb35cf24028c555cd95583ccb1e932d1d3a92b928e9`; it verifies
the carry transfer against a letter-stepped carry, A1 and `Φ` at each prefix, the
actual least prefix realizer run forward under `T`, the MASTER identity, and
eventual N1 vacuity.

`evidence/sparse_subcritical_driver.py` (THEOREM S's driver, stdlib only,
exact `int`/`Fraction` with a 200-digit Decimal second route for floors,
output path as argument, exit-determining): 59 checks, 3/3 mutation controls
rejected —

    SPARSE SUBCRITICAL DRIVER PASS: 59 exit-determining checks, 3/3 mutations rejected
      witness: 362 blocks, word length 1246, max depth 36, insertion hat_delta margins [8, 12, 18, 27, 40, 56, 76, 99]
      straddling depth<=3 pd gaps [14, 24, 34, 44, 54, 64, 74] vs thresholds [7.5, 13.5, 19.5, 25.5, 31.5, 37.5, 43.5]

It checks the NT and ledger certificates, `H2_3` cofinality, `δ̂ ≥ 1` at every
window past `J0 = 24` with the insertion margins strictly growing, N1(1)'s
bound below `1/2` insertions included, THEOREM A on the word, a depth-`≤3` pd
time per stage filler, the straddling gaps against `(3/2)(R_i − 3)`, the
transfer identity by two independent routes, and the realization block on the
actual 1243-bit least prefix realizer (forward-`T` parity and depth equality
at every position, identical pd inventory, MASTER, the closed-form block map
anchor-by-anchor with strict growth, A1 exact, `Φ` strictly increasing). Two
runs byte-identical at SHA-256
`f57de8c78d94358e1c3fb5ec89fe554cc87e56e4fd0e58b3621bb14ff09288a8`. Mutations,
each rebuilding the object and breaking a named predicate: the `2R` growth
margin starved to `R/2` (insertion windows go `δ̂ ≤ −2`); runs capped at
`V = 3` (the straddling gaps never reach the first true threshold); the `+1`
deposit deleted from the carry (MASTER fails on the actual realizer).

All three drivers state their scope: finite identity and prefix checks only,
no L528 conclusion.

## Owning-front adoption and composition grade

ADOPTED as a tier-0 lead, with its consumption fence intact.  The exact
TRANSFER and THEOREMs A--D/S remain candidate proofs at the lead's recorded
standing; this composition adds three placements: (P1) B/C are wholly immune
to deficit-sign instruments by THEOREM B with M=2; (P2, corrected) sub-critical
words meet A--E and corner immune words meet B--E, using separate mechanical
alphabets for B/C and D — the gap-one and mixed-gap constructions are tail
constructions, and their completion to full words needs a prefix realizing
exactly `s_{j0}` depth-two blocks among its first `j0`, which is possible
because `s_j/j -> beta/lambda < 1` (checked at `j0 = 4000`:
`s_{j0} ~ 2920 < 4000`); (P3) E splits into a bounded-run steady face and an
unbounded-run deep face, with universal burst geometry carried by A and D
restricted to super-critical windows.  Exact stdlib drivers with mutations
accompany each placement.  No positive realizer, L528 consequence, or
verification tier is asserted.

The composition repairs two overstatements from its intake pose: the
`(2,1)/(2,2)` mix lies in D rather than B/C, and a corner immune word cannot
lie in ledger-divergent A.  It also repairs the band map's universal
burst-only description of E.

The pooled verification of this page rides the drain OPEN ITEM on
[carry_nonstabilisation_principle](../carry_nonstabilisation_principle/_index.md)
§11 (first in its dependency order).

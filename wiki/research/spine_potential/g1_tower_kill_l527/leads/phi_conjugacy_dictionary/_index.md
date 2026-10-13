---
name: research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary
desc: |
  The 2-adic seed of a parity word is verbatim the published
  shift-conjugacy of the 3x+1 map, term by term; the tape-infinitude
  form in published coordinates is a slice of the open half of the
  Periodicity Conjecture, and no published statement reads the binary
  digits of the conjugacy against word structure. Frontier map with
  fetched primaries, the exact dictionary, and the nearest-miss record.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T04:40:00Z
updated: 2026-10-07T20:29:54Z
---

# research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Status: open lead (tier-0; a frontier map with an exact dictionary,
consumed by
[[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]] —
it pins that lead's classical citations to fetched primaries and places
TIF\* in published coordinates).**

## The identification (exact; machine-checked)

Read the parity word `w` as the 2-adic `z = Σ_k ω_k·2^k` with
ones-positions `a_0 < a_1 < …`. From the carry recursion,
`C_N·3^{−O_N} = Σ_{a_i<N} 2^{a_i}·3^{−(i+1)}`, so

    ν(w) = lim_N (−C_N·3^{−O_N}) = −Σ_i 2^{a_i}·3^{−(i+1)} = Φ(z),

**the corpus's 2-adic seed IS the Bernstein/Bernstein–Lagarias conjugacy
Φ, verbatim, term by term** — Bernstein 1994's expansion (Proc. AMS
121(2) 405–408) and Bernstein–Lagarias 1996 eq. (1.6) (Canad. J. Math.
48, 1154–1169), with `Φ⁻¹(x) = Σ_i (T^i(x) mod 2)·2^i` their (1.5),
`Φ(x) ≡ x (mod 2)` their (1.4), and solenoidal = 2-adic isometry their
Appendix A. The residue stream `R_N` is the solenoidal truncation of Φ;
the access bit is the N-th binary digit of Φ(z); tape-finiteness of
`ν(w)` is "Φ(z) is a nonnegative integer". Machine check: four seeds,
120 letters, zero mismatches
([[research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification/evidence/_index|the stratification route's evidence]],
PROBE 1).

## TIF\* in published coordinates, placed exactly

- Bernstein's Corollary 1 proves `Φ(Q ∩ Z_2) ⊆ Q ∩ Z_2` — the half of
  the Periodicity Conjecture (`Φ(Q ∩ Z_2) = Q ∩ Z_2`) that the kill
  does NOT need (periodic word ⟹ rational seed).
- The OPEN half — rational seed ⟹ eventually periodic word — CONTAINS
  TIF\*: TIF\* is its slice `{seed ∈ Z_{≥1}} ∩ {word has DIV* ∧ H1}`.
  No published partial result on any slice exists beyond density floors
  (Monks–Yazinski 2004, Discrete Math. 275, 219–236, Thm 2.7(b): a
  divergent rational 2-adic's word has liminf ones-density
  `≥ ln2/ln3` — DIV\*∧H1 words satisfy it, so density yields no
  contradiction) and cycle exclusions (bounded depth — the other side
  of H1).
- Monks–Yazinski Theorem 2.1 chains the equivalences: Periodicity ⟺
  Autoconjugacy (`Ω = Φ∘V∘Φ⁻¹` preserving Q_odd) ⟺ no rational 2-adic
  has a divergent T-orbit; and `Ω(Z⁺) ⊆ Q_odd` ⟺ the Divergent Orbits
  Conjecture.
- Bernstein–Lagarias state the Periodicity Conjecture is equivalent to
  no-divergence for EVERY `3x + k`, `k ≡ ±1 (mod 6)` — the published
  form of the inhabited-pole discipline (rational T-cycles are integer
  3x+k cycles rescaled; any instrument that treats rational-cycle
  denominators as too cheap is false at the `q = 5077565` pole).
- Their own structure theorems for Φ (cycle structure mod 2^n) carry the
  printed disclaimer "not related to the 3x + 1 Conjecture in any
  immediate way" — the only published study of Φ's internal structure
  disclaims contact; Φ and Φ⁻¹ are nowhere differentiable (no analytic
  transfer; printed functional equations for the pair DO exist — of
  argument-doubling type, see the Rozier pin below — but none of
  q-difference type, so the q-difference lane's fence stands untouched).

## The nearest-miss record (what is provably absent in print)

(1) No published statement reads the BINARY DIGITS of Φ(z) against word
structure — the only digit fact in print is a.e. density (measure;
ghost-admitting); the nearest print is López–Stoll, Integers 9 (2009)
#A13, which computes examples of Φ-images of Sturmian words suggesting
full digit complexity (examples and an open question, no theorem;
bounded-run word class, disjoint from the growing-run quarry). (2) Every published word→no-integer-seed exclusion
factors through a finite closed form (cycle equations); DIV\* words
never close — TIF\* is the first demand for an infinite-word exclusion,
and its novelty seam survives the search recorded here CLEAN. (3) The word side has
cheap tape rigidity — inside Bernstein's Theorem 3 it is PROVED that a
positive integer's word `z` is never tape-finite-or-cofinite; the
asymmetry is structural (the word is the shift's expanding coordinate,
the seed the contracting one) — all the difficulty of TIF\* lives on
the seed side. (4) The autonomous single-orbit digit-avoidance genre's
difficulty bar is the Erdős 2^n-ternary conjecture (open since 1979);
adaptivity cuts both ways against it: it destroys the sampling-rigidity
slack but supplies the hop identity, which the Erdős problem lacks.

## The Rozier 2019 pin

O. Rozier, "Parity sequences of the 3x+1 map on the 2-adic integers and
Euclidean embedding", Integers 19 (2019), article A8 (arXiv 1805.00133),
fetched at theorem level — the nearest printed contact with Φ's internal
structure beyond Bernstein–Lagarias:

- **Theorem 2 is a PRINTED functional-equation pair for the conjugacy**:
  `Φ(2z) = 2Φ(z)`, `Φ(2z+1) = (2Φ(z) − 1)/3` (equivalently
  `Q⁻¹(2x) = 2Q⁻¹(x)` and its odd companion) — argument-doubling
  (self-similar, 1-Lipschitz) type, NOT q-difference (`z → z^q`) type;
  the q-difference fence is untouched. Φ is thereby the address map of
  the affine 2-adic IFS `{2x, (2x−1)/3}` (measure-genre relatives are
  ghost-admitting — a frame, not a lead). Independently verified at
  exact points: the seed-side pair at `z = 0, −1, 1` and the word-side
  `u(2x+1) = (2u(x)−1)/3` at `x = −1` (`u = −1`) and `x = 0`
  (`u(1) = −1/3`).
- Lemma 1 / Theorem 1 / Corollary 2 print the inverse-transform formula
  — verbatim this page's `ν(w)` series and its complementary form
  `x = −1 − Σ (1−s_k)·2^k·3^{−σ_k}`.
- Corollary 3 proves `Q^{2^k}(x) ≡ x (mod 2^{k+4})` and Theorem 5
  proves ergodicity of Q on unions of 2-adic balls centered at its
  cycle elements — the closest printed objects to "2-adic distance to a
  periodic orbit" along these maps (distance under Φ, not along
  T-orbits).

This pin corrects the previous nearest-miss recollection that no
carrying functional equation for the pair exists in print: one exists,
of doubling type; the absence that matters to the fenced lane (a
q-difference-type equation) is confirmed, not weakened.

## What would sharpen it

The tape lead's untranscribed classical citations can be pinned to the
primaries above at its next revision. Beyond that: any
published movement on the open half of the Periodicity Conjecture, or
any digit-reading statement for solenoidal isometries of Z_2, changes
this lead's assessment — the standing literature watch names those two
genres. The first genre has unrefereed 2026 entries on the Sturmian
family, recorded on
[[research/spine_potential/g1_tower_kill_l527/leads/sturmian_conjugacy_transcendence/_index|the
Sturmian transcendence lead]]: three notes claim that Φ is irrational
on every Sturmian word, which would settle the open half there, and a
fourth claims transcendence on the characteristic words of slope below
about 0.8259, their 0- and 1-prefixed forms and all their shifts. The
second genre stays empty.

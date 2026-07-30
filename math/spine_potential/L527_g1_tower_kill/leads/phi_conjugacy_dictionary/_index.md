---
name: spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary
desc: |
  The 2-adic seed of a parity word is verbatim the published
  shift-conjugacy of the 3x+1 map, term by term; the tape-infinitude
  form in published coordinates is a slice of the open half of the
  Periodicity Conjecture, and no published statement reads the binary
  digits of the conjugacy against word structure. Frontier map with
  hashed primaries, the exact dictionary, and the nearest-miss record.
tags: []
sources: []
status: open
created: 2026-07-30T04:40:00Z
updated: 2026-07-30T04:40:00Z
---

# spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

***

**Status: open lead (tier-0; a frontier map with an exact dictionary,
consumed by
[[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/_index|tape_infinitude_form]] —
it pins that lead's classical citations to fetched primaries and places
TIF\* in published coordinates).**

## The identification (exact; machine-checked)

Read the parity word `w` as the 2-adic `z = Σ_k ω_k·2^k` with
ones-positions `a_0 < a_1 < …`. From the carry recursion,
`C_N·3^{−O_N} = Σ_{a_i<N} 2^{a_i}·3^{−(i+1)}`, so

    ν(w) = lim_N (−C_N·3^{−O_N}) = −Σ_i 2^{a_i}·3^{−(i+1)} = Φ(z),

**the corpus's 2-adic seed IS the Bernstein/Bernstein–Lagarias conjugacy
Φ, verbatim, term by term** — Bernstein 1994's expansion (Proc. AMS
121(2) 405–408, PDF SHA-256
`6b17ddffb41416fb04dc0cba487a9c042a1186f40ae1a5d330b83f96770a3562`) and
Bernstein–Lagarias 1996 eq. (1.6) (Canad. J. Math. 48, 1154–1169,
retypeset PDF SHA-256
`13b45ce8f71e107a60a5c2193ba6b781c753ffc701953d19f0dc440da934a525`),
with `Φ⁻¹(x) = Σ_i (T^i(x) mod 2)·2^i` their (1.5), `Φ(x) ≡ x (mod 2)`
their (1.4), and solenoidal = 2-adic isometry their Appendix A. The
residue stream `R_N` is the solenoidal truncation of Φ; the access bit
is the N-th binary digit of Φ(z); tape-finiteness of `ν(w)` is "Φ(z) is
a nonnegative integer". Machine check: four seeds, 120 letters, zero
mismatches
([[spine_potential/L527_g1_tower_kill/routes/sparse_bank_stratification/evidence/_index|the stratification route's evidence]],
PROBE 1).

## TIF\* in published coordinates, placed exactly

- Bernstein's Corollary 1 proves `Φ(Q ∩ Z_2) ⊆ Q ∩ Z_2` — the half of
  the Periodicity Conjecture (`Φ(Q ∩ Z_2) = Q ∩ Z_2`) that the kill
  does NOT need (periodic word ⟹ rational seed).
- The OPEN half — rational seed ⟹ eventually periodic word — CONTAINS
  TIF\*: TIF\* is its slice `{seed ∈ Z_{≥1}} ∩ {word has DIV* ∧ H1}`.
  No published partial result on any slice exists beyond density floors
  (Monks–Yazinski 2004, Discrete Math. 275, 219–236, PDF SHA-256
  `3fcf49c2e0a24a65c6ed11cd25d34964e4949e26e6a381181c5e6d6ae31ed7e1`,
  Thm 2.7(b): a divergent rational 2-adic's word has liminf ones-density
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
  3x+k cycles rescaled; any instrument pricing rational-cycle
  denominators too cheaply is false at the `q = 5077565` pole).
- Their own structure theorems for Φ (cycle structure mod 2^n) carry the
  printed disclaimer "not related to the 3x + 1 Conjecture in any
  immediate way" — the only published study of Φ's internal structure
  disclaims contact; Φ and Φ⁻¹ are nowhere differentiable (no analytic
  transfer, consistent with the q-difference lane's recorded absence of
  a carrying functional equation).

## The nearest-miss record (what is provably absent in print)

(1) No published statement reads the BINARY DIGITS of Φ(z) against word
structure — the only digit fact in print is a.e. density (measure;
ghost-admitting). (2) Every published word→no-integer-seed exclusion
factors through a finite closed form (cycle equations); DIV\* words
never close — TIF\* is the first demand for an infinite-word exclusion,
and its novelty seam survives this pass CLEAN. (3) The word side has
cheap tape rigidity — inside Bernstein's Theorem 3 it is PROVED that a
positive integer's word `z` is never tape-finite-or-cofinite; the
asymmetry is structural (the word is the shift's expanding coordinate,
the seed the contracting one) — all the difficulty of TIF\* lives on
the seed side. (4) The autonomous single-orbit digit-avoidance genre's
difficulty bar is the Erdős 2^n-ternary conjecture (open since 1979);
adaptivity cuts both ways against it: it destroys the sampling-rigidity
slack but supplies the hop identity, which the Erdős problem lacks.

## What would sharpen it

The tape lead's untranscribed classical citations can be pinned to the
hashed primaries above at its next touch (its owner's pen). Beyond
that: any published movement on the open half of the Periodicity
Conjecture, or any digit-reading statement for solenoidal isometries of
Z_2, re-prices this lead — the standing hunt names those two genres.

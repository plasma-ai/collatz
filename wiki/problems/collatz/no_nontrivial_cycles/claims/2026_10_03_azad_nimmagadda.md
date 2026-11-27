---
name: problems/collatz/no_nontrivial_cycles/claims/2026_10_03_azad_nimmagadda
title: Azad and Nimmagadda, no m-cycle with m at most 92
desc: |
  Azad and Nimmagadda's Lean theorem Collatz.Hercher.collatz_m_ge_93: from
  Barina's verification below 2^71 and Simons–de Weger's Theorem 3 taken as
  hypotheses, every nontrivial cycle of the shortcut map has at least 93
  local minima. Unrefereed, unbuilt here; partial.
authors:
- Azad
- Shastri L. Nimmagadda
status: claimed
claim: proved
scope: partial
published: 2026-10-03
submitted: null
links:
- url: https://github.com/azadveersingh/hercher-lean
  kind: formalization
  date: 2026-10-03
created: 2026-11-25T05:12:16Z
updated: 2026-11-25T08:37:20Z
---

***

**Claim.** For the shortcut map T, T(n) = n/2 for even n and (3n + 1)/2 for
odd n (the repository's `Collatz.T`), let `nextMin n` be the iterate of an
odd n reached after its run of odd steps and the following run of even
steps, the next local minimum. An m-cycle datum (`MCycle`, after Hercher's
Definition 6) is m local minima n_i, each followed by k_i ≥ 1 odd and
ℓ_i ≥ 1 even steps reaching the next, with K the sum of the k_i. The Lean
theorem `Collatz.Hercher.collatz_m_ge_93` (`formal/Collatz/HercherM93.lean`)
assumes three hypotheses: `hver`, every 1 ≤ n < 2^71 reaches 1 under T;
`hSdW75`, no m-cycle datum with m ≤ 75 has all its minima above
X_0 = 695 · 2^60; and `hSdW`, for 76 ≤ m ≤ 92 every m-cycle datum with all
its minima above X_0 has K at most 2.55 · 10^17 for m = 76 and 77,
1.3993 m δ^m for 78 ≤ m ≤ 90 and 1.4784 m δ^m for m = 91 and 92, with
δ = log 3 / log 2. It concludes that for every odd y ≠ 1 with
`nextMin^[m] y = y` and m ≥ 1, m ≥ 93. Every cycle of T other than {1, 2}
passes through an odd local minimum other than 1 whose orbit of minima
closes after the cycle's number of local minima, so in the problem's terms
every such cycle has at least 93 local minima: no m-cycle with m ≤ 92
exists. The hypotheses `hSdW75` and `hSdW` restate parts (b), (c) and (d) of
Simons and de Weger's Theorem 3 in their 2010 version 1.44, rounded up at
m = 76 and 77 and weakened to minima above X_0; the hypothesis file calls
them Theorem 3(c)–(e), while that version prints the parts (a) to (d). The
m ≤ 91 part is `Collatz.Hercher.hercher_m_ge_92`
(`formal/Collatz/HercherBridge.lean`), from verification up to X_0 and the
same hypotheses, which the README calls a machine-checked proof of
Hercher's result as his 2026 corrigendum corrects it. The case m = 92
follows, by its docstring, the window exclusion of Wang's Zenodo preprint
(10.5281/zenodo.21670936) with a wider window: cycles whose minima all
exceed 16 · 2^71 are closed by the bootstrap, and a kernel-checked search
excludes a least minimum in (2^71, 16 · 2^71].

**Covers.** Rungs 1 through 92 of the local-minimum ladder of
[[problems/collatz/no_nontrivial_cycles/_index|the cycle problem]]: no
cycle of T on the positive integers other than {1, 2} has at most 92 local
minima, one rung beyond
[[problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher's
accepted exclusion through m = 91]] and inside the ranges of
[[problems/collatz/no_nontrivial_cycles/claims/2026_06_18_wang|Wang's
earlier preprint claim through m = 95, whose window exclusion its m = 92
case follows]] and of
[[problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|Alick's
earlier, pending claim through m = 101]]. Left open: every m ≥ 93,
divergent trajectories, the negative integers.

**Depends on.**
[[../library/barina_2025_improved_verification_limit/section_6|Barina's
published verification that every positive start below 2^71 reaches 1,
which is `hver`]], and
[[problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|the
Simons–de Weger page, whose Theorem 3 in version 1.44 supplies `hSdW75` and
`hSdW`]], parts that page records as resting on the authors' unrefereed
2010 update beyond m = 68. Both enter the Lean theorem as hypotheses and
are not proved there. The rest is the repository's own Lean proof and
consumes no other wiki page.

**Dating.** The page is dated by the repository's creation and its only
commit, tagged `v1`, both on October 3, 2026 (GitHub API, read
2026-11-25); the date the repository became public is not recorded there.
The README names a paper by the two authors, *Collatz cycles have at least
93 local minima: a formal proof* (2026), whose version it identifies with
the tag; the paper was not found in a search on 2026-11-25.

**Acceptance.** None recorded, so the claim stands as claimed. The work is
unrefereed and has no Palomar entry (registry search, 2026-11-25), and
GitHub records no workflow run for the repository. The repository's only
commit carries a co-author trailer naming Claude Opus 5.5, an AI system;
the README names no AI assistance. The
`formal/lean-toolchain` file pins `leanprover/lean4:v4.34.1`, with Mathlib
at the same tag, outside the range that the advisory of 2026-08-02 on a
Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. The README reports that the axioms
of `collatz_m_ge_93` are only `propext`, `Classical.choice` and
`Quot.sound`, and that the code contains no `sorry` and no `native_decide`.
These are the authors' checks, reported here and not counted: the corpus
has not built, replayed or audited the development, and no corpus Lean
module adapts it, so the `formalization` link records the development
without formalized evidence.

**Read depth.** Read on 2026-11-25 at the tag `v1`: the README; the
`lean-toolchain` and `lake-manifest.json` files; the statements and
docstrings of `collatz_m_ge_93`, `no_cycle_92` and
`minima_ge_of_verified` (`HercherM93.lean`) and of `hercher_m_ge_92`
(`HercherBridge.lean`); the definitions of `T` (`Residues.lean`), `oddLen`,
`evenLen`, `nextMin` and `toMCycle` (`HercherBridge.lean`), `MCycle`
(`HercherBound.lean`), and `X₀` and `sdwUpper` (`HercherCert.lean`). The
proofs, the certificate modules and the m = 92 search were not read, and no
Lean was executed here. This page claims the theorem as stated and nothing
about its proof.

---
name: research/spine_potential/paid_excursion/paid_ancestry/evidence
desc: "Exact finite payment, GE, inverse-word and transport checks with all original controls retained."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/paid_excursion/paid_ancestry/evidence

[[research/spine_potential/paid_excursion/paid_ancestry/_index|..]]

[[research/spine_potential/paid_excursion/paid_ancestry/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/evidence/main.py

Full and quick modes have identical coverage. The driver uses the shared
Checker; every helper obligation raises on failure even under -O.
All decisions use Python integers and fractions. Floating values are
display diagnostics only. Dependencies are the standard library and
the repository tools harness. Runtime is a few minutes under 1 GiB.

The entry point regenerates every intermediate object before any later
check reads it. All products go to ignored output/. Cached success,
private scratch files, revision pins and old census counts are not
inputs. The small assets/chains.json lists exact (m,u,z,N) path inputs;
each is replayed literally and refactored. They are selected finite
stress chains, with no assertion of covering an interval of endpoints.
The original eleven optima and large repetition-avoidance original are
read from their existing path-based evidence assets, not duplicated.

Coverage includes:

- Complete repeated-interval and primitive-boundary matching-factor
  payments at eleven prescribed optima and 22 named chains.
- Five prefixes of the same retained 4094-bit positive source, with
  exact repeated and original-source payments.
- GE input residues, the next-block boundary, extra-carry controls,
  four finite Thue-Morse realizers and one de Bruijn realizer.
- All primitive words through 14 odd steps, and the exact joint
  A/B cylinder intersection through 32 odd steps. This is a word
  search, not a positive-endpoint census.
- Complete closure under every primitive edge with at most 32 odd
  steps at the two fixed-source stress endpoints. The per-edge
  cutoff is explicit; no upper bound on full ancestry is returned.
- Literal short-gadget counterfamilies at r=1,2,4,8,16,32,64,
  every local transport on the two stress chains, and exact
  original-prefix copy controls including native negative and five.
- All 90 possible positive ancestors below 91 through first coefficient
  dip; the exact six-node tree; and three complete bounded closures
  for the long-gadget CRT shadow family.
- The -1 live-word shadow through 56 odd inverses and finite Haar
  word moments through odd budget eight, with no infinite inference.
- The existing eleven exact phase optima, selected mu0 corrections,
  reflection controls, and repeated odd cores at the unchanged 27.

The [[research/spine_potential/paid_excursion/paid_ancestry/transport|inverse enumeration proof]]
justifies finite completeness at the stated odd budget. Exhausting a
declared state cap is an error. Analytic statements and uniform
counterfamilies have their author proofs on L9019-L9023. Passing this
entry point grants no independent tier and proves neither GAP M,
GE avoidance nor L529.

`assets/README.md` and `util/README.md` describe the files in those
folders.

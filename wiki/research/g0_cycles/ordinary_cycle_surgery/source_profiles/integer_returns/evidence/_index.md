---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence
desc: "Exact checks of integer graphs, native returns, symbolic asynchronous mixing, actual-path admission and escape flux."
tags: []
sources: []
created: 2026-10-29T03:56:00Z
updated: 2026-10-29T06:55:01Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py
```

The standard-library helpers use integers and exact fractions; the entry
point uses the repository Checker. Every failed obligation exits nonzero,
including under optimized Python. The full run normally takes a few
seconds, is single threaded and stays below 2 GiB. There is no quick mode.
Outputs are disposable and written only under ignored `output/`.

The eight reconstruction legs check the complete declared domains:

- `fixed_clock.py` recomputes all centered-box paths and exact duals,
  local ordinary division/valuation exits, complete canonical native
  graphs and the signed/multiplier controls. It reads the inherited
  positive source list at the neighboring
  `boundary_carries/literal_cones/evidence/assets/literal_cone_inputs.json`.
- `dictionaries.py` separately iterates every candidate initial carry
  in the three thirty-source dictionaries and checks the actual cofactor
  polynomial factor and the twisted modulus.
- `multilap.py` reconstructs every one of the 54 target rows, its
  three source-clock seams, native residue, canonical bounds and
  primitive-rank comparison.
- `minimum.py` compares traces with full word enumeration, reconstructs
  all nine and all 93 smaller-seed trajectories, checks the complete
  263-vertex potential, exact all-parameter pole coefficients, affine
  power tests, minimum moment and native controls.
- `reset_graphs.py` reconstructs both complete J=0 graphs and every
  target word, checks the nonzero reset moments, the explicit J=4
  witness and every local binary row in the declared interval.
- `binary_sources.py` enumerates every primitive indexed binary source
  through K=15 with D>0,A<2K and checks the retained nonbinary target
  for each full native modulus. Its 17734 sources occupy 42 count cells
  and 67 modulus groups.
- `escape_flux.py` reconstructs all seven native19 graphs at J=0,...,6,
  their least potentials, scalar and reciprocal flux identities, the complete
  six-seed first-return forest, all declared reflections and dilations, and
  every unordered mixed-phase pair for four retained complete sources.
  Its positive dilation range is only h=1,...,12; negative heights cover
  every legal negative height for the c14303 source. Every terminal cycle
  and the complete 17-row mixed target are independently reconstructed
  by affine numerators, literal rows and exact valuations.
- `asynchronous_mix.py` verifies the four endpoint-parameter identities
  as sparse exact polynomials in 2^(-a),2^(-b). It also checks 1008 cases
  with each endpoint in its declared six-value range and each of seven
  common words, including 1003 cases with positive determinant, four
  high-minimum examples, and a rank/minimum separation example. For four
  odd-period sources it exhausts every cyclic cut and output allocation,
  including empty connectors and all forced rational weights, by a complete
  literal numerator decoder. It checks actual-path content admission, the
  signed nonunit pole certificate and every moving scalar-carry row.

The entry point additionally reconstructs forty explicitly retained native
source/target pairs. Their original discovery used odd c<=199 and initial
states at most 50000; it was not an exhaustive source classification.
Only the literal pair witnesses and exact target bound are replayed.

## Input provenance and logical scope

`assets/centered_*.json` contains proposed integer paths and exact rational
dual certificates. A numerical optimizer was only a discovery aid; the
replay uses no optimizer and re-enumerates the entire stated box before
checking its dual. `dictionary_*.json` contains the actual thirty source
words and successful target paths, not just counts. `cofactor_factor.json`
holds the exact source, cofactor and polynomial divisor.

`multilap_cycle.json` gives every literal state, exponent, height and
source-clock cut for the 54-row witness. `native_187_trajectories.json`
gives the guarded source and all 93 complete smaller-seed trajectories;
the checker independently regenerates them. The finite seed classification
supports the written all-period reduction in L10819. `binary_sources.json`
contains a target for each finite source modulus. `native_binary_targets.json`
contains only the forty exact source/target pairs and their discovery bounds.

`escape_flux_inputs.json` contains the four complete sources and forcings,
the finite scale and dilation ranges, and every state and exponent of the
strict mixed target. `asynchronous_mix_inputs.json` contains the four guard
words and exact cut-domain counts, parameter ranges and common words,
high-minimum examples, rank separator, binary-target sum counterexample,
nonunit pole certificate and moving-carry target. These proposed witnesses
were obtained by exact finite exploration. The replay reconstructs their
mathematics; no saved success output is consumed. The all-parameter proofs
are written in L10821 and L10822, not inferred from the sampled native cases.

The general carry, trace and reset theorems are proved in L10817, L10818
and L10820. L10821 supplies conditional strict rank returns on its stated
languages; L10822 gives bounded potentials under global absence of a smaller
actual cycle. These finite checks do not prove a universal ordinary
strict-return supplier, arbitrary-source coverage, or L526.
All evidence is author-recorded; separate implementations here do not
constitute independent mathematical review.

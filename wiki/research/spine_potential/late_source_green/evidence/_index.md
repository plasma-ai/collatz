---
name: research/spine_potential/late_source_green/evidence
desc: "Exact finite certificates, complete small-endpoint rows, and bounded falsification probes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:38:36Z
---

# research/spine_potential/late_source_green/evidence

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/evidence/main.py|main.py]]: ...

[[research/spine_potential/late_source_green/evidence/produce.py|produce.py]]: ...

***

From the repository root, run the complete retained check:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/evidence/main.py
```

The repository Python environment supplies NumPy and `tools.Checker`; nothing
is downloaded. Expected runtime is tens of seconds, single-threaded, below
4 GiB. The default runs all declared checks. `--quick` omits the complete
nine-million-source row calculation and explicitly reports reduced coverage.
`--section controls`, `--section witnesses`, `--section envelope`,
`--section transport`, and `--section rows` select the
documented independent parts. Failures produce nonzero exit even under
`python -O`. Rational decisions use integer arithmetic; floating output is
diagnostic only.

The entry point checks:

- The x=13 local spike and x=20 even-resolvent reset, moving renewal-spike
  and all-odd families, and ordinary finite Green sums for 27,31,63728127.
- Exact finite renewal boundaries, actual cycle tails at finite horizons,
  even conjugation, odd inverse guards, and the native minus/five controls.
- The exact constants in the two-renewal bound, lift identities, and a
  non-Collatz size-window countermodel.
- Fourteen `operator_witness_*.json` certificates, comprising 111 source
  terms, for the specified full and exterior finite-depth failures.
- Sixty-six `single_term_witnesses.json` certificates, each replayed with
  its original source, endpoint, odd count, total time and valuations.
  Their depth counts are 2,1,1,2,20,40 at depths 12,13,14,15,16,17.
  Each remains exterior and its one term exceeds the entire allowed row.
- The complete forward closures of the declared 4249 seeds at sampling
  depths 1,2,4,8,12,16,24,32. Exact rational fourth powers compute the
  least maximum envelope on each finite graph. A separate source-pulse
  construction gives exactly the same values and checks every completed
  outgoing boundary. These are finite lower enclosures, not global bounds.
- Complete dyadic source bands through B_12 for the still-open window
  cohorts at depths 1,2,4,8,16, including the exact B_4 growth witness.
  Every retained source is followed to its own window closure; an
  exhausted finite guard is an error, never an inferred closure.
- All-odd transport of 4116 stated sources, each with 65 shifted future
  coefficients checked, and complete initial binary bands B_0 through
  B_12 for the joint prefix moment. Rational certificates check the
  three-renewal half-moment constants and the failed fourth-step majorant.
- The entire two-renewal maximum envelope at endpoint 433: every source
  below 10000 is enumerated and every larger source is bounded by the
  positive-carry power tail. Sources 111 and 27 give the exact later-path
  failures. This is a complete single-endpoint result, not a global bound.
- Complete source bands B_3 through B_6 for squared maximum-envelope
  gains through 16 renewals, including every intervening ordinary step
  and repeated cycle step. Rational square-root intervals certify the
  B_4 increase after its third renewal; no later tail is declared zero.
- Modular fixed-clock counterexample certificates at depths
  1,2,3,4,8,16,32,64, and direct large-integer replay through the listed
  depths at most 8. These are checks of the formulas; the proof establishes
  all fixed depths.
- The complete source range 3 through 9,000,000 at depth 16 and endpoints
  3 through 40, with exact upper fourth roots and the analytic all-source
  remainder. `row_parameters.json` declares this coverage. Required
  finite contributions are regenerated, never read from a success cache.
- The finite structured panel, retained inverse sources, and the seven
  prescribed excursion phase panels. Their surviving half-factor tests
  are single-source lower estimates, not upper row certificates.

The structured file holds 76 integers selected by earlier finite source
tests; the entry point adds the explicitly defined moving families and named
controls, giving 155 distinct sources. Their only evidentiary role is that
each is a prescribed positive integer whose trajectory is recomputed.
The operator certificates were discovered by enumerating sources up to
65,536; only their distinct exact witnesses and their lower-root numerators
are needed to replay the counterexamples.

`inverse_sources.json` retains 180 actual source witnesses from the bounded
odd-jump constructor. It records endpoints, depths, sources, odd counts,
and ordinary times, not cached verdicts. Each is replayed forward. The
constructor has positive waiting exponents at most 8, inner width 24,
five even-tower representatives, outer width 8, and a 4,096-bit source
cutoff. Targets are 13,20,40,2308,7547108969323217 and (3^J-1)/2 for
J=16,32,64,128,256; depths run through 20. Endpoint 20 has no predecessor.
The optional `produce.py` reruns this heuristic discovery and prints proposed
inputs. Pruning never supplies an upper bound on discarded paths.

Five of the seven excursion origins are the integers
180352746940718527, 104899295810901231, 28019077177231758495,
1980976057694848447, 2358909599867980429759, selected from the displayed
headings of [a public Collatz computation page](https://ericr.nl/wondrous/).
The other two are 93571393692802302 and 63728127. No record claim or
theoretical result from that page is a premise. Every used trajectory and
coefficient is independently recomputed by the entry point, with a
1,600-phase exhaustion guard. No network access is used by evidence.

The single-term sources were selected by direct finite source searches
and a bounded inverse-trajectory search. Only the actual integer sources
and their replayed fields enter the refutations; search scores and stored
decimal ratios do not certify an inequality. The
[[theory/spine_potential/L8936_nonstrict_exterior_comparison/_index|depth-16 counterexample]]
alone refutes the uniform exterior comparison.

The analytic scope is stated by
[[theory/spine_potential/L8939_complete_small_endpoint_rows/_index|L8939's finite-endpoint theorem]]
and [[theory/spine_potential/L8940_finite_green_polynomial_failures/_index|L8940's exact finite-depth failures]].
Nothing here certifies the global maximum-envelope norm or the original
late-source Green norm. The
[[theory/spine_potential/L8942_maximum_envelope_source_consumer/_index|maximum-envelope consumer]]
is an analytic conditional theorem, not a consequence of the finite graph.
The [[theory/spine_potential/L8943_all_odd_source_transport/_index|source transport identity]]
and [[theory/spine_potential/L8944_three_renewal_dyadic_half_moment/_index|three-renewal bound]]
are analytic results with the finite algebraic checks described above.
Their [[research/spine_potential/late_source_green/source_transport|full moment-packing consumer]]
has an unproved all-depth hypothesis.

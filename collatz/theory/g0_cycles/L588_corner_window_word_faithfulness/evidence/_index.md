---
name: theory/g0_cycles/L588_corner_window_word_faithfulness/evidence
desc: |
  Machine evidence for L588, single-driver shape: one standard-library
  main.py in exact integer/Fraction arithmetic certifying the log and
  continued-fraction enclosures, the complete 44-stretch upper one-sided
  ladder with its partition property, the threshold envelope maximum and
  margin, the exact corner floor and window endpoints, the above-floor
  frame bounds, the frame-free sub-horizon envelope through j = 122, and
  the orbit anchors. Exit 0 = every printed assertion passed.
tags: []
sources: []
created: 2026-07-29T22:10:33Z
updated: 2026-09-17T18:00:24Z
---

# theory/g0_cycles/L588_corner_window_word_faithfulness/evidence

[[theory/g0_cycles/L588_corner_window_word_faithfulness/_index|..]]

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/_index|verify/]]: Independent harness and verification report (refuted-as-stated on the unqualified first-descent
sentence, exact witness x = 1; the framed theorem and its numerical
certificates survived); four disjoint legs plus a driver, each with
a planted flipping control. repaired_dossier_regrade/ holds the later
independent regrade harness of the repaired dossier.

***

Run:

```sh
python3 main.py
```

The default run is the full check and takes a couple of seconds. `--quick`
lowers only the brute-force and orbit anchors; every claim-bearing
continued-fraction and corner-window certification still runs. `--output`
redirects the human-readable summary, so an independent verifier can rerun
without overwriting a supplied artifact.

Every deciding comparison is an exact integer or `Fraction` comparison;
decimal strings in the output are display only, and the driver says so on its
last line. What the run certifies:

- **Enclosures.** `ln 2 = SUM 1/(k 2^k)` and `ln(3/2) = SUM 1/(k 3^k)` to 700
  terms with the proven geometric tails, giving `alpha = log_2 3` to better
  than `1e-200`; the continued fraction is extracted only where both interval
  endpoints share a floor, so every partial quotient is certified.
- **The ladder.** Every upper rung below `J = 137528045312` with its
  unimodular lower partner and a directed rational error interval; that the
  ladder terminates exactly at the excluded horizon; and that its half-open
  stretches start at `q = 1` and tile without a gap — the partition property
  the completeness argument rests on.
- **The envelope.** The per-stretch bound and its global maximum, asserted
  strictly below `X_w = 8.32e21`, with the margin printed; then the sharpened
  maximum from the refined lemma, asserted self-consistently below the lower
  floor `X_s = 4.4e21` with that floor's own carry multiplier, together with the
  improvement factor.
- **The refined lemma.** `delta(j) >= ceil(j/q_t) d_t` exhausted on every index
  below `10^6` in its own stretch — with the `j = k q_t` cases decided by an
  integer comparison, since there the two sides are equal as reals, and with
  `k d_t < 1` asserted throughout.
- **A redundant finite anchor.** An independent scaled-integer scan of every
  `j <= 10^6` whose running minima of `ceil(j alpha) - j alpha` must land
  exactly on the predicted rungs; its last record is `190537`, and at that reach
  8 of the 44 stretches carry no finite anchor. `--deep-anchor LIMIT` pushes the
  same predicate further with a 2^96-scaled proxy whose every deciding
  comparison must clear a certified error margin of `2(LIMIT+1)` scaled units —
  ambiguity aborts the run — and whose recorded proxy values must agree with
  the rungs' certified error intervals. `--deep-anchor 6586818670` reaches
  ladder rung 43 of 44 in about ten core-minutes;
  `--deep-anchor 137528045311` scans every index below the horizon in a few
  core-hours (`--anchor-workers` splits it over processes; the chunked scan is
  merged exactly, so the result is independent of the worker count) and anchors
  all 44 stretches: the running minima over the whole range `1 <= j < J` land
  exactly on the 44 rungs, so the ladder-completeness inequality the envelope
  consumes is finitely verified over its entire domain, independently of the
  lattice lemma.
- **The corner floor.** `Lambda = A ln2 - K ln3` enclosed positive, the
  two-term directed enclosure of `e^Lambda - 1`, the `(2/3)^K < 2^-1000`
  premises, `floor(T')` with both endpoint floors agreeing, `T' > X_w`,
  `T' > 1.35 X_w`, the explicit odd window endpoints, and `X* < 2^74`.
- **The horizon obstruction.** The error at `j = J` and the resulting envelope,
  asserted above the corner floor.
- **The frame-free sub-horizon.** Statement item 4's realizable-word envelope
  `RHO(j, c) = 3^{j-1} + SUM 3^{j-1-i} min(2^{c-(j-i)}, 4^i X*)` tested at
  every `1 <= j <= 122` and every admissible `c`, all exact integers, with
  the recorded worst cases asserted (`j = 41` at `c = 65`; `j = 121` at
  `c = 192`, the tightest index; `j = 122` at `c = 194`); the first failure
  located exactly at `(j, c) = (123, 195)`; the cap-ceiling certificate there
  (the extremal chain assignment's exact carry `3^122 (1 + 2^73) - 2^195`
  already meets the floor times the gap, so every cap-derived envelope fails
  at `j = 123`); the exact bracket `(3/2)^125 < T'_odd <= (3/2)^126`;
  `c_j >= 195` at any word-descent `j >= 123` from `2^194 < 3^123`, with the
  realizing class modulus `2^{c_j+1} >= 2^196` against the window width
  (`< 2^73`); the modulus exhibit (the length-17 word of `x = 165` is
  invariant under `+k 2^28` and broken under some `+k 2^27`, likewise
  `x = 7, j = 6` under `2^14` versus `2^13`); and a frame-free brute-force
  cross-check of item 4 on window sub-bands through the full sub-horizon,
  with the off-window control `x = 165` confirming the harness detects the
  known frame-deletion failure at `j = 17`.
- **Orbit anchors.** The transfer identity on deterministic orbits;
  first-word-descent threshold semantics for every odd `x <= 20000` with
  ascent faithfulness checked at every earlier index; the `x = 1` boundary
  where the threshold is attained; the `3x-1` sign control; the `x = 165`
  frame-deletion witness together with the certificate that it does not lift
  above the floor; the above-floor carry bound and threshold envelope on
  complete orbit prefixes with the prefix minimum in place of `x`; and the
  word-level frame test, which checks that the integer condition
  `x 3^i > floor 2^{c_i}` over a proper prefix really does force
  `min_{i<j} x_i > floor` at five different floors.

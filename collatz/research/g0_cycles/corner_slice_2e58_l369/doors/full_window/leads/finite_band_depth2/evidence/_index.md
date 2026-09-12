---
name: research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/evidence
desc: |
  Exact evidence for the finite-band count: an adaptive cylinder union,
  a bounded recount with complete candidate accounting, direct orbit walks
  at cylinder endpoints, the global threshold bound, the forty-family
  reproduction, small-cell identities and the Haar comparison, with three
  planted controls.
tags: []
sources: []
created: 2026-09-11T23:16:00Z
updated: 2026-09-11T23:16:00Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/evidence

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/evidence/main.py|main.py]]: ...

***

`main.py` delegates all options to
[[theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/_index|L718's
canonical evidence driver]]. That driver uses exact Python integers and
`Fraction` in every decision and the
shared `tools.Checker` harness; there is no random sampling and no Python
`assert` statement. Its inputs are the two tie-audited band edges of L369 and
the cell constants, pinned in the source with their provenance. Its legs:

1. the phase interval and population from the edges, against L369's certified
   count;
2. Lemma 1's closed-form residue classes against the profile definitions on a
   deterministic grid of phases inside and outside the band;
3. the fire-cylinder union, with closed-form and lift-by-testing residues
   compared at every node in the default mode (explicitly skipped in the
   split-automatic control), disjointness of all retained classes, and the
   integer `e_0` formula against rational search; a separate bounded
   rectangular recount checks the totals and accounts for every candidate
   as firing or surviving; the first and last member of every occupied
   cylinder are checked by direct odd-map iteration;
4. brute force over sub-intervals at both band endpoints and in the interior
   against the partition restricted to the same sub-interval (three blocks of
   `2 * 10^5` phases in quick mode; five blocks of `10^6` in the full run);
5. Lemma 5's integer bit-length bounds and `D_2 + 2 E_2 <= (K - 20)/2` on
   every candidate, including members with larger jumps inside the `d` and
   `e` tails; both crossings lie before `K`; parity and `e_0` minimality;
6. the forty-cylinder instance as ten cylinders with `e_0 = 1`, its exact
   count and periodic mass, and the separate family refinements
   `(7,1,31,1)` (the common phase modulus `2^11` instead has 654 classes);
7. on small cells, the word-based depth-two partial sum against the closed
   form and the displacement identity, `P_2 <= S(w) - N`, the conditional
   certificate whenever the threshold holds, a positive count of instances
   where `alpha_2 > 1` but the threshold fails and no kill follows, and the
   band inequality `x Delta - N <= N q^r` on real small cells;
8. the capped Haar sum `shat_2` (`g <= 90`, `h <= 140`) by this program's own
   enumeration against L620's truncated display, the cutoff for the Haar
   threshold-tail bound, and the strict comparison
   `9 < N_20 (1-sigma_2) - C_2 < 10`. These are comparison checks, not the
   basis of the finite count.

Three planted controls must exit 1: `--control split-automatic` splits the
automatic events `d >= 1`, `h >= 1`, `e >= 1` (the count then halves per level
and brute force catches it); `--control small-K` replaces `K` by `500` so the
sufficient threshold guard must fail; `--control omit-upper` drops the
inclusive last phase from the adaptive construction, and exact whole-band
accounting must fail.

Run from the repository root:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/evidence/main.py
```

Add `--quick` for smaller brute-force blocks. Exit 0 means every stated check
passed. The proof sketch supplies the exhaustive reduction and threshold
argument; the program checks their finite arithmetic and counts. This is
author evidence for band 20, not an independent audit of L620. The band is
not cleared, and there is no conclusion about `m = 92` or Collatz.

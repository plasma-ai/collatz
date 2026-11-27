---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/evidence
desc: "Exact finite checks of first-entry groups, stopped renewal, noncyclic witnesses, coupled transport, source phases, and trace loss."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:26:07Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/evidence

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/evidence/main.py
```

`main.py` uses the repository's `Checker` and `evidence_parser`, Python
integers, and exact rational arithmetic. It requires no external paper,
compiler, network, or private input. Its expected runtime is under two
minutes and memory use is below 2 GiB. Failure is nonzero under ordinary
Python and under `python -O`. The default is the full check. `--quick`
reduces Haar depth from 13 to 8, rectangle depth from 9 to 6, and omits
the six source-200000 censuses; all other clauses remain enabled.

The retained `assets/finite_fixtures.json` contains exact first-entry and
phase records obtained by forward enumeration, plus the six census counts
and the rational window payment. These are comparison inputs, not success
receipts. The checker reconstructs them from the positive integer map;
no cached pass is read. It writes no output files.

## Checked clauses and limits

- For the distinct 27 prefix through time 59, complete the orbits of
  sources through 64 to their first repetition and compare their first
  actual entrance labels. Compare 54 finite stopped renewal identities
  against direct inverse enumeration, with both constant and harmonic
  source weights, horizons before, at, and beyond the backbone length,
  and discounts 1, 1/2, and 9/10.
- Compute inverse-clock maxima for endpoints 6154 and 9232 by completing
  all sources through 9232. Positive carry excludes a clock exceeding
  one from a source above its endpoint, so the maxima are all-depth,
  not depth-cutoff assertions. They are both one. The time-43-to-45
  normalized side payment is exactly
  `43980465111040/5559060566555523 < 1/100`, while the backbone clock
  ratio is 9/4. This refutes that short-window payment, not all eventual
  payments on a hypothetical divergent orbit.
- Complete first-entry labels through source 200000 for the six prefixes
  ending at first descent below 27, 703, 77671, 255, 4095, and 65535.
  Check occupied groups, far-entrance counts, and the multiplicity of
  the stated comparable-state assignment. A source completion guard
  fails rather than inferring nonarrival if it is exhausted.
- Verify noncyclic power-of-two endpoint families for both local-potential
  obstructions; exact sample inequalities use exponent 1/2. The proofs
  cover every fixed exponent below one by a limit argument. Check the
  five-multiplier odd family, the minus-sign cycle, and the affine ray.
- Compute complete ternary-period first, diagonal, and square moments
  through depth 13. Independently check the general affine-pair recursion
  on slopes 1, 3, 9, 27 and intercepts -12 through 12 at seven depths:
  700 substitutions. These are complete finite periods, not a uniform
  bound over depth or a positive-interval discrepancy theorem.
- Check 35 moving-lattice pair identities through depth 6 against direct
  source-labelled inverse enumeration, including singleton intervals and
  positive arguments with a negative intercept. Check twelve all-odd
  conductors with their true synchronous partner.
- Enumerate rectangle overlaps through depth 9, obtaining counts
  `0,0,0,1,5,17,49,130,328`. Check the depth-four area 1/48 and the
  actual paths from 19 and 56 to noncyclic endpoint 11.
- Follow sources through 128 for times 0 through 14, checking exact trace
  transport and loss. Positive carry gives a uniform omitted-source mass
  at most 1/128. Follow sources through 2048 on the 27 prefix to time 59,
  checking the original phase-zero pair and exact weighted moments.

## Finite phase calibration

At time 1, sources 27 and 82 are the two phase-zero sources under the cap
2048. Their normalized sum is \(91/2214\) and off-diagonal is
\(1/3321=2/(3\cdot27\cdot82)\). At times 10, 20, 30, 40, 45, 58,
and 59 there are twelve sources under that cap, with the same values

\[
W_M(x_M)/A_M=\frac{1102290993769554238513}{23385722257798768098000},
\quad
U_M(x_M)/A_M^2=\frac{36090057829499588576897}{44199015067239671705220000}.
\]

These are finite observations on the actual 27 trajectory, not limits on
a divergent orbit. Every infinite or asymptotic assertion in L7550--L7554
rests on its written proof with the stated dependencies. These author
checks do not raise their tier or prove the open side of an equivalence.

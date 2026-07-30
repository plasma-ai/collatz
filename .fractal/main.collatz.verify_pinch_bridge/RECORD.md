# Verification record

## Iteration 58.1 — lot 1

- **Frozen lot:** commit
  `363fde285d4b853069cfe1c820ea5d7b50278498`,
  `math/spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch/`.
- **Verdict:** `refuted-as-stated`.
- **Verdict-bearing report section:**
  `.fractal/main.collatz.verify_pinch_bridge/REPORT.md`,
  `## Lot 1 — band_escape_entropy_pinch`.
- **Structurally disjoint keeper:**
  `.fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py`.
- **Rerun instructions and counterexample proof:**
  `.fractal/main.collatz.verify_pinch_bridge/harness/lot1/README.md`.
- **Actual verifier output:**
  `.fractal/main.collatz.verify_pinch_bridge/tmp/execute/disjoint_default.txt`;
  mutation outputs share the prefix
  `.fractal/main.collatz.verify_pinch_bridge/tmp/execute/disjoint_mutation_`.
- **Exact defect:** the frozen \(O_c(N)\) finite-ramp inventory is impossible
  uniformly over all eventually band-locked words at fixed \(c\); order-\(m\)
  de Bruijn ramps give
  \(\binom m{\lfloor m/2\rfloor}\) same-length factors. The report also records
  the boundary-language equality gap and the false exact-arithmetic evidence
  descriptor.
- **Fence:** this verdict neither closes nor adjudicates L528.

## Iteration 58.2 — lot 2

- **Frozen lot:** commit
  `363fde285d4b853069cfe1c820ea5d7b50278498`,
  `math/spine_potential/L528_g2_prime_top_density_kill/routes/tape_anchor_bridge_package/`.
- **Verdict:** `refuted-as-stated`.
- **Verdict-bearing report section:**
  `.fractal/main.collatz.verify_pinch_bridge/REPORT.md`,
  `## Lot 2 — tape_anchor_bridge_package`.
- **Structurally disjoint keeper:**
  `.fractal/main.collatz.verify_pinch_bridge/harness/lot2/verify_lot2.py`.
- **Rerun instructions and failing-input inventory:**
  `.fractal/main.collatz.verify_pinch_bridge/harness/lot2/README.md`.
- **Exact rerun command:**
  `cd .fractal/main.collatz.verify_pinch_bridge &&
  python3 harness/lot2/verify_lot2.py`.
- **Actual verifier output:**
  `.fractal/main.collatz.verify_pinch_bridge/tmp/execute/disjoint_lot2_default.txt`;
  mutation outputs are
  `.fractal/main.collatz.verify_pinch_bridge/tmp/execute/disjoint_lot2_mutation_bridge-plus.txt`
  and
  `.fractal/main.collatz.verify_pinch_bridge/tmp/execute/disjoint_lot2_mutation_denominator-plus.txt`.
- **Exact defects:** the frozen unqualified two-prime nesting sentence is
  false at the valid prefix `d=(1,2,1), g=(1,1)`: dyadic residues nest
  (`29 mod 8 = 5`) but ternary residues do not
  (`25 mod 3 = 1 != 2`). The L568 consequence omits that row's unproved
  exhaustive lift/anchor-carrying inventory hypothesis. Independently, the
  card's expressly load-bearing tier-0 demand-law consumption fails
  verify-charter clause (e).
- **Surviving fragment:** the affine bridge, both pointwise congruences,
  dyadic nesting, the universal return-index biconditional, all hand numbers,
  finite counts, and twin cycle survived independent derivation and disjoint
  reproduction.
- **Fence:** this route verdict neither closes nor adjudicates L528.

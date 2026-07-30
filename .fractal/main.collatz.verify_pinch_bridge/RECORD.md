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

Lot 2, `tape_anchor_bridge_package`, remains deliberately untouched for the
next iteration.

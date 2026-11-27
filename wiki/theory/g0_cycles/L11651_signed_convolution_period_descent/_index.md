---
name: theory/g0_cycles/L11651_signed_convolution_period_descent
desc: "Signed literal convolution preserves the full conductor, and a proper actual target period pays rank without a convex maximum bound."
tags: []
sources: []
id: L11651
statement: |
  Let w,f be positive exponent words of length K and total A with D=2^A-3^K>0, and let S,H be extended prefixes with S_0=H_0=0. Let rational beta_t, 0<=t<K, have denominators coprime to D, without a sign restriction. Suppose integer carries c_j give permuting labels sigma(j)=j-c_j modulo K and exact rows sum_t beta_t 2^S_(j-t)=3^c_j 2^H_(sigma(j)) for every j. Then C(f)=(sum_t beta_t 3^(-t))C(w) modulo D, with every prime power retained, and the reduced unit-forcing conductor of f divides that of w. If d>0 is odd and w is a primitive positive odd integer cycle at forcing d, the whole target at the same forcing is a positive odd integer cycle. If its actual primitive period is proper, K'<K, it has smaller original rank regardless of coefficient signs. In particular an ordinary source with A<2K and such a proper-period target gives a nontrivial positive ordinary descent. The decorated prefix inverse remains valid; no same-period maximum decrease is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:57:18Z
---

# theory/g0_cycles/L11651_signed_convolution_period_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11651_signed_convolution_period_descent/_proof|_proof]]: Exact argument and scope of L11651.

***

**Statement.** Let w,f be positive exponent words of length K and total A with D=2^A-3^K>0, and let S,H be extended prefixes with S_0=H_0=0. Let rational beta_t, 0<=t<K, have denominators coprime to D, without a sign restriction. Suppose integer carries c_j give permuting labels sigma(j)=j-c_j modulo K and exact rows sum_t beta_t 2^S_(j-t)=3^c_j 2^H_(sigma(j)) for every j. Then C(f)=(sum_t beta_t 3^(-t))C(w) modulo D, with every prime power retained, and the reduced unit-forcing conductor of f divides that of w. If d>0 is odd and w is a primitive positive odd integer cycle at forcing d, the whole target at the same forcing is a positive odd integer cycle. If its actual primitive period is proper, K'<K, it has smaller original rank regardless of coefficient signs. In particular an ordinary source with A<2K and such a proper-period target gives a nontrivial positive ordinary descent. The decorated prefix inverse remains valid; no same-period maximum decrease is asserted.

**Standing.** Author-recorded proof, tier 0.
The [[theory/g0_cycles/L11651_signed_convolution_period_descent/_proof|complete argument]] carries the stated scope.
No independent verification or Lean warrant is claimed.

**Scope.** Signed coefficients remove a positivity requirement only when a separate proper-period target pays rank. Coprime same-count sources cannot use this period mechanism.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/_index|evidence contract]] separates exact certificate
replay from bounded discovery. It reads no scratch file or cached success.

## Roadmap

The statement is proved at author standing.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|ordinary-source sketch]] records the remaining target
selection and original-rank obligations; it supplies no uniform coverage.

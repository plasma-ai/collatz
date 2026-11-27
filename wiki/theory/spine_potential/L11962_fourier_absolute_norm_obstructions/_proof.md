---
name: theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_proof
desc: "Complete author argument for L11962 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_proof

***

Split the length-n residue sum into even and odd inputs. An even input
2y has image y; an odd input 2y+1 has image 3y+2. Substitute the
inverse of 3 modulo 2^(n-1) into the odd sum. Its phase combines to
exp(2 pi i k3^(-1)/2^n); its relative mass is p. The even mass is
1-p. This proves the recurrence with reduced frequencies. Direct
enumeration through n=10 checks the same convention numerically in
the evidence, but the substitution is the proof.

Every block has row absolute sum at most one by the triangle inequality.
For a fixed b choose the primitive frequency k=3^b and let n tend to
infinity. During those b steps all inversions of 3 cancel ordinary
powers of 3; the finitely many phase numerators stay bounded while
their denominators are at least 2^(n-b). All path phases approach
one. Applying the row to the constant incoming vector of norm one
therefore gives a value tending to the sum of its path probabilities,
which is one. This proves that the supremum is one. It says nothing
about contraction on the particular coefficient vector arising from
the original parity law.

For the second assertion, Fourier inversion gives

```text
sum_x h(x) f_n(x+d)
 = sum_k phi_n(k) H_n(k) exp(2 pi i kd/2^n).
```

Choose d so that an atom of mass w is at -1 modulo 2^n. Its first
n parities are all odd, and its contribution is
w z^n/a^n. All other contributions are nonnegative. The triangle
inequality proves the lower bound in the statement, and multiplying
by kappa^n proves its asserted growth.

Here -1 is a translate used to test a translation-insensitive norm;
it is not a positive Collatz counterexample. For a fixed-length
arithmetic-progression law the same argument applies. Thus discarding
every inter-frequency sign cannot yield a horizon-uniform direct
moment bound for an atomic law. It does not preclude finite-window
filter estimates or the signed difference of the two complete future
laws in L11963. The fixed-block and absolute-sum failures have distinct
causes, and neither is a refutation of the global comparison.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.

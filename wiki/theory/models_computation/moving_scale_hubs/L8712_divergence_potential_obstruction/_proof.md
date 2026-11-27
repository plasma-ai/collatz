---
name: theory/models_computation/moving_scale_hubs/L8712_divergence_potential_obstruction/_proof
title: "Exact finite contradictions for the divergence inequalities"
desc: "Positive rational weights cancel every interpolation knot and leave a negative right side on actual escaping integer sources."
created: 2026-10-27T22:27:07Z
updated: 2026-10-27T22:27:07Z
---

# Exact finite contradictions for the divergence inequalities

Write the claimed inequality as \(a_{A,n}z\le b_{A,n}\), where
\(b_{A,n}=1-2k_A(n)\), and \(a_{A,n}z\) is the sum of child
interpolants minus the source interpolant. For a fixed \(L\), writing
\(Ln=jA+s\), \(0\le s<A\), gives the exact source interpolation
coefficients \((A-s)/A,s/A\) at knots \(j,j+1\) of residue \(n\bmod9\).
The even child is \(2n\) when it is below \(A\). The odd child is
\((2n-c)/3\) exactly when it is a positive integer; it is automatically
odd, and only children below \(A\) are retained. These formulas determine
every coefficient rationally from \((A,n)\).

The exact inputs in `assets/exit_divergence_certificates.json` under the
[[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
provide the following positive rational combinations, using only rows from
actual escaping sources:

| c | L | Number of rows | Sum of weighted right sides |
|---|---:|---:|---|
| 1 | 16 | 21 | -3012508284548267/6587069889889039 |
| 1 | 32 | 32 | -3161078516551271/6992453770941484 |
| -1 | 16 | 16 | -5697769297/12309687270 |

For each row list, the checker verifies that every source is in the claimed
range and escapes its stated cutoff, every weight is positive, and their sum
is one. It then reconstructs the source and child interpolation coefficients
and verifies exactly

\[
 \sum_{A,n}y_{A,n}a_{A,n}=0,\qquad
 \sum_{A,n}y_{A,n}b_{A,n}<0.
\]

The weighted sum of the proposed inequalities is therefore
\(0\le\sum yb<0\), a contradiction. This is a finite rational proof of
the stated obstruction; the supplied inputs and the integer reconstruction
are required evidence, not a cached solver result. Because every column is
zero, allowing either sign of knot value cannot avoid the contradiction.

The corresponding unrestricted-row certificates are also retained as checks,
but the three escaping-source combinations above already prove the claim.
No statement about a larger continuous interpolation family rests on an
optimizer's infeasibility status.

## Why these inequalities were considered

If such a function satisfied the divergence inequality on every vertex of one
complete exit atom, summation would cancel all internal edges. There is one
outgoing boundary source \((2e-c)/3\). Thus it would give

\[
 2c_A(e)-v_A(e)\le F_{(2e-c)/3\bmod9}((2e-c)/(3A)).
\]

Here \(v_A(e)\) is the atom's cardinality and
\(c_A(e)=\sum_{n\in\operatorname{Atom}_A(e)}k_A(n)\), as in the
[[theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_index|source-injection construction]].

This explains the attempted reinforcement bound. The finite obstruction
blocks the stated interpolants at these cutoffs. It does not preclude a
potential with additional state, an eventual estimate avoiding these scales,
or a direct bound on the complete joint return graph. Those distinctions are
maintained in the [[research/models_computation/moving_scale_hubs/exit_returns|whole-target sketch]].

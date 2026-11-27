---
name: theory/g0_cycles/L2391_signed_transport_modes
desc: "Exact signed periodic transport and its full prime-power integrality criterion."
tags: []
sources: []
id: L2391
statement: |
  Let e,V be positive-integer exponent words for mx+b, m in {3,5},
  b in {1,-1}. Let e have length K and sum A, and V have length t
  dividing K and sum a=A*t/K. Set p=K/t, E_j(i)=sum of i exponents of e
        starting at j, M_ij=2^E_j(i), and d_i=2^E_V(i), for 0<=i,j<K.
        Assume det(M)!=0. The solution c=M^(-1)d gives mass-one literal
        signed transport to V's rational unit-forcing cycle and satisfies
        c_(j+t)=c_j*2^(E_j(t)-a). For every prime ell not dividing 2K,
        c is ell-integral iff rho_(V^p)(lambda)/rho_e(lambda) is integral
        at every root lambda of X^K-2^A in its unramified splitting field,
        where rho_w(X)=sum_i 2^E_w(i)*X^(length(w)-1-i).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:58:51Z
---

# theory/g0_cycles/L2391_signed_transport_modes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2391_signed_transport_modes/_proof|_proof]]: Exact signed periodic transport and its full prime-power integrality criterion. Proof and exact scope.

***

Formal periodicity allows a separate signed amplitude on each
      phase-shift orbit. It does not impose positivity across those orbits.
      The complete local criterion retains prime powers; solving for c
      alone supplies no denominator-free shorter target. The
      [[theory/g0_cycles/L2901_support_cover_obstruction/_index|nonnegative support obstruction]]
      keeps its own sign hypotheses and is not contradicted.

**Standing.** Author-recorded proof, tier 0. No independent verification or
Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py`. The
[[research/g0_cycles/primitive_parity_bridge/evidence/_index|evidence page]] states the finite checks and
their limits; the written argument carries the universal quantifiers.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/primitive_parity_bridge/_index|ordinary parity-bridge sketch]] still needs a supplier
of a nontrivial literal shorter integer orbit or a source exclusion.

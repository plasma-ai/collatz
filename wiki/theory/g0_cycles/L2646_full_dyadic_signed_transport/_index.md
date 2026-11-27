---
name: theory/g0_cycles/L2646_full_dyadic_signed_transport
desc: "A full monomial basis and unit-denominator multiplication transport ordinary integrality and all signed mass rows without a count-gcd restriction."
tags: []
sources: []
id: L2646
statement: |
  Let K>1, A>0, D=2^A-3^K>0 and d=gcd(K,A). There are
  integers j,h with 1<=j<K, gcd(j,K)=1 and Aj-hK=d. In the entire
  algebra B=Q[Y]/(Y^K-2^A), T=Y^j/2^h satisfies T^K=2^d and
  1,T,...,T^(K-1) is a basis. Let e be one positive odd integer
  3x+b source with b positive and odd, exponents e_i>=1 and sum A,
  S_i=sum_(l<i)e_l, rho_e(Y)=sum_i 2^S_i Y^(K-1-i), and
  E=D/gcd(D,b). Let Gamma=sum_(i=0)^(K-1) a_i*T^i/n, with
  dyadic a_i, n odd and coprime to E. If an integer z satisfies
  rho_v(Y)=2^z*Gamma*rho_e(Y) in B for a
  positive exponent word v of counts (K,A), then v is a positive
  literal integer 3x+b cycle. With s_i=ji mod K its signed amplitudes are
  c_(s_i)=(a_i/n)*2^(S_(s_i)+A*floor(ji/K)-hi+z).
  They satisfy every mass and source trace row and have odd denominator
  coprime to E. For b=1 this transfers every prime power of D,
  including primes dividing K. No target-existence or rank assertion
  is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:55:54Z
---

# theory/g0_cycles/L2646_full_dyadic_signed_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2646_full_dyadic_signed_transport/_proof|_proof]]: A full monomial basis and unit-denominator multiplication transport ordinary integrality and all signed mass rows without a count-gcd restriction. Proof and scope.

***

The construction converts a supplied word image into a full signed certificate for all count gcds. The source-dependent choice of an admitted image is a separate open implication.



**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L526 and ordinary-source target existence
remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_transport/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_transport/evidence/_index|shared exact evidence]] records its complete
domains, retained inputs and controls. Finite observations do not replace
the written universal argument.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_transport/_index|ordinary-source transport sketch]] separates its use
from the missing target-existence implication.

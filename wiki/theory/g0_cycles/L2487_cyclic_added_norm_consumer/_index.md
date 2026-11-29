---
name: theory/g0_cycles/L2487_cyclic_added_norm_consumer
desc: >-
  L2487: the added Eisenstein binomial gives nonzero norms at every actual phase and an integer-cycle divisor.
tags: []
sources: []
id: L2487
statement: >-
  For e_0,...,e_(K-1)>=1 put E=sum e_i, A=2^E,
  D=A-3^K and P_j(X)=sum_(i=0)^(K-1) 2^(S_i^(j))X^(K-1-i),
  where S_i^(j) are the prefixes of the cyclic word starting at j.
  Set F0=X^K-A and F1=X^(K+1)-3A. Then
  2^e_j P_(j+1)=X P_j-F0 and F1=X F0+A(X-3).
  All R_j=Res_X(F1,P_j) are nonzero. The number
  C_cyc=gcd_j odd(R_j), with odd(n)=abs(n)/2^v_2(n), is a positive
  integer coprime to six. For g=gcd(D,P_0(3)), g divides C_cyc.
  Consequently an integral closed literal-unit source has |D| dividing C_cyc.
status: proved
tier: 0
lean: Collatz.L2487.claim
depends_on: []
created: 2026-10-27T12:01:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2487_cyclic_added_norm_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_proof|_proof]]: Argument for L2487, with its hypotheses and limitations explicit.

***

The [proof](_proof.md) constructs the certificate from all
phases of one word. **Standing:** author-recorded, tier 0. The
declaration named in the `lean:` field, `Collatz.L2487.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded.

The polynomials retain the actual successor matching. Rotation is affine
modulo F1, unlike the neutral norm whose rotated odd parts coincide.
The full pencil identity [[theory/g0_cycles/L2486_consecutive_norm_pencil_content/_index|L2486]] is contextual: it motivates the
added binomial but is not needed to prove this consumer.

For physical rows m*y_j+c=2^e_j*y_(j+1), use cP_j and
X^(K+1)-mA. A positive clearing changes the norm by c^(K+1).
It cannot be tested with a normalized unit polynomial while its integer
values are left at the physical scale.

## Roadmap

Nonvanishing, transport and divisibility are proved. [[theory/g0_cycles/L2490_strict_cyclic_norm_supplier/_index|L2490]] is the
open strict supplier. [[theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_index|L2491]] refutes replacing the certificate by
the exact numerator gcd on the broader class with minimum above one.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.

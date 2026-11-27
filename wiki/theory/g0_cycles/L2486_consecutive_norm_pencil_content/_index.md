---
name: theory/g0_cycles/L2486_consecutive_norm_pencil_content
desc: >-
  L2486: two consecutive binomial degrees recover the exact content of a resultant pencil.
tags: []
sources: []
id: L2486
statement: >-
  Let a,A be nonzero coprime integers, K>=1, D=A-a^K nonzero,
  and P in Z[X]. Define F0=X^K-A, F1=X^(K+1)-aA and
  Ti(s)=Res_X(Fi,P+s(X-a)). If content is the nonnegative gcd of
  all coefficients, then gcd(content(T0),content(T1))=gcd(D,P(a)).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2486_consecutive_norm_pencil_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2486_consecutive_norm_pencil_content/_proof|_proof]]: Argument for L2486, with its hypotheses and limitations explicit.

***

The [proof](_proof.md) handles full prime powers by choosing a
simple root in one of two consecutive degrees. **Standing:** author-recorded,
tier 0. No count coprimality is assumed.

In the cycle application a=3, A=2^E and P is a literal prefix
polynomial. The identity computes the existing numerator gcd; it does
not prove that gcd is smaller than D. The
[[research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants|ramification witnesses]] show why one anchor,
or two anchors whose degrees share a prime, need not give this identity.

## Roadmap

The identity is proved. Its nonzero binomial F1 supplies [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]];
the uniform strict estimate remains separate in [[theory/g0_cycles/L2490_strict_cyclic_norm_supplier/_index|L2490]].

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.

---
name: theory/g1_tower/L3895_exact_prefix_quadratic_content
desc: "Complete all-prime content and exact congruence-class optimization for original-prefix positive quadratics, with an adaptive determinant repair and a cycle control."
tags: []
sources: []
id: L3895
statement: |
  Let sigma>=0, N>=1, a=3^sigma, U=aX+b, q=2^N C, with b,C odd,
  C nonzero and prime to three, and b prime to three when sigma>0.
  Let D>0 satisfy D=2 mod4, D=2 mod3 and gcd(D,C)=1. For k in Z put
  P=(kU+q)^2+D U^2, epsilon=1 for even k and zero for odd k, and
  L=min(sigma,v3((kb+q)^2+D b^2)). Then its complete coefficient
  content is T=2^epsilon*3^L*gcd(abs(C),k^2+D). At any fixed positive
  odd integer bank M with U(M)=2^N n and n positive odd, the primitive
  polynomial G=P/T is strictly positive and has value valuation
  v2(G(M))=2N+2(k mod2)-1. Moreover L=min(sigma,v3((kn+C)^2+D n^2)).
  Put H_D(k)=max(((a+b)k+q)^2+D(a+b)^2,
                 ((b-a)k+q)^2+D(b-a)^2).
  The maximum E_D over all integer k of 2^v2(G(M))/||G||_1 equals
  the maximum of 2^(2N+p)*3^l*d/min H_D(k) over 0<=l<=sigma,
  d dividing abs(C), p in {0,1}, and all root classes
  k=rho_3-q/b mod3^l, rho_3^2=-D mod3^l,
  k=rho_d mod d, rho_d^2=-D mod d, and k=p mod2.
  A modulus-one condition is empty; hence no inverse of b is used
  when sigma=0. Every progression minimum exists and is computed
  by exact convex integer minimization. E_D<=M^2.
  If C>0, choosing D=tC-1 with t=3 for C=1 mod4 and t=9 for
  C=3 mod4 preserves these hypotheses and collects the whole carry
  C on k=+-1 mod C, with D<=9C-1 retained in H_D.
  For the actual positive 1-2 cycle, M=1, N=2sigma, U=3^sigma X+
  (4^sigma-3^sigma), C=1, the determinant-two maximum is exactly
  E_2=1 for every sigma>=2, despite growing excess source precision.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T06:19:35Z
---

# theory/g1_tower/L3895_exact_prefix_quadratic_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3895_exact_prefix_quadratic_content/_proof|_proof]]: Local proof of the full content formula, exact all-carry optimizer, fixed-bank precision, adaptive determinant and cycle counterexample.

[[theory/g1_tower/L3895_exact_prefix_quadratic_content/evidence/_index|evidence/]]: Exact local-content checks, complete orbit-prefix controls and finite witnesses for the all-carry quadratic theorem.

***

Author-recorded, tier 0. The [proof](_proof.md) is elementary local
coefficient arithmetic, exact progression minimization and integer
evaluation. It has no independent whole-statement review or formal warrant.

The theorem resolves the complete carry factor in a positive prefix
quadratic, including every prime power, while preserving its actual source
precision and ordinary coefficient norm. For adjacent complete prefixes
with \(V=RU+2^NC\), it applies with \(k=B+R\) to
\((BU+V)^2+DU^2\). No original prefix is removed.

The [executable evidence](evidence/_index.md) checks the local formulas,
unchanged orbit prefixes in three control maps, a finite determinant
repair with carry five, and the all-order cycle formula at specified
orders. The general optimizer equality is proved, not inferred from a
finite optimizer census.

## Roadmap

The complete content and exact finite-class optimization are established
at author standing. An H1-conditioned estimate forcing unbounded
primitive gain remains open. The actual depth-one cycle shows why short
cutoffs and growing source precision alone do not provide that estimate.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/prefix_quadratics|The original-bank quadratic sketch retains the direct norm, adaptive determinant cost, controls and remaining source-conditioned gap]].

---
name: theory/g1_tower/L12414_ordinary_source_quotient_coordinates
desc: Literal quotient coefficients retain the exact odd denominator and original orbit states; primitive prefix prices use the odd part after full content division.
tags: []
sources: []
id: L12414
statement: |
  Let F=sum_(k>=0)c_k z^k in Z⟦z⟧, C=-F(2/3)=p/q in Z_2,
  with p,q coprime and q>0 odd, and G=(C+F)/(2-3z)=sum g_k z^k.
  Then the reduced denominator of g_k is q/gcd(q,3^k), so
  G belongs to Z⟦z⟧ if and only if C is an ordinary integer.
  For a positive orbit of T_Q(x)=(3x+Q)/2 on odd x and x/2 on even x,
  with Q>0 odd, its literal parity source satisfies C=(x0+Q)/Q.
  At the boundary after k odd steps and all following even steps before
  the next odd step, let E_k be the total even count and n=k+E_k.
  Then g_k=2^(E_k-1)(x_n+Q)/Q. In the case Q=1, put C=x0+1,
  2^n(x_n+1)=A_n(C), A_n(X)=3^a_n X+sigma_n, sigma_n>=0,
  x_n+1=2^d_n m_n with m_n odd, and h_n=gcd(3^a_n,sigma_n).
  Then h_n is odd and divides m_n. For B_n=A_n/h_n,
  -log2(m_n/h_n) <= v2(B_n(C))-log2(norm1(B_n))
                 <= log2(C)-log2(m_n/h_n).
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:30:18Z
---

# theory/g1_tower/L12414_ordinary_source_quotient_coordinates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12414_ordinary_source_quotient_coordinates/_proof|_proof]]: Exact quotient denominators and full-prefix identities identify the ordinary arithmetic retained by positive-image selection.

***

Author-recorded proof, tier 0, in [_proof.md](_proof.md). No independent review or formal verification is asserted.

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the arithmetic exclusion of parity schedules]]. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/ordinary_coordinates|ordinary-coordinate account]] uses these identities to distinguish a rational control from an actual-integer supplier theorem. Neither quotient integrality nor the prefix price supplies the open actual-H1 height estimate.

## How to verify

Read the algebraic proof. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/_index|shared evidence page]] gives the rational-controls command, which reconstructs literal sources, quotient denominators, state boundaries and primitive prefix inequalities from exact inputs.

## Roadmap

The stated identities are complete at author scope. Selecting fully priced cofinal images on arbitrary actual H1 remains open in the linked account.

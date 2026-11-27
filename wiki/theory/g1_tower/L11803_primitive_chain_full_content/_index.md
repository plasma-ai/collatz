---
name: theory/g1_tower/L11803_primitive_chain_full_content
desc: "Primitive center chains retain full common content, every rational height and the true fixed-dimensional norm."
tags: []
sources: []
id: L11803
statement: |
  Let 2^K_i m_(i+1)=3^D_i m_i+C_i be a finite positive integer path with K_i,D_i>=1 and C_i>0. Put M=m_0, N_t=sum_(i<t)K_i, S_t=sum_(i<t)D_i, N=N_j, S=S_j. Choose 0=p_0<...<p_B=j and reduced rational centers q_b=u_b/w_b with w_b>0 and m_(p_b)+q_b>0. Let L=lcm(w_b), A_b=L(m_(p_b)+q_b), n_b=N_(p_b), s_b=S_(p_b), Q_b=2^(n_b-n_(b-1))A_b-3^(s_b-s_(b-1))A_(b-1), y_0=3^S A_0, y_b=2^n_(b-1)3^(S-s_b)Q_b and y_(B+1)=-2^N A_B. Delete zero terms, let r be the number of nonzero Q_b, g=gcd(abs(y_b)), h=out(g), H=max abs(y_b/g), and Gamma=log2 H-sum log2 out(y_b/g), where out removes factors two and three. Set H(q)=max(abs(u),w) and W_star=(M+1)prod_(b=0..B)H(q_b)prod_(Q_b!=0)out(Q_b)/h^(r+1). Then sum y_b=0, gcd(A_0,...,A_B)=gcd(w_b*m_(p_b)+u_b), Gamma>=N-log2 W_star, W_star>=prod_(b>=1)H(q_b), W_star>=(M+1)H(q_0)/(m_j+1), and H<=2^(N+1)(m_j+1)^2 W_star^2. If the nonzero relation has no vanishing proper subsum, for every epsilon>0 and fixed B there is c_B(epsilon) with Gamma<=epsilon log2 H+c_B(epsilon). Consequently, along one fixed positive path satisfying log2(m_j/M)<=(log2(3)-1)N_j+c with c fixed, no fixed B and delta>0 admit such nondegenerate centers with W_star<=2^((1-delta)N_j) at arbitrarily large N_j. No uniform bound in growing B or existence of favorable centers is asserted. [map: shortcut T normalized positive paths]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:23:55Z
---

# theory/g1_tower/L11803_primitive_chain_full_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11803_primitive_chain_full_content/_proof|_proof]]: Primitive center chains retain full common content, every rational height and the true fixed-dimensional norm.

***

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/_index|The original-word sketch]] identifies the
remaining cofinal supplier and its relation to the fixed-dimensional
consumer. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/evidence/_index|The portable exact evidence]]
recomputes the finite domains and witnesses, with all prices paid.

## Roadmap

The stated result is closed at author standing. The actual-word cofinal
upper-price supplier and growing-dimension loss remain open.

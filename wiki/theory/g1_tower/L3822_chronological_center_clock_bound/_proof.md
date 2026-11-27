---
name: theory/g1_tower/L3822_chronological_center_clock_bound/_proof
desc: "Local clocks are at most linear in the accumulated clock, and small chronological targets give no fixed proximity surplus."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L3822_chronological_center_clock_bound/_proof

***

## Qualified fixed-source account

All logarithms are base two. Set a=log2(3), rho=49/1000 and
E_j=log(U_j/M). For delta_i=C_i/(2^K_i m_(i+1)) one has

    0<delta_i<=2^(-rho K_i),
    E_j=sum_(i<j) -log(1-delta_i)=o(j)=o(N_j).

Each summand tends to zero and j/N_j tends to zero. A finite limit
of U_j is not needed. The envelope is exactly

    a S_j+E_j<=a N_j+c.                                  (1)

In particular N_j<=h_j<=a N_j+log M+c and S_j=O(N_j+1).

## The local clock, with both bank prices

Apply [[theory/g1_tower/L3826_fixed_packet_primitive_loss/_index|the fixed two-term inequality]]
to 3^D_i m_i+C_i=2^K_i m_(i+1), first removing
g_i=gcd(m_i,C_i). This gcd is prime to six and divides m_(i+1).
Positivity bounds the primitive point norm by 2^K_i m_(i+1)/g_i.
For each fixed epsilon>0 the same constant therefore gives

    K_i<=log(m_i/g_i)+log(C_i/g_i)
         +epsilon log(2^K_i m_(i+1)/g_i)+c_2(epsilon)
       <=log m_i+log C_i
         +epsilon(K_i+log m_(i+1))+c_2(epsilon).

Use the toll floor and the envelope at both i and i+1. The result is

    (rho-a epsilon)K_i
      <=(a-1)(1+epsilon)N_i
        +(1+epsilon)(log M+c)+c_2(epsilon).               (2)

Take epsilon=1/100. The exact inequality 3^5<2^8 implies
rho-a epsilon>33/1000 and (a-1)(1+epsilon)<303/500.
Their ratio is less than 202/11<19. Absorb the fixed remaining
positive constant in B. This proves K_i<=19N_i+B.
Letting fixed epsilon decrease after taking a limit also gives
limsup K_i/N_i<=(a-1)/rho. Neither conclusion asserts K_i=o(N_i),
and B is not uniform over changing sources or envelopes.

## Exact target norms and the positive first omitted toll

For primitive rational coordinates use the max norm at every place
and lambda_v(L,P)=log(||L||_v ||P||_v/|L(P)|_v), with normalized
absolute values |2|_2=1/2, |3|_3=1/3. Both P_j and L_p are
primitive. Their real heights are h_j and h_p because U_j>=M>=1.
The evaluation is

    L_p(P_j)=3^(S_p+S_j)(U_j-U_p)>0.

Its exact valuations are v2=N_p and v3=S_p: the first omitted
toll supplies the binary valuation, and the second term has strictly
larger ternary valuation than the first. The local max norms at
2 and 3 are one. Summing the three proximities gives the displayed
formula for T. The two coordinate targets give 2h_j-log m_j.

Positivity and the first omitted toll give

    U_j-U_p>=2^N_p C_p/3^S_(p+1),
    0<=T(p,j)<=2a S_p+a D_p+log U_j+log U_p-log C_p.       (3)

If h_p=o(h_j), the height comparison after (1) gives N_p=o(N_j).
Equation (2) gives K_p=o(N_j). For p>=1 the stated phase bound
and K_(p-1)<=N_p give D_p=o(N_j); for p=0, D_0 is fixed.
Also S_p=O(N_p+1), log U_p=O(N_p+1), and log U_j=o(N_j).
Equation (3) proves T=o(N_j)=o(h_j), including macroscopic-clock
regimes elsewhere in the path. A fixed number of targets preserves
this bound. No moving-target theorem is invoked to get it.

The phase inequality is an explicit hypothesis here; its
[[theory/g1_tower/L3810_actual_word_phase_windows/_index|actual-word interpretation]]
does not permit arbitrary phase-feasible affine rows to be treated
as actual words. Negative tolls invalidate (3). Bounded-clock cycles
do not satisfy K_i tending to infinity. Changing-source long-reset
examples retain their source cost in (2), so they are not exceptions.

**Verification record.** This is an author-recorded proof, tier 0. Its external inputs and finite computational scope are explicit above. No independent review or solution of L527 is claimed.

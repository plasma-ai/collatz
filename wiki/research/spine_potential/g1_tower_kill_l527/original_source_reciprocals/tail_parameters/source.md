---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/source
desc: "The complete binary-defect source, its two valuations, and the distinction between the original seed and a late bank."
tags: []
sources: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:23:41Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/source

***

The definitions are those of [[theory/g1_tower/L10746_positive_source_hankel_guard/_index|the complete original-source Hankel construction]].

Keep prefix 1110 and every letter of

    1^(7+5k+epsilon_k) 0 (11010)^(5+k),  epsilon_k in {0,1}.

Put

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5, c=16r^7,
    E_k=sum_(j<=k)epsilon_j,
    f_k=r^E_k q^binom(k,2)(c0 z0^k+c1 z1^k),
    h_k=sum_(j<k)f_j, B_k(X)=27X+35+c h_k,
    xi=-(35+c sum_(k>=0)f_k)/27 in Q_2.

The real sum and the two-adic sum are different completions. Only the
hypothesis xi=M for one ordinary positive integer permits the consumer.
Here X is the seed BEFORE the literal1110 prefix. It is not silently
identified with the late bank of the whole-H1 sketch. The consumer may be
applied directly at this fixed original integer; a bank-coordinate version
would require its complete affine pullback and corresponding norm price.
Put w_k=q^(-binom(k,2))r^(-E_k). Every f_k is positive in the ordinary order, lies in Z[1/3], and has

    b_k:=v2(f_k)=10 binom(k,2)+38k+E_k,
    v3(f_k)=-8 binom(k,2)-30k-E_k-15.

The inequality f_(k+1)/f_k <= 2z1 q^k holds for all k>=0. The factor
c1 z1^k-|c0|z0^k is positive and strictly log-concave: its adjacent
cross difference is -|c0|c1(z1-z0)^2(z0z1)^(k-1). Consequently

    f_(k-1) f_(k+1)/f_k^2 <= q/r.

All appearances of a head or tail below use these complete deposits.

---
name: theory/g1_tower/L3827_prefix_series_root_removal/_proof
desc: "Removing the known binary root has exact coefficients and gives no radius-product gain on a regular normalized path."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L3827_prefix_series_root_removal/_proof

***

## One original source and the exact quotient

As in the direct positive account, U_i=2^N_i m_i/3^S_i satisfies
log2(U_i/M)=o(i)=o(N_i). The j-term partial sum of F(2) equals
U_j-M. Since the banks are odd, v2(U_j)=N_j tends to infinity,
proving F(2)=-M in Q_2. Every coefficient at degree N_i is nonzero
and the intervening zero gaps have lengths K_i-1 tending to infinity.
A rational formal series has an eventual recurrence of fixed finite
order; a subsequent zero block at least that long forces every later
coefficient to vanish. Hence F is not rational.

Coefficient comparison in F+M=(z-2)G gives
g_n=(g_(n-1)-coeff_n(F+M))/2, starting with g_(-1)=0,
where coeff_n denotes the coefficient of z^n.
The normalized edge identity then proves, by induction through each
gap,

    g_n=-2^(N_(i+1)-n-1)m_(i+1)/3^S_(i+1),
    N_i<=n<N_(i+1).                                    (1)

In particular g_(N_j-1)=-m_j/3^S_j. The original M is not
restarted when the coefficient formula is used at another prefix.

## The regular regime

Write a=log2(3). The exact row identity gives
a S_i=N_i+log2(m_i/M)-log2(U_i/M). Thus under the stated additional
limits a S_i/N_i -> 1+c'. Since K_i=o(N_i), N_(i+1)/N_i -> 1
and log2 C_i=o(N_i). Cauchy-Hadamard at the nonzero degrees N_i
now gives R_infinity(F)=2^(1+c') and R_3(F)=2^(-(1+c')).
Every nonzero coefficient of F is a 2-adic unit, so R_2(F)=1.
At another prime p it is integral and
v_p(C_i)log2 p<=log2 C_i=o(N_i); hence R_p(F)=1.

Formula (1) can be written in real size as
|g_n|=2^(-n-1) U_(i+1). Its logarithmic error log2 U_(i+1)
is o(N_(i+1))=o(n), giving R_infinity(G)=2. Its 3-adic valuation
is -S_(i+1), giving the same R_3 as F. All g_n are 2-integral,
and the endpoint coefficients g_(N_j-1) are 2-units, so R_2(G)=1.

For p other than 2 and 3, all g_n are p-integral. The edge identity
gives p^min(v_p(m_i),v_p(m_(i+1)))|C_i. Because log2 C_i=o(N_i)
and N_(i+1)/N_i -> 1, it follows that
liminf_i v_p(m_i)/N_i=0. The endpoint coefficients in (1) then
show R_p(G)=1. This proves the stated radius product.

When c'>0, F is real-analytic at 2 and F(2)+M>0 by positivity,
so G has a genuine real pole at 2. This sign argument fails for
negative tolls. The calculation tests this particular root removal;
it proves neither a rationality theorem nor an impossibility of
continuation to noncircular domains. No such continuation or
external rationality criterion is supplied here.

**Verification record.** This is an author-recorded proof, tier 0. Its external inputs and finite computational scope are explicit above. No independent review or solution of L527 is claimed.

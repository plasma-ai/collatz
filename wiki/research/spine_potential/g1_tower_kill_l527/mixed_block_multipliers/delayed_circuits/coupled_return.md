---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/coupled_return
title: Complete coupled return at one integer source
desc: The source1934 return retains every dependent prime coordinate; original and residual outer prices differ by a bounded telescoping term.
tags: []
sources: []
created: 2026-10-29T08:02:58Z
updated: 2026-10-29T08:02:58Z
---

# Complete coupled return at one integer source

Fix the original positive shortcut source n=1934. For v_t=x_t+1 define
Z_N=sum_(t<N)s^t chi(v_t), w=s chi(3/2), R_N=(1-w)Z_N and
M(P)=integral log(1+|P|^2). The integration is normalized product Haar
measure on the time circle and the prime circles: chi(q)=product_p
z_p^(v_p(q)). Every finite expression uses only finitely many coordinates,
and the measure is fixed across cuts. There is no independent-head
approximation. The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/source_identity|source identity]] gives the complete residual and its normalization.

## Exact finite construction

The complete return 63 to 70 contains the head-63 block of depth four and
the two depth-zero blocks at heads 68 and 69. Its represented even inputs
are 67, 68 and 69. R_63 has 48 terms; R_70-R_63 has six terms. Their full
joint support uses one time circle and 19 prime circles. In particular the
old weight has dependent prime phases, including its nonconstant time-zero
Fourier row.

The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/complete_prices|two-profile polynomial correction]] minimizes the complete new weight against the old positive-time profile and its increment. Exact convolution gives

    new complete energy = 77565197650/1790871293,
    increment over the old one-profile trial
                        = 655031790607224/143891135778671 > 0.

Both norms are charged, the initial time row is one, and the product is
retained through time 140. This disproves local payment by that specified
trial space. It gives no lower bound for the unrestricted optimum and no
contradiction to a source-dependent cumulative allowance C(n).

## Original-weight outer repair

For a fixed finite cut, put W_N=1+|Z_N|^2 and define the time outer factor

    G_N(s,z)=exp[(1/2) integral_(|tau|=1)
                    (tau+s)/(tau-s) log W_N(tau,z) d tau],
    h_N=exp(M(Z_N)/2)/G_N.

The kernel integral uses normalized angular measure. This factor is
positive at time zero, has boundary modulus squared W_N, and has bounded
reciprocal. Time Jensen followed by concavity of log gives, for any
time-Hardy h with integral_z log|h(0,z)|>=0,

    log(||h||_2^2+||h Z_N||_2^2) >= M(Z_N).

The displayed h_N attains equality and has integrated initial logarithm
zero. Fixed-cut time-polynomial approximants preserve the initial row and
converge in both norms. This is a parameter-Hardy optimum; no spatial
bidisk analyticity or bidisk-origin normalization is asserted. A nonzero
infinite-source limit still requires a cofinal uniform bound.

Using the same prime angles for Z and R tests whether regularizing the
residual hid payment of this particular return. Two independent seeds,
23 and 31, with 1,500,000 samples each give the following paired estimates.

| quantity | mean | standard error |
| --- | ---: | ---: |
| M(Z_63) | 3.22138787 | 0.00080192 |
| M(Z_70) | 3.32304840 | 0.00080437 |
| M(Z_70)-M(Z_63) | 0.10166053 | 0.00037190 |
| M(R_70)-M(R_63) | 0.10288339 | 0.00038226 |
| change of M(Z)-M(R) | -0.00122286 | 0.00012129 |
| free-phase baseline for the Z insertion | 0.10240134 | 0.00016530 |
| actual increment minus that baseline | -0.00074081 | 0.00033335 |

These are exploratory Monte Carlo means and standard errors, not rigorous
intervals. For the complete original insertion P=Z_70-Z_63 and B=Z_63,
the free-phase baseline is evaluated pointwise by

    D=(1+|B|^2+|P|^2
       +sqrt((1+|B|^2+|P|^2)^2-4|B conjugate(P)|^2))/2,
    baseline=integral log(D/(1+|B|^2)).

The auxiliary free phase defines only a comparison. All actual phase
dependence remains in the full increment and its signed difference from
the baseline. The original-weight repair has positive sampled return cost.
Small negative signed credit is not complete payment. Neither these
numbers nor comparison with other sources extends L11129's
independent-prefix asymptotic to dependent old weights.

## What changing the weight can supply

The exact comparison |M(Z_N)-M(R_N)|<=log4 follows from |1-w|<=2 and
integral log|1-w|=0. In the reverse direction first write

    M(Z_N)=integral log(|1-w|^2+|R_N|^2).

Consequently, with Psi_N=M(Z_N)-M(R_N), any sequence of complete cuts obeys

    sum_j(Delta M(Z)_j-Delta M(R)_j)=Psi_last-Psi_first,
    |Psi_last-Psi_first|<=2log4.

Switching these weights redistributes finite costs by a bounded total.
It does not alone pay an unbounded cumulative cost. A new upper theorem
for either full weight would still be useful; this comparison does not
exclude one.

The open statement remains: at one original divergent H1 source, find
cofinal complete head cuts with M(R_(h_J))<=C(n). No finite positive
increment refutes that assertion. The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/mahler_costs|Mahler repair]] exposes a different unpaid cost but supplies no H1 bound either.

Standing: the identities and finite polynomial values are author-recorded
proofs and exact calculations. The displayed integrals are exploratory.
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/evidence/_index|evidence entry point]] checks the source, complete norms and endpoints; its optional producer reconstructs the stated sampling experiment. No independent review or target proof is claimed.

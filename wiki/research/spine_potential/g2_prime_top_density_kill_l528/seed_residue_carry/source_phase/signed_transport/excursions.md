---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/excursions
title: Signed excursions and forward shadows
desc: An exact orientation-changing return has an actual paid merger; weighted carry and shadow identities retain the remaining one-source gap.
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:12:00Z
---

# Signed excursions and forward shadows

***

All claims here are author-recorded. With q'= (3q-1+2^-s)/2^a,
the following exact return refutes a local prohibition on bounded
signed orientation changes. States are (s,q), and edge labels (a,e):

    (1,1/2) -(4,1)-> (4,1/16) -(1,2)-> (3,-3/8)
      -(1,8)-> (-4,-1) -(2,1)-> (-3,3) -(5,1)-> (1,1/2).

The original and companion words are D=(4,1,1,2,5) and
F=(1,2,8,1,1), both of total halving length 13. Their affine maps are

    D(x)=(243x+1249)/8192,
    F(y)=(243y+10447)/8192,
    F(2x+1)=2D(x)+1.

At (1,1/2), simultaneous exponent-one steps give a self-loop.
Prepending h of them gives multiplier3^(h+5)/2^(h+13), greater
than one for h>=9. This is not infinite ordinary realizability.

At the fixed source n=1232715743494143, y=2n+1 and
m=973997624489199, the actual word (1,1,1,2) takes m to y.
Its price is 81/32, giving normalized gain 81/64. The pair follows
32 self-loops and D,F, then merges at aligned clock 39 at
2218513612153221997, with -4<=s<=4 and |q|<=3. All three sources
converge. This verifies exact paid acceptance, not divergent occurrence.
The initial kernel run ends with a=4, so the head rewrite from
[[theory/g2_divergence/L4721_positive_potential_minimum/_index|L4721's minimum-source restrictions]]
already improves such a source. It is calibration, not a surviving
minimum's initial word.

## Amortized carry identity

For a divergent original and a bounded signed actual carry, dividing
the recurrence by P_(j+1)=3P_j/2^a and summing gives

    q_J/P_J = sum_(i>=J) (1-2^-s_i)/(3P_i).

The lower scale bound of
[[theory/g2_divergence/L4727_signed_carry_transport/_index|L4727]]
and reciprocal summability from L4706 justify absolute convergence.
Positive orientation spends this weighted quantity and negative
orientation replenishes it. Finiteness is not a sign estimate or an
H2 comparison, and the actual return above prevents a no-refill rule.

## Forward-shadow diagnostic

Let sigma_j=P_j*Lambda-x_j and lambda_j=P_j*Lambda on a divergent
source. The exact tail formula is

    sigma_j=sum_(i>=j) 2^(L_i-L_j)/3^(i-j+1),
    sigma'=(3sigma-1)/2^a,
    sigma_j/lambda_j=(1/3)*sum_(i>=j) 1/lambda_i.

Thus rho=sigma/lambda obeys rho'=rho-1/(3lambda), but rho tends to
zero and is not a proper source-height functional. Its reciprocal
has the wrong drift. No proper combination nonincreasing at shallow
pd times is supplied.

For a convergent positive source Lambda is infinite, so numerical
finite shadows are different objects. Kill the shadow at the first
state 1 for the source 3. Shortcut times 0 and 1 are both shallow pd;
the killed lambda increases32/9 to 16/3, x/sigma increases27/5 to 15,
and lambda/(1+sigma) increases16/7 to 4. These refute those proposed
finite diagnostics, not an undefined infinite shadow on convergence.
The ordinary source remains fixed through every such comparison.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/evidence/_index|exact evidence]] replays the paid merger,
the return identities, actual centered-carry controls and these
terminal-killed values. No unrefereed external premise is consumed.

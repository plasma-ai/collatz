---
name: theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_proof
desc: "Complete argument and scope for L9189."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_proof

***

All centered numerators before tau are nonzero: the only positive integral
fixed point of a single odd branch is x=1,a=2. Since

    M_i=(3-2^a_i)x_i+1=2^a_i*(x_(i+1)-x_i),

we have F_i>=a_i+1. At two successive unequal valuations a,b,

    3(x_(i+1)-x_i)=2^b*x_(i+2)-2^a*x_(i+1).

The states are odd, so the valuation on the right is min(a,b). Therefore

    F_i=a+min(a,b),
    R_i=F_(i+1)-min(a,b)>=b+1-min(a,b)>0.

If a=b, affine transport gives F_(i+1)=F_i-a, hence R_i=0. Thus every
valuation switch is automatically a determinant resonance. It supplies
no additional rarity after the adjacent guards have been imposed.

For N<tau, direct telescoping and summation by parts give

    sum_(i<N)R_i=sum_(i<N)a_i-F_0+F_N>=N+1-F_0,
    B_y(N)=sum_(i<N)w_(i+1)a_i+w_NF_N-w_0F_0
           +sum_(i<N)(w_i-w_(i+1))*F_i.

The final sum is nonnegative by positive carry. Thus every truncated
occupation sum before absorption is at most B_y(N)+y^(-2)F_0.

## Upper comparison by whole constant runs

A maximal constant-a run j<=i<k=j+r has

    F_j=ra+min(a,a_k).

This follows by transport to its last step and the unequal-valuation
identity. At absorption set a_tau=2; the incoming branch differs from 2,
so the same proof works without valuing the zero numerator at 1. Every
nonabsorbing run is finite because its finite nonzero fuel decreases by a
per step. At a run entry j>0, the charge is at most F_j<=(r+1)a<=2ra.

Put rho_a=1/(2^a-3). On the run,

    x_(j+t)=rho_a+(3/2^a)^t*(x_j-rho_a).

For a=1, rho_a=-1 and L_(j+t)/L_j<=1+1/x_j<=4/3. For a=2 the
endpoint is at least 3, so the ratio is at most x_(j+t)/(x_(j+t)-1)<=3/2.
For a>=3, 0<rho_a<=1/5; even an endpoint of 1 gives ratio at most 5/4.
Consequently every weight in the run, including its last endpoint, is at
least (4/9)w_j. Its occupation contribution is at least (4/9)w_j ra,
paying the entry recharge within a factor 9/2. Sum over disjoint runs;
the initial run has no entry charge. This proves B_y<=(9/2)O_y, also for
infinite sums. The reverse finiteness implication follows from the Abel
identity; an absorbed source only adds one finite final occupation term.

## Exact consumer and its open supplier

Define B_Y(N)=sum_(odd y<=Y)B_y(N). If a source diverges,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds its reciprocal carry]],
so L_i tends to a finite L(y). Its bank is at least
L(y)^(-2)*(N+1-F_0), and hence unbounded. Conversely, a bounded source
reaches 1 or eventually enters a positive cycle. In the latter case its
F and R are finite and periodic, while its weights multiply per period by
c_cycle^2<1. Its bank is a convergent geometric sum. Thus L529 is
equivalent to sup_N B_Y(N)<infinity for every fixed finite Y.

This is a target-equivalent consumer. A global bound uniform in Y would
be stronger and is not imposed. No bounded bank has been proved by its
comparison with occupation. Exact resonance locations are all switches,
so a sparsity claim needs a further condition controlling their sizes.

## Controls and retained source state

The nonnegativity identity holds for any odd multiplier and either carry
sign on actual odd states with nonzero centered numerator. On the minus
cycle (5,7), a=(1,2), F=(2,3), R=(2,1). The original-square multiplier
per traversal is 81/64, so its full cycle bank diverges. On the five cycle
(1,3), a=(1,4), F=(2,5), R=(4,1), and its multiplier is 625/1024,
giving a finite full cycle bank. Their ordinary cycles are preserved.
The positive domination and the three-map finite-completion input are
not transferred to these controls. No five-map divergence is asserted.
Every weight is the same original source's c_i^2/x_i^2. Paired labels,
their distinct clocks, complete congruences and physical guards remain
available and are not replaced by residue averages.

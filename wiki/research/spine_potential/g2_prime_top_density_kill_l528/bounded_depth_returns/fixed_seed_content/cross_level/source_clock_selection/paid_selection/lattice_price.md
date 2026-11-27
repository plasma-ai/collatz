---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/lattice_price
title: Full original lattices and joint content-price selection
desc: |
  Exact minimal-scalar certificates and verified upper prices, followed by the unresolved rate in a specified odd coset.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Full original lattices and joint content-price selection

***

Use one ordinary shifted source z and its actual original prefix
P_t=(a_t,E_t). Fix an anchor T, support offsets 0 through S, and
primitive target f=(p,q), with p odd and p*z+q!=0.

## Full-support exact scalar problem

For four genuine zeros form the six-row integer matrix M whose rows are

    (P_(T+l+j)(z))_(l=0..S), j=0,1,2,3,
    (a_(T+l+4))_(l=0..S), (E_(T+l+4))_(l=0..S).

Put b=(0,0,0,0,p,q). A literal paid lift is M*c=lambda*b.
If lambda is odd then the final leading coefficient is odd, so the
coefficient sum and every earlier leading coefficient are odd. The
first four equations are genuine zeros; the target gives the first failure.

Suppose the exact Smith decomposition U*M*V=D has full row rank six,
D diagonal, and |det U|=|det V|=1. With b'=U*b, necessity and
sufficiency in each diagonal coordinate give the minimum positive scalar

    lambda_min=lcm_i |D_ii|/gcd(|D_ii|,b'_i).

Take c0=V*y with y_i=lambda_min*b'_i/D_ii at the six nonzero
diagonal coordinates and zero elsewhere. The remaining columns of V
are a basis K for the full integer kernel, because V is unimodular.
If lambda_min is odd, all odd scalar lifts are exactly

    c0+span_Z(K,2*c0).

LLL, exact nearest-plane rounding and l1 coordinate descent yield rows
whose original equations, first failures and whole gcds are checked
directly. These are upper prices, not solutions of the nearest-point
problem. Minimal scalar and minimal coefficient price differ.

At z=695043993217074413482397858526745180, S=11:

| T | Target precision | Minimum positive scalar | Verified reduced price |
| --- | --- | --- | --- |
| 119 | 140 | 3^86 | 145003695471849413405039306968188281865035 |
| 126 | 140 | 3^91 | 4464519161351283268055723997511351016927063 |
| 126 | 300 | 3^91 | 2991224484039942681827189347162880250793504119321915738845 |

The first two prices use larger odd multiples of the minimum scalar;
the last uses the minimum itself. The composed four-zero construction
at T=126,N=140 costs more than 10^208, so it is not a lower bound on
all representations of that target. Exact targets, Smith matrices and
rows are rebuilt by full_paid_lattice.py under the evidence entry point.

The original-prefix controls at shifted sources 61356,T=8 and
69026,T=5 use S=8 and respective targets (15309,28484),(1701,2710).
Both have minimum scalar 1 and retained scalar-1 price 52038519.
Larger odd scalars of magnitude 22159 have price 1743237, with rows
equal up to sign. Their original qualities are still different:
65536/43793 and 8192/4411. This agrees with the finite image scope
of L10254 and does not extend it to all levels.

## Joint selector before choosing a target

Instead of prescribing f, impose m evaluated zeros, odd coefficient sum,
and the exact congruence

    F_m(c)(z)=2^N*g0 mod 2^(N+1)*g0.

This is a specified affine integer coset. In an augmented Smith system,
the last two rows impose the value congruence and coefficient-sum parity;
auxiliary integer coordinates encode their multiples. A unimodular solution
and full integer kernel describe the coset before price reduction.

The natural content divisor is g0=gcd_l a_(T+l+m). Since z is
an integer, every member's other original coefficient is divisible by
g0 as well. The whole content must still be computed. The odd value
congruence gives exact nonzero primitive precision N. Dividing the
coefficient row by its own gcd can leave this prescribed coset, so keep
both its paid-coset price before division and its reduced price.

At the same source, T=126,S=11,m=4,N=140, two exact rows show that
smaller coefficient price does not imply better primitive quality:

| Prescribed g0 | Paid coefficient price | Complete output content | Primitive quality |
| --- | --- | --- | --- |
| 1 | 7451257749880110484977692934311115506071 | 1 | less than 3*10^-45 |
| 3^93 | 7451257749880248314427660734181876705761 | 7*3^93 | greater than 4 |

The slightly more expensive row has vastly larger quality. No price
optimality is claimed for either. At N=300 the g0=1 row has price
less than 8*10^39 and quality between 95000 and 96000; imposing
3^93 gives price less than 2*10^52 and quality between 2*10^35 and
3*10^35, still strictly below z. Thus full content is a necessary part
of this quantitative test, not a detail removable from the objective.

The same selector at six clocks of this fixed finite source uses
N=T+15. Its quality rises through T=119 and drops at T=126, whose
continuation includes the actual binary exit. This disproves unconditional
monotonicity of this finite selector, not a statement conditioned on an
infinite binary source. Three fixed-source comparisons for each other
language are also retained. [[theory/g2_divergence/L10262_ordinary_block_odd_coset_price/_index|The uniform price criterion]]
states the remaining cofinal rate precisely. No observed finite slope,
minimum-scalar identity or generic determinant bound proves that rate.

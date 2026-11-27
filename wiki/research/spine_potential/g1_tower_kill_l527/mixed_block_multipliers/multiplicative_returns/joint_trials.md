---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/joint_trials
desc: Complete dependent-return and deep-return trials retain the joint normalization price, and exact balanced products delimit the small-scale signed test.
tags: []
sources: []
created: 2026-10-28T21:41:17Z
updated: 2026-10-28T21:41:17Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/joint_trials

The [complete sketch](_index.md) needs a cumulative signed bound for one
actual H1 integer source. The trials here test concrete corrections and
local sign proposals. They supply no infinite H1 source or cofinal bound.
Their exact identities and witnesses are
[[theory/g1_tower/L3755_joint_prices_and_signed_relations/_index|L3755]],
and all replay code is in its
[[theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/_index|evidence]].

## Joint prices retain one inherited density

Start with S_0, ell=integral log S_0>=0, E_0=integral S_0 W_0 and
dnu_0=S_0 W_0/E_0. For the complete conditional increments g_i of
L3753, simultaneous retuning gives

```text
S_J W_J=S_0 W_0 exp(sum_i[(1-theta_i)g_i+theta_i integral g_i]),
Psi_J=log(E_J/E_0)
 =sum_i theta_i integral g_i+log E_nu0 exp(sum_i(1-theta_i)g_i),
Psi_J=M_J-M_0+D_J-D_0,       D_i=log E_i-ell-M_i>=0.
```

The Hessian is a tilted covariance matrix. These exact convex prices
allow an improvement over sequential optimization but recover at most
the fixed initial Jensen deficit relative to all theta_i=1. They do not
independently control the signed mass difference M_J-M_0.

For source27 use the first complete block of length3 and the seed
h_0=(1-w)(1+(w+w^3)/4), whose exact energy is7/2 and integrated
logarithmic norm zero. The optional computation retains every subsequent
complete return and the literal cumulative density. The two Sobol trials
use respectively 2^15 points with seed1815 and2^16 with seed1816.
Their rounded jointly retuned energies, scaled by the exact seed energy,
are:

| Complete cut | Represented blocks | Smaller sample | Larger sample |
| --- | --- | --- | --- |
| 54 | 18 | 23.41 | 23.46 |
| 64 | 24 | 29.29 | 29.49 |
| 65 | 25 | 30.28 | 30.40 |
| 70 | 29 | 34.00 | 34.23 |
| 80 | 34 | 38.73 | 38.67 |
| 96 | 42 | 41.44 | 41.49 |

At the last cut the larger-sample joint price is about2.47271, versus
2.52073 for all theta_i=1. The initial Jensen deficit is about0.19148.
The inherited weighted phase is kept separately from its Haar mean;
for example at the return beginning94, the larger-sample baseline is
about0.02430, signed mean -0.02308 and inherited weighted signed mean
-0.02373. These are observations, not certified signs or inequalities.

The exact seed scaling in the table is a reporting convention. Sampled
greedy and joint prices use the same sampled seed norm. Sample means
used for centering do not certify true Haar logarithmic normalization.
There is no quadrature error bound. Agreement of two samples does not
turn these fits into admissible bounded-energy witnesses.

Source27 enters its two-cycle at time69. Its periodic multiplier
1-s^2 has complete energy at most144 at every cut. Thus the displayed
growth in this restricted tilt family cannot refute a source-dependent
allowance or boundedness of its full admissible correction class.

For the independent deep-return test use source41 and complete cuts
2,8,10, with heads42,32,122 and lengths2,6,2. The relative characters
w, s^2 chi(32/42), s^8 chi(122/42) are independent, so both conditional
signed terms vanish exactly. Use h_0=(1-w)(1+(w+w^2)/3), exact energy
10/3 and zero logarithmic normalization. At midpoint grids of sizes
128,256,512, the largest-grid observations are:

- Sequential parameters approximately0.139393,0.924350 give prices
  0.418223,0.181046 and energies10/3,5.064199,6.069291.
- Joint parameters approximately0.125724,0.914465 give total price
  0.599245 and energy6.069146.
- The all-ones price is about0.687362; the initial Jensen deficit is
  about0.241549.

These are again numerical exploration. The exact complete covariance
trials of L3757 at these cuts instead give10/3,120/23,407/61.
The two constructions are distinct and their displayed numbers are not
claimed to be the full admissible infima.

## What an actual relation contributes

For a complete graph G=B+eta P introduce an independent marker z on
the new block and put G_free=B+z eta P. The exact integer differences
Delta_k=integral|G|^(2k)-integral|G_free|^(2k) are nonnegative.
For 0<lambda N^2<1, L3755 gives

```text
integral kappa_lambda=sum_(k>=1)(-1)^(k+1)lambda^k Delta_k/k.
```

An order-m fibre has Delta_k=0 for k<=m. The first nonzero degree,
not the existence of a relation alone, determines the small-scale sign.
Exact complete-source examples are:

| Source27 new-block start | Cut | Delta_2 | Delta_3 |
| --- | --- | --- | --- |
| 54 | 55 | 0 | 0 |
| 56 | 58 | 0 | 0 |
| 59 | 63 | 0 | 0 |
| 63, order27 | 64 | 0 | 0 |
| 65, order1 | 66 | 0 | 288 |
| 70 | 72 | 0 | 18 |
| 80 | 82 | 300 | 411894 |
| 94 | 96 | 1728 | 3427116 |

At time65, the four cubic product keys include
264*41*21=168*123*11 with time sums19+63+64=26+55+65.
The complete count and a rational remainder bound certify
integral kappa_lambda>0 at lambda=10^(-13). The mean at lambda=1
is not determined by this proof. The separately labeled non-orbit
polynomials1+z+z^2 and1+z+z^3 have opposite certified signs at
lambda=1/10000.

This is an exact failure of all-scale local nonpositivity, not of the
actual H1 cumulative supplier. A proof at a shrinking graph scale still
owes M_1<=M_lambda+log(1/lambda). The next input must bound the entire
signed relation sum, or an exact resummation, at one fixed positive scale
on the same all-level H1 source. No such inequality is established.

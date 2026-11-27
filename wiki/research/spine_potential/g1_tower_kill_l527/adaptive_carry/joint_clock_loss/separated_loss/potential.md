---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/potential
desc: Source-one and closing-edge reductions, an exact finite potential certificate, and the remaining unbounded-bank estimate.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T19:54:03Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/potential

***

Fix h>=1 and epsilon=1/100. On a positive generalized edge
2^K n=3^D m+C, with D,K>=h and m,n,C prime to 6, put

```text
e=(1-epsilon)K-log_2 C+epsilon log_2 m-epsilon log_2 n.
```

[[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|The source,
cycle and potential equivalence]] keeps every bank charge. If k_h is least
with 2^k_h>3^h, the edge 1->M with C=2^k_h M-3^h changes the
path loss by more than -epsilon k_h. If k is least with 2^k>3^h m,
the edge m->1 with C=2^k-3^h m has e>-epsilon(h log_2(3)+1).
These exact inequalities explain why one source and one closing edge
suffice for the generalized arithmetic question. They are not allowed
alterations of the actual orbit in the conditional L527 application.

## Finite certificate and its boundary

Consider every bank m with 1<=m<=511 and gcd(m,6)=1, and every edge
with K between 2 and 128 and D>=2. At fixed m,n,K, let D_max be the
largest D with 3^D m<2^K n. This choice minimizes the positive C,
so it maximizes both the true loss and the integer upper bound

```text
W=99K-100 floor(log_2 C).
```

It is enough to check D_max whenever D_max>=2. All other admissible
D have a larger C and a no-larger W. The retained nonnegative integer
array f in `evidence/assets/finite_potential.json` satisfies, for every
such edge,

```text
W<=1000+f(m)-f(n),        f(1)=0.                    (1)
```

The [evidence checker](evidence/_index.md) recomputes the entire finite
edge set and (1) from exact integers. It does not trust a stored verdict.
Consequently Phi(m)=f(m)/100+(1/100)log_2 m is nonnegative and
e<=10+Phi(m)-Phi(n) throughout this box. Every path starting at one
and staying in the box has R<=10t. This is a finite author-recorded
calculation; it is not L3789, a formula for all banks, or an asymptotic
estimate in the exponent cap.

The array can be found by iterating
f_new(m)=max(0,max_n(W(m,n)-1000+f(n))), where W(m,n) is the
maximum over the finite exponents. Its stabilization supplies the
certificate. Verification needs only the array and the edge inequality,
not that search procedure or a floating logarithm.

## Exact lower control and failed regular potential

[[theory/g1_tower/L3790_positive_generalized_cycle_loss/_index|L3790's
source-one cycle]] has banks 1,173,475,119,53,17,7,1, total binary
clock 485, total ternary exponent 306, and exact mean loss greater than
8.8. All its exponents are at least ten. Repeating it produces separated
rows with linear loss and a fixed source, but leaves room for a finite
linear upper bound. In particular a conjecture of bounded total loss
or slope zero is false; the open supplier permits positive slope.

For every h and every finite residue modulus, upward edges 1->n with
fixed K=h and fixed C force Phi(n)<=epsilon log_2 n+O(1). Downward
edges m->1 with fixed D=h and fixed C force Phi(m)>=log_2 m-O(1).
[[theory/g1_tower/L3791_residue_log_potential_obstruction/_index|L3791
constructs both infinite families in the same admissible residue class]].
Thus Phi(m)=kappa_r log_2 m+o(log m) cannot work, even with a
different kappa_r for each of finitely many residue classes. A potential
depending on finer arithmetic, without an asymptotic slope, remains open.
The finite array demonstrates consistency on a box, not an extension.

## Arithmetic horizon repairs and the remaining full-history value

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/_index|17-edge source-one control]]
has exact mean loss greater than 109/10 at h=2. Thus A=10 does not
extend from the finite box to every generalized bank; an unspecified
larger finite A remains possible.

[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_index|L3792 computes the unrestricted finite-horizon return and access profiles]],
with every intermediate bank included, and proves that each fixed horizon
fails the potential inequality. The incoming cost is the negative maximal
access weight. [[theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_index|L3793 also excludes continuous asymptotic combinations of finitely many such values]].
Bounded corrections and fixed per-edge penalties leave the profiles unchanged.

The remaining candidate is a penalized unbounded-horizon value, or other
arithmetic data with no continuous finite-horizon profile. Its finiteness
still requires the uniform cycle estimate. At h<=10 the positive cycle
already makes the unpenalized full-horizon supremum infinite. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/trees|coherent packet tree]]
provides a different complete-history construction, whose simultaneous
height and outside-mismatch estimate is open.

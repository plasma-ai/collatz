---
name: theory/models_computation/L7968_anchored_cut_windows/_proof
desc: |
  Exact signed corrections, a Diophantine cut window, anchored rigidity,
  and the reduction of the finite all-parameter check to two inputs.
tags: []
sources: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-27T23:17:52Z
---

# theory/models_computation/L7968_anchored_cut_windows/_proof

***

Use the notation of
[[theory/models_computation/L7968_anchored_cut_windows/_index|L7968]].
The pure states r_j=P_j/Q_j lie in [1,2), and the next exponent is
two precisely when r_j<3/2. At B write

    3d_(j+1)=4d_j+delta(d_j),
    delta(d)=0,-1,+1 for d=0,1,2 modulo 3.

At A the correction is zero and the guard is 3 dividing d_j.
For a surviving prefix there is an exact signed integer N_j with

    Q_j d_j=P_j m+N_j,
    N_(j+1)=2^c_j N_j+Q_j delta(d_j) 1_(c_j=2).

Consequently |N_j|<=E_j. Comparing 2d_j with 3m gives

    Q_j(2d_j-3m)=(2P_j-3Q_j)m+2N_j.

The coefficient 2P_j-3Q_j is nonzero. If m>h_j its sign cannot
be changed by the correction, proving the asserted exceptional window.
The equality case stays inside the window, with the cut assigned to A.

## Polynomial ceiling

Writing d_j=m r_j+e_j gives

    e_j=sum_(i<j,c_i=2) delta(d_i) r_j/(3r_(i+1)).

The same expression with every delta replaced by 1 equals E_j/Q_j.
Thus E_j/Q_j<2j/3 for j>=1. Also

    |r_j-3/2| >= (ln 2) ||(j+1)L||.

Indeed the logarithmic distance is
|s_j+1-(j+1)L|, at least the distance to the nearest integer, and
the derivative of 2^x on [0,1] is at least ln 2. The
[[theory/g1_tower/L328_rhin87_effective_measure/_index|effective measure]]
gives ||qL||>1/(360q^(133/10)). Hence

    h_j=(E_j/Q_j)/|r_j-3/2|
       <(240/ln 2)j(j+1)^(133/10)
       <360(j+1)^(143/10),

using ln 2>2/3. At j=0 the ceiling h_0=0 is immediate. This
consumes only the stated measure, under its existing source warrant.

## Why complete cut agreement would terminate anchored paths

For even m, the native annular map F_m preserves [m,2m): a B step
below 3m/2 stays below 2m, and a guarded A step at or above the cut
stays at least m. Suppose a path beginning at m never dies. If every
exceptional window agrees with the pure code, induction makes its
entire code c. Since the path is deterministic on a finite set, that
code must be eventually periodic. But the limiting average exponent
of c is the irrational number L. This is impossible.

This conclusion concerns the path **starting at the specified m**.
It does not assert that every cycle of F_m would contain m. The
[[research/record_depth_duality/annular_cycles/anchored_windows|application to a balanced cycle]]
uses that cycle's own minimum, through L7965.

## Anchored rigidity at convergent scales

Let q_n,q=q_(n+1) be consecutive continued-fraction denominators of L,
q>=3. If k<q and m>=2q^2, the native c-prefix and the path of F_m
from m have the same first k decisions and simultaneous native death.
For j<k, best approximation gives

    ||(j+1)L|| >= ||q_n L|| >1/(q_n+q)>1/(2q).

Therefore m|r_j-3/2|>q ln 2>2q/3>|e_j|. The correction cannot
change the cut; the A guard is identical. Induction proves the claim.

## Complete finite certificate

A native length-j cylinder is recorded as (rho,v), meaning

    m=rho+3^j h,    G_prefix(m)=v+P_j h.

To append a letter, put h=t+3u. At B keep all t=0,1,2; at A keep
the unique t satisfying v+P_j t=0 modulo 3. The resulting rows are
disjoint and exhaustive. A row may be pruned below a bound X exactly
when its least even member at least 4 exceeds X. Original inputs,
including their actual images, are retained throughout.

The exact checker generates h_j for every 0<=j<200. The largest
floor(h_j) is 4633 at j=199. It enumerates only the original even
inputs below these ceilings, by the complete cylinders just described.
All native survivor sets inside the windows are empty except at j=4,
where the candidates are m=8 and m=12. Both agree with the true cut.
Every larger original input is already covered by the rational window
proof. This proves the finite-length, all-parameter assertion.

The cylinder checker is independently compared with direct iteration
of every even input through 20000 at each length through 18. Required
code and the two-input check live in
[[research/record_depth_duality/evidence/_index|the executable evidence]].
The excluded m=2 has F_2 code BA, while c begins BB; the checker
replays this exception. No finite coverage here proves all-length
agreement, and no part consumes the provisional infinite-cocycle argument.

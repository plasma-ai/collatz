---
name: theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_proof
title: "Subcritical Green convergence would exclude positive cycles — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Subcritical Green convergence would exclude positive cycles — proof

***

Use the densities of [[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|L8129]]: h_0=1 and P f(y)=6 sum 3^(-a) f((2^a y-1)/3), over a>=1 with an integral positive odd predecessor; h_k=P^k 1.

## 2. The infinite correction and its consumer

Specialize to m=3, sigma=+1. Write P for the positive operator on functions of
positive odd integers defined above, so h_k=P^k 1. Define

    s=log_2 3,
    lambda=3^s/6,
    G_beta(n)=sum_{k>=0} beta^(-k) h_k(n).                       (2)

All terms are nonnegative. **Open premise:** G_(21/20)(n) is finite at every
positive odd n>=1025. Finiteness just on this domain suffices. Nonnegative
summation of the inverse recurrence would then give

    P G_beta(y)=beta (G_beta(y)-1).                            (3)

Equation (3) is valid as an extended-real identity before assuming finiteness;
finiteness at y forces it at every predecessor used on its right.

For an inverse branch n=(2^a y-1)/3,

    (n+1/3)^s = (2^a y/3)^s = 3^a (y/3)^s.

Consequently g(n)=G_beta(n)/(n+1/3)^s, restricted to odd nonmultiples of 3 at
least N, satisfies

    sum_{n>=N, Tn=y} g(n)
        <= lambda beta (G_beta(y)-1)/y^s
        < c_y g(y),
    c_y = beta (3+1/y)^s/6.                                  (4)

For beta=21/20 and N=1025, c_y<1. This is an exact inequality: s<317/200 follows
from 2^317>3^200, and

    21^200 * 3076^317 < 120^200 * 1025^317.

The evidence checks both integer-power comparisons. Each term in the incoming
sum is positive. Hence g(Tn)>g(n) on every internal edge in this domain. Summing
these strict inequalities around a finite cycle is impossible.

The finite exception certificate checks every odd starting integer below 1025
reaches 1. It retains 834 nonterminal edges on 835 vertices, with largest ordinary
odd height 83501. A cycle meeting those starts would therefore be terminal.
Every other positive cycle is wholly in the domain of (4). A cycle cannot contain
a multiple of 3, because no odd value of T is divisible by 3.

Thus the open finiteness premise in (2), together with the retained finite
exception certificate, would exclude every nonterminal positive integer cycle.
A hypothetical native unit return with integral odometer gives precisely such
an odd cycle. This supplies the end-to-end consumer of the construction, not
the missing finiteness premise.

One can instead take beta=1001/1000 and N=11. The same exact check is

    1001^200 * 34^317 < 6000^200 * 11^317.

This smaller cut was used to calibrate all four requested heights. Choosing the
larger finite exception set is a tested repair that allows the less demanding
discount 21/20. Neither choice proves convergence.


## Packing does not prove the premise

## 5. Best elementary convergence attempt: exact critical cancellation

Let N_(k,A)(y) count length-k inverse words at the positive odd integer y, with
total exponent A and all intermediate values integral. For a fixed k,A,y,
different words have different starting integers: the forward integer orbit
recovers its valuation word uniquely. The affine composition gives

    2^A y=m^k n+C(word),  C(word)>0.

Thus 0<n<2^A y/m^k, N_(k,A)(y)<=2^A y/m^k, and N is zero unless
A>k log_2 m-log_2 y. This is the step that spends ordinary positive integrality.
With h_k(y)=(2m)^k sum_A 3^(-A)N_(k,A)(y), geometric summation gives

    h_k(y) <= 3 y^s [2 m^(1-s)]^k
           = 3 y^s lambda_m^(-k),  lambda_m=m^s/(2m).        (9)

The unused oddness factor can improve a constant, not the exponential rate.
For m=3, this proves convergence from this bound only when beta>lambda^(-1).
The needed incoming contraction requires beta<lambda^(-1), and in fact the
slightly stronger inequality c_N<1. The intervals do not overlap. At the tested
beta=21/20 the missing input is a genuine exponential improvement over (9),
not a different multiplicative constant.

The same cancellation survives every geometric weighting. For
p_a=(1-q)q^(a-1), 0<q<1/2, set s=-log_2 q and

    lambda_m=m^(s-1)/(2^s-1).

The identical packing proof gives h_k(y)<=C_q y^s lambda_m^(-k), while the
incoming inequality requires beta lambda_m (1+1/(my))^s<1. Choosing q cannot
repair the missing exponential gain. This is a limitation of this packing
argument, not a refutation of Green convergence.

For sigma=-1 the affine equation is 2^A y=m^k n-C(word). It gives no upper
packing bound of the required form. For rational y of fixed denominator d prime to 2m, inverse paths that remain positive lie in a mesh-(1/d) lattice, and their restricted version of (9) has an additional constant d. The full arithmetic density also admits negative predecessors: 5/7 -> 1/7 -> -1/7 is an accepted inverse word. No bound on that full rational density follows from the positive-path packing argument. The displayed positive rational cycles have W<lambda_m^(-r), consistent with the restricted bound. Treating
the mesh constant as the missing integer/rational separator would be false.

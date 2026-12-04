---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/analytic_limits
desc: "Exact real-window and 2-adic representations retain the fixed-integer escape problem; finite remainders and known disk radii do not settle it."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/analytic_limits

Put lambda=243/128, beta=128/243 and I=[251/115,287/115]. The
GE carries are C0=287, C1=251 and source residues r0=91, r1=39.
On an infinite integer realization y_k, the future completion error
delta_k belongs to I and obeys
delta_k=(C_i+128delta_(k+1))/243 at a block of type i.

## Exact real-window equivalence

Define W0=[2264/3105,84/115] and W1=[37/115,1003/3105]. A positive
GE integer exists if and only if some xi>0 satisfies

~~~text
fractional_part(xi*lambda^k) in W0 union W1 for every k>=0.
~~~

For necessity take xi=L(y_0)/128. The current residue and the error
recursion put (r_i+delta_k)/128 in W_i. For sufficiency write
xi*lambda^k=u_k+f_k, select i_k from the disjoint windows, and define
y_k=128u_k+r_(i_k), delta_k=128f_k-r_(i_k). These are positive integers
y_k with delta_k in (C_(i_k)+128I)/243. The integer

~~~text
y_(k+1)-(243y_k+C_(i_k))/128
  =lambda*delta_k-delta_(k+1)-C_(i_k)/128
~~~

lies in I-I=[-36/115,36/115], so is zero. The binary residues then
force the actual original blocks. This converse retains the same integer
part through all times, unlike the relaxed interval covering relation.

Each window has width 4/3105. Multiplication by lambda gives width
9/3680, less than the least gap 1261/3105 between window copies.
Each surviving connected component therefore has at most one child and
its permitted initial width shrinks geometrically. There are at most two
infinite candidates in each unit interval. Countability is not emptiness.

Every finite k-block word still has a distinct positive binary realizer
in (0,128^k). Choosing a terminal error in I supplies a nonempty initial
xi interval for each such word. Thus all 2^k finite words survive; a
source-independent forbidden finite block cannot be extracted. Counting
sources below B via k=ceil(log_128 B) gives only O(B^(1/7)), which
permits the order log B block states of one hypothetical infinite orbit.
An o(log B) estimate for the infinite positive-source set would exclude
it, but is not supplied by this finite-language count.

## The 2-adic expression

Let b_j=(C_j-251)/36. The exact infinite 2-adic identity is

~~~text
sum_(j>=0) b_j*beta^j=-27*(115y_0+251)/460.
~~~

It follows by summing y_0=-sum C_j*128^j/243^(j+1) in Q_2.
The remainder after k digits, rescaled by beta^(-k), is
-27*(115y_k+251)/460. The finite evidence checks the corresponding
congruence modulo 2^(7k-2) and every split through eight blocks.
It is the same fixed positive integer y_0 that must equal this 2-adic
expression. Nonemptiness of a 2-adic digit set is insufficient.

Rationality of this starting expression gives no finite remainder set:
the displayed remainders grow on an actual positive GE orbit. This
specific finite-remainder argument needs a boundedness input it does
not have. An eventually periodic GE itinerary is impossible for a
positive integer: its period has affine fixed point
-C/(243^r-128^r)<0. This sign calculation does not exclude an
aperiodic integer itinerary, and it changes for 3x-1.

## What the known analytic disks do and do not supply

For a hypothetical GE integer define

~~~text
Y(z)=sum_(k>=0)y_k*z^k,
G(z)=(128-243z)Y(z)=128y_0+sum_(k>=1)C_(k-1)*z^k.
~~~

G has bounded integer coefficients and converges in the complex unit
disk. There it gives Y a meromorphic expression with a pole at 128/243;
the numerator at that positive point is positive, so it does not cancel.
A rational finite-alphabet series would have an eventually periodic
coefficient sequence: its eventual linear recurrence evolves in finitely
many coefficient states. Thus G is not rational under this hypothetical
positive realization. No p-adic natural-boundary assertion follows from
that observation.

At every finite prime the power-series radius of Y is exactly one.
Integrality gives at least one. A radius greater than one would force
y_k to tend to zero p-adically, and hence force 128y_k-243y_(k-1)
to tend to zero. Its two possible fixed nonzero values 251 and 287
make that impossible. This proof does not assume that every y_k is a unit.

These disks provide no radius product strictly greater than one for a
meromorphic rationality criterion. For a reference formulation see
[Kedlaya, Weil cohomology in practice, Theorem 11.1.4](https://kskedlaya.org/weil-cohom/chapter-11.html).
No application of that theorem is claimed. A larger meromorphy domain,
functional equation or strict capacity input remains a possible additional
hypothesis; none is supplied by the integral recurrence itself. This is
the failure point of this disk argument, not a prohibition on all
analytic approaches.

---
name: research/models_computation/unit_return_trace/height_depth/rates
title: "Density rates, first-hit bounds, and finite-pole failures"
desc: "The stronger exponential moment has a logarithmic first-hit consequence; packing and finite poles do not supply a separator."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Density rates, first-hit bounds, and finite-pole failures

***

Use T(n)=oddpart(3n+1) on positive odd integers and set

    s=log_2(3), R=6/3^s, u=3076/3075, rho=R*u^(-s).
    w_k(n)=6^k/3^A=R^k*(3^k/2^A)^s,
    h_k(y)=sum_{T^k(n)=y}w_k(n).

Here A is the sum of the exact dyadic valuations along the complete word.
GAP 1* denotes the light-subsequence claim L8138, and G-L the prescribed
finite-source ladder claim L8144. All closed results have author standing.

## 2. Distinct-source packing: exact failure and its scope

### The single-word stopping-time implication is proved

Before the first hit of y the forward values v_i are distinct positive odd
integers. Thus

    product_{i<k}(1+1/(3v_i)) <= C (k+1)^(1/6).

If G_beta(y) is finite and c=R/beta>1, each of its nonnegative word terms is
bounded, and

    c^k (y/n)^s product_i(1+1/(3v_i))^(-s) <= G_beta(y).

Taking logarithms first gives k=O_y(log n), then

    k <= (s/log c) log n + O_y(log log n).

This verifies the substance of the exponential-moment overshoot without relying on
any literature attribution. The assertion is a uniform bound over all first
hits of this fixed y, not a sampled stopping-time observation.

For GAP 1*, a lower bound on one coefficient does not control coefficients at
other depths. The preceding argument consequently does not derive such a
pointwise bound from GAP 1*. This is a limitation of the argument, not a proved
logical independence between GAP 1* and every stopping-time bound.

### The proposed pigeonhole step is false from its reduced premises

At each fixed depth, positivity gives

    2^A y = 3^k n + C_w,     C_w>0,
    alpha_k(n) <= y/n.

If y is acyclic, source sets at different depths are disjoint. These facts,
including the actual slopes 3^k/2^A, still permit all-depth heaviness.

Here is explicit data satisfying those reduced hypotheses. Fix y=1025. For
every k>=1 set n_k=y+2k, and choose A_k minimally so that

    2^(A_k) y >= 2*3^k n_k.

Then A_k>=k and, with C_k=2^(A_k)y-3^k n_k,

    C_k>0,
    y/(4n_k) < alpha_k=3^k/2^(A_k) <= y/(2n_k).

The odd source labels are distinct and even lie above y. The critical sum
sum_k alpha_k^s converges. Nevertheless

    [R^k alpha_k^s]/rho^k > [y u^k/(4n_k)]^s -> infinity.

This is not a Collatz inverse tree: no assertion is made that C_k has the
required digit-word expansion or that these data compose into literal
transitions. That omitted word constraint is exactly the missing input. The
data refute a deduction from packing, first-visit uniqueness, positive affine
remainders, and critical summability alone. The program checks the inequalities
at k=1,10,100,1000,10000,20000; the displayed formulas prove the whole model.

A second correction concerns the scale of a forced small ancestor. From
all-depth heaviness h_k>=epsilon rho^k, the tail of sum n^(-s) yields only

    min{n:T^k n=y} <= C_(y,epsilon) exp(eta k),
    eta = s log(u)/(s-1) = 0.000880998639... .

It does not yield the proposed scale exp(delta k) with delta=log(u)=
0.000325150385. A mass lower bound can be distributed over many sources.
Both scales leave exponentially many available source labels; summing over a
window of depths does not exhaust them. The polynomial-label model already
shows why even the stronger proposed count cannot supply a contradiction.

Post-mortem: retain exact word arithmetic and actual returns, rather than
attempting another count with only these inputs. No claim that every arithmetic
refinement of packing is impossible is made.

## 3. Pole detection: tested failure and two repairs

### The formal renewal identity is proved; a simple pole is not

If y is on a primitive r-cycle, let A_y(t) count inverse words which reach y
for the first time. Determinism gives the formal identity

    F_y(t) = sum_k h_k(y)t^k = A_y(t)/(1-W t^r).

The coefficients are finite and nonnegative. The cycle alone proves that the
radius of convergence is at most W^(-1/r). It does not prove a simple pole at
that point: A_y can already be singular, or fail to be analytic there. A
simple-pole assertion needs this additional analytic input.

### Finite Padé detection is refuted exactly

The depth-13 experiment is evaluated at the negative-cycle points,
positive points, and rational controls. Approximants [4/4], [5/5], [6/6],
[6/7] were computed from the same residue construction, with floating point
results explicitly diagnostic.

The approximants recover the -1 pole near 0.5 and the -5/-7 poles near 0.864,
close to sqrt(3/4)=0.866025. They do not reliably recover the seven-cycle
pole near (81/128)^(1/7)=0.93672. For example the positive point 3077 has
spurious positive poles near 0.55–0.61.

The decisive obstruction is exact, independent of numerical fitting. Put
M=3^13. Each positive integer y=2M+z below is congruent to its negative
control z modulo 3^13, so h_j(y)=h_j(z) for every 0<=j<=13. The program
retains exact forward paths to 1 for each positive shadow:

| negative cycle point z | positive y | odd steps to 1 |
| --- | ---: | ---: |
| -1 | 3188645 | 43 |
| -5 | 3188641 | 31 |
| -7 | 3188639 | 31 |
| -17 | 3188629 | 31 |
| -91 | 3188555 | 84 |

Every operation on these finite coefficient lists gives the same result on
each pair. Thus a pole inferred from these lists cannot certify periodicity.
This does not refute a statement about infinitely many depths at one fixed
positive integer.

### Repair by holomorphic continuation: open, with the overshoot exposed

Holomorphy on a disk extending past |t|=1/rho would imply convergence at
t=1/rho. Applying the single-word argument with beta=rho gives

    k(n) <= [1/log(u)] log n + O_y(log log n),
    1/log(u) = 3075.49997... .

Thus this proposed analytic repair again needs a quantitative first-hit
bound, not merely cycle exclusion. Proving continuation on that disk is
OPEN here. Meromorphic continuation or regularity near one point after
going around earlier singularities would not provide this convergence and
would not exclude all cycle singularities inside the disk.

### Repair by nonreal cycle poles: the scalar observable can cancel them

Positivity of coefficients and the renewal factor alone do not ensure that
all r cycle poles remain visible. For omega>0,

    (1+omega t+...+(omega t)^(r-1))/(1-(omega t)^r)
       = 1/(1-omega t).

This is the scalar row sum for a weighted primitive r-cycle with constant
edge weight omega. The same row sum comes from an acyclic inverse ray with
that edge weight. The exact tests use (r,omega)=(2,2),(7,3/2). These are
control graphs for the proposed scalar-pole inference, not native integer
Collatz countermodels. Recovering the diagonal or the whole matrix trace
would restore state identities, but then requires the original lattice and
height boundary construction; it is not supplied by the scalar series.

Post-mortem: finite Padé fitting is retired as a separator. Full holomorphic
continuation is no cheaper hard input than the positive series bound for this
purpose. The next repair stays with individual finite coefficients and an
explicit ordinary-integer source boundary instead of asserting continuation.



[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The evidence retains exact witnesses and separates diagnostics from certificates]].

---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls
title: TENDING controls for balance, large gaps and height supply
desc: |
  Two arbitrary-choice DIV*/TENDING families refute balanced-window
  and bounded-gap-slope suppliers. A future large run shields a
  zero-gap slope of ten while every fixed-cluster ratio remains
  below its exclusion threshold. Explicit affordable windows show
  why neither control refutes the actual contact price.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-12-05T03:44:34Z
---

# TENDING controls for balance, large gaps and height supply

These are author-recorded constructions by Plasma AI. They test two
proposed suppliers for the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/odd_step_refinement|odd-step
contact price]]. Both families satisfy the literal DIV*/TENDING
conditions of [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]],
at tier 0. Neither is asserted to have a rational seed or to be a
counterexample to L527. Their height bounds do not establish evaluated
nonvanishing.

Write alpha=log_2(3), kappa=alpha-1. The exact inequalities
`3/2<alpha<8/5` will suffice. At odd-step index i let Gamma_i
be the total number of preceding zeros. The homogeneous multiplier
there is 2^(kappa i-Gamma_i). All real affine heights below start
at the real value 1.

## 1. A band of slopes can pay the actual price

For a sequence of M-odd-step windows, suppose fixed finite
0<=a<=b and e_M=o(M) satisfy, for every interval inside the window,

```text
a h-e_M <= Gamma_(i+h)-Gamma_i <= b h+e_M.          (1)
```

Suppose the logarithmic global height at the start is at most
beta M+o(M), beta>=0. At ell/M tending to lambda in (1/2,1),
the exact odd-step count and affine height give a margin at least

```text
[F_(a,b)(lambda)-beta] M-o(M),
F_(a,b)(lambda)
 =(1+a)(1-lambda)-max(kappa-a,0)lambda
  -(b-a)(1-lambda)^2/[2(2lambda-1)].                (2)
```

Here the actual row discrepancies obey
`Delta_h<=(b-a)h+2e_M`, the interval gain is at least
`(1+a)r-e_M`, and the largest local upward excursion of
`kappa i-Gamma_i` is at most `max(kappa-a,0)u+e_M`.
The affine sum has logarithm at most this excursion plus
O(log M): its b-th term is

```text
2^(kappa b-Gamma_b)
 [1+(1/3)sum_(i<b)2^(-kappa i+Gamma_i)].
```

Summing the row bounds and dividing by u-r proves the last term
of (2); the image-count logarithms contribute O(log M).
Thus a strict inequality F>beta supplies the one-row height part.
It does not supply a nonzero literal form.

Degree optimization is material. For a<=kappa and w=b-a>0,
the maximizing degree ratio satisfies

```text
2lambda-1=sqrt[w/(4alpha+w)],
sup F_(a,b)=1+a-alpha/2+w/4-sqrt[w(4alpha+w)]/4.     (3)
```

Putting delta=2lambda-1 in (2) gives
`1+a-alpha/2+w/4-(alpha/2+w/8)delta-w/(8delta)`;
minimizing the final two positive terms proves (3). At w=0
the supremum is approached as lambda decreases to 1/2. A fixed
lambda>1/2 with a strict margin is required before taking M to
infinity. Testing only lambda=5/8 is not an optimized test.

## 2. Balanced windows with negligible starting height need not exist

Define F(0)=0 and, for every integer n and positive t,

```text
F(t)=(3/16)t+(1/12)4^n,  4^n<=t<=2*4^n,
F(t)=(5/16)t-(1/6)4^n,   2*4^n<=t<=4^(n+1).
```

The endpoint values agree. Its slopes lie in [3/16,5/16],
F(4t)=4F(t), and

```text
F(4^n)/4^n=13/48,
F(2*4^n)/(2*4^n)=11/48.                           (4)
```

Let d_j=floor(log_2(j+1))+16, D_j=sum_(i<j)d_i, and
choose eta_j in {0,1} arbitrarily and independently. Set

```text
g_j=floor(F(D_(j+1)))-floor(F(D_j))+eta_j,
w=1^(d_0)0^(g_0)1^(d_1)0^(g_1)... .
```

All gaps are positive, and
`(3/16)d_j-1<=g_j<=(5/16)d_j+2`. The inverse multiplier
q_j=2^(d_j+g_j)/3^(d_j) is below 1/2, since
`log_2(1/q_j)>=(alpha-1-5/16)d_j-2>1`.
The positive affine value at the next anchor exceeds twice the
previous one. Values increase in a one-run and decrease through
the following zeros to that larger next anchor. This proves DIV*
at every parity position.

Successive depths differ by at most one. The anchor scores
3d_j-2r_j strictly decrease. At the exit of run j the next anchor
is the largest later anchor and has clearance

```text
Q_j=3d_(j+1)-2g_j >=(19/8)d_j-4 -> infinity.
```

At remaining one-depth h, pd is exactly 5h>=Q_j; no zero
position is pd. This is the complete suffix comparison, with the
same definition as [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]],
at tier 0. It proves literal TENDING, including the pd points
inside runs.

In odd-step coordinates,

```text
Gamma_(D_j)=floor(F(D_j))+sum_(i<j)eta_i,
max_(0<=i<=N)|Gamma_i-F(i)|=o(N).                  (5)
```

Indeed, at a point of run j the discrepancy is at most
`j+1+(5/16)d_j`. The maximum number of runs through odd
index N is O(N/log N), and their maximum length is O(log N).
These estimates hold for every choice sequence.

The global real affine height at odd index s is at least its
homogeneous multiplier, so

```text
log_2(1+X_start)>=(kappa-5/16)s-o(s).               (6)
```

Suppose windows starting at odd indices s, with lengths M
tending to infinity, had both negligible starting height and
uniformly balanced prefixes, even with a varying slope rho_M:

```text
log_2(1+X_start)=o(M),
max_(0<=i<=M)|Gamma_(s+i)-Gamma_s-rho_M i|=o(M).    (7)
```

By (6), s=o(M). The endpoint of (7), (5), and the Lipschitz
bound for F show that rho_M is bounded. Let N be the largest
power of four at most M. Then N>M/4 and N/2>M/8. Both absolute
indices lie inside the window for large M. Applying (7) there
would force Gamma_N/N and Gamma_(N/2)/(N/2) to have the same
limit difference from rho_M. Equations (4)-(5) instead give a
difference tending to 1/24. This contradiction refutes (7).

Nevertheless these words have affordable rows. At a fixed start,
(1) holds with a=3/16, b=5/16, beta=0. Already lambda=5/8 gives

```text
F_(3/16,5/16)(5/8)=19/16-5alpha/8-9/256>39/256.
```

Thus (2) gives a positive linear margin. Each fixed number J of
maximal runs has length O_J(log j), while the starting height
is at least a positive multiple of D_j. The normalized
fixed-cluster ratio therefore tends to zero. The balance failure
is neither a failure of the actual price nor a rational-realizer
counterexample.

## 3. Large gaps can be shielded by a later anchor

A second construction defeats a universal upper gap slope of 3/2.
It also survives both fixed-cluster necessary conditions from
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]]
and [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]],
both at tier 1 within their exact accepted scopes. Their value
conclusions are not premises of this author-recorded membership
calculation.

Begin with `1^625 0`. For each n=0,1,..., append the following
stage. It starts at odd-step index a_n=625*3^n. Put D_n=n+16.
To partition an integer L>=D_n into small run depths, take
q=floor(L/D_n) parts: the first q-1 equal D_n and the last
equal D_n+(L mod D_n). Every part lies in [D_n,2D_n).

- One large run of depth 77*3^n, followed by one zero.
- Small runs with total depth 1143*3^n, partitioned as above;
  each following gap is 1+eta.
- Small runs with total depth 30*3^n, partitioned as above;
  each following gap is 10d+eta, where d is that small run's depth.

Every eta is an independent arbitrary member of {0,1}. The
stage contains exactly 1250*3^n odd steps, so the next begins
at a_(n+1)=1875*3^n. All maximal run depths and gaps are positive.

For any run in the final, large-gap part, the next large anchor
has depth 231*3^n. The elapsed distance from the start of that
part to this anchor is at most

```text
330*3^n+q_high,   q_high=floor(30*3^n/D_n).
```

Consequently, from the exit of every run in that part, its
clearance is at least

```text
3*231*3^n-2(330*3^n+q_high)
 =33*3^n-2q_high >29*3^n.                         (8)
```

For a large run or a small run in the middle part, its gap is
at most two and its next run has depth at least D_n. Its
clearance is therefore at least 3D_n-4. These are lower bounds
using specific later anchors; the maximizer need not be the
immediate next one.

The suffix maxima exist. In stage n every anchor has depth at
most 77*3^n and position at least 625*3^n, so its score is at
most -1019*3^n. Scores at all later positions tend to negative
infinity. At a remaining depth h in any run, pd implies
5h>=Q at that run's exit, by direct score comparison. The
bounds above tend to infinity for every run. This proves the
full TENDING quantifier: inside a zero gap, the same future
anchor has positive score, so no zero position is pd. In
particular the large-gap blocks
cannot be tested using only their immediate next small anchor.

Define a continuous scale-periodic F by, for every integer n,

```text
F(t)=150*3^n,                     625*3^n<=t<=1845*3^n,
F(t)=150*3^n+10(t-1845*3^n),       1845*3^n<=t<=1875*3^n.
```

The endpoints agree, F(3t)=3F(t), and F(t)/t<=6/25.
The stage's zero count is 300*3^n plus at most
`1+2316*3^n/D_n`. Between small-run endpoints its difference
from the linear profile is O(D_n). Summing the geometric stage
errors proves, uniformly on bounded scale intervals,

```text
Gamma_i=F(i)+o(i).                                (9)
```

Thus the homogeneous exponent is at least
`(kappa-6/25)i-o(i)`, with kappa-6/25>13/50.
It tends to infinity at every odd position, and across a zero
gap the minimum is at its final endpoint. This proves DIV* at
all positions. The real carry series converges, since its odd
terms decay exponentially in i. Therefore the logarithmic
affine height at an odd boundary is

```text
log_2(1+X)=kappa i-Gamma_i+O(1).                   (10)
```

On the large-gap interval in stage n, the quotient of total
zeros by total odd steps tends to ten. Its length is a fixed
positive fraction of a_n. Hence no bound
`Gamma_(i+h)-Gamma_i<=(3/2)h+o(a_n)`, uniformly over intervals
at this scale, can follow from DIV*/TENDING. The later large
anchor in (8) is the precise reason that inference fails.

## 4. The shielding run does not trigger the old finite-cluster exit

Fix J>=1. At large stages a cluster of J maximal runs contains
at most one large run. If it and its next run endpoint contain
none, their total distance is O_J(n), against height of order
3^n. If they contain the large run at a_n, their distance is
77*3^n+O_J(n), and the starting height is
`(625kappa-150)3^n+o(3^n)`. Thus the exact limiting upper
normalized cluster ratio is

```text
77/(625kappa-150) <154/325<1.                      (11)
```

The first inequality uses kappa>1/2. The position at the large
anchor is `775*3^n+o(3^n)`, so the fixed-J start-position
ratio has upper limit

```text
1+77/775=852/775<3/2<alpha.                        (12)
```

These computations cover every fixed J, not only the cluster
starting exactly at a large anchor. They show that neither
fixed-cluster criterion supplies an exclusion for this family;
they do not assert immunity from every other method.

The actual contact price is still affordable on an explicit
window. Start at a_n and stop at the first large-gap run,
odd index 1845*3^n. Then M=1220*3^n and the total intervening
zero count is o(M). Use lambda=81/160, so ell/M tends to this
fixed number greater than 1/2. The discrepancy sum gives
log_2||W||=o(M). The starting height is as in (11), and the
local height exponent is at most kappa u+o(M). The normalized
margin is at least

```text
[1995-(9941/8)alpha]3^n-o(3^n)
 >(34/5)3^n-o(3^n) -> infinity.                    (13)
```

The arithmetic in (13) is
`(1-alpha lambda)1220-(625kappa-150)`; its lower bound uses
alpha<8/5. All the small gaps and their arbitrary choices are
included in the o(M) term. This is not an assertion that they
can be neglected in every TENDING word.

The same windows have elapsed length M+o(M), and their
chronological odd-count discrepancies are o(M). Thus the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
matrix]] gives the same positive asymptotic height margin.
Neither construction has supplied evaluated nonvanishing on all
these windows. No seed-value conclusion follows from (13) alone.

## 5. Post-mortem and successor

The balance attempt fails because macroscopic gap-density
oscillations persist across every window long enough to dominate
the starting height. The upper-slope attempt fails because
TENDING compares with every later anchor; a distant large run
can dominate a whole high-gap burst. Both failures meet the
literal word hypotheses and retain arbitrary choices. They
refute these two proposed bridges, not the contact supplier.

Retrying either bridge from TENDING alone is unjustified. The
successor keeps the ordered word, uses the correlated global
height, and tests the chronological matrix's bounded-increment
profile inequality or its exact rectangular count. The supplied
windows in (2) and (13) are positive controls for that attack.
They do not prove a universal supplier, a failure of the
optimized supplier, or the nonvanishing obligation. The
full DIV*/TENDING extension remains open.

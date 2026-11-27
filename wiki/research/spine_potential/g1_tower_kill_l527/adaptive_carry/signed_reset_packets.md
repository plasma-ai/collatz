---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_reset_packets
desc: |
  Signed pole elimination on h=3 improves the coefficient budget but
  leaves an explicit growing-dimension arithmetic theorem unproved.
tags: []
sources: []
created: 2026-10-26T06:44:28Z
updated: 2026-10-26T06:44:28Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_reset_packets

***

The route tested here is exclusion of one positive integer realizing
three consecutive resets at each depth 2,3,4,..., with one even gap
between runs. This is the h=3 minimal hard instance in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression|whole-L527
compression sketch]]. Excluding it is necessary for L527, not sufficient,
and is not a confirmed strictly weaker keystone.

The deciding test is the primitive outside product against the surviving
dyadic clock, with the same original integer Y and all nonzero subsums
checked. [[theory/g1_tower/L3170_signed_reset_packet_tradeoff/_index|L3170
gives the exact pole-eliminating construction and its full normalization]].
It improves on the cost in L3161: a complete sweep with one packet per
plateau has asymptotic outside cost alpha*q^2, instead of
(3/2)*alpha*q^2, where alpha=log2(3). But K is only asymptotic to
(3/2)*q^2, so those packets still fail. Selective splitting really
repairs that coefficient inequality. It pays with growing term count;
the arithmetic estimate needed for that repair is unproved here.

## End-to-end argument and exact missing theorem

1. Assume one positive integer Y realizes the entire tape. For every
   prefix, keep this same Y in the original affine identity. There is
   no restarted bank or newly chosen seed.
2. Perform L3170's signed two-pole splits and complete sweep. Split
   the last t packets into smooth monomials, retaining the first
   q-t packets whole. Full coefficient division removes exactly
   Delta*3^(q+1); evaluated gcd division removes nothing further.
3. All coordinates are positive. Thus every nonempty subsum is
   nonzero. The exact available clock is K=3q(q+5)/2, and the
   number of coordinates is n=q+2t+1.
4. Apply the fixed-dimension inequality through
   [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452's
   specialization of Evertse's Theorem 2]]. In notation with n
   coordinates, choose its constant at most one and write
   E_n(eps)=-log2 C_n(eps)>=0. It gives the inequality below.
5. [GAP] Control E_n(eps) as n grows, strongly enough for (2) below.
   No such control is supplied by the held theorem. If it were
   supplied, the strict inequality would contradict realization.

For the primitive vector, write H for its maximum absolute coordinate
and W for its product of outside-{2,3} parts. The source inequality is

```text
K <= log2 W + eps*log2 H + E_n(eps).                    (1)
```

Theorem 2, page 228, conditions (13) and (14), asserts a constant for
each fixed number of terms and epsilon. Its statement was inspected
against the held print, including the requirement on every nonempty
subsum. Its proof is not checked here; the source premise is consumed
through L1452 at its recorded standing. In particular, this account
does not infer a growth rate from the constant's existence, or choose
epsilon depending on q while pretending the source constant is fixed.

If (q-t)/q tends to lambda, L3170 gives

```text
n/q -> 3-2lambda,
log2 W/q^2 -> alpha*lambda^2,
log2 H/q^2 -> (3/2)*alpha.
```

A precise sufficient additional theorem would give, for one fixed
eps>0, constants valid for all nondegenerate integral n-tuples over
the places {infinity,2,3}, with

```text
limsup_(n->infinity) E_n(eps)/n^2 <= gamma,
alpha*lambda^2 + (3/2)*eps*alpha + gamma*(3-2lambda)^2 < 3/2.    (2)
```

This is a concrete quantitative strengthening of the source theorem,
not an index statement or a renamed whole-H1 supplier. Even
E_n(eps)=o(n^2) for a sufficiently small fixed eps would suffice.
No proof or applicable published premise for (2) is retained here.
A family-specific replacement could also work, but it would have
to prove an estimate on these vectors, not assume the desired
exclusion in another form.

For comparison of proposed quantitative bounds, the greatest permitted
quadratic coefficient within this one-parameter splitting family,
at fixed 0<eps<1/alpha, is

```text
gamma_*(eps) = (1-alpha*eps)/(6-4/alpha+4eps),
lambda_* = 1/alpha-eps.                                (3)
```

Indeed maximize
((3/2)*(1-alpha*eps)-alpha*lambda^2)/(3-2lambda)^2
over 0<=lambda<=1; its derivative vanishes at lambda_* and
changes from positive to negative there. The limiting threshold
as eps decreases to zero is 1/(6-4/alpha). This optimization is
only over which final packets to split, not over all signed
representations. Strict slack and one fixed eps are still necessary.

Full splitting gives 3q+1 coordinates and W=out(Y). Splitting each
plateau into a two-term packet and a singleton gives 2q+1 coordinates
and log2 W=(alpha/2)*q^2+O_Y(q). Both preserve K exactly. Thus
outside-prime cost alone is no longer a universal obstruction after
splitting, but none of these constructions has fixed term count.

## Growing-order barycentric coefficients are not free

Set x=2(2/3)^d and z=2/3, so c_(d+j)=1/(1-z^j x). For r>=1 put

```text
J_k=3^k-2^k,  P_r=product_(k=1)^r J_k,  s_j=j(j+1)/2,
G_(r,j)=P_r/(P_j P_(r-j)),
B_(r,j)=(-1)^j 2^s_j 3^s_(r-j) G_(r,j).
```

The exact partial-fraction identity is

```text
product_(j=0)^r c_(d+j)
    = (1/P_r) sum_(j=0)^r B_(r,j)c_(d+j).                (4)
```

To derive it, the coefficient of 1/(1-z^j x) is
1/product_(k!=j)(1-z^(k-j)); cancelling the negative powers of z
gives (4). Alternatively both sides have the same simple poles
and residues and vanish at infinity. The homogeneous Gaussian
coefficients G_(r,j) are positive integers: their boundary values
are one and

```text
G_(r,j)=3^j G_(r-1,j)+2^(r-j)G_(r-1,j-1).
```

They are prime to 6. The common denominator P_r is exact, since
the j=0 numerator is 3^s_r, prime to P_r. The integer coefficient
tuple including P_r has full gcd one. In fact the two endpoint
numerators are a pure 3-power and a pure 2-power. Consequently

```text
log2 P_r = (alpha/2)*r(r+1)+O(1),
out(B_(r,j)) = G_(r,j),
log2 product_(j=0)^r out(B_(r,j))
    = (alpha/6)*r(r^2-1)+O(r).                          (5)
```

The bounded errors follow from the convergent sum of
log2(1-(2/3)^k). At r=1 the weights are 3,-2; at r=2 they
are (27,-30,8)/5. Order two already introduces the outside prime 5.
Orders one through eight were tested exactly, including full
coefficient content, not merely the size of a raw denominator.

Equation (4) is a coefficient diagnostic. It is not by itself a
sum-preserving endpoint vector. Moving its two sides into a vector
produces a zero sum, outside Theorem 2's hypotheses. Any endpoint
application must keep the complementary rows and recompute their
content, evaluated gcd, height and precision. The cubic coefficient
cost in (5) cannot simply be discarded; nor is (5) a universal
lower bound on every possible endpoint embedding, since further
evaluated cancellations would require their own analysis.

## Exact finite tests and a signed repair

The [re-runnable evidence](../../../../theory/g1_tower/L3170_signed_reset_packet_tradeoff/evidence/_index.md)
tests the original affine vector against direct reset composition,
both two-pole splits, full polynomial and evaluated gcd division,
every binary split choice through q=8, and the packet and splitting
families through q=16 and at q=24,32,64. Positivity excludes all zero
subsums in the theorem's families.

A further explicit signed repair chooses, successively, an integer
t_i minimizing the absolute value of

```text
C_i-t_(i-1)M_(i-1)+t_i M_i,
```

using nearest-integer division and a fixed tie rule. It is chosen
from the affine coefficients, without evaluating or changing Y.
The complementary flow is retained in the next packet, and the
last packet keeps the entire residual. All its coefficient and
evaluation divisors are charged. For q=2,...,16, at Y=3 and at
a legal finite realizer, exhaustive subset tests find no zero
subsum. The integer transfers grow and this rule does not yield
a useful margin in the tested range. This finite failure does
not classify other integer transfers or prove its asymptotics.
For q=16 its largest transfer coefficient has 195 bits; its final
coordinates, rather than just those coefficients, determine the
primitive cost in the table.

The following entries use floor(log2 W), computed by integer bit
length. Y=3 is a fixed arithmetic diagnostic, not a legal realizer
of the displayed long prefixes. Its actual clock is 2 throughout.

| q | hypothetical full K | whole packets | nearest-integer signed transfers | two-piece packets | split last floor(3q/8) plateaus |
| --- | --- | --- | --- | --- | --- |
| 4 | 54 | 47 | 47 | 24 | 31 |
| 16 | 504 | 486 | 645 | 244 | 210 |
| 32 | 1776 | 1779 | not tested | 890 | 733 |
| 64 | 6624 | 6800 | not tested | 3401 | 2730 |

The tail-split vector has respectively 7,29,57,113 terms in these
rows. Its full-splitting version has 3q+1 terms and W=1 at Y=3,
but still only two actual clock bits. A table assigning it K
would manufacture the desired gain.

The fixed positive exit Y=234012487671 is a stronger distinction:
it realizes the first three plateaus, giving clocks 21 and 36 at
q=2 and q=3. Its actual precision is 41 at q=4 and stays 41 at
every larger tested q. In contrast, the separately constructed
finite realizer at q=32 has the full clock 1776, but its tail-split
outside product has floor logarithm 2606, including the original
seed. At q=64 these figures are 6624 and 9552. These finite seeds
are different integers. Neither their precision nor their costs
can be combined with the fixed-Y asymptotic formula by omission.

## Controls, failure point and scope decision

For odd multiplier a, sign c and fixed even gap g, put
h_d=a^d-2^(d+g). Then

```text
h_(d+1)-2h_d=(a-2)a^d,
h_(d+1)-a h_d=(a-2)2^(d+g),
Y_next=(a^d/2^(d+g))*(Y+c(2^g-1)).                     (6)
```

The packet algebra transports with carry factor c(2^g-1).
For a=5 the factor a-2=3 and the actual-state condition
2^d*m=1 modulo 3 must be retained. One cannot reuse outside-{2,3}
costs for a multiplier-5 S-unit argument.

The actual cycles (a,c,d,g,m)=(3,1,1,1,1), (3,-1,2,1,1),
(5,1,2,3,1) remain valid. Their leading fixed-point offsets vanish.
They test sign and nonvanishing assertions, not the unbounded-depth
staircase or its quadratic clocks. The separate original-seed fixture
[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451's seed-7
admissible zero]] is rederived as Delta(s)=9(s-7)/4096 and retained.
The variable s there is the orbit seed, not this page's exit Y.

The failed link is the inference that removing poles supplies a
usable fixed-term arithmetic bound. It is false for the binary
one-packet-per-plateau sweep, by L3170's all-order cost theorem.
The nearest-integer signed repair was tested with its residual and
large coefficients retained and supplies no favorable finite result.
The strongest retained repair is selective splitting: it repairs
the outside-product budget and loses fixed dimension. The precise
remaining theorem is (2), not another carry-image index calculation.

The post-mortem therefore supports developing a quantitative
growing-term estimate, if a credible method for it is proposed,
or testing a genuinely different endpoint-preserving signed
representation. More pole cancellation alone has no demonstrated
route to the required estimate. No proof of h=3 integer exclusion,
of L527, or of a universal obstruction to signed transformations
is asserted. The fixed-integer, sign, root and clock requirements
remain part of any successor test.

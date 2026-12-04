---
name: research/spine_potential/adjacent_pair_trace/quadratic_trace
desc: "An exact whole-conjecture equivalence, its signed covariance and mixed-scale identities, and failed fair-energy and logarithmic corrections."
tags: []
sources: []
created: 2026-10-24T12:19:46Z
updated: 2026-12-04T03:37:29Z
---

# research/spine_potential/adjacent_pair_trace/quadratic_trace

***

All arguments have author standing. The quadratic trace estimate is open and equivalent to universal positive convergence; it is not a weaker keystone. [[research/spine_potential/adjacent_pair_trace/pair_kernel|The pair kernel defines the primitive state and signed parity defect used here]].

## The real logarithmic correction and its exact failure

For positive endpoints X,Y and c in {1,-1}, put

```text
q = X mod 2,  r = Y mod 2,
ell_c(z) = log(1+c/(3z)),
L = log(XY),
R = log(X/Y)-d log 3.
```

Every logarithm is real and defined. The two actual step identities are

```text
L' - L = -2 log 2 + (q+r) log 3
           + q ell_c(X) + r ell_c(Y),
R' - R = q ell_c(X) - r ell_c(Y).                 (RL)
```

They follow by writing T_c(z)=z*3^(z mod 2)/2 times
(1+c/(3z))^(z mod 2), and using d'=d+q-r. This is a deterministic
identity on the actual endpoints, with no fresh parity assumption.

When I is odd, q+r=1. The product height then has drift
log(3/4)+ell_c(Z), where Z is the odd endpoint. For c=1 and Z>=3
this is at most log(5/6)<0. However its difference between the two
parity branches is only ell_c(X)-ell_c(Y). On a ray with both endpoints
tending to infinity this tends to zero, whereas the branch difference
of d^2 is 4d. A bounded scalar multiple of the product-height increment
therefore does not pay this quadratic parity discrepancy. The raw log
ratio has a leading 2 log 3 branch difference, but removing d log 3
leaves exactly the reciprocal-endpoint occupation term in (RL).

More explicitly, for a pair starting at n,n+1,

```text
d_H log 3 = log(X_H/Y_H)-log(n/(n+1))
              - sum_(t<H) [q_t ell_1(X_t)-r_t ell_1(Y_t)].  (RO)
```

Bounding these actual time occupations is an additional requirement.
Neither a fair-prefix moment nor a bound on the present endpoint scale
bounds their signed accumulated difference after the available prefix.

There is an exact obstruction to turning a proper logarithmic height
into a pointwise decreasing pair potential. The plus-map state

```text
s=(-1,-2),  Y=3X+2
```

is fixed whenever both endpoints are odd. For every integer j>=1, start
with the actual adjacent pair

```text
n=2^(j+1)-2, n+1=2^(j+1)-1.
```

After one step it has this state and endpoints X=2^j-1, Y=3*2^j-1.
During its next j steps both endpoints are odd, the primitive state
stays (-1,-2), and after i of those steps

```text
X_i=3^i 2^(j-i)-1,
Y_i=3^(i+1) 2^(j-i)-1,       0<=i<=j.             (OL)
```

In particular, log(X_j Y_j)-log(X_0 Y_0)=j log(9/4)+O(1),
whereas log(X_i/Y_i) stays in a bounded interval. Suppose a stationary
potential on this ray has the form

```text
V(s,X,Y)=a log(XY)+b log(X/Y)+O(1),  a>0,
```

with fixed finite a,b and a uniformly bounded remainder on the ray.
Then V at the end of (OL) exceeds its initial value for all sufficiently
large j. It cannot be nonincreasing at every actual step before a pair
certificate. For j>=2 the displayed long segment has neither a meeting
nor two visits to 1. State-dependent coefficients do not evade this
argument when the fixed state's coefficient a is positive.

This kills this proper logarithmic, bounded-correction ansatz. It does
not kill an averaged estimate in (SD), a time-dependent comparison, or
an unbounded arithmetic correction such as a valuation. In particular
the family has small mass in a large annulus, so it is not an averaged
counterexample. Keeping that distinction prevents an obstruction to one
candidate from being promoted to a prohibition on the whole mechanism.

### A deterministic separation that avoids the fair survival tail

Let A_H(n) be the number of odd entries among the first H shortcut
steps of the positive integer n. Set

```text
alpha = log 2 / log(10/3) - 1/2 > 0.
```

The positivity follows from 10/3<4. If n never reaches 1, then every
endpoint in its orbit is an integer at least 3. At every odd endpoint
x>=3, the multiplier T(x)/x is at most 5/3, and at an even endpoint
it is 1/2. Therefore

```text
3 <= T^H(n) <= n (10/3)^(A_H(n)) 2^(-H),
A_H(n) >= H log 2/log(10/3) - log(n/3)/log(10/3).  (BS)
```

If m reaches 1, its eventual shortcut cycle is 1,2, so

```text
A_H(m)=H/2+O_m(1).                               (GS)
```

It follows that adjacent starts with different bad/good labels have

```text
liminf_(H->infinity) |A_H(n)-A_H(n+1)|/H >= alpha. (SEP)
```

This proof does not assume that a nonconvergent orbit is divergent,
that its odd frequency has a limit, or that it has positive density.
The alternative may be a nontrivial cycle. The real lower bound 3 and
the fixed finite initial n are precisely where one positive integer is
used; the proof is not a statement about a random 2-adic word.

### Complete alternative whole-C sketch

For N=2^k with k>=0 define the full, unfiltered annular energy

```text
E_N(H) = (1/N) sum_(N<=n<2N) d_H(n)^2,
d_H(n)=A_H(n)-A_H(n+1).
```

All original pairs are included, including pairs that have already
reached the 1,2 cycle. This convention avoids any hidden removal term.
The proposed arithmetic trace statement is

```text
[GAP QE]
for every fixed dyadic N,
liminf_(H->infinity) E_N(H)/H^2 = 0.              (QE)
```

Here is the entire implication to C. If C were false, let b be the
least bad positive integer. Then b-1 reaches 1. Choose the dyadic N
with N<=b-1<2N. By (SEP), the single pair b-1,b gives

```text
liminf_(H->infinity) E_N(H)/H^2 >= alpha^2/N > 0,
```

contrary to (QE). Conversely, if C holds, the finitely many starts
N,...,2N all enter 1,2 after a finite maximum hitting time. Their
A_H(n)-H/2 are bounded, with a bounded parity-phase oscillation, so
E_N(H) is bounded in H. Thus C implies (QE).

Consequently (QE) is exactly equivalent to C, unconditionally. It is
not a strictly weaker keystone, and a finite experiment cannot certify
its infinite-time quantifier. What the replacement buys is removal of
the unverified predecessor-density and reference-absorption premises
from this whole-C sketch. It does not by itself decrease the established
distance to solving C. A possible tool would be a signed quadratic trace
inequality for the actual Collatz parity cocycle, or an arithmetic
corrector controlling the mixed-scale expression below. No such bound
is currently supplied.

### The exact remaining covariance

Write q_t(n)=T^t(n) mod 2 and

```text
z_t(n)=q_t(n)-q_t(n+1),
p_N(t)=(1/N) sum_n z_t(n)^2,
Gamma_N(t)=(1/N) sum_n d_t(n) z_t(n),
```

where all sums have N<=n<2N. Since d_(t+1)=d_t+z_t,

```text
E_N(H) = sum_(t<H) p_N(t) + 2 sum_(t<H) Gamma_N(t),
0<=p_N(t)<=1.                                  (QE-ID)
```

For the unfiltered state law, in the earlier notation this covariance
is 2 sum_(s:I odd) d e_t(s). Thus (QE-ID) is the quadratic-observable
instance of the signed transfer calculation, with no reference survival
function and no killing. Its first term is at most H. The exact remaining
inequality can therefore also be stated as

```text
[GAP QC] for every fixed dyadic N,
liminf_(H->infinity) H^(-2) sum_(t<H) Gamma_N(t)<=0.  (QC)
```

Nonnegativity of E_N and p_N<=1 force the opposite liminf inequality
>=0, so (QC) and (QE) are equivalent. There is no absolute-value error
budget here: the sign and the factor d are load-bearing.

There is a genuine all-time first-moment cancellation, even after the
prefix bits have run out:

```text
sum_(N<=n<2N) d_H(n)
  = A_H(N)-A_H(2N)
  = A_H(N)-A_(H-1)(N)
  = q_(H-1)(N) in {0,1},       H>=1.             (TEL)
```

The middle equality uses T(2N)=N and its first even step. But (TEL)
does not control the d-weighted covariance in (QE-ID): a finite list
can have signed sum 0 or 1 and a large sum of squares. In particular,
one cannot drop the factor d, apply (TEL), and infer (QC).

For H<=k the exact parity-prefix law does give

```text
Gamma_N(t)=0 for 0<=t<k, and E_N(H)<=H.           (PF)
```

This uses complete residue classes modulo 2^(t+1), or equivalently the
martingale d under the fair pair kernel. It does not use its absorption
or a stationary moment. The direct extension E_N(H)<=H to all H is
false, already at N=2,H=2:

```text
(A_2(2),A_2(3),A_2(4))=(1,2,0),
(d_2(2),d_2(3))=(-1,2),
E_2(2)=5/2 > 2.                                 (EC)
```

At this example sum p=3/2 and 2 sum Gamma=1. The failure occurs exactly
beyond its one-bit prefix horizon. Adding a constant to the fair bound
could avoid this example, but no all-time estimate with such a correction
has been derived. The finite probes are not grounds for assigning one.

The same horizon blocks a direct import from probability. The first k
parities of n fix n modulo 2^k, and the N starts of the annulus are
distinct modulo 2^k. So on the annulus the parity sequence generates a
filtration that is complete at time k: every later z_t and d_t is a
function of the first k parities. A central limit theorem for a
stationary sequence that is proved by martingale approximation, such as
the theorem of Maxwell and Woodroofe (2000) for additive functionals of
a stationary Markov chain, which the library does not hold, has nothing
to act on after time k. With respect to this filtration every later
increment of d is already known at time k, so its martingale part is
zero. The fair bound (PF) ends at k for this reason, and (EC) shows it
failing one step later. This is a limit of that import, not of every
comparison with a random model.

The original exact recurrence for A also identifies the arithmetic term
which an induction would have to estimate. For N>=2 put M=N/2. Since

```text
A_(t+1)(2m)=A_t(m),
A_(t+1)(2m+1)=1+A_t(3m+2),
```

expanding the two adjacent squared differences gives

```text
E_N(t+1) = (1/4) E_M(t)
   + (1/M) sum_(M<=m<2M)
      [1+A_t(3m+2)-(A_t(m)+A_t(m+1))/2]^2.        (MS)
```

The cross term in (MS) is not a local nearest-neighbor energy at the
smaller scale. It compares m with 3m+2, and the latter can exceed the
original annulus. Bounds from 0<=A_t<=t or a plain Cauchy inequality
leave order t^2, which is precisely the scale (QE) must improve.
This is the exact failure of a naive smaller-integer or dyadic energy
induction, not a claim that every mixed-scale estimate is impossible.

### Controls decide where the missing arithmetic must enter

The state-prefix martingale, (QE-ID), (TEL), and the appropriate
even/odd recurrence hold for 3x-1 as well. Yet (QE) fails there in an
explicit finite annulus. Under T_-, starts 4,6,8 reach the fixed point 1,
whose odd frequency is 1; starts 5,7 lie in the cycle 5,7,10, whose
odd frequency is 2/3. Hence for N=4 the four d_H(n)/H tend to
1/3,-1/3,1/3,-1/3, and

```text
E_4(H)/H^2 -> 1/9,
H^(-2) sum_(t<H) Gamma_4(t) -> 1/18.             (NC3)
```

This verifies that the exact first-moment cancellation can coexist
with a positive quadratic defect. Any attempted proof of (QC) from
only the shared martingale and telescoping identities proves too much.

The 5x+1 control needs no supposition of a divergent orbit. Its shortcut
cycles 1,3,8,4,2 and 13,33,83,208,104,52,26 have respective odd
frequencies 2/5 and 3/7. The adjacent starts 12 and 13 enter these
different cycles. Therefore the annulus N=8 already satisfies

```text
liminf E_8(H)/H^2 >= (1/8)(1/35)^2 = 1/9800.     (NC5)
```

The quadratic estimate is thus not a generic property of odd affine
maps. What remains to prove for 3x+1 must use more than the common
parity-prefix structure, and it must keep the integer high bits fixed.



## Remaining input and repair criterion

The proper logarithmic correction fails at (OL), and the direct all-time
fair-energy bound fails at (EC). The replacement estimate (QC) removes
predecessor-density and reference-absorption premises but remains equivalent
to the full conjecture. No global covariance bound is supplied.

The
[[research/spine_potential/adjacent_pair_trace/scale_energy|scale-summed
energy attempt]] proves that no positive diagonal gradient weight makes
composition with T bounded on arbitrary finite-energy profiles. Its
discounted nonlocal repair does not give a subquadratic time bound. These
failures leave estimates restricted to the actual parity-count sequence,
nonlocal cross terms, and arithmetic correctors open.

A useful next test must exhibit an inequality for that actual sequence,
or a correction containing an unbounded arithmetic feature such as a
valuation. It must survive (OL), retain the distinct control cycles
(NC3) and (NC5), and keep the higher bits of the original positive integer
fixed. Neither the first-moment telescope nor a generic diagonal
operator estimate supplies it.

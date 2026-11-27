---
name: theory/models_computation/L5838_finite_equal_potential_siblings/_proof
desc: "A finite exact decision for equal-potential smooth siblings; exact argument and limitations."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5838_finite_equal_potential_siblings/_proof

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

Here Sigma(w) denotes nonnegative integers of the form 2^L3^K w-c, with L,K>=0 and c in {1,3}.

Suppose Y reaches 0 with counts(a,b), and write Y+3=2^tau 3^s w,
gcd(w,6)=1. Put Pi(Y)=b-2a. A head on a zero tail within the available
reserve to -c, c=1 or 3, is equivalent to an actual nonnegative y reaching 0
with

```text
y+c=2^lambda 3^mu(Y+3),   mu>=-s,
Pi(y)=Pi(Y)+lambda+2mu,                              (6.1)
```

and, for c=3, 2lambda+3mu<0.

Necessity is affine transfer and the count identity. For sufficiency,
let the first paths of Y and y have counts (a,b) and (a_y,b_y).
Append i zero-state u steps to Y and prepend j inverse U loops at 0
to the reversal of y's path. Choose nonnegative i,j with
i-j=mu-(a-a_y). The multiplier of the composite inverse-after-forward
word is then 2^lambda 3^mu precisely because (6.1) holds. Its residual
ternary reserve is s+a+i-a_y-j=s+mu>=0. Actual guards therefore
transfer at every division to the dyadic shadow, whose final value is
y-2^lambda 3^mu(Y+3)=-c. For c=3 the relative charge is
2lambda+3mu, giving the stated strict payment condition. A head at an earlier meeting transports
to the zero tail with its relative charge and reserve preserved. Thus a
complete no-hit tail decision excludes all in-reserve itinerary heads.

An integer-only finite box avoids relying on floating-point logarithms.
With X=3y+2 and first path counts a_y,b_y, every odd shortcut input before
first reaching 2 is at least 3. A visit to 1 would require a preceding visit
to the already-terminal 2. The exact product identity gives

```text
2^(b_y+1)<=3^a_y X (10/9)^a_y,
Pi(y)<=log2 X-1-a_y log2(6/5).
```

Both log2(6/5) and log2(4/3) exceed 1/4, as their fourth powers exceed 2.
For c=1, write y+1=2^L3^K w and substitute(6.1). This bounds a_y+K
by four times an explicit integer upper bound for

```text
log2(3w/2)+tau+2s-Pi(Y).
```

The initial odd run gives L<=a_y, so L,K and the path's odd-count cap
are finite. The empty path is included. A candidate is stopped at the
necessary count bound without presuming its convergence. For c=3, the
charge inequality bounds L,K directly, and the product bound supplies
each candidate's odd-count cap. Intervening p steps cannot continue
forever without reaching 0 or an odd-count step.

The larger safe integer boxes in the retained tail decision confirm the no-hit results
Y=41,137,169,708585, and recover hits at 9 and 73, including owner 54 for73.
This is only an in-reserve cycle-head exclusion, not an unrestricted
post-reserve exclusion.

### Same-class captures can have unequal potential

Equation(6.1) is an additional condition, not mere Sigma membership.
For the excluded r=5 packet,

```text
n=393213,   Y=708585=4*3^11-3,
S^78(Y)=69=S^2(61),   61=2^6-3<n.
```

Both endpoints are in Sigma(1). Here lambda=4, mu=-11, and

```text
Delta=Pi(61)-Pi(Y)-lambda-2mu=29.
```

That is why the equal-potential test does not see this actual capture.
Even the eventual endpoint0 is in Sigma(1). The assertion that
class changes are indispensable is therefore false at its stated scope.

A first test admits every smaller endpoint 2^L3^K-c, c=1 or 3, below the
unchanged original n. Each owner's entire orbit is literally completed
before being added to the union. For all r=1,...,32 the exit reaches
that complete finite smaller-smooth union. Nonzero defects at the first
meeting occur at:

| r | Post-packet time | Owner | Owner depth | Defect |
| --- | --- | --- | --- | --- |
| 1 | 6 | 29 | 2 | 2 |
| 3 | 19 | 3 | 2 | 7 |
| 5 | 78 | 61 | 2 | 29 |

The other first owners in this finite test have defect 0; the largest
first-meeting time is 163. Ordinary unrestricted capture at r=5 occurs
much earlier. This test repairs the class inference and supplies another
production type; it is not a claim of optimality or global coverage.
Pi(Y) is calculated only after finite convergence here. It is unavailable
as an outer rank before Y is captured.

## Verification standing

This is an author-recorded argument. Finite checks test the displayed inputs and identities; they do not replace the universal deductions or supply outer termination.

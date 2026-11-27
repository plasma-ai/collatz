---
name: theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/_proof
desc: Exact valuations and integer margins distinguish waiting switches from terminal payments at every reserve.
tags: []
sources: []
created: 2026-10-28T04:59:08Z
updated: 2026-10-28T04:59:08Z
---

# theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/_proof

For j>0, v3(4^j-1)=1+v3(j). To see this without an imported
valuation theorem, factor x^d-1 by x-1 for d prime to 3 and x=1
modulo 3; the quotient is d modulo 3. Each cubing contributes exactly
one further factor because x^2+x+1 has valuation one at x=1 modulo 3.
Starting with x=4 proves the formula. With j=(k+1)/2 it gives
v3(U)=1+v3(k+1)=i. Thus w is an odd positive 3-free integer.

The lower endpoint is z=4(2^(k-1)-1)/3. Two E steps reach the odd
integer a=(2^(k-1)-1)/3>1. Its next O reaches 2^(k-2), followed
by k-2 halvings to the first 1. The upper endpoint first halves to
K-1. Its k subsequent O steps follow

```text
3^j*2^(k-j)-1,       0<=j<=k,
```

and end at 3^k-1. Every lower state in this interval is at most z,
whereas every upper state is at least K-1>z. This proves the stated
interval nonmeeting, not a statement about every smaller donor.

During the original head's initial odd burst every canonical price is R.
At x=U-1 the forward price is K and the direct price is R. All subsequent
odd checkpoints before 3^k-1 have both prices K. At the final even
endpoint, k odd gives v2(3^k-1)=1, hence

```text
rho(3^k-1)=(3^k+1)/2 > K > R,
kappa(3^k)=K.
```

Indeed R/K<2^(i+1)/3^i<=8/9 for i>=2, and the other inequality
holds at k=5 and increases thereafter. This proves elementary nonpayment
through the deadline, including the head prefix.

Let r0 be the least positive r with 2^(i+r)>3^i. Equality is impossible.
The exact inequality for a waiting switch is

```text
Q_r<q  iff  3^i < 2^(i+r)-2^(i+r-k-1).
```

Since k+1 is an even positive multiple of 3^(i-1),
k>=2*3^(i-1)-1. Also r0<=i because 4^i>3^i, so
i+r0<=2i<=2*3^(i-1)-1<=k. At r0 the positive integer margin
2^(i+r0)-3^i is at least 1, whereas the subtracted term is at most
1/2. Thus Q_r0<q. At every smaller r the leading inequality already
fails. Monotonicity in r proves minimality.

For a completed payment the exact condition is

```text
Q_r<R  iff  3^i < 2^(i+r+1)-2^(i+r-k).
```

The same integer-margin argument makes its least positive r equal to
r0-1; r0>=2 for i>=2. Thus waiting and payment thresholds differ
by one. The condition 2^r0>(3/2)^i proves unboundedness. For example,
K/4 lies between q and R at i=4, and exceeds R itself at i=6.
A fixed quarter cannot be an all-reserve waiting or payment rule.

Finally k is odd. The source 3^k-1 is 2 modulo 4, so EO is native
and ends at (3^(k+1)-1)/4. If r is even, k-r is odd and the companion's
EO ends at (3^(k-r+1)-1)/4. If r is odd, k-r is positive and even,
so the companion is divisible by 4 and EE ends at (3^(k-r)-1)/4.
In either case the output relation is

```text
x'=3^s*z'+(3^s-1)/4,       s=r+(r mod 2).
```

The constant is integral because s is even. At r>=r0 with r<k this
attaches an actually cheaper waiting companion, but it still needs a
terminally complete chart. No convergence or selector is proved by the
identity alone.

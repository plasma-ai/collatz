---
name: theory/g2_divergence/L4814_matched_phase_collapse_failure/_proof
desc: "Author proof of L4814: Collapsing all eligible spatial phases to their autocorrelation-weighted direction leaves a fixed fraction of diagonal energy unpaid on the cycle 1,2."
tags: []
sources: []
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# theory/g2_divergence/L4814_matched_phase_collapse_failure/_proof

***

All notation is that of
[[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807's positive quadratic form]].
Write lambda=4^(-r), c=||V_N||^2 and d=||F_N V_N||^2. V_N is real
and has mean zero. Its cross term with the constant in the weighted
Gram form is lambda*c. Therefore the two-dimensional Schur formula is

```text
beta = 1 - 1/[1+lambda N-lambda^2 c^2/(c+lambda d)].       (1)
```

If V_N=0 use beta=lambda N/(1+lambda N). No phase average is made.
On this cycle the full shallow pd starts are exactly the even times.
For even N and sufficiently large N at fixed r, every lag h<=H is
eligible, where H=H_(N,r)=O(log N). The selected positive frequencies
and their original autocorrelations are

```text
(h,0),   a_N=N-h             for even h,
(h,1),   a_N=(N-h+1)/2       for odd h.
```

Include their negatives. Put e=floor(H/2), o=ceil(H/2). The exact
correlation kernel for arbitrary positive lag is N-h at even h,
delta=0; (N-h+1)/2 at odd h,delta=1; (N-h-1)/2 at odd h,delta=-1;
and zero elsewhere. Negative lags use reflection.

Expanding c and d using this kernel gives

```text
c/N^2 = 2e+o/2+O(H^2/N),
d/N^3 = 4e^2+2eo+o^2/2+O(H^3/N).                       (2)
```

Here is a direct error justification. A selected coefficient divided
by N differs from 1 (even) or 1/2 (odd) by at most H/N. A kernel
coefficient at a difference of two selected frequencies has the same
error bound with 2H in place of H. There are O(H) terms for c and
O(H^2) terms for d. In d the even-even pairs contribute 4e^2; the
two orders of even-odd pairs contribute 2eo; and the same-spatial-sign
odd pairs contribute o^2/2. The opposite-spatial-sign odd pairs vanish.
This proves (2) without quadrature or a limit interchange.

Since e/o tends to one, c^2/(N d) tends to 25/26. Also c/d tends to
zero. Consequently the subtracted gain in (1), divided by lambda N,
tends to 25/26. Its Schur denominator grows like lambda N/26 and
beta tends to 1.

For a finite check of the mechanism, retain only lags one and two
and write N=2m. Then

```text
V=m(su+s^-1 u^-1)+(2m-2)(s^2+s^-2),
c=10m^2-16m+8,
d=52m^3-128m^2+112m-32.
```

The exact evidence recomputes these polynomials and the finite costs.
The full-support limit above is the argument for the stated theorem.

For any C choose a fixed r with C2^(-r)<1. The limit contradicts
that envelope. For the summed version, fix R. Eventually J_N>=R
and each of the first R nonnegative costs tends to 1, so the liminf
of the whole sum is at least R. Let R grow. All even cut indices
are full pd here. The full coherent optimum need not fail: the
[[theory/g2_divergence/L4816_retained_phase_bank_budget/_index|phase-resolved bank]]
retains separate spatial groups and satisfies a bounded-cycle bound.

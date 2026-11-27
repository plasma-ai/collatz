---
name: theory/models_computation/L9893_complete_window_odd_lift/_proof
desc: "Author argument with literal-integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/L9893_complete_window_odd_lift/_proof

***

## Complete-window transport

For a fixed w>=1 and a binary word s of length w, N_(h,s)(n) counts
ternary truncations floor(n/3^b) whose binary words have length at least
h+w-1 and whose complete window at position h from the most significant
end is s. Missing digits are never supplied by zero padding.

For each source truncation of binary length h+w-1 let A_(h,s)(n)=1
at its final complete window, and zero otherwise. There is at most one
such truncation at a given height, because successive positive ternary
truncations shrink by a factor at least three. Let B_(h,s)(m) indicate
the complete window of m at position h. Then, for every n>1,

```text
N(n)-N(Tn)=A(n)-1_[n odd] B(Tn).
```

For an even source, floor(n/(2*3^b)) is the halved b-th truncation,
so its last complete window is removed. For odd n and m=(3n+1)/2,
floor(m/3^b)=floor(n/(2*3^(b-1))) for b>=1. To verify the floor identity,
write n modulo 2*3^(b-1); its odd remainder is at most that denominator
minus one, so adding 1/3 cannot cross the next multiple. The target
truncations therefore consist of the halved source truncations and the
new word m. This proves the same deletion/insertion formula.

For s<t let c_(s,t)(N)=N_s N_t, and let c_(s,s)(N)=N_s(N_s-1)/2.
The moments M_(w,s,t,p)=sum_(h>=2) h^p c_(s,t)(N_h), p=0,1,
are natural. Every nonnegative combination is nonincreasing at even
edges, where each histogram coordinate can only be deleted. The same
holds for Z_(v,p)=max_(h>=2) h^p(v dot N_h)^2 when v is nonnegative;
empty maxima are zero. A terminal-state guard can switch on an even
edge, so guarded versions do not inherit that monotonicity argument.
All these statements use the actual canonical source and quotient.

## The exact odd-run clock

Set E(1)=1, k(1)=0. For even n set E(n)=n,k(n)=0. For odd n>1 write
n+1=2^k u with u odd and put E(n)=3^k u-1. Induction gives

```text
T^j(n)=3^j 2^(k-j) u-1,  0<=j<=k.
```

For j<k this is odd and above 1; for j=k it is even. In particular
k is exactly the remaining length of the actual odd run and
E(Tn)=E(n), k(Tn)=k(n)-1 at every odd source n>1.

Let S be any total nonnegative rational function on the positive even
integers and on 1, with S(1)=0 and one fixed positive denominator D
such that D*S is integer-valued. Define R(n)=S(E(n))+k(n).
Then R>=0, D*R is natural-valued, and R(n)-R(Tn)=1 at every odd
source n>1. At an even source the strict-payment condition is exactly

```text
S(n)-S(E(n/2)) > k(n/2).
```

No all-input payment is inferred merely from this reduction. For an
integer-valued S the condition is equivalent to the margin at least
1+k(n/2); for rational S that margin is a stronger sufficient condition.
With S=H plus unguarded nonnegative moments or peaks, every source
divisible by four pays at least one, since its successor is even, H
falls by one, and the unguarded costs cannot increase. Guarded versions
still have exact odd-edge payment but need separate even-edge analysis.

## Controls

The identities use specifically the odd branch (3n+1)/2. They are not
asserted for the control maps. Any total readout, evaluated on a closed
3x-1 or 5x+1 cycle, telescopes to zero and cannot strictly decrease on
all its edges. The shared checker replays the cycles through 5 and 17
for 3x-1 and through 13 and 17 for 5x+1. Isolated center positivity
supplies no distinction between these maps.

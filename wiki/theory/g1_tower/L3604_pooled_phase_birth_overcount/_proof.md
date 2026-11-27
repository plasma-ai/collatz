---
name: theory/g1_tower/L3604_pooled_phase_birth_overcount/_proof
desc: A simple rational shadow certifies three deep integer pd anchors, and a resonant ray gives a linear layer gain at linearly many phases.
tags: []
sources: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3604_pooled_phase_birth_overcount/_proof

***

Fix d>=8 and put

```text
H=2d-1,   k=d+1,   C=3^(d-1)-2^(d+1)>0,
C0=2^k*C+3^H,   rho=2^(-k) modulo 3^d.
```

Both C and C0 are odd and prime to three. Choose arbitrarily large L
in the class

```text
2^L = C+3^H*rho modulo 3^(H+d).                    (1)
```

Such a class exists because 2 generates the units modulo every power
of three. Its order modulo 3^v is 2*3^(v-1), as follows by lifting
v3(2^(2u)-1)=1+v3(u). The right side of (1) has residue (-1)^d
modulo three, so L and d have the same parity.

Define the positive odd banks and positive integer seed

```text
m=(2^L-C)/3^H,   B0=2^k*m-1=(2^(L+k)-C0)/3^H,
B1=3^d*m=(2^L-C)/3^(d-1),   n=2^d*(B0/3^d)-1.
```

Condition (1) makes B0 divisible by 3^d. The seed has a maximal odd
run of depth d, then one even step, then another maximal odd run of
depth d. Its first two exit banks are B0 and B1.

## The whole integer tail and present domination

After the second exit, the state is

```text
B1-1=xi+2^L/3^(d-1),
xi=-2+2^(d+1)/3^(d-1).
```

The exact rational shadow xi takes one even step, then d odd steps,
and reaches 2, then 1. Its depth at time one is d, and its depths
along that run are d,d-1,...,1. Thus its largest future pd score,
relative to the second exit, is 3d-2 at time one.

For large L the positive integer follows this prefix. At time d+2
after the second exit it equals

```text
1+3*2^(L-d-2).
```

The exponent is even. The two-step identity
1+3^u*2^v -> 2+3^(u+1)*2^(v-1) -> 1+3^(u+1)*2^(v-2)
applies while v>=2. All these depths are at most one. At time L the
state is 1+3^((L-d)/2). The sparse-tail estimate

```text
D3(1+3^j)=o(j)
```

proved in [[theory/g1_tower/L3601_price_area_pd_counterfamily/_proof|L3601,
"A bound on the distant tail of a positive sparse seed"]] shows that
all later scores, measured from the second exit, are at most o(L)-2L.
This is below 3d-2 for large L. That source argument uses the positive
three-coordinate specialization of L3580; termination is not assumed.

The first three anchors, at times 0,d+1,2d+2, therefore have decreasing
scores 3d,d-2,-d-4 and are consecutive global pd anchors. At a point of
depth a inside either of the first two runs, comparison with the next
depth-d anchor is exactly 5a>=3d-2. Hence the least pd depth through
the middle exit is ceil((3d-2)/5), which tends to infinity with d.
The rational shadow certifies a family of finite integer intervals;
it is never substituted for a positive-integer H1 orbit.

## Many counted layers on one ray

For r>=0 take common phase h=H+r and common upper bit J=L+k.
The exact source and target run lengths are

```text
ell0=L+k-bit_length(C0*3^r),
ell1=L-bit_length(C*3^r).
```

For 0<=r<=floor(L/8), both are positive and exceed s+kappa*h
when L is sufficiently large at fixed d and s. They are the unique
longest runs at their respective phases: their other binary parts
have length at most bit_length(C0*3^r) or bit_length(3^r), both less
than L/3 for large L, whereas the displayed lengths exceed 2L/3.

Using alpha=log2(3)>3/2 gives

```text
ell1-ell0
 > log2(C0/(2^k*C))-1
 > (alpha-1)*d-2
 > d/2-2.
```

The new layers above ell0 consequently have rank one at the target
and are absent at the source. Each has weight one under any decreasing
rank weighting with w_1=1. The pooled count is more than
(floor(L/8)+1)*(d/2-2), while log2 B0+k=L+O_d(1). First choose
fixed d arbitrarily large and then let admissible L tend to infinity.
This disproves a universal linear-height bound.

Nevertheless the offsets at these phases are C0*3^r and C*3^r.
Dividing by three r times carries every displayed record back to its
single primitive offset C0 or C. Pooling the ray charges the same
underlying head repeatedly. No bound on the birth cost of an optimized
head selection follows from this calculation.

The ordinary clock increment over the exit interval is 1/B0. Thus it
can tend to zero while the stated pool grows. Negative tolls do not
supply the construction's one-sided inequalities. For multiplier five
the sparse-tail score estimate has the wrong sign. No cyclic root,
including seven, is excluded.

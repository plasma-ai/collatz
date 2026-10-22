---
name: theory/g1_tower/L823_lacunary_run_seed_transcendence/_proof
title: "Lacunary run schedules: the moving-tail proof"
desc: |
  A universal common-denominator bound for literal prefix heights
  and fixed-dimensional S-unit approximation bound every finite
  cluster under an algebraicity assumption. Includes arbitrary
  bounded-gap dyadic schedules and the cascade's rational exclusion.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Lacunary run schedules: the moving-tail proof

This is the author proof of
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]],
by Plasma AI. Its published arithmetic input is
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], in exactly the specialization stated there.
The source statement is checked and its proof read; independent
verification of this argument remains owed.

## 1. The literal telescope and all subsums

Let A_j=sum_(i<j)d_i, and set

```text
X_j = 2^r_(j+1) / 3^A_(j+1),
Y_j = 2^(r_j+d_j) / 3^A_(j+1),
F = sum_(j>=0) (X_j-Y_j).
```

Each one-run contributes
`2^r_j/3^A_j - Y_j` to the negative seed. Summing the first m
blocks gives

```text
sum_(t<r_m) w_t 2^t/3^O_(t+1)
  = 1 + sum_(j<m) (X_j-Y_j) - 2^r_m/3^A_m.
```

The final term tends to zero 2-adically. Hence

```text
-nu(w) = 1+F.                                           (1)
```

Positivity of both d_j and g_j gives

```text
v_2(Y_j)=r_j+d_j < r_(j+1)=v_2(X_j)
                  < r_(j+1)+d_(j+1)=v_2(Y_(j+1)).        (2)
```

All the signed terms, ordered as −Y_0,X_0,−Y_1,X_1,…, have
distinct increasing valuations tending to infinity. Every infinite
remainder obtained by deleting finitely many terms is therefore
nonzero: its first term is the unique term of least valuation.

Write

```text
F_k = sum_(j>=k) (X_j-Y_j).
```

Then `v_2(F_k)=r_k+d_k`, and the same nonvanishing assertion holds
after deleting any subset of a finite initial segment of this tail.
Signs do not change the valuation argument.

## 2. Bounding the moving tail's height

Let `P_k=sum_(j<k)(X_j-Y_j)`, r=r_k and A=A_k. The negative
seed sum through position r has numerator

```text
C_r = sum_(t<r) w_t 2^t 3^(A-O_(t+1))
```

over denominator 3^A. For a nonzero summand,
`A-O_(t+1)<=r-t-1`. Therefore

```text
0 <= C_r <= sum_(t<r) 2^t 3^(r-t-1) = 3^r-2^r,
P_k = (C_r-3^A+2^r)/3^A.
```

Since A≤r, the absolute numerator and denominator in this last
representation are at most 3^r. Reduction cannot increase height:

```text
H(P_k) <= 3^r_k.                                       (3)
```

This bound needs no growth or regularity assumption on the schedule.

Suppose F is algebraic of degree D. Put K=Q(F), using its actual
embedding in Q_2 and the induced normalized place v above 2. Its
completion is Q_2: the closure of K is contained in Q_2 and contains
the dense subfield Q. Thus its local degree is one, and
`|2|_v=2^(-1/D)`. Scalar heights remain absolute Weil heights.
Let S contain the archimedean places, all places above 2 and 3, and
the denominator places of F.

All X_j,Y_j are S-units of positive height. Since F_k=F−P_k,
each F_k is an S-integer. Also

```text
h(X_j), h(Y_j) <= r_(j+1) log 3.
```

Here `A_(j+1)<=r_(j+1)`, and both numerator exponents are positive
and at most r_(j+1). The ordinary height inequality applied once
to F−P_k and (3) gives

```text
h(F_k) <= r_k log 3 + C,       C=h(F)+log 2.             (4)
```

## 3. The degree bound for a fixed cluster

Put lambda=(log 2)/D. Suppose some fixed J≥1 violates the
claimed bound. There are a number a>D log_2(3) and infinitely
many k for which

```text
r_(k+J) >= a r_k.
```

Write R=r_(k+J), and put `mu=lambda-(log 3)/a>0`.
Along this infinite subsequence, (4) and R→∞ give, eventually,

```text
h(F_k) <= (lambda-mu/2) R.
```

Apply the source theorem to the tuple with 2J+1 coordinates

```text
w = (-F_k,X_k,Y_k,...,X_(k+J-1),Y_(k+J-1)),
c = (1,1,-1,...,1,-1).
```

The logarithm of its scalar-product height satisfies

```text
hhat(w) <= [lambda+2J log 3] R = B R.
```

Choose δ=mu/(4B)>0. The sum of the displayed signed coordinates
is −F_(k+J), so (2) gives

```text
-log |sum c_i w_i|_v
  = lambda (R+d_(k+J))
  >= lambda R
  > h(F_k) + δ hhat(w).                                 (5)
```

Thus the source's strict smallness inequality holds. Every subsum
containing −F_k is the negative infinite tail after some of the
displayed signed terms have been deleted. Section 1 proves it
nonzero. The coordinate Y_k has strictly increasing 2-adic valuation,
so these are infinitely many distinct tuples. All other hypotheses
were verified in Section 2. Theorem 4 contradicts their infinitude.

This proves the claimed upper bound for every fixed J. By (1), F
and the seed have the same degree. If the supremum over J of those
limiting ratios is infinite, no finite degree is possible.

If `r_(j+h)>=eta r_j` eventually with eta>1, iteration gives
`liminf r_(k+mh)/r_k >= eta^m` for every fixed m≥1. The supremum
over J is therefore infinite, proving the uniform-lacunarity
corollary. There is no effective transcendence measure asserted.

If u is a finite word of length L and o ones, splitting the seed sum
gives

```text
nu(uw) = -sum_(t<L) u_t 2^t/3^(sum_(s<=t)u_s)
         + (2^L/3^o) nu(w).
```

This is a rational affine map with nonzero multiplier and preserves
transcendence. It completes the stated theorem.

## 4. All bounded positive gaps in the paired dyadic family

For

```text
W_(D,g) = product_(m>=0)
          1^(D 2^m) 0^g_(2m) 1^(D 2^m) 0^g_(2m+1),
D>=1,       1<=g_j<=G<infinity,
```

the run starts satisfy

```text
r_(2m)   = 2D(2^m-1) + O(m),
r_(2m+1) = D(3*2^m-2) + O(m).
```

The constants in O(m) may depend on G. For both parities,
`r_(j+2)/r_j -> 2`. Thus h=2 and any fixed eta in (1,2)
satisfy the hypothesis eventually. The seed is transcendental for
every such gap sequence, including aperiodic ones. No functional
equation, L699 premise, or eventual periodicity of g is used.

The [[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/_index|gap-family
page]] separately records its DIV*/TENDING membership argument.
That membership is not a premise of the arithmetic conclusion here.

## 5. The cascade and the exact boundary

For the cascade tower,
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_proof|the
literal block calculation]] gives a run start
`a_i=(76/25)L_i+O(i^2)` before the last two cascade runs and the
anchor. Three runs later, the next block's first run starts at
`5L_i+O(i^2)`. Removing the initial zero shifts both positions by
one. Hence a subsequence of three-run start ratios tends to 125/76.
Since `125/76>8/5>log_2(3)`, the degree-one case excludes a
rational seed. L822 also gives a direct three-unit proof using
the isolated-zero telescope.

Near each cascade block's beginning, any fixed number of its
shortest runs has total length O(i), at a position comparable to 2^i.
Thus uniform lacunarity fails; the rational conclusion uses the
subsequence criterion instead. No unbounded cluster-ratio assertion
for this word is made.

If `r_k ~ C k^p` for fixed C,p>0, every fixed-J ratio tends to
one: divide `r_(k+J)/r_k` by `((k+J)/k)^p` and use the two
asymptotic equivalences. These schedules survive the rational necessary
condition, as do any other schedules satisfying that condition.

A polynomial upper bound, or even two-sided polynomial comparability,
does not imply this conclusion. For example, set r_0=0 and

```text
r_k = 2k+4^m,       2^m <= k < 2^(m+1),       k>=1,
d_j = 1,           g_j = r_(j+1)-r_j-1.
```

All run lengths and gaps are positive integers, and `r_k=Theta(k^2)`.
For every fixed J and n=2^m sufficiently large,

```text
r_n/r_(n-J) = (n^2+2n)/(n^2/4+2n-2J) -> 4.
```

A fixed-J interval eventually crosses at most one dyadic boundary.
Away from boundaries its ratio tends to one; across a boundary the
same calculation gives four. Thus the fixed-J limsup is four.
This example fails the rational necessary condition despite its
polynomial comparability.

Neither DIV* nor TENDING is proved to contradict the surviving
fixed-cluster condition. Excluding integer seeds in that class remains
the gap to the full tower-horn exclusion.

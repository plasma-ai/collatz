---
name: theory/g1_tower/L3598_short_reset_phase_mass/_proof
desc: Complete tolls force geometric growth outside the good resets; a finite selection from the resulting blocks consumes the fixed-term concentration budget.
tags: []
sources: []
created: 2026-10-27T11:05:00Z
updated: 2026-10-27T11:05:00Z
---

# theory/g1_tower/L3598_short_reset_phase_mass/_proof

***

Use the notation and fixed original positive integer on the card. Put
E_i=G_i-o_i and nu_i=v3(A_i). H1 refers to tending depth at every
sufficiently late present-dominated time, not an unbounded subsequence.

## The two inputs and local alternative

The full stretch starts with an even letter. In y=x+1 coordinates, construct
its numerator A starting at zero. After g letters and o odd letters,

```text
A/3^o < 2^(g-o).
```

Indeed the first even letter gives 1<2. An odd letter multiplies A by
three, leaving the displayed quotient unchanged. An even letter adds 2^g
to A and hence adds at most 2^(g-o) to A/3^o, while the right side
doubles. The bound stays strict. Therefore

```text
A_i < 3^o_i 2^E_i,        nu_i < o_i+E_i/alpha.       (1)
```

If i is not good, nu_i>=o_i+(31/32)d_i. By (1) and L1453,

```text
E_i > alpha(31/32)d_i,
G_i < (3/2)d_(i+1),
d_(i+1) > (2alpha/3)(31/32)d_i > r d_i,             (2)
```

where r=589/576>1; the last comparison follows from 3^12>2^19.

Two consequences of L1452 and L1453 will be used. With
F_j=sum_(h=1..j)d_h,

```text
(2/5)N_j < F_j <= N_j.                              (3)
```

For every fixed integer Q, the sum of any at most Q of these depths obeys

```text
selected sum <= (p+o(1))N_j,    p=(alpha-1)/alpha,    (4)
```

uniformly over the selection as j tends to infinity. This is exactly the
bounded-run concentration consequence of L1452, applied at the moving exit
time. The elapsed time differs from N_j by a fixed initial clock. Its
arithmetic premise is Evertse (1984), Theorem 2, in the rational
specialization stated and derived there. No growing-Q constant is used.

## Splitting into geometric blocks

Fix epsilon>0, 0<theta<1 and a positive integer k. At a sufficiently late
terminal j, let a be the first index with N_a>=theta N_j. This index tends
to infinity with j. The sum of depths before a is at most N_(a-1), so
(3) gives

```text
sum_(h=a..j)d_h > (2/5-theta)N_j.                   (5)
```

Split the depth list d_a,...,d_j after every good edge i. Within each
resulting block all intervening edges are bad, so (2) makes its successive
depths grow by a factor greater than r.

Call a good edge short when L_i<epsilon N_(i+1), and long otherwise.
For a long good edge of this list,

```text
epsilon theta N_j <= L_i
  =d_i+G_i+d_(i+1) < d_i+(5/2)d_(i+1)
  <= (7/2)max(d_i,d_(i+1)).                         (6)
```

There are fewer than 7/(2epsilon theta) depths exceeding
(2epsilon theta/7)N_j, by F_j<=N_j. A depth is an endpoint of at most
two edges. Thus this list has fewer than 7/(epsilon theta) long good
edges, independently of j.

For a geometric block ending at a short good edge i, its entire depth sum
is at most d_i/(1-1/r). Since these blocks are disjoint, their total is
at most S_j(epsilon)/(1-1/r).

The other blocks end at long good edges or at the terminal depth d_j.
Keep their last k depths, or every depth if the block is shorter. There
are at most

```text
Q=k(ceil(7/(epsilon theta))+1)
```

kept depths. This number is fixed while j increases. Their sum is at most
(p+o(1))N_j by (4). The discarded part of each such block is at most
r^(-k)/(1-1/r) times its final depth. Those final depths are distinct
members of d_1,...,d_j, so their sum is at most N_j. Combining the three
disjoint kinds of terms with (5) gives

```text
(2/5-theta)N_j < (p+o(1))N_j
  + S_j(epsilon)/(1-1/r) + r^(-k)N_j/(1-1/r).        (7)
```

First take the lower limit in j, with epsilon, theta and k fixed. Then
let theta decrease to zero and k increase to infinity. The resulting
bound is

```text
liminf S_j(epsilon)/N_j >= (1-1/r)(2/5-p).           (8)
```

Every use of (4) was at a fixed Q. These successive limits make no claim
about uniformity of the arithmetic constant in Q. Since 3^5<2^8 gives
p<3/8<2/5, the right side is positive.

## Cofinal cutoffs and the ordered-row corollary

For each fixed epsilon>0 there must be infinitely many short good indices;
otherwise S_j(epsilon) would eventually be constant, contradicting (8).
Apply this successively with epsilon=1/l and choose indices increasingly.
Then L_i/N_(i+1) tends to zero along the resulting sequence. Also

```text
K_i <= L_i,       D_i<=d_i+G_i<=L_i,
log2 A_i < alpha o_i+E_i <= alpha G_i <= alpha L_i.
```

H1 makes d_i tend to infinity, so D_i-nu_i>d_i/32 tends to infinity at
these good cutoffs.

In the original complete identity ending after reset i, every earlier raw
toll and the source is divisible by 3^D_i. Its final toll is
2^N_i A_i, of ternary valuation nu_i<D_i. A merge of earlier tolls
remains divisible by 3^D_i. Thus the inverted-phase merging rule cannot
join the final toll to an earlier block; it stays a singleton.

Suppose now that the ordered row in the card is obtained with an initial
absorption q bounded at the same original source. Its final toll has clock
N_i-q and the total clock is N=N_(i+1)-q, so their difference is K_i.
The final singleton cannot be absorbed into the higher-phase source.
The two-group case of L3597 therefore gives

```text
Phi <= K_i+2 log2(g*) = o(N)+2 log2(g*).
```

If Phi>=delta N-O(1), rearrangement gives the asserted exponential
common-factor requirement. With a singleton source of bounded coefficient,
the sharper L3597 bound is Phi<=K_i+log2(C_0)=o(N).
There is no assertion that other internal gaps are sublinear.

The complete real carry ratio on a divergent integer prefix is at most
N+1, by the distinct-state product argument in L3597. Its exact source
phase formula therefore bounds Phi by log2(N+1) if the source group
contains the final toll. For a source group ending earlier, retaining
Phi>=delta N-O(1) also requires alpha(p_s-p_m)>=delta N-o(N).
This necessary phase reserve is separate from the common-gcd requirement.

## Integrality, controls and the exact open link

The fixed positive integer is essential in (4): it fixes the original bank
and the constants while the finitely many selected runs vary. A real
envelope, a 2-adic word, or separately chosen positive finite realizers
does not provide that premise. Likewise, a short local reset does not
give its moving bank a bounded original-source cost.

For shortcut multiplier five, the concentration threshold is
log_5(5/2)>2/5, since 5^3>2^5. Thus (8) would give no positive bound
with that threshold. The positive-toll and positive-bank inputs in (1)
and (4) are not automatically valid for the negative-offset control.
Bounded cycles satisfy no H1 hypothesis here.

The theorem removes a terminal-selection assumption from the two-group
test. It supplies neither a useful gcd nor a cheap nonzero coefficient
lift. The full primitive arithmetic supplier, or the uniform estimate on
growing support, is still the missing link to L527.

---
name: theory/g1_tower/L3814_positive_partition_source_position/_proof
desc: Positive full-prefix partitions pay a source-position bound and require an explicit large outside gcd for a fractional saving.
tags: []
sources: []
created: 2026-10-28T19:40:50Z
updated: 2026-10-28T19:40:50Z
---

# theory/g1_tower/L3814_positive_partition_source_position/_proof

***

## Conventions

All logarithms are base two and a=log2(3). Let

    2^K_i m_(i+1)=3^D_i m_i+C_i,
    N_j=sum_(i<j)K_i, S_j=sum_(i<j)D_i,
    U_j=2^N_j m_j/3^S_j, M=m_0.

The exponents are positive integers. All banks and tolls are positive integers prime to six. The outside part out(z) removes all factors two and three from abs(z); it is used only for z nonzero. Statements involving o(N_j) concern one fixed infinite path with K_i tending to infinity and log2 C_i<=(1-rho)K_i for a fixed rho>0. The slow-clock conclusions also assume max_(i<j)K_i=o(N_j) and the complete actual-word phase bounds of L3810. These hypotheses are conditional, not an existence assertion.

## Source-group position

Consider the complete prefix identity

    X=2^N m=3^S M + sum_(i<j) t_i,
    t_i=3^(S-S_(i+1)) 2^N_i C_i.

Partition its positive summands into any r>=2 nonempty groups. Write Y_0
for the group containing 3^S M, Y_1,...,Y_(r-1) for the others, and

    g=gcd(Y_0,...,Y_(r-1)), g_o=out(g), beta=v2(g),
    alpha=v3(Y_0),
    B_prim=beta+sum_G log out(Y_G/g).

The full gcd, not a raw budget, is used. Then

    B_prim >= N - a*alpha - log(U_j/M).                 (P1)

Proof. Let k be the first carry omitted from Y_0. The sum of the omitted
carries has exact binary valuation N_k: its first term is odd after that
power of two is removed, and all later terms have larger valuation. As
v2(X)=N>N_k, v2(Y_0)=N_k. The group containing carry k has the same
valuation and every other group has valuation at least N_k. Consequently
beta=N_k. Also g divides X and v3(X)=0, so g is prime to three and
g_o divides m. The source-group contribution alone gives

    2^beta out(Y_0/g)
      = Y_0/(3^alpha g_o)
      >= 3^S M/(3^alpha m)
      = 2^N (M/U_j) 3^(-alpha).

Every other primitive outside part is a positive integer at least one.
Taking logarithms proves (P1). This proof works for any number of groups.

Let

    delta_i=C_i/(2^K_i m_(i+1)).

Then delta_i<=2^(-rho K_i), and

    log(U_j/M)=sum_(i<j) -log(1-delta_i)=o(j)=o(N_j).   (P2)

For completeness, delta_i tends to zero. The summand is bounded by a fixed
multiple of delta_i once delta_i<=1/2. Cesaro averaging gives o(j);
the finite initial part is constant, and K_i tending to infinity gives
j=o(N_j). No finite limit of U_j is required.

If the source group contains the last carry, its ternary valuation is
zero, because that carry alone is prime to three. Thus

    B_prim >= N-o(N)

even with growing r and arbitrarily large compatible outside content.
More generally, if b is the last carry in the source group, then
alpha=S_j-S_(b+1). A fixed fractional saving requires

    a*(S_j-S_(b+1)) >= delta*N_j-o(N_j).               (P3)

The source group must therefore stop a macroscopic ternary distance before
the endpoint. A terminal source group cannot be repaired merely by increasing
the number of positive groups or their gcd.

**Scope.** This is a statement about positive group sums of the complete
identity. It does not cover signed regrouping, fresh rational corrections
which destroy positivity, or the source group ending far earlier. It gives a
precise restriction on a live construction, not an exclusion of the path.

## Raw covering with the exact primitive correction

Define B_raw=beta+sum_G log2 out(Y_G). If a carry-only group has first index
p and last index q, factor its exact outside part as

    out(Y_G)=sum_(i in G)
       3^(S_(q+1)-S_(i+1)) 2^(N_i-N_p) C_i
      >= 3^(S_(q+1)-S_(p+1)).

Set b=-1 when the source group has no carries. If b is its last carry index otherwise, the source contribution after
the common binary charge is restored is at least log M+a*S_(b+1).
These intervals cover all D_i except possibly the first index of each
carry-only group lying beyond b. There are at most r-1 such omitted
indices. Hence, with D_max=max_(i<j)D_i,

    B_raw >= log M+a*S_j-a*(r-1)D_max,
    B_prim=B_raw-r log g_o.                            (P4)

On a slow actual path, max_(i<j)K_i=o(N_j), L3810 implies
D_max=o(N_j). Using (P2) and aS_j=N_j+log m_j-log U_j, any fixed-r
grouping with B_prim <= (1-delta)N_j must satisfy

    r log g_o >= log m_j+delta*N_j-o(N_j).             (P5)

In particular (r-1)log m_j>=delta*N_j-o(N_j), since g_o<=m_j.
For r=2, useful content is larger than sqrt(m_j) by an exponential factor.
This is a necessary condition; its supply has not been proved.

## Compatible two-color transport

Keep one prefix coloring rather than choosing unrelated realizers. Let Y_j
be the carry-only group's sum, X_j=2^N_j m_j the full sum, and
g_j=gcd(m_j,Y_j) its full outside gcd. Appending edge j and assigning its
toll to this group with bit e in {0,1} gives

    X_new=3^D_j X_j+2^N_j C_j,
    Y_new=3^D_j Y_j+e*2^N_j C_j.

The two possible next outside gcds are exactly

    p_0=gcd(m_(j+1),Y_j),
    p_1=gcd(m_(j+1),X_j-Y_j).

Indeed 3 and 2 are units modulo m_(j+1), and X_new is zero there.
Using the edge equation gives

    gcd(g_j,p_e)=gcd(g_j,C_j),
    gcd(p_0,p_1)=gcd(g_j,C_j),
    p_0*p_1 <= m_(j+1)*gcd(g_j,C_j).                  (P6)

The last line follows because the lcm of p_0,p_1 divides m_(j+1).
Thus at most one continuation has gcd larger than
sqrt(m_(j+1)*gcd(g_j,C_j)).

On a slow floor path, log C_j=o(N_j). By (P5), a continuation yielding a
fixed fractional two-group saving would be above this threshold, if such
a continuation exists. This turns the compatible selection problem into
an arithmetic existence problem with at most one cheap continuation.
It does not establish existence, and it does not rule out retroactively
changing old group memberships.

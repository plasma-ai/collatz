---
name: theory/g1_tower/L3815_word_content_recoloring_packing/_proof
desc: Complete-word tolls bound reused bank content and the size of a block that can change between two cheap positive partitions.
tags: []
sources: []
created: 2026-10-28T19:40:50Z
updated: 2026-10-28T19:40:50Z
---

# theory/g1_tower/L3815_word_content_recoloring_packing/_proof

***

## Conventions

All logarithms are base two and a=log2(3). Let

    2^K_i m_(i+1)=3^D_i m_i+C_i,
    N_j=sum_(i<j)K_i, S_j=sum_(i<j)D_i,
    U_j=2^N_j m_j/3^S_j, M=m_0.

The exponents are positive integers. All banks and tolls are positive integers prime to six. The outside part out(z) removes all factors two and three from abs(z); it is used only for z nonzero. Statements involving o(N_j) concern one fixed infinite path with K_i tending to infinity and log2 C_i<=(1-rho)K_i for a fixed rho>0. The slow-clock conclusions also assume max_(i<j)K_i=o(N_j) and the complete actual-word phase bounds of L3810. These hypotheses are conditional, not an existence assertion.

## Whole-word toll and bank overlap

For any consecutive complete block [p,q), write

    L=N_q-N_p, T=S_q-S_p,
    B_pq=2^L m_q-3^T m_p.

Assume the normalized edges are consecutive complete word segments with no absorbing segment, as in L3810. Their composition is the same complete word segment with its intermediate banks eliminated. Its segment starts
and ends with an even letter, has length G and endpoint phase
zeta_q=d_q+w_q. Its word toll A obeys A<=3^(G-1), while
L=G+d_q and B_pq=A/3^w_q. Therefore

    0<B_pq<=3^(L-zeta_q-1),
    gcd(m_p,m_q) divides B_pq.                         (W1)

This is an exact word-derived bound on every growing block. It is stronger
than bounding each D_i separately and then estimating the number of terms.
The second line follows by reduction of the block identity modulo the bank
gcd. More generally, if g_p|m_p and g_q|m_q, then

    gcd(g_p,g_q) | B_pq.                               (W2)

For a fixed-bank return m_p=m_q=b, (W1) gives only
L>=zeta_q+1+log_3 b. This still gives lower bounds on
the total excursion clock, not an upper bound for the minimum edge clock
independent of excursion length. Thus PC_h(b) is still a separate open
obligation. Repeated generalized cycles remain a filter only.

## Recoloring at one endpoint

At one endpoint j, let Y,Y' be the carry-only sums of two distinct positive
two-group partitions of the same full-prefix identity. Their outside contents
are g=gcd(m_j,Y), g'=gcd(m_j,Y'). Suppose all changed carry indices lie
in [p,q), and take p,q to be the first changed index and one beyond the last.
After factoring the common 2^N_p 3^(S_j-S_q),

    Y-Y'=2^N_p 3^(S_j-S_q) H,
    H=sum_(p<=i<q) epsilon_i 3^(S_q-S_(i+1))
                          2^(N_i-N_p) C_i,
    epsilon_i in {-1,0,1}, epsilon_p!=0.

The first term of H is odd and every later term is even; hence H!=0.
Positivity of the full toll sum gives |H|<=B_pq. The complete outside
common content, not an unnormalized group budget, consequently obeys

    gcd(g,g') | out(H),
    g g'/m_j <= gcd(g,g') <= out(H) <= B_pq
                                      <=3^(L-zeta_q-1).    (W3)

The left inequality uses lcm(g,g')|m_j. If just one carry is changed,
the stronger bound is gcd(g,g')|C_p. If all carries are complemented,
then gcd(g,g')|M: a common divisor divides the total carry sum and the
full sum, hence the original source term 3^S M. Complementing all colors
does not preserve a large outside dividend for free.

On a slow actual floor path, L3814 (P5) applies to each partition. If both have
B_prim<=(1-delta)N_j, then

    log2(g g'/m_j)>=delta N_j-o(N_j).

Thus the changed block must satisfy

    L>=zeta_q+1+(delta/a)N_j-o(N_j).                   (W4)

Two cheap partitions at the SAME endpoint cannot differ solely on a block
of clock o(N_j). This statement is not an assertion about different
endpoints, where the banks differ and an old partition need not remain
cheap after extension. Nor does it exclude a unique cheap partition, or
changes spanning a macroscopic block.

## Packing a compatible source group

A compatible coloring preserves the color of every old carry when a new edge is appended; the source term always stays in group zero.

Fix the membership of the source group after an endpoint b. Its later value
is multiplied only by powers of three. Every later outside content divides
the one integer R=out(Y_source,b). For any selected endpoints j_1,...,j_k,

    product_t g_(j_t)
      <= R product_(u<v) gcd(g_(j_u),g_(j_v)),          (W5)

because their lcm divides R and primewise the product-to-lcm quotient is
bounded by the product of all pairwise gcds. Equation (W2) prices each
overlap by the actual intervening toll.

Here is a quantitative consequence rather than an all-endpoints heuristic.
Fix 0<delta<=1/2 and an integer k with k delta>1. On a slow actual floor
path, a compatible two-coloring cannot have k consecutive sufficiently late
endpoints with B_prim<=(1-delta)N at each endpoint.

Proof. Put n=N at the first such endpoint, h=log2 m there. Fixed k and
the slow-clock condition imply that every clock difference and bank-log
difference among these endpoints is o(n). By L3814 (P1)-(P2), the last carry
cannot belong to the source group at a cheap endpoint. Hence the source
group is frozen over these k endpoints. Its valuation alpha at the first
endpoint obeys a alpha>=delta n-o(n). Therefore

    log2 R<=n+h-delta n+o(n).

By L3814 (P5), every content has log2 g>=(h+delta n)/2-o(n). Every pairwise
overlap in (W5) has logarithm o(n), by (W1). Consequently

    (k/2)(h+delta n)<=n+h-delta n+o(n).

Also g<=m and L3814 (P5) give h>=delta n-o(n). For delta<=1/2 the function
2(1+x-delta)/(x+delta) is nonincreasing in x, so the displayed inequality
forces k<=1/delta+o(1), a contradiction.

The same argument applies to k endpoints in an o(n)-clock window whenever
the source group is unchanged between them. It is a packing result, not a
cofinal exclusion. A cofinal selector can skip endpoints, and a fully
adaptive selector can revise old membership. In particular, it would be
incorrect to turn (W5) into a bound for arbitrary newly chosen partitions.

There is also a precise age restriction. If an endpoint is cheap, every
carry in its source group lies a ternary distance at least delta N/a-o(N)
before the endpoint. Indeed L3810 gives S_j-S_(b+1)<=N_j-N_(b+1)+zeta_(b+1), and zeta_(b+1)<=K_b=o(N_j) on the slow path. This converts the ternary age bound to binary-clock distance at least delta N/a-o(N). Thus a rule allowed to
change only an o(N)-clock terminal window cannot change that source group
while preserving cheapness. Global old-membership changes remain outside
this restriction.

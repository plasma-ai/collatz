---
name: theory/models_computation/L12346_fixed_source_bounded_offsets/_proof
title: "Proof of L12346"
desc: "Complete author derivation with original source, all denominator and content costs, and exact control boundaries."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# Proof of L12346

Author-recorded proof of [the precise statement](_index.md).

## Fixed original controls with any prescribed finite 2- and 3-adic depth

Fix any positive odd N, K>=2 and H>=1. Put Q=2^K 3^H. We construct one
infinite positive ordinary path, with a bounded sequence of positive odd
offsets, using

    x_(j+1)=(3x_j+b_j)/2 if x_j is odd,
    x_(j+1)=x_j/2       if x_j is even,
    b_j=1 mod Q on every odd step.                   (P4)

The source N does not change when a longer prefix is examined. The first
K parity letters agree with the literal +1 path from N. After that finite
prefix, the path diverges, its parity is not eventually periodic, and
its completely normalized boundary t_j=2^j x_j/3^o_j stays bounded.
The balanced image interpolation still holds on each unit order: modulo
2, both f_i and y_i equal e_i. Expand the image matrix along the row
(1,2,...,2^d) modulo 2; the remaining high and endpoint rows, with
columns reversed, are precisely the unit parity Hankel matrix. Thus its
determinant is odd and both complete image basis rows exist over Z_(2).
This is the needed interpolation proof for the modified path; it does
not assume that a theorem stated only for constant offsets transfers.
The bound on every odd offset is the fixed finite number

    B=1+Q(2^(K+1)-1).                                (P5)

### Bootstrap without moving the source

Let x_K^* and O be the endpoint and odd count of the first K literal
steps from N. Change only the first offset to 1+Qh, with
0<=h<2^K; keep the other odd offsets in this prefix equal to 1.
Every one of its K parity letters is unchanged, since the initial
change is divisible by 2^K and each later division loses at most one
factor of 2. The entire endpoint becomes

    x_K=x_K^*+3^(O-1+H)h.

The coefficient of h is odd, so one unique h modulo 2^K gives
x_K=-1 mod2^K. All endpoints are positive ordinary integers. This
step also works when the literal orbit has already entered its cycle.

### Two expanding block types

Start a block at x=-1 mod2^K. Its first K steps are odd if its first
offset is 1+Qh and its remaining K-1 offsets are 1. The endpoint is

    w=(3^K(x+1)-2^K)/2^K + 3^(K-1+H)h.

Choose 0<=h<2^(K+1) so that w is either -1 or -2 modulo 2^(K+1).
The first choice completes the block; the second appends one actual
even step. In either case the next block starts at -1 modulo 2^K.
The two actual parity blocks are O^K and O^K E. At block endpoints,

    x_next >= (3^K/2^(K+1)) x,    3^K>2^(K+1).        (P6)

Hence the path tends to infinity, including between block endpoints.
Choose the optional E by the Thue-Morse bit tau_r, the parity of the
binary digit sum of the block index r. This sequence is not eventually
periodic. For completeness, an eventual period can be divided by powers
of 2 using tau_(2r)=tau_r. An odd eventual period p would give both
tau_(r+(p-1)/2)=1-tau_r and tau_(r+(p+1)/2)=1-tau_r, forcing eventual
constancy, contrary to tau_(2r+1)=1-tau_r. The block coding is uniquely
decoded by counting groups of K odds. If its output were eventually
periodic, the successive distances between its even letters would make
tau eventually periodic. Thus the actual path has nonperiodic parity
and consequently cofinal unit parity Hankel orders.

### The full boundary, not a discarded endpoint

Put y_j=x_j/3^o_j and f_j=e_j b_j/3^o_(j+1), with f_j=0 at even
steps. The complete identity 2y_(j+1)=y_j+f_j still holds. All f_j>=0.
Let s=K be the end of the bootstrap, let

    q=2^(K+1)/3^K<1,
    C_K=sum_(r=0)^(K-1) 2^r/3^(r+1).

At each next block, the scale 2^j/3^o_j is multiplied by at most q.
The entire increase in t in that block is at most the starting scale
times B C_K. Therefore the finite, explicit bound

    t_infinity <= t_s+(2^s/3^o_s) B C_K/(1-q)         (P7)

pays every prefix and endpoint of the same ordinary path. No density or
moving-source lift is being used. The controls retain integrality,
positive corrections, the literal odd-count normalization, bounded
forcing, and arbitrary fixed finite congruence depths at both primes.
They do not retain the exact offset +1.

These controls also pay the previous signed-excess obstruction. Their
initial bootstrap is finite and all later even runs have length one,
so every high column eventually contains an odd correction. Each nonzero
2^i f_i is at least (1/3)(2/3)^i. With L equal to the finite bound (P7),
the sign-balance argument gives (P1), also for their real minimum nu.
Consequently the desired smaller upper excess cannot follow from only
the retained hypotheses of these modified paths. Bounds that use the
exact offset, or a height restriction excluding (P5), remain unrefuted.


For the cofinal unit-order assertion, eventual vanishing of the leading
parity Hankel determinants would make its formal series rational over F2.
A rational binary series has an eventual finite-state recurrence and is
eventually periodic, contrary to the block argument. This uses only the
finite-field criterion in L11172, not its literal-map rationality theorem.

---
name: theory/g1_tower/L3722_source_circuit_corrections/_proof
desc: Balanced source relations construct normalized spaces, complete affine and actual Grams separate closure cost, and continuants compute both paid norms of verified cycles.
tags: []
sources: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# theory/g1_tower/L3722_source_circuit_corrections/_proof

## From a source relation to a normalized correction

For distinct times t_i let an integer vector m satisfy

    sum_i m_i=sum_i t_i m_i=sum_i x_(t_i)m_i=0.          (1)

Its positive and negative coefficients have a common total L>0.
List the positive index copies and the negative index copies in
increasing order, and pair them. A pair (j,i) contributes the graph
difference (j-i,x_j-x_i). No time difference is zero: an index cannot
have both a positive and a negative coefficient. The differences sum
to zero in both coordinates by (1).

Order all positive time differences first, then all negative ones,
in increasing time difference within each part. Both parts occur.
Every internal partial time sum is strictly positive: during the
negative part, the positive sum still equals the absolute sum of all
remaining negative steps. The final vertex is the origin. Retain the
origin and the internal vertices, deduplicating equal actual vertices.
Their monomials are independent, and only the origin has time zero.
Every linear combination with origin coefficient one consequently
has h_0=1. The spatial exponents may have either sign.

For F_N=sum_(t<N)s^t u^x_t, the Gram between vertices v_i and v_j is
their multiplier inner product plus their full product inner product.
It has diagonal N+1 and off-diagonal equal to the corresponding
autocorrelation of the entire graph. Positive definiteness follows
already from the multiplier norm. Solving the tangent normal equations
therefore gives the unique minimum and retains all terminal rows.
No graph edge is removed because it was not in the chosen walk.

A useful supply of (1) comes from four points: take the signed maximal
minors of the matrix with columns (1,t_i,x_(t_i)), then divide by their
gcd when the rank is three. This yields its primitive kernel. It is
not a minimum-order claim among relations with more indices.

## Source labels and the comparison with two arms

For the fixed source n, write 2^t x_t=a^o_t n+C_t and set
A_t=2^(N-1-t)a^o_t, B_t=2^(N-1-t)C_t. Construct the lifted walk
with steps (j-i,A_j-A_i,B_j-B_i). Its endpoint is

    (0,A,B),       An+B=0.                              (2)

If A is nonzero, (2) is specific to this original source. If A=B=0,
the relation is universal for its affine word. Substituting v=u^n
in every lifted monomial gives the actual walk with its spatial
coordinates multiplied by 2^(N-1); removing this common factor
preserves every Haar norm.

For a walk with L distinct vertices, choose p+q=L-1. Lift vertices
0 through p from the initial endpoint. Lift vertices p+1 through
L-1 from the terminal endpoint by subtracting (0,A,B). The actual
specialization is unchanged by (2). This constructs a comparison with
both arms incident to the normalized origin. Its full Gram must still
be computed: extra affine overlaps can occur in general. Likewise the
actual Gram need not be a cycle merely because the chosen walk closes.

The finite witnesses below have exactly the cycle and two-arm Grams.
A comparison with only the forward lifted walk omits the second arm
at the origin and is not a measure of closure's extra benefit. For
example the source-9 length-three circuit has gain -1/78 against
both arms, although a one-arm comparison is favorable.

## Exact cycle formula and both norms

Assume the complete actual Gram is lambda I+Adj(C_L), L>=3 and
lambda>2. Let U_-1=0, U_0=1 and U_(k+1)=lambda U_k-U_(k-1).
These continuants are positive for k>=0. Define, for 0<=j<=L,

    h_j=(-1)^j[U_(L-j-1)+(-1)^L U_(j-1)]/U_(L-1).     (3)

Formula (3) has h_0=h_L=1 and satisfies
lambda h_j+h_(j-1)+h_(j+1)=0 for 1<=j<L. These are precisely
the tangent normal equations on the cycle. Positive definiteness
makes it the unique minimum. Taking its inner product with the
normalized vector, only the origin row remains, giving

    E_cycle=lambda-2[U_(L-2)+(-1)^L]/U_(L-1).           (4)

A path of length p incident to the origin has Schur contribution
U_(p-1)/U_p; this follows either by eliminating its last vertex or
by the same second-order recurrence. Thus two independent arms give

    E_arms=lambda-U_(p-1)/U_p-U_(q-1)/U_q.              (5)

All monomials in the verified cycle are distinct, so the squared multiplier
norm is the Euclidean squared coefficient norm. Differentiating the
stationary quadratic form in lambda leaves just this norm:

    ||h||^2=E_cycle'(lambda),
    ||hF_N||^2=E_cycle-E_cycle'(lambda)                (6)

at lambda=N+1. In particular a recurrence computation is not dropping
the multiplier norm. One can evaluate (6) entirely rationally using
U'_(k+1)=U_k+lambda U'_k-U'_(k-1). The product norm in (6) is valid
because the complete product Gram, including every terminal overlap,
has already been checked to be (lambda-1)I+Adj(C_L).

## Actual full-return witnesses

Use the original positive ternary source n=65535 and the prefix of
length N=23. It contains sixteen odd transitions, six halving
transitions and the next odd state. The two primitive relations are

    times (0,4,10,22), coefficients (315,-397,18,64),
       order 397,    source equation -4032n+264237120=0;
    times (2,4,6,22), coefficients (7537,-10978,2929,512),
       order 10978,  source equation -32256n+2113896960=0.

The construction above specifies every vertex from these four-index
inputs. The evidence enumerates every full graph difference and checks
its incidences with every retained vertex. For each actual witness,
the only off-diagonal incidences are its two unit cycle neighbors;
for its affine two-arm reference, precisely the edge between vertices
p and p+1 is absent. No dense-matrix approximation is used.

Both actual vertex sets have nonnegative spatial coordinates after
the common covering factor is removed. Thus (3) gives bidisk
polynomials, not just parameter-Hardy Laurent corrections. The odd
397-cycle reaches time 1260 and its full product reaches time 1282.
Against its two-arm reference its closure gain is strictly negative.
Its positive apparent gain against a one-arm reference therefore does
not supply a signed source budget.

The even 10978-cycle has 10977 tangent vertices, p=5488 and q=5489,
and diagonal lambda=24. Its multiplier reaches time 15074 and its
full product reaches time 15096. The exact integer recurrences (4)
and (5), followed by rational cross multiplication, give

    10^(-15142) <= E_arms-E_cycle < 10^(-15141),
    23.9165 < E_cycle < 23.9166,
    1.0034 < ||h||^2 < 1.0036.                          (7)

The complete positive product norm is E_cycle-||h||^2. The replay
checks the exact decade enclosure in (7), not a floating-point sign.
For the odd witness it also checks (6) against the directly expanded
multiplier and sparse exact normal equations. Smaller source and
control circuits are checked by both sparse and dense rational solves.

These are finite witnesses at one specified ordinary source. The
enumeration of primitive four-column kernels does not bound arbitrary
mixed circuits. The isolated positive gain in (7) does not pay a whole
return, and its smallness is not an obstruction to coupling larger
spaces. General source relations and their complete norms retain odd
a and toll sign c; the positive signed and quinary cycles still admit
their periodic corrections. A ternary-specific cumulative H1 estimate
is not supplied by the circuit formula.

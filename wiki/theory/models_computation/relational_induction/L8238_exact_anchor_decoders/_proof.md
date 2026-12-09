---
name: theory/models_computation/relational_induction/L8238_exact_anchor_decoders/_proof
desc: "Author proof of L8238, including its exact arithmetic scope."
created: 2026-10-27T21:58:31Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/relational_induction/L8238_exact_anchor_decoders/_proof

***

A word Q of length L and odd count q has a unique native input residue
modulo 2^L. This follows inductively: the next input bit selects its next
parity, since 3 is odd. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Its residue is

    x=-3^(-q)c_Q mod 2^L.

The signed affine word is S_Q(a)=(3^q a-c_Q)/2^L; it is an
algebraic word and need not be native on a rational anchor. Complexity
counts below count arithmetic steps, not bit operations.

## Integer anchors

Fix an ordinary integer p, an odd integer N and d>=1. All words Q
of length d with S_Q(p)=N/2^d are obtained as follows. For each
q=0,...,d reconstruct the native T-word of length d from

    x_q=3^(-q)N-p mod 2^d.

Retain it precisely when its odd count equals q and

    3^q p-c_Q=N.                                      (1)

Necessity follows by substituting (1) in the native residue formula;
uniqueness of the parity word leaves only that candidate. Sufficiency is
the exact integer equality. Checking a congruence alone is insufficient.
There are d+1 candidates of length d, proving the arithmetic-step bound.

An incorrect native choice at an integer signed anchor produces an odd
numerator over 2. Subsequent free letters double the reduced denominator
exactly. Thus if N is odd, a length-d word producing N/2^d has its
first nonnative signed step immediately. In the inverse direction this
describes exactly the first integer-anchor layer, not an arbitrary bounded
prefix of it.

For the source family z=3^K w-17 and a native P beginning with E,
write k=k(P), d=|P| and N=17*3^k-c_P. Then N is odd and

    T_P(z)=(3^(K+k)w-N)/2^d.

An integer-anchor image (p,q) has incoming state 3^(K+k-q)w-p.
It belongs to the w-formal budget only when K+k-q>=0; otherwise
additional ternary information would be needed. When p=1, exhausting the
remaining 3-power through odd inverses gives h=2^(K+k-q)w-1.
Its original coefficient pays exactly when k-q<=4r, for K=7r+1
and n=(2^(11r+3)w-47)/3. Whole-value positivity and price remain
separate tests.

## Dyadic unit bands before the integer layer

At inverse length L=d-b, 1<=b<=d, with j odd inverses, a formal
head has the form

    h=(3^(K+k-j)w-p)/2^b.

Fix an integer t and require t<p/2^b<t+1. For every b and
0<=j<=d-b, congruence fixes the unique possible numerator

    p=t*2^b+(3^(-j)N mod 2^b).

It is odd, so neither endpoint of the open interval is lost. Take
3^(-j)N modulo 2^d, reconstruct the unique native word Q of length
d-b from

    ((3^(-j)N-p)/2^b) mod 2^(d-b),

and retain it exactly when its odd count is j and

    3^j p-2^b c_Q=N.                                 (2)

The quotient defining the residue is integral. Formula (2) proves both
directions as in (1). There are O(d^2) parameter pairs and at most d
letters per candidate. For a formal incoming word also require K+k-j>=0;
replay its binary guard and its original whole value. The finite-band
decision does not bound which bands a successful head could need.

## Ternary crossings after binary clearance

Put H=K+k. Let an incoming word Q have H+s odd letters, s>=1,
and total length d+a, a>=0. Solving T_Q(h)=T_P(z) gives

    h=(2^a w-p)/3^s,
    2^a N+c_Q=3^H p.                                 (3)

If h is integral then the second numerator is divisible by 3^H,
so p is an integer. Conversely, the full equality (3) plus

    w=p*2^(-a) mod 3^s

gives integrality. Intersect that guard with the original w modulo 9 and
the binary cylinder w=w2 mod 2^d. The native word is uniquely determined
from the head residue

    (2^a w2-p)*3^(-s) mod 2^(d+a).

Reconstruct it, check the odd count H+s and the full equality (3).
This is necessary and sufficient for the displayed affine merger on its
guard. Positivity and 0<h<n are not consequences of the carry equality
and must be checked. The reconstructed native word verifies every intermediate parity.
A positive head remains positive along its actual T-trajectory.

For a fixed s and positive integer band bound B0, the conditions

    0<p<=B0*3^s,
    H+s<=d+a,
    3*2^a<=3^s*2^(11r+3)

give a finite enumeration of all post-clearance candidates in that band
with coefficient at most the original coefficient. If coefficients are
equal, strict price additionally requires 3p>47*3^s. When the
coefficient is smaller, use the full inequality

    [3^s*2^(11r+3)-3*2^a]w > 47*3^s-3p

and positivity 2^a w>p. These also give an explicit threshold for
choosing a positive CRT representative. They do not impose a sufficient
upper bound on B0 or s. Larger coefficients can pay for finitely many
small w by cancellation and are outside this coefficient-priced screen.
Crossings before binary clearance are outside (3)'s a>=0 scope.

The evidence compares (1) with every free word through length 10 at the
declared anchors, (2) with a separate inverse-tree enumeration through
length 8, and (3) with 26,642 independently enumerated small words.
These are tests of the implementations. The residue and exact-equality
arguments above establish the general decoder statements.

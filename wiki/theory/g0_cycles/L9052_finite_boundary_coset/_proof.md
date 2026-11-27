---
name: theory/g0_cycles/L9052_finite_boundary_coset/_proof
desc: "Boundary normalization, exact source-dependent denominator bounds and a finite transition algorithm."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9052_finite_boundary_coset/_proof

***

Write f_e(x)=(3x+1)/2^e and T_(UV)=T_V composed with T_U.
For a positive word Z, write k=|Z|, a=sum(Z),
T_Z(x)=(3^k x+N(Z))/2^a and D(Z)=2^a-3^k.
Let b_(s,u)(x)=1+p 2^u 3^(-s)(x-1).
An identity means equality of affine functions, not equality at one orbit point.

## Forced virtual trajectories

For a source block 1^r 2^n, evaluate its identity at f_1^(-r)(1).
The source endpoint is one, so its target piece sends

    y=b_(s,u)(f_1^(-r)(1))
     =1-2^(u+1) p (3^r-2^r)/3^(s+r)

to one. This value is never one. Any positive-exponent word from a
rational y to odd one must follow the exact odd valuations. Indeed,
a negative 2-adic valuation stays negative after 3x+1 and division
by a positive power of two. An even 2-adic integer becomes an odd
numerator divided by an even denominator at its next step. Starting
odd, underdivision makes an even value and overdivision makes a
negative valuation; neither can later reach odd one. A zero numerator
also cannot lead to one. These observations apply to rational virtual
values; they are not an assertion of integer-cycle existence.

If u<=-2, y has negative 2-adic valuation; if u=-1, y is even
2-adically. Hence an admitted boundary has u>=0. If u>=2, then
v_2(3y+1)=2, since y=1-2^(u+1) times an odd rational. Its forced
first target letter is two, and

    f_2 composed with b_(s,u)=b_(s-1,u-2).

Move floor(u/2) leading twos from this target piece to the end of
the preceding piece, cyclically. Doing this at every boundary changes
only the cuts of the complete cyclic target word and makes every u
equal to zero or one. No piece disappears: a word consisting entirely
of twos cannot send y!=1 to one. Its first return to one lies strictly
after those moved letters. Incoming and outgoing modifications preserve
each edge identity and leave a positive, nonempty target piece.

## Bounds supplied by the complete source

Multiplying the edge slopes around one turn gives
3^(K_target-K)=2^(A_target-A), hence equality of both integer counts.
This uses the multiplicative independence of two and three. Each
positive target piece therefore has at most K letters, before or after
the cyclic reassignment.

At a normalized boundary, s+r<=0 would make y a negative odd
integer. Its forced odd 3x+1 orbit remains negative and cannot end
at positive one. Consequently s>=1-r.

Rotate the entire source to this boundary and write it P 2^nprev.
The last letter of P is one. Direct composition gives

    N(w)-D(w)=3^nprev (N(P)-D(P)).

If P=Q1, reduction modulo three gives
N(P)-D(P)=-2^sum(Q) mod3, a unit. Thus
v_3(N(w)-D(w))=nprev exactly. The closed identity at this boundary is

    N(target)=D(w)+p 2^u 3^(-s)(N(w)-D(w)).

Its left side is an integer. Since p is coprime to three, s>nprev
is impossible. This proves the finite interval 1-r<=s<=nprev.
The upper bound uses one complete source and its original closing
divisor; it is not a collection of independently chosen congruences.

## Exhaustive deterministic transition

Start with one of the 2(r_0+n_last) normalized states at the first
boundary. At each block verify its state bounds and follow the virtual
trajectory for at most K steps. If it does not first reach one along
a word X, reject the state. Put k=|X| and a=sum(X). Every possible
target piece is X followed by some number of twos: the only forced
continuation from one is f_2(1)=1.

For a normalized destination (s',u'), comparison of slopes gives
the count changes

    |Y|-(r+n)=s-s',   sum(Y)-(r+2n)=u-u'.

Eliminating the number of appended twos yields

    j=u-2s+2k-a-r,
    u'=j mod2 in {0,1},   s'=(u'-j)/2,
    h=k-r-s+s',          Y=X 2^(n-h).

These formulas determine the destination and piece uniquely. Reject
if n<h or the cumulative target length exceeds K. Check both affine
coefficients and proceed. After the last block require return to the
initial state. Returning paths are identities by composition; every
normalized identity follows this same trajectory, so none is omitted.
No global convergence assumption is needed: K is a proved length bound.

## Gcd, rank and controls

When D>0, put G=gcd(N(w),D). Since D is coprime to six, the complete
identity gives

    gcd(N(target),D)=G gcd(p,D/G).

Thus ordinary closure transfers for a constructed target. A positive
nonbinary target with the same K,A has fewer letters above one than
its binary source, because sum(e-1)=A-K and some e-1 is at least two.
If the source is primitive, passing to a shorter target root decreases
A-K; otherwise the block count decreases. For a repeated source,
construct on its primitive root first. The finite algorithm itself
does not guarantee either a target or nonbinary output.

The map 3x+1 supplies the two fixed points, the forced
valuations, the exact numerator identity and the source bounds.
The native negative cycle word12 has the p=1 identity in the algorithm.
The cycles of 3x-1 through 1,5,17, their negative 3x+1 reflections,
the 5x+1 cycles through 13,17, and positive one remain intact.
Word22 is outside the nonconstant binary hypothesis. The affine
algebra alone is not a sign-sensitive cycle exclusion.

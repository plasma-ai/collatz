---
name: research/spine_potential/paid_excursion/arithmetic/least_starts
desc: "The full-carry least-start identity and the open positive-integer instance using only primitive words 1 and 110."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/arithmetic/least_starts

***

These identities and implications have author proofs. The all-chain price
and the positive-integer avoidance statement below remain open. No
necessity or strictness claim for the uniform price is inferred from them.

## The least admitted source

Let W be a live binary word of length L with K odd letters. Write
c_j=3^(number of ones before j)/2^j, P=3^K, Q=2^L, and

    B=sum_(j:W_j=1) 3^(number of ones after j) 2^j,
    r_W=(-B P^(-1)) mod Q, taken in {1,...,Q}.

Native parity induction shows that the sources following W are exactly
r_W+Qt, t>=0. One way to see sufficiency is to reduce Pn+B=0 mod Q
at each successive power of two; its j-th reduction fixes the next
native parity, and P is odd. Their endpoints are a_W+Pt, where
a_W=(P r_W+B)/Q. Thus a_W is the least positive endpoint with this word.

For y_j=x_j+1, an odd step multiplies y by 3/2, while an even step gives
y_(j+1)=(y_j+1)/2. Dividing by c_(j+1) and telescoping gives

    a_W+1=c_L(r_W+1+E_W),
    E_W=sum_(j<L,W_j=0) 1/c_j.

If W has zeros, liveness gives E_W<their number; if it has none, E_W=0.
This last distinction matters for the all-odd word. The coefficient and
E_W are determined by the word; r_W is the paid arithmetic admission.

Every concatenation of primitive words is live. The
[[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|rank price]]
is therefore equivalent to the existence of C>=1 such that

    r_W+1+E_W >= (8/5)^N/(C c_L)

for every ordered concatenation of N primitive words. Indeed any actual
chain has endpoint at least a_W, and the least-source realization is itself
an actual chain. The empty chain causes no difficulty. The
[[research/spine_potential/paid_excursion/arithmetic/evidence/_index|exact checker]] verifies the identity on every composition
of {1,110,111010,111100} through seven letters, 21844 chains. That finite
alphabet does not define the full rank.

## A necessary two-branch instance

Consider the statement that no positive integer has a parity vector in
{1,110}^omega. Every block has coefficient at least 9/8 and at most 3/2.
After J blocks the coefficient is at least (9/8)^J, so the orbit diverges.
Also the reciprocal coefficient sum is geometric, hence the shifted
budget Gamma has a finite limit. Thus L529 implies this avoidance
statement. A rank price q^D(z)<=C(z+1) with any q>3/2 also implies it,
without an infinite-survivor theorem: after J blocks,

    q^J <= C(x_(u_J)+1) <= C Gamma_infinity (3/2)^J,

which is impossible as J tends to infinity.

At any boundary of an infinite positive such itinerary the next two bits
are 11. Thus x=3 mod 4. Put t=(x+1)/4. Requiring that the next block is
literal and that its endpoint is again 3 mod 4 gives exactly

    A: t even,       t -> 3t/2;
    B: t=7 mod 8,    t -> (9t+1)/8.

All other positive t exit the language. Conversely every infinite orbit
of this partial integer map gives the required native Collatz itinerary.
Its inverse branches are disjoint: A has endpoint divisible by 3 and
inverse 2t/3; B has endpoint 8 mod 9 and inverse (8t-1)/9. These inverse
formulas retain positive integer admission. The negative controls t=0
and t=-1 correspond to x=-1 and x=-5. No positive cycle can lie in this
language, since every block increases positive height.

In run coordinates x+1=2^a w, with w odd, positive admission requires
a>=2 and 3^a w=-1 mod 8. The next run starts at

    y'=(3^a w+1)/2,
    a'=v2(y'),  w'=y'/2^a'.

The backward equality a=v3(2y'-1) requires 3 not dividing w. It holds
after a preceding run, whose new y is 2 mod 3, but need not hold at the
initial source. For x=59, y=60=2^2*15, the actual word 110 ends at
x'=67, y'=68, while v3(2y'-1)=3 rather than 2. This exact exception
prevents dropping original admission from a two-place recurrence.

## What the first tests exclude

A future binary word and a past ternary word put a central state in one
class modulo 2^b 3^j. Its count below X is at most
X/(2^b 3^j)+1. The boundary term persists beyond the height scale;
independent word counts do not bound the least occupied representative.
This is the same gap as the least-start estimate, not a source price.

The normalized infinite future tail for these two blocks has inverse
maps v->2v/3 and v->8v/9+4/9. They send [0,4] to [0,8/3] and [4/9,4],
whose union is [0,4]. Their common contraction coding consequently allows
the full interval. Membership in the symbolic language alone supplies no
proper fractional-part confinement; any further restriction would have
to use ordinary integer admission. Run lengths also do not impose a
low-complexity code: every sequence of lengths at least two is symbolically
realized by 1^a0=1^(a-2)110. Neither test rules out a more arithmetic
restriction on the actual positive orbit.

Stationary symbolic measures need a further scope distinction. A finite
Markov process can enforce at least two ones between successive zeros:
after a zero it forces two ones, then chooses between another one and
a zero with probabilities strictly between zero and one. Its stationary
parity process lives on the shift-closed extension of the block language.
The block-boundary set itself is not invariant under one native step,
since a 110 block passes through an even input. Such a symbolic measure
therefore supplies neither a one-step invariant measure on the odd
boundary set nor simultaneous binary/ternary invariance of integer
states. A stronger rigidity input remains to be constructed.

For comparison, distinct states give an elementary complexity floor.
If an orbit is not eventually periodic, its first N+1 states are distinct
and satisfy x_u+1<=(m+1)(3/2)^u. If (m+1)(3/2)^N<=2^K, equality of two
length-K parity factors would give equal states modulo 2^K and hence equal
states in [1,2^K), a contradiction. Thus there are at least N+1 distinct
factors. This excludes sufficiently low complexity; it does not exclude
an exponentially growing orbit in an exponentially complex language.
It is not a classification of all possible pointwise methods.

## The two-place series retains the same gap

If the odd input positions are 0=d_0<d_1<..., finite parity induction gives

    m = -sum_(d_j<u) 2^d_j/3^(j+1) mod 2^u.

The infinite sum converges in the 2-adic metric. Liveness is equivalent
to d_j<j log_2 3 for j>=1, since the coefficient is smallest just before
each next odd input. Consequently the author-qualified L6001 bridge turns
L529 into exclusion of a negative ordinary integer as the value of such
a live 2-adic sum. This is a reformulation, not an upper estimate.

For a live prefix of length L and K odd inputs, its periodic word has
positive rational sum

    s_L=B/(3^K-2^L)
       =(x_L-lambda_L*m)/(lambda_L-1),
    s_L=-m mod 2^L.

On a hypothetical survivor with the L8999 finite-budget conclusion,
s_L tends ordinarily to Gamma_infinity-m and 2-adically to -m.
The denominator 3^K-2^L grows with the prefix. The elementary product
lower bound on a nonzero rational difference leaves this situation
possible; no approximation theorem for the unspecified real limit is
provided. An algebraicity or stronger arithmetic input remains unproved.

The [[research/spine_potential/paid_excursion/arithmetic/bank_repairs|valuation and future-charge repairs]] and
[[theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity/_index|fixed-window numeral obstruction]]
test concrete suppliers on this instance. None settles its positive
integer avoidance statement or the full least-start estimate.

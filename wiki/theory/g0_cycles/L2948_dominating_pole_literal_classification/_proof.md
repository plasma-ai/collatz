---
name: theory/g0_cycles/L2948_dominating_pole_literal_classification/_proof
desc: "Exact recurrence and uniqueness of two-factor Mersenne products classify all scalar-literal dominating-pole shadows."
tags: []
sources: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T19:10:21Z
---

# theory/g0_cycles/L2948_dominating_pole_literal_classification/_proof

This proves the direct pole-shadow classification, including arbitrary
positive scalar normalization. It does not
classify general signed filters, rounded shadows or source-dependent carries.
The full selector in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/exact_boundaries|the fixed-count boundary equations]] remains open.

## Positive integral shadows at every exit height

Let e_i>=1, K=length(e), A=sum e, b=A-K>0, E=2^b-1 and W_i=2^B_i,
where B_i=sum_(j<i)e_j. Define (Yv)_i=v_(i+1) for i<K-1 and
(Yv)_(K-1)=2^A v_0, so Y^K=2^A. Set

    H=E(Y-2)^(-1)W=(1/2) sum_(j=0)^(K-1) 2^(-j)Y^j W,
    V=(lambda-Y)H, lambda=2^r, r>=max(2,max_i e_i).

Multiplying the finite geometric sum by Y-2 gives
(2^(A-K)-1)W=EW, proving the displayed inverse formula. The prefix
exponents include the twisted seam, so every cyclic j-letter prefix
has total at least j.

For every phase, S_i=2H_i/W_i is a positive integer, since every
j-letter prefix has total at least j. Thus

    P_i=V_i/W_i=(2^(r-1)-1)S_i-E

is an integer. Directly,

    2^e_i P_next = 2P_i+E(2^r-2^e_i).              (P1)

If some e_i<r, the cyclic solution is strictly positive: iterate (P1)
or equivalently V_next=2V_i+E(2^r-2^e_i)W_i, whose increments are
nonnegative with one positive, and whose seam multiplier is 2^A>2^K.
All e_i=r gives the zero shadow. In the nontrivial ordinary-source case
some e_i=1, so this exception cannot occur.

For an integer source 3x_i+c=2^e_i x_next, set C_i=W_i x_i. Then

    J=(Y-3)^(-1)cV=(2^r-3)EC-c(2^r-2)H.          (P2)

Indeed (Y-3)C=cW and (Y-3)H=EW-H; applying Y-3 to the right side
of (P2) gives c((2^r-2)H-EW)=cV. Composing the positive source
rows gives D*x_0=c*rho with rho>0, so D=2^A-3^K>0 when c>0.
The inverse (Y-3)^(-1) is the positive polynomial
(Y^(K-1)+3Y^(K-2)+...+3^(K-1))/D.

Every coordinate of J is integral because C and 2H are integral.
For c,D=2^A-3^K positive, positivity of V also implies J>0 by the
positive cyclic inverse. Thus nonbinary positivity is repairable by a
larger pole. The question is literal extraction, not lack of a positive
integral shadow. Rounding still does not preserve (P2)'s cofactor.

## A Mersenne-product fact

For positive integers a,b,c,d,

    (2^a-1)(2^b-1)=(2^c-1)(2^d-1)

forces the unordered pairs {a,b} and {c,d} to agree. If both exponents
of a pair are at least two, its product lies strictly between
2^(a+b-1) and 2^(a+b). Equality of two such products gives a+b=c+d;
subtracting their common leading power gives 2^a+2^b=2^c+2^d, whose
binary expansion identifies the unordered pair. If one exponent is one,
the product is a single Mersenne number. It cannot equal a product with
both exponents at least two: that product has bit length c+d, while
(2^c-1)(2^d-1)<2^(c+d)-1. The remaining single-factor case is immediate.

## Complete literal classification, including odd scalar factors

Assume the source contains an exponent one and V is a positive scalar
multiple of a vector of powers of two. Since W_i is a power of two,
the positive integers P_i have a common odd part Q, so

    P_i=Q*2^t_i, t_i>=0.

At a source-one row, (P1) gives

    P_next-P_i=E(2^(r-1)-1),

an odd positive integer. Hence t_i=0 and t_next=h>=1, where the same
h occurs at every source one. Put R=r-1 and

    mu=E/Q=(2^h-1)/(2^R-1).                       (P3)

This rational number is positive and has binary valuation zero. After
division by Q, (P1) becomes

    2^s = 2^(t+1-e)+mu*(2^(r-e)-1),              (P4)

where t=t_i and s=t_next.

If e=r, (P4) forces t>=R and s=t-R. If e<r, its second summand has
binary valuation zero. When t+1-e<0, the sum has negative valuation,
which is impossible. When t+1-e>0, the sum has valuation zero, so
s=0, but its positive real value exceeds one. Therefore e=t+1,
t<R, and

    (2^s-1)(2^R-1)=(2^h-1)(2^(R-t)-1).           (P5)

Start immediately after a source-one row, with t=h. While t>=R,
the only possible source letter is r and t decreases by R. If the first
remainder satisfies 0<t<R, the Mersenne-product fact applied to (P5)
forces h=R, contradicting that nonzero remainder. Thus h=qR for an
integer q>=1. The next source one occurs after exactly q letters r.
Every one has the same h, so the entire source is a repetition of

    (1, r, ..., r), with q copies of r.           (P6)

Conversely this repeated word produces the stated scalar-literal shadow:
the exponents t traverse 0,qR,(q-1)R,...,R. Here Q is integral because
E=2^b-1 is divisible by 2^(qR)-1 whenever the word is repeated.
The proof covers common odd factors, not only unscaled powers of two.

## Consequence for a positive ordinary countercycle

Every odd state of a nontrivial ordinary cycle is greater than one.
Multiplying 2^e_i=3+1/x_i<4 gives A<2K. If every e_i>=2,
each successor would be at most (3x_i+1)/4<x_i, contradicting closure.
Thus the source contains an exponent one.
For the primitive word (P6), A=1+rq and K=q+1. If r>=3,
A<2K would require (r-2)q<1, which is impossible. Hence r=2.
Repeating this block does not change its affine fixed point: for a
multiplier a other than one, the fixed point of an affine map and of
any positive iterate are identical. Here a=3^(q+1)/2^(1+rq) is
never one. Thus it suffices to consider the displayed primitive block.
The primitive source is then (1,2,...,2). For q>=2 its state at the
source-one row is

    x=1+2*3^q/(2*4^q-3^(q+1)).                   (P7)

The denominator D is odd, prime to three, and at least five: D=5 at
q=2 and D_(q+1)=4D_q+3^(q+1). It cannot divide 2*3^q, so x is not
an integer. The case q=1 has negative determinant. Thus no hypothetical
nontrivial positive ordinary source has a scalar-literal shadow in this
entire dominating-power-of-two-pole family.

This is a failure of the direct shadow constructor. It does not exclude
the source without assuming that constructor's output is literal, and it
does not exclude a carry correction that changes V. No K classification
or independent verification is claimed.

## Controls and the remaining repair

The 3x-1 word (1,2) survives: its literal shadow gives a rotation, and its
determinant is negative. The 5x+1 word (1,3,3) also has the scalar-literal
shadow predicted by (P6), with common odd part three; its A/K=7/3 lies
outside the ordinary multiplier-three inequality. The other native controls
are retained without any exclusion claim.

For the changed-forcing word (1,1,1,4), the pole four shadow has a negative
entry, while pole sixteen gives a positive integral shadow. Its adjacent
ones already violate (P6), so no common scalar makes it literal. This is
the first test of the nonbinary positivity repair and its exact limitation.

The post-mortem is precise: changing the pole repairs positivity but cannot
repair literalness, even after removing a common odd factor. The next
operation must alter the individual coordinates or use a different filter,
and must keep the complete integer cofactor. The boundary graph in
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns|the maximum-return experiments]] makes that missing selection explicit.

Open questions and minimal hard instances: source-conditioned integer
correction beyond this classified family. No implication involving a
recognized external open problem other than cycle exclusion is known.

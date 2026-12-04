---
name: theory/g0_cycles/L2328_canonical_content_alternative/_proof
desc: "Canonical constant-piece classification and coefficient-sensitive prime content with explicit exceptions."
tags: []
sources: []
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:15:13Z
---

# theory/g0_cycles/L2328_canonical_content_alternative/_proof

***

Use the literal-source, normalization and canonical-form conventions of [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]] and [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322]]. The denominator D is positive and prime to six; all coefficients are the actual primitive integer coefficients, with inactive labels removed. Put alpha=log2(3), s=v2(D*T), t=v3(D*T), and N(T)=strip23(D*T)/D. The PS law has independent climb permutations of (1,1,1,3), independent descent blocks (2,4)/(4,2), and the bounded deterministic closing piece. No observed height or valuation is conditioned on when applying the product law.

The cleared endpoint integer R2 is defined by [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326]].

## Constant pieces

 Let every state of a positive literal 3x+1 source be
at least one. Take an original canonical triangle, with its actual primitive
coefficients, and a proper nonempty subset of its active labels. Suppose that
piece has zero homogeneous coefficient on a once-unrolled literal arc.
Then the piece consists of two consecutive labels i,i+1 with a_i=1 and
coefficients +/-(-3,2). Its constant value is +/-1, and the whole triangle
is +/- (x_k+1) at its remaining label k.

Here and below a piece is formal constant relative to the specified arc;
this does not mean that every reference of the closed source has the same
homogeneous coefficient.

Proof. A singleton cannot be homogeneous-zero. A primitive two-active
canonical vector is (+1,-1); a proper subset is again a singleton. The
all-equal-height fallback (1,-2,1) has no zero two-label homogeneous sum,
since no nonzero coefficient is divisible by three.

For three distinct heights write their primitive coefficient magnitudes as

    u=(2^v-1)/g,
    M=(2^w-1)/g,
    e=2^v(2^(w-v)-1)/g,
    g=2^d-1, d=gcd(v,w), 0<v<w.

The signs are, up to reversal, (+,-,+) in increasing-height order. All
coefficient pairs are coprime because the full primitive vector has sum
zero. The largest coefficient M is odd, u is odd, and e is even.
If labels i<j have zero leading sum, with k=j-i and S=A_j-A_i, then

    gamma_i*2^S+gamma_j*3^k=0.

Coprimality forces their magnitudes to be 3^k and 2^S. Since the largest
canonical magnitude is odd, 3^k>2^S and M=3^k. The even coefficient is a
pure power of two. Its odd factor must therefore be one, giving w-v=d.
Put n=w/d. Then S=v=(n-1)d and

    M=(2^(nd)-1)/(2^d-1)=3^k, n>=2.

Only (d,n,k)=(1,2,1) and (3,2,2) solve this repunit equation. Here is an
elementary proof, not an imported classification theorem. If d is even,
v3(M)=v3(n), so a pure power of three would be <=n, while M>n. If d and
n are odd, M is one modulo three. If d is odd and n is even, factoring
powers of 4 gives

    v3(M)=1+v3(d)+v3(n), hence M<=3dn.

The valuation identity follows by factoring a geometric sum and observing
that replacing an exponent by three increases v3 by exactly one; it is
the elementary binomial identity for a base congruent to one modulo three.
For n>=4, d=1 gives 2^n-1>3n. For n>=4,d>=3, the last term alone exceeds
3dn, starting with 2^9>36 and increasing exponentially in both parameters.
For n=2,d>=5, 2^d+1>6d. The only remaining cases are (d,n)=(1,2),(3,2),
which yield 3 and 9.

The latter coefficient pattern is (1,-9,8), with both consecutive height
gaps equal to three. Its zero pair would require k=2,S=3, so its two
exponents are (1,2) or (2,1), and

    x_j=(9*x_i+c)/8, c=5 or 7.

For x_i>=1 its ratio to x_i is at most two. But a height increase of
three forces the ratio to exceed four. This is impossible. The remaining
pattern is (1,-3,2), k=S=1, and the literal row gives the stated constant
and whole-form collapse. This proves CC.

The finite repunit check covers 1<=d<=64, 2<=n<=64 and finds exactly the
two displayed arithmetic solutions. It supports the proof; the proof's
scope is not bounded by that enumeration.

## Shifted values on the PS law

**Shift bound.** On every PS word with at least two descent blocks,

    v2(x_i+1)<=7,             v3(x_i+1)<=9

at every label. Fractions are evaluated with their denominator prime to six.
These bounds use the particular block law, not just positivity.

For two, v2(x_i+1)=r+1, where r is the number of consecutive exponent-one
rows starting at i. Under an exponent-one row, x_next+1=(3/2)(x_i+1);
the first non-one exponent occurs precisely when that valuation reaches
one. PS words have at most six consecutive ones, including the bounded
closing junction, so the bound follows.

For three, an exponent-one row increases v3(x+1) by one. An even exponent
resets it to zero, and exponent three resets it to one, since the preceding
state is a unit at three. Exponent five can occur only in the closing
piece. If it is the second row of the even closing (1,5), its preceding
state is two modulo three and the new valuation is one.

For odd closing (5), suppose the following state were -1 modulo 3^4.
Its predecessor would be -11 modulo 3^3. If the preceding descent exponent
is two, the next backward state is -15 modulo 3^2, contradicting that it
is a unit. If that exponent is four, the backward state is -59 modulo
3^2; the preceding exponent in its descent block is then two, giving -79
modulo three. This is two modulo three, whereas the state before the last
descent block is one modulo three when there are at least two descent
blocks. Contradiction. Thus exponent five resets the valuation to at most
three. Add at most six following exponent-one rows to obtain the bound nine.

The coefficient classification therefore removes the potentially long
constant-piece content cost entirely for canonical triangles. A large
cleared leading valuation in this case is NOT a large realized branch.

## Coefficient-sensitive content

Let b=max(1,ceil(log2 B)), where B is the maximum magnitude of the actual
canonical coefficients. On any once-unrolled PS arc,

    A_j-A_i <= 3(j-i)+8.                         (PS density)

Complete climb blocks have exponent sum six in four rows; complete descent
blocks have sum six in two rows. Partial descent endpoints and the bounded
closing contribute a uniformly bounded excess. Eight is conservative.

**Content alternative.** For an original canonical form on a source satisfying
CC and SC, at any chosen support arc one of the following holds:

1. Its homogeneous coefficient is zero, so its value is an integer.
2. A proper constant pair occurs, so its value is +/- (x_k+1), with actual
   valuations bounded by SC.
3. Its nonzero [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326]] leading integer R2 satisfies

       v2(R2) <= 6b+8,
       log2(3)*v3(R2) <= 7b+32.

This controls content without charging the length of the support arc.

Proof at two. With at most two active labels, the same argument below ends
at the two-term sum. With three, let f<j<l, S=A_l-A_j and delta=l-j.
If S>b, the last summand has the unique minimum valuation, at most b.
Otherwise S<=b and delta<=S. Combine the last two summands using

    H=gamma_j*2^S+gamma_l*3^delta.

If H=0, CC gives case 2. Otherwise

    log2|H| <= (1+alpha)b+1 =: u, alpha=log2 3.

The full R2 is gamma_f*2^(A_l-A_f)+3^(j-f)*H. If A_l-A_f>u, its
valuation equals v2(H). Otherwise each summand of R2 has magnitude at
most B*3^(A_l-A_f), so

    v2(R2) <= b+alpha*u+alpha
             = (1+alpha+alpha^2)b+2alpha < 6b+8,

unless R2=0, case 1. Here each row exponent is at least one and
3/2<alpha<8/5, the latter inequalities following from 3^2>2^3 and 3^5<2^8.

Proof at three. Combine the FIRST two labels. If delta=j-f>b/alpha,
the first summand uniquely minimizes the valuation. Otherwise use
S=A_j-A_f<=3*delta+8 and

    H=gamma_f*2^S+gamma_j*3^delta.

For H!=0,

    v3(H) <= (b+9)/alpha + 3b/alpha^2 =: u3.

If l-f>u3 the last summand cannot cancel its valuation. If l-f<=u3,
PS density bounds every full R2 summand by B*2^(3(l-f)+8), giving

    alpha*v3(R2)
       <= b+8+alpha+3*u3
       = (1+3/alpha+9/alpha^2)b + 8+alpha+27/alpha
       < 7b+32.

H=0 is case 2 and R2=0 is case 1. This proves PC. The argument works for
primitive pairs and equal-height fallbacks as well; their proper constant
pair case is absent.

In case 1, if all active heights are in the bottom band [h,h+W], the
[[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322]] offset estimate gives |T|<=800 B*2^W. For a nonzero integer T,

    v2(T)+alpha*v3(T) <= log2|T| <= W+b+10.

Thus this case cannot pay a normalization cost comparable to h when W is
a small fraction of h. This bound is explicitly a BOTTOM-band bound; it
must not be applied unchanged to a high mixed-region cluster.

The literal coefficient identities use three, the positive correction, and the exact canonical family. For 3x-1 the constant of the exponent-one pair is -1 and the collapse is x_k-1; the PS shift bound is not asserted for that control. For 5x+1 the homogeneous ratio and repunit question change. The evidence retains all four prescribed integer control cycles. These results do not exclude an integral cycle.

The finite replay includes all active cuts of 3382 retained form occurrences, giving 10023 checks. Five large-content exceptions are actual shifted values, so omitting the exceptional case is false. It also checks 1440 spread-out forms and a 768-word closing sweep. See [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]]. The larger arbitrary-vector claim is refuted in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/interfaces|the interface tests]].

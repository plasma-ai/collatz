---
name: theory/g0_cycles/L2360_one_exceptional_letter_bound/_proof
desc: "Exact head and terminal clocks prove the one-letter bound and finite height-49 certificate."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g0_cycles/L2360_one_exceptional_letter_bound/_proof

***

Author derivation. This is a restricted necessary-condition theorem, not a
proof of U, U2, Gap A or E_min. All symbols here use the signed normal
recurrence; the positive magnitude recurrence begins after the crossing.

Let d>3 be odd. Start at an odd crossing seed 0<3v<d and follow

    2^alpha z_next = 3z-d.

Suppose the exact letters up to a negative terminal output -s, s>0 odd,
are

    (1^(J-1), delta+1, 1^k, ell),
    J>=1, delta>=1, k>=0, ell>=2.

Thus there is exactly one nonunit letter before the terminal letter; its
size and its position are unrestricted. Put

    m=J+k+1, P=m+delta-1,
    p=3^J+(2^delta-1)2^J, q=3^J, F=p/q,
    L=log2(d), lambda=log2(3).

The backwards reference is p/q. This follows either by composing
x=(2^alpha x_next+1)/3 backwards from 1, or by the numerator identity

    R=3^m F-2^(m+delta),
    dR=3^m v+2^(P+ell)s.                                    (1)

The first J-1 ones followed by an exponent above one give

    nu2(d-v)=J, hence J<L.                                   (2)

Indeed, before that exceptional letter the states are
z_j=d+(3/2)^j(v-d). The first exponent above one occurs precisely after
J-1 ones if d-v has valuation J. Here 0<d-v<d is an ordinary integer
inequality, not a property of a freely chosen 2-adic seed.

Rearranging (1) gives

    3^m(dp-qv)=q 2^(m+delta)(d+2^(ell-1)s).

The bracket is odd because ell>=2. Therefore

    nu2(dp-qv)=m+delta,
    2^(m+delta) <= dp-qv < dp,
    m+delta < L+J lambda+log2 F.                             (3)

From the positive terminal term in (1),

    ell-1 < L+(lambda-1)m+log2 F-delta.

Substitution of (3) yields the useful stronger bound

    ell-1 < lambda L + lambda log2 T,
    T=1+((3/2)^J-1)/2^delta
     =p/2^(J+delta).                                        (4)

In particular the integer inequality

    (dp)^8 > 2^[8(J+delta)+5(ell-1)]                         (5)

is necessary, by lambda<8/5. It is a size cut; passing it asserts no
event and does not replace either exact valuation.

For a bound independent of both exceptional parameters, before simplifying
to (4) use J<L and

    F/2^delta = 2^(-delta)+(1-2^(-delta))(2/3)^J <= 5/6.

It follows that

    ell-1 < lambda^2 L - lambda log2(6/5).

The exact integer inequalities

    3^5<2^8, 3^12>2^19, 6^95>2^24*5^95

give lambda<8/5 and lambda log2(6/5)>2/5. Consequently

    d^64 > 2^[25(ell-1)+10].                                (6)

If ell>=2H+2, this proves the necessary denominator restriction

    d^64 > 2^(50H+35).                                      (7)

Thus whenever an actual difference denominator d|2^H-1 fails (7), every
normal actual-row exchange whose crossing-to-terminal prefix has at most
one nonunit letter is excluded. The zero-nonunit case is the already held
all-one exclusion. This covers arbitrarily placed exceptional letters of
arbitrary size, not just the letter two, and all appended ones tails.
It does not say that every exchange has such a prefix. Positive transitions
before the crossing and common reversals are not classified by this word.

## The large-letter cut and complete targeted decision

If d<2^H, H>=2, and 2^(J+delta)>=3^J, then T<2. Formula (4) gives

    ell-1 < lambda(L+1) < (8/5)(H+1) <= 2H+1,

which contradicts ell>=2H+2. Hence every remaining high event satisfies

    1<=J<=floor(log2 d),
    1<=delta<=floor(log2(3^J))-J.                            (8)

The final upper bound follows from the strict 2^(J+delta)<3^J;
3^J is not a power of two. For a surviving pair (J,delta), (3) bounds
m by floor(log2(dp))-delta. For each m>=J+1, set P=m+delta-1 and form R
from (1). The unique possible high-event seed is

    v=dR (3^m)^(-1) modulo 2^(P+2H+2).

The modulus exceeds d/3. Test whether its least representative is in
0<3v<d and, if so, replay every exact prefix valuation and the terminal
valuation. This is a complete finite decision for this one height and
denominator, including all exceptional sizes and all ones tails. It is
not an orbit census, and it asserts nothing about other prefix grammars.

At H=49, d=4432676798593, (8) gives J<=42 and 507 core pairs. Inequality
(5) rejects 490 pairs. The remaining 17 pairs have delta<=4 and m<=107;
their 1067 cylinders have no crossing seed. Thus this targeted denominator
has no doubled-threshold one-nonunit excursion, even though (7) holds.
The computation is in the shared evidence helper `one_defect.py`; no cached success is consumed.


## Tests, controls and source scope


The reference and numerator formulas were checked in 6144 cases with
J<=64, delta<=32 and three tail lengths. In the 400 retained complete
changed-forcing source fixtures, 271 actual crossing-to-reversal paths
have this one-nonunit form; 20 have terminal valuation at least 2H+2.
Every such path passes (2), (3), (5), and (6). Their actual normalized
d can be larger than 2^H-1 because their forcing is not one. This is
exactly where the source-specific use d|2^H-1 fails for them.

For an odd multiplier p>2 the natural recurrence is
2^alpha z_next=pz-d. Its backwards all-one fixed point is 1/(p-2),
and its one-defect reference is

    [p^J+(2^delta-1)2^J]/[(p-2)p^J].

The first clock becomes nu2(d-(p-2)v)=J. Repeating the argument gives

    ell-1 < (log2 p) log2[d T_p] - log2(p-2),
    T_p=1+((p/2)^J-1)/2^delta.

At p=5 the squared logarithmic coefficient exceeds five, and the
multiplier-three estimate (7) does not follow. The formula is checked on
192 backwards-reference cases for p=3,5. For forcing f on the original
paired rows the exact laws are

    2^alpha S_next=pS+f(B+1),
    2^alpha W_next=epsilon[pW-f(B-1)].

For f>0, divide W by f(B-1)/d to obtain the normal recurrence with d;
integral rows imply d|f(B-1), not d|B-1. Negative f reverses the
oriented crossing direction (one may negate W to rewrite the difference
recurrence, but the sum forcing and ordinary-source descent must also
be retained). Negative 3x+1 sources fail source positivity. All seven
specified literal cycles and the local (213,35)->(5,53) transition are
replayed exactly. Their primitive totals are outside the nonzero
constant-height even-even source domain, so those controls alone do not
establish sign separation. Full S, W, all inverse phases and original
primitive rank remain indispensable for consuming this restricted bound
as part of the E_min sketch.

The remaining normal-exchange obligations are mixed cores with two or
more nonunit prefix letters and one-nonunit cores at arbitrary large
denominators satisfying (7). The targeted H49 certificate does not settle
either uniform obligation. Common exchanges are addressed only under the prefix conditions of L2363; arbitrary mixed cores and primitive-sum cancellation remain open.

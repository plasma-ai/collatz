---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/certified_cuts
desc: Collective two-incidence cut certificates, exact affine nonvanishing and residue amplification, with their zero-root and selector limitations.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/certified_cuts

***

Keep one primitive positive rational unit cycle
2^e_i y_(i+1)=3y_i+1, with y_i=n_i/q in common reduced form and
q prime to six. Ordinary integrality is the special case q=1. Every
congruence below acts on these same actual vertices, with denominators
prime to six inverted. No independently filled edge data are substituted.

## The weighted cut and its integer consumer

Let P and N be disjoint equal-cardinality sets of phases. Put c_i=1
on P, -1 on N, and zero elsewhere. The form F=sum c_i y_i is
also a weighted rank-cut sum. If v_1<...<v_K are the actual sorted
values and C_j is the coefficient sum strictly above v_j, then

    F=sum_(j=1..K-1) C_j*(v_(j+1)-v_j).

This follows by writing each v_i as v_1 plus preceding rank gaps;
the v_1 term vanishes because sum c_i=0. The weights depend on the
selected source positions. They retain every shared vertex once with
its signed coefficient, not merely the number of threshold crossings.

Choose h incoming and f outgoing exponents at each selected phase.
If P and N have the same multiset of incoming h-words and the same
multiset of outgoing f-words, then

    F=0 modulo M,  M=2^(s_min+1)*3^h,

where s_min is the least exponent sum of any selected outgoing word.
Indeed equal past words imply equal residues modulo 3^h. Equal
future words of sum s imply equal residues modulo 2^(s+1), since
the common affine carry leaves an odd endpoint. The pairings for
past and future can be different; their union is an alternating
circulation and need not be one circuit.

More generally it suffices that the sums of the actual two-incidence
residues agree modulo a chosen 2^g*3^h. This keeps collective carries
which separate pair matchings can miss. A certified cut consists of

    F=0 modulo M,  |F|<M.

On an integer source this forces F=0. A proof that the selected form
is nonzero then excludes that source. Neither the weighted identity
nor a large class of candidate subsets supplies nonvanishing by itself.

## Literal affine forms and the all-anchor sign reduction

At any cyclic anchor a, unroll the complete literal word and express
the cut as F=A_a*y_a+B_a. Its slope is nonzero for simple signed
coefficients: the last supported prefix slope has uniquely least
dyadic valuation. At the first support, clearing through the last
support gives

    F=(U*y_a+V)/2^S,  gcd(U,6)=1.

Oddness of U comes from the last term; modulo 3 only the first
supported term remains. Thus a cut has one well-defined affine zero
root, but that root need not be integral or positive.

After reversing overall sign, A_a>0 and B_a>=0 are a sufficient
nonvanishing condition on y_a>0. This condition need not hold at the
first support. It can nevertheless be tested at at most the support
size many anchors. Put rho=3^K/2^E, r_a=3/2^e_a, W_a=A_a*y_a.
Moving the first supported coefficient to the end of the unrolling gives

    A_a=r_a*A_(a+1)+(1-rho)c_a.

On a stretch with c_a=0 the actual literal row gives

    W_(a+1)=W_a*(3y_a+1)/(3y_a).

For F>0 the sign certificate is exactly 0<W_a<=F. Along a
zero-coefficient stretch a positive W increases, and a negative W
stays negative. If any anchor in that stretch works, the first anchor,
immediately after the preceding support, works. This proves the finite
support-boundary reduction, without classifying all other sign tests.

## Positive affine certificates amplify into residue overflow

Suppose a certified cut has F=(U*y_a+V)/2^S with U,V>=0, not
both zero, and 0<F<M, where M=2^g*3^h with g>=1. Let
L=2^S*M and let R be the least nonnegative representative of the
actual residue of y_a modulo L. It is odd, hence positive. The
congruence F=0 modulo M gives U*R+V=0 modulo L. If R<=y_a,

    0<U*R+V<=U*y_a+V<L,

a contradiction. Therefore R>y_a. This is a consequence of a supplied
positive certificate, not a uniform residue-overflow theorem.

Both sides of the residue are read from the literal word. If an outgoing
f-block has exponent sum s and unit carry C, and s>=bits-1, then

    r2=(2^s-C)*3^(-f) modulo 2^bits.

For incoming sums B_j=e_(a-1)+...+e_(a-j),

    r3=sum_(j=1..h)3^(j-1)*2^(-B_j) modulo 3^h.

Their CRT combination supplies R. A finite residue lift by itself
does not compare this representative with the actual positive value.

## Exact large examples and collective carries

The literal words `excursion_left` and `excursion_right` in
`evidence/assets/affine_words.json` both have K=15601,E=24727,
gcd(K,E)=1 and all closed values greater than one. At the displayed
anchors their six-value cuts are:

| Word | Positive phases | Negative phases | Anchor | Affine form | Value interval | M |
|---|---|---|---:|---|---|---:|
| excursion_left | 2,10,20 | 1,11,12 | 1 | (5083*y+239505389)/2^27 | (7,8) | 12 |
| excursion_right | 11,16,15596 | 8,18,15589 | 15589 | (161901775*y+191978135915543)/2^45 | (8,9) | 12 |
| original large word | 8,9,15598 | 0,1,15600 | 15598 | (4716007*y+154934597)/2^22 | (11755871,11755872) | 21233664 |

The last word is the exact primitive input of
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185's
four-value obstruction]], retained at its existing asset path. The
six-value certificate does not contradict that four-value statement.

For the three rows, the amplified representatives R and moduli L are
respectively

    (1568106025,1610612736),
    (255249676169671,422212465065984),
    (16067397659149,89060441849856).

They come from outgoing depths 20,31,25 and incoming depths 1,1,4.
In the last cut, independent optimal pair matchings guarantee only
dyadic and ternary valuations (3,2), whereas the collective cut has
(18,4). Its positive residues modulo M are
(4116095,6174143,11512333), and its negative residues are
(20739311,20492135,1804789). Their summed difference is -M.
This literal carry cancellation is information lost by pairwise bounds.

The left excursion also has a four-value cut with positive phases
(15,15592), negative phases (9,15591), and

    F=(-6139997*y_15591+68661858381917)/2^41,
    9<F<10<12.

Its root is positive and nonintegral, and no anchor gives the same-sign
affine certificate. Thus the positive cone is sufficient, not necessary.
These explicit examples also prevent inferring an arity obstruction
from a limited search that missed collective cuts.

## Zeros, affine rank, and exact scope

If a simple cut vanishes exactly, its root equals the actual rational
anchor. At the first support its reduced denominator q therefore divides
U. The bound on U must include dyadic factors:

    |U|<=sum_(supported j)3^j*2^(S-S_j).

The unsupported estimate |U|<=3^span is not available. Multiple cut
equations can have rank two and hence incompatible roots, but rank one
can already exclude integrality. On the twelve-state word `zero12`,
positive phases (1,7) and negative phases (4,10) give the exact zero

    F=(-8765*y_4+52415)/32768,
    y_4=10483/1753.

The single equation is consistent over the reals but pins a nonintegral
root. This corrects only a real-rank test on an arbitrary chosen
subfamily; it is not a counterexample to an unspecified complete module.

Conversely genuine positive ordinary local zeros exist. On the path
from 31, the values at positive phases (6,7) are (91,137), and
those at negative phases (3,5) are (107,121). Both sums equal 228,
with matching one-edge context histograms. At phase 3 the form is
(-y_3+107)/64. Its positive integral root is admissible locally.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation|root
continuation analysis]] proves why local parity cannot reject such a root
inside its support, and states the remaining global gap.

A zero affine carry B_a=0 cannot repair a nonzero small cut on
y_a>1. Its dyadic slope A_a, multiplied by a vertex that is a unit
at 2 and 3, must itself be divisible by M in the localization.
Consequently |A_a|>=M and |F|>=M*y_a>M. Literal carry and the
admissible root domain must therefore remain part of the construction.

All proofs and finite examples here are author-recorded. The required
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|exact
evidence]] reconstructs the words and certificates. No uniform
source-conditioned supplier, nonlinear classification, or proof of L526
is asserted.

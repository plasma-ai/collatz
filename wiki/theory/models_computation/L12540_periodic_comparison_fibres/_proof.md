---
name: theory/models_computation/L12540_periodic_comparison_fibres/_proof
desc: "Exact primitive-prefix counts separate zero and nonzero comparison fibres and retain the all-zero-tail correction."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/models_computation/L12540_periodic_comparison_fibres/_proof

***

[[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538 provides prefix reduction and its literal compiler]].

Fix one actual positive odd source coordinate x=rho/D, with rho and D
odd, retaining the original D even when the supplied word is a repetition.
Let W be its *primitive*
binary parity period, of length A0 and weight K0. For comparisons u of
positive length, retain

    N_u=(2^n-3^k)rho-D r_u.

Temporarily allow k=0 as well as k>=1. An all-zero word has r_u=0 and
comparison fixed point zero; it is an auxiliary coefficient generator, not
an additional positive source. For N_u nonzero, call u small when
|N_u/2^v2(N_u)|<D.

The exact zero fibre is

    N_u=0 if and only if u=W^j for an integer j>=1.       (P3)

Proof: a fixed point of a finite binary affine word follows that word's
parity bits. The first bit follows from the parity of r_u and the odd
denominator 2^n-3^k; rotating the word proves each subsequent bit. Thus
N_u=0 gives the same deterministic periodic parity stream as x, so A0
divides n and u=W^(n/A0). Conversely complete source closure fixes x under
every such power. An all-zero comparison fixes only zero and contributes no
zero word for the present positive source. This argument also works for
the native odd multipliers and offsets in the controls.

For arbitrary v, complete source closure gives

    N_(Wv)=2^A0 N_v.                                      (P4)

Deleting the maximal leading power of W therefore preserves every nonzero
normalized residual. The remaining word is unique. A nonzero small word
cannot reduce to the empty word, which would have N=0. Define formal series:

- Z counts exact zero words by z^length y^weight;
- F counts nonzero small words, including weight zero;
- H counts such small words that do not start with W;
- P=z^A0 y^K0.

Then the two fibres are exactly

    Z=P/(1-P),       F=H/(1-P).                            (P5)

These are formal counting identities, with no analytic convergence claim.
At each length they count finite comparison words, not all coefficient
lifts, distinct image values, or the endpoint-affine functions of L12535.
For the full odd-rotation list, sum the corresponding series; each rotation
has the same A0 and K0 and its own H. Complete-source repetition contributes
the factor 1/(1-P), but cannot by itself force H to be nonempty.

There is a real edge case in restricting comparisons back to k>=1. Set

    G_x(z)=sum over n>=1 with (2^n-1)x<1 of z^n.

These are precisely the small all-zero words: rho and 2^n-1 are odd, so
their valuation is zero. This is a finite polynomial for positive x. If
F_+ and H_+ retain only positive-weight words, then

    F_+ = (H_+ + P G_x)/(1-P),                             (P6)

not H_+/(1-P) in general. On the nonterminal ordinary domain every
coordinate exceeds one, so G_x=0. It also vanishes on every integral control.

**Exact counterexample to dropping this term outside that domain.** The
complete dilute source w=(1,1,1,1,7) has D=1805, rho_0=211 and
W=11111000000. The positive-weight comparison u=W0 has length 12,
weight 5, N=2^11*211 and residual 211/1805. Deleting W leaves the
weight-zero comparison 0. A positive-weight reduced catalogue
does not contain this seed. Reconstruction of *all* bounded comparisons must
include G_x or impose x>=1. The ordinary-domain reduction, the 33/50 minimal
length results, and their literal vectors are unaffected. The retained evidence
compiles this dilute witness literally as well.

Literal costs do not have to grow when redundant source prefixes are
removed: return the same vector already compiled for the reduced residual,
with exactly the same mass, height, support, and coefficient parity.
An all-zero reduced seed has the literal vector (2^n-1)E_s, of mass and
height 2^n-1 and support one. The unit complement costs at most Ucost more.
This reuse is a *pointwise* equality on the one closed source. Prefix removal
does not preserve the corresponding affine function away from the source
point, and supplies no new full-interval endpoint estimate.

## Boundary fibre

In this paragraph let V be the supplied complete source word, including
all repetitions used to define the original D; V need not be the primitive
W used in the counting formulas. Choose a rotation whose last odd exponent
is at least two, so V has a last one at position t followed by a zero.
Swap that last adjacent 10 to 01,
leaving all other bits and the length and weight fixed. No one lies after
that position, hence for 3x+1 the constant changes by exactly 2^t:

    d_u=D, r_u=rho+2^t,
    N_u=-D 2^t, R_u=-1.                                (P11)

Every source with such a block has this boundary comparison, regardless
of positive height. The two D=13 examples have every odd rotation above
one and give explicit nonterminal positive counterexamples to the proposed
boundary-implies-terminal assertion. This is not a counterexample to its
restriction to hypothetical ordinary 3x+1 sources; that restricted statement
would be another unproved exclusion assertion.

For native px+c with p odd and c=+1 or -1, the same swap changes r
by c*2^t and gives R=-c. In
particular all four complete native controls and terminal repetitions
retain boundary collisions. A literal boundary vector is minus any native
source row, of mass at most p+2^e_h, support at most two, odd coefficient
sum, and image -c. The construction retains the original signed native
conductor in the affine comparison and the full positive denominator used
to record source coordinates. It does not manufacture a nonzero even gap
below two. In the 3x+1 case the unit complement has value exactly two.

Further adjacent swaps that preserve n and k cannot repair strictness:
the comparison denominator remains the original D, and every nonzero
normalized residual is an odd integer. Complete source-period insertions
also preserve divisibility by D. Varying length and weight escapes that
particular obstruction and is exactly what the inverse transfer permits;
it does not remove the ordinary-source selection gap.

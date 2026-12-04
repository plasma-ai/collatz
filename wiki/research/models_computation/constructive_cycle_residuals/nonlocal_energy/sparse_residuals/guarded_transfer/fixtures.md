---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/fixtures
desc: "Exact guarded channels, source-local literal costs, native controls and a compressed shadow first test."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:20:00Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/fixtures

***

For a full-list coordinate a=N/D and shift epsilon, factor
N-epsilon D=2^b3^sH. Put r=2^(b-1)3^s, V=2H and use
F_t=r+t(a-epsilon). All these forms are nonzero; the centered orbit
of D modulo |V| decides whether any has norm below one, as
[[theory/models_computation/L9662_guarded_affine_orbit_selection/_index|the guarded orbit theorem]] proves.

## Complete large-source test

On the [retained original word](evidence/assets/near_critical_word.json),
all 49292 coordinate-shift tests have sigma(a-epsilon)>1. The smallest
is approximately 299.360164717, at q_164+1. A fixed shift by itself
therefore fails on this source.

Searching the channel orbits instead, the first centered band visit
over all channels occurs at depth 137, uniquely at q_164+1. Its
factorization has b=4,s=1,r=24. The exact parameter is

    t=363411185615911404258314700367620732126729443048325749425260211.

The form F=24+t(q_164+1) has v_2=3, v_3=138 and norm approximately
0.9375844561522831. Its raw vector has mass 6t+120, height 3(t+24),
support three and coefficient sum -24. The source-local compiler gives
the support-five, 345-bit-mass literal vector in
[[theory/models_computation/L9663_source_local_smooth_division/_index|the division theorem]].
The original numerator and D are evaluated exactly throughout.

The first-visit calculation has two author implementations. In the
filtered one, M=2|H| is at least 2D. For j>=1, a representative
3^j h=D+kM must have k nonzero, since 3 does not divide D. Hence
|h|>=(M-D)/3^j. A channel can be deferred while 3^j D<=M-D.
The other implementation applies every division step to every channel
at all depths zero through 137, with no height filter. They agree:
no visit at zero through 136 and exactly one at 137. This is the
first centered band visit, not a minimum-cost assertion.

An initial channel at q_160+1 visits the band at depth 418. Its form
has v_2=3,v_3=419 and norm approximately 0.19102212305. The local
compiler has backward weight 818, forward length six and weight seven,
with endpoint rotations 15342,160,166. Its even literal vector has
support four, mass of 818 bits and image approximately 0.80897787695.
Both literal vectors are regenerated before their evaluation against
a separate exact forward-composition reconstruction of the source.

## Fixed short source and compressed shadow

The [41-letter source](../evidence/assets/local_word.json) has a
successful q_0+1 channel at depth three, with raw mass 25 and norm
approximately 0.373703. This is a growing-family test on the same
source that defeats all pair tests and every block-local bounded
triple test.

For the compressed source e=(1,2)^n with its final exponent increased
by t, use n=2119641,t=360180, K=2n,A=3n+t and the full
D=2^A-3^K. Direct affine composition gives

    q_0+1=5*2^(3n-2)*(2^t-1)/D.

Here s=v_3(2^t-1)=4, b=3n-2 and H=5(2^t-1)/3^s. The exact
inequality D>20(2^t-1)>H is checked with the full integers. Therefore
the centered residue h_0 of D modulo 2H is odd and nonzero and
satisfies |h_0|<=H<D. This supplies a channel success at depth zero,
with parameter (h_0-D)/(2H), without expanding millions of rotations.
D has 6719087 bits; the raw bound 5r+6|t_parameter| has 6358929 bits.
This test proves a certificate, not that its cost beats other available
compilers on the shadow.

## Controls and finite scope

The four complete native words are (1,2) and (1,1,1,2,1,1,4) for
3x-1, and (1,1,5) and (1,3,3) for 5x+1. Native quotients are
((p-2)x+c)/2^k, and normalization uses the native {2,p} norm.
Every tested native channel is exhausted up to the symmetry h -> -h;
none has norm below one. Terminal repetitions of (2) of lengths
one, two, three and five give the same negative result. Their
pair-sum tests retain zero collisions but no nonzero even literal
gap below two.

The calibrations (1,2,2), (1,1,3), dilute one-block sources and small
compressed shadows supply successful rational tests. There are 420
exact local-division tests, including native controls, wraparound
windows and zero-length windows. Finite orbit tests compare their
computed complete minima with explicit affine values. The finite
K-horizon census is described on the [sketch page](_index.md). Its
successes are tests of the open supplier, not a proof of it.

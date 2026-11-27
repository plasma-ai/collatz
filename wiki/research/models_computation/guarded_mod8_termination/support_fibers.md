---
name: research/models_computation/guarded_mod8_termination/support_fibers
desc: "Arithmetic support resonances, exact carry intervals, and the limits of shallow-component elimination."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:40Z
---

# research/models_computation/guarded_mod8_termination/support_fibers

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

The [[theory/models_computation/guarded_mod8/L1214_deep_heavy_support_obstruction/_index|residue-mask counterexamples]] refute unqualified deep-support relevance.

### Concrete repair of the fixed-fiber problem

For k>=0 use the cyclically 111-free block

    sigma_(K,k) = (110)^K 0^k.

Its affine map has multiplier 9^K/2^(3K+k) and numerator offset
b=5(9^K-8^K). Choose K large enough that it expands and 2K>=v.
Its negative rational fixed point p then satisfies

    p = -5/2^k modulo 3^v.

As k runs through 0,...,2*3^(v-1)-1 these cover all units modulo 3^v,
since 2 generates those units. Taking K=max(v,6k+2) suffices for
expansion, since 9^6>2*8^6. Thus no fixed finite 3-adic unit mask is inaccessible to
every guarded expanding family. The exact first test at v=1,2,3
passes and retains the complete residue tables.

This repairs that arithmetic restriction, not the general support
theorem refuted by L1214 or its unit-compatible repair. A finite quotient must be studied together with the selected
affine family, heavy entry, heavy exit, and eventual repetition class.
Arbitrary finite support need not reduce to a value-modulo-3^v tracker.

## Free-tail and persistence lemmas: exact standings

### The carry identity: PROVED

Let Q=A^L, d=A^(L-j), C=d c_j+r with 0<=r<d, and let an ell-bit
input of value v take common carry C to C'. Write C'=d k+u,
0<=u<d. With B=2^ell, the endpoint output o is

    C' = floor((C+Qv)/B),
    o = c_j + A^j v - k B,
    u B-r <= d o < (u+1)B-r.

The admissible inputs form an integer interval and the outputs an
arithmetic progression of step A^j. This proves the correct interval
description, including its finite endpoint correction.

### The centered-interval shortcut is false; a prescribed-word repair

At a heavy carry C'=floor(Q(c+theta)/A^j), let
eta={A^(L-j) theta} and delta=A^(-(L-j)). The normalized limiting
output interval is

    [theta-eta*delta, theta+(1-eta)*delta),

not the interval using theta in place of eta. For A=9,L=2,j=1,
theta=1/3,c=1,C'=12 it is [1/3,4/9); the erroneous centered formula gives [8/27,11/27).
The seven-bit theta-prefix cylinder is [21/64,43/128); it is not
contained in the actual interval. The assertion that every extension
of that prefix fits is false.

The boundary case matters for exit routing: when eta=0, a word whose
first deviation from theta^infinity is downward cannot follow that
carry, no matter how much continuation is inserted. Mere positive
measure of words sharing theta's first N digits is insufficient.

Put f=(c+theta)/A^j, with theta in [0,1] and the binary expansion
specified by the desired heavy word. A useful repair is available for
a prescribed exit word. If Q f is
nonintegral, theta has room on both sides, bounded below by a fixed
multiple of delta determined by theta's denominator. Prepend enough
whole heavy periods to the chosen exit word; the cylinder fits, with
a positive relative share independent of L. If Q f is integral, both
Q f and Q f-1 are fixed carries for a whole input period. They put
theta on opposite sides of the interval. Select the side on which
the exit word departs from theta. After reaching a persistent SCC,
one may extend the finite routing word to make a definite departure.
The all-zero and all-one periods use their available one-sided interval.

For the explicit example, f=4/27, the period length is 18 and input
v=38836 fixes both carries 11 and 12. Both output `(01)^9` at the
heavy endpoint; their tail intervals lie below and above theta,
respectively. The finite check verifies these identities.

To see the uniform share, for a fixed rational theta choose the number
N of continuation digits to be a multiple of its period and within
one period of log_2(1/delta)+C. The chosen departure cylinder has
length a fixed multiple of 2^(-N), hence a fixed positive multiple of
delta. Take ell large enough that the lattice and O(2^(-ell)) endpoint
errors are smaller than its interior margin. This repairs a single
known exit route. It does not select a route from a state correlated
with the free word, the obstruction of the unit-fiber counterexample of L1214.

For arbitrary carries, even the common-prefix-length heuristic needs
qualification: an interval centered across 1/2 can have no common first
bit although delta is arbitrarily small. Work with intervals and
chosen interior cylinders, not a universal bounded-fuzz assertion.

### FT.2/FT.3: marginal form PROVED; routing use FALSE

Since A^j is odd, for v ranging over 2^m consecutive integers the low
m output bits are exactly uniform. After restricting v to a residue
modulo 3, write v=r+3z; 3A^j remains odd, so the same statement holds
for z ranging over 2^m consecutive integers. A large enough admissible
input interval contains such complete blocks. A word higher in the
output can be placed using a lower adjuster long enough to cover the
relevant odd modulus, or a bottom word using an upper adjuster.

Exact uniformity at an arbitrary higher position needs the corresponding
power-of-two period in the input parameter, not an unspecified interval
length independent of the position. Restricting an output prefix can
also change the admissible interval. Those details can be dealt with
by choosing whole blocks and interior cylinders.

These are marginal arithmetic statements. For example, the sixteen
outputs 9v, 0<=v<16, have perfectly uniform low four bits and are ALL
0 modulo 3. No choice among them makes a mod-3 reader accept residue
1. Thus these statements do not prove the conditional routing step.

### PS and AV: PROVED, with no independence upgrade

For an unkillable restricted support semigroup its minimal ideal has
no zero matrix. It is completely simple (a singleton absorbing
nonzero element causes no exception). Right multiplication of a
minimal-ideal element m by any word stays in its minimal right ideal,
so m and m B(u) are R-related. R-related Boolean matrices have the
same nonempty rows, because each factors on the right through the
other. Therefore a nonempty row after m persists through every u.
This is exactly PS; it says nothing about which state is occupied.

AV is linearity of expectation. It remains true with arbitrary
dependence between acceptance events. Its application requires actual
positive marginal probabilities, which the unit-fiber counterexample of L1214 disproves for the
proposed general construction.

### Shallow components and competing contributions

A simple shallow example has Y(n)=n on powers of two and zero
otherwise, and U(n)=1_[n is not a power of two]. The pair is
lexicographically weak for n>=2.
Powers of two stay powers of two under halving; entering that set costs
the sole upper drop. Its heavy component has no wall relevance, so
this is not a counterexample to a unit-relevant deep theorem.

Killing applies componentwise. Consider accepted paths through a
specified state h that stay in killed SCCs throughout. With at most d
component transitions a path cannot cross d+1 copies of a common
killing block: some copy lies wholly in one killed component. These
paths therefore contribute zero on such numerals. A shallow-component
argument must verify this path restriction on the actual numeral
family; graph terminology alone is not an accepted-support condition.
It does not follow that all of Y is non-heavy if another deep heavy
component can contribute. A direct sum with Z_int already shows why.

For Y_top alone the Kronecker argument is a proof: select increasingly
long leading zero runs of 9^B t along an irrational rotation, and
realize any finite selected list in a long positive 110 wall. The
suffix cost is absent. The corresponding assertion for a general Y
needs control of ALL other accepted paths, not just bounded weight
on the selected path through the top window.

The [[theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction/_index|specified S3 heavy theorem]] supplies conditional routing with fixed incoming and outgoing carries; it does not assume the marginal-to-conditional inference rejected here.

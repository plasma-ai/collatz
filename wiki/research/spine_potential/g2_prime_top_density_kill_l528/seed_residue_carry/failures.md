---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/failures
title: Exact failures and repairs of the carry selectors
desc: Local drift, raw repetition, positive dual filters and positive rational continuation each fail at a specific input; the general height and source-zero separation problem remains open.
tags: []
sources: []
created: 2026-10-27T08:58:52Z
updated: 2026-10-27T08:58:52Z
---

# Exact failures and repairs of the carry selectors

***

These failures qualify the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|same-source carry sketch]].
They do not refute L528 or all carry constructions.

## Finite drift cannot force a new bit

The proposed positive drift of Theta on a growing shallow return is
false: after a positive source stabilizes, Theta is nonincreasing on
**every** return. For source 27, the pd anchors at binary times 27 and
37 give a growing return of length ten after stabilization. Complete
histories, including the eventual 10 tail, certify these pd tests. They
do not represent a divergent counterexample. A bound on the whole future
height from even one anchor would exclude divergence by itself, but such
an amortized bound is unproved here and is not a supplied weaker lemma.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/carry_laws|normalized carry laws]]
also distinguish unbounded unnormalized height from Theta and distinguish
an all-time limsup from an anchored limit. The same source must be
retained throughout any replacement argument.

## Repetition is a consumer, not a general supplier

For a word with affine map `(A x+B)/q`, q=2^ell, put
`F_w(x)=(A-q)x+B`. Then
`F_w(T^ell(x))=(A/q)F_w(x)`. After r repetitions,
`F_w(x)` belongs to `2^(r ell) Z_2`. Pulling back from a cut t gives

$$
L_w(n)=(A-q)A_0n+(A-q)B_0+B2^t
\in2^{t+r\ell}\mathbb Z_2.
$$

For the main map, A>q and n positive make this form positive. Its
precision still has to exceed its full primitive height. Formal H2
does not supply unbounded raw repetition scores:
[[theory/g2_divergence/L1018_bounded_repetition_formal_h2/_index|L1018 gives a bounded-repetition formal H2 construction]].
That obstruction does not address compression of changing return
constants or the retained source's height. Full-band compression gives
[[theory/g2_divergence/L4700_square_band_seed_irrationality/_index|the square-band irrationality theorem]],
and variable blocks give the general identity with a remaining selection gap.

There is a useful stronger height bound for the specialization in which
the middle order is constant within each square band. In the notation of
L4700, the repeated full-stage form has positive coefficients and
precision `M=t+(2m+1)ell`. Its height H satisfies

$$H=(A-q)A_0(1+S_t+c/P_t)<2^8 A A_0,\qquad c=B/(A-q).$$

Indeed `c<=4O/3`, `S_t<=296/3`, and, for m>=1,
`c/P_t<83`, using `(4/3)^(m^2)>=m`. Hence

$$M-\log_2H>\frac{23}{2}m^2+\frac{777}{5}m-\frac{98}{5}
\ge11m^2+155m-20.$$

Here one uses `ell>=9D+6`, `log_2A<(8/5)O` and
`log_2P_t<(13/2)m^2`. Primitive normalization cannot decrease this
surplus, since its change is `log_2(g)-v_2(g)>=0`. This gives a direct
positive-source exclusion without the ternary selector when an entire
band repeats one word. Arbitrary swaps destroy that literal repetition;
L4700 compresses their additive choice sequence instead. The same-word
five-map prefix has an additional cost of order m^3, so this bound does
not transfer to five.

## Radius balance and a prescribed diagonal shape

For `G(z)=sum v_t z^t/3^(o_(t+1))`, the product of the real and
finite-prime coefficient radii is at most one. Equality does not force
rationality. As an explicit example, take depths
`d_j=2+(popcount(j) mod 2)`. The resulting H2 tape has density 5/7,
exponentially growing multiplier and radius product one, but G is not
rational. To see this, put `h_t=3^(-o_t)`; its adjacent ratios are 1
or 1/3. A linear recurrence for h would give finitely many normalized
recurrence states, since each ratio across a fixed finite number of
steps has finitely many possibilities. The recurrence makes the
normalized state transition deterministic, forcing eventual periodicity
of the adjacent ratios. That contradicts the Thue--Morse depth word.
Finally `v_t/3^(o_(t+1))=(h_t-h_(t+1))/2`, so rationality of G and
of the h series are equivalent. This is not an assertion about the
ordinary realization of the tape's source.

The prescribed binary-time Padé shape `deg Q<=N`, `deg P<N`,
`QG-P=O(z^(2N))` gives exact source forms after denominator clearing
and complete scalar content. Its N=32 tests have negative guaranteed
surplus on the two L4901 fixtures, canonical L4902, a specified
exploratory depth-two/three word, source 27, and finite quinary source 7.
Each tested kernel is one-dimensional with a primitive generator. Thus
saturation cannot repair **that generator**; an eventual or selected-index
bound and other degree ratios remain open. The variable construction uses
`p=floor(3r/5)` and a full integer kernel. A negative result for a
convenient unsaturated rational-basis sublattice is not a lower bound
for that full kernel.

## A modular selector and two exact counterexamples

For a common-slope macro band use the notation of L4700, and let
`d=(A-q)/gcd(A-q,B)`. If

$$0<|Q(1)|<d,$$

the local form cannot vanish at an integer x. A zero would imply
`d | Q_h`; reduction modulo A-q gives `Q_h=A^p Q(1)` modulo d,
and A is coprime to d. This supplies a selector when its hypothesis
holds, but says nothing when Q(1)=0.

For these stages the denominator is large:
`d>=2^D/(1+4O/3)`. Write the negative periodic point as -u/d in lowest
terms. Its first D bits are odd, so `2^D | d-u`. It is not -1 because
the word contains a zero. The bound `u/d=B/(A-q)<=4O/3` therefore
gives `2^D<=|d-u|<=(1+4O/3)d`. Thus polynomial-height Q with
nonzero Q(1) suffices for large D. The missing nonzero-Q(1) selection
does not follow from the pigeonhole lemma; periodic choices can force
Q(1)=0 for every kernel vector.

A proposed universal repair was that Q(1)=0 throughout the kernel
would always admit a nonnegative dual filter. This is false. Let the
period-30 word have support

```text
{0,1,2,3,4,7,8,9,10,11}.
```

Use r=63, p=37 and the 25 by 38 matrix
`R_(k,j)=epsilon_(k-j)`, with k=38,...,62 and j=0,...,37.
Its rank is 25. The unique solution to `R^T y=1` is the coefficient
vector of

$$Y(z)=(1+z^{10}+z^{20})(1-z+z^2-z^3+z^4),$$

which has negative coefficients. Thus Q(1)=0 on the kernel, yet no
nonnegative dual exists. The signed Y is positive on (0,1), since
its final factor is `(1+z^5)/(1+z)`. This explains why a signed
real-positivity repair can handle this example without proving a universal
positive-continuation theorem.

That universal theorem also fails. At r=11 and p=6 take

```text
(epsilon_0,...,epsilon_10)=(0,0,0,1,0,0,0,1,1,1,1).
```

The four constraint rows have rank four. The entire kernel consists of
the degree-at-most-two polynomial multiples of

$$P=z^3(1-z),\qquad Q=1-z-z^4.$$

These three independent multiples satisfy all constraints, proving the
description by dimension. At alpha=3/4 their common quotient is -27/17.
The continuation first leaves the binary alphabet at coefficient 11,
where it is 2. This refutes positive rational continuation from finite
binary agreement. Since Q(1)=-1, it does not by itself refute the
narrower Q(1)=0 case, nor exhibit a positive integer root of a carry
form. Both witnesses are reconstructed in the exact evidence.

L4700 resolves its own nonvanishing step using a backward ternary
valuation instead of either positivity assertion. For general H2 the
replacement remains
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/variable_forms|separation from the actual-source zero module]].
Its identities and finite tests are established; the cofinal small-vector
bound is unknown. Complete positive controls demonstrate why this
nonvanishing condition cannot be omitted.

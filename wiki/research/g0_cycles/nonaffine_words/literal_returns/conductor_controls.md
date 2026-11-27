---
name: research/g0_cycles/nonaffine_words/literal_returns/conductor_controls
desc: "The nonconstant denominator-13 minimum, convolution guard failures, exact seam scope and finite-cap correction."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/nonaffine_words/literal_returns/conductor_controls

***

The word (1,2,1,2,2) has the literal unit-forcing cycle

    (319,485,367,557,421)/13.

It is least among nonconstant cycles of exact denominator 13. It is not
least among all cycles of that denominator, nor among all nontrivial
normalized cycles with only ordinary fixed 1 excluded: word (4) fixes 1/13.

There is an exact local-coefficient descent to that fixed point:

    H(x)=2x-49,  H(319/13)=1/13,  x=(H(x)+49)/2.
    1-13H(x)=-2(13x-319).

Thus a blanket class-minimum obstruction based on this five-cycle is false
when constant rational targets are allowed. Under native forcing 13 this
map is H_native(x)=2x-637 and selects fixed 1; it fails the explicitly
nonconstant native-target filter. For ordinary forcing 1 the only positive
integer constant cycle is 1, so the ordinary nontriviality obligation is
unchanged. The same-count obstruction below remains valid.

The minimum's exact justification needs no seed census. A positive phase of
exact denominator 13 is at least 1/13, so the product of the literal rows
gives A<=4K. The order of 2 modulo 13 is 12 and 3=2^4 modulo 13; thus
A=4K modulo 12. For K<=5 the positive-determinant possibilities are

    (1,4), (2,8), (3,12), (4,16), (5,8), (5,20).

Equality A=4K forces every factor 3+1/x to be 16, hence all phases are 1/13.
The seven necklaces at (5,8) have maxima

    (557,653,665,761,797,905,1121)/13.

The first is the displayed word. This proves the nonconstant minimum with
the constant exception visible.

## Exact convolution control

**Proved rejection at the declared scope, not a failure of the conditional
consumer.** For the denominator-13 five-cycle the next nonrotation
same-count maximum is 96/13 above M. A positive convolution has

    y_sigma(j)=sum_t omega_(j,t) x_(j-t)+E_j.

At span R its upward correction is at most

    B_odd(R)=sum_(ell=1)^(R-1) (3/2)^ell/3.

For R<=6 this is at most 211/32<96/13. No nonrotation positive convolution
can therefore satisfy its forward equations in this range, even before
checking coefficient denominators or the rank guard. This includes spans three and four.

For the dual shortcut construction the source maximum is 842/13, the next
target maximum is 986/13, and the upward correction is bounded by

    B_dual(R)=sum_(ell=1)^(R-1) (3/2)^ell/4.

For R<=7 this is at most 1995/256<144/13, so the dual forward equations also
have no nonrotation positive solution in this range.

There is a stronger all-span statement about the guards on this one source.
Its odd phases have minimum separation 48/13>2, so
x_(r)+2r<=M for decreasing rank r. At a target maximum,

    E-delta_ordered
      =M'-sum_t omega_t (x_(j-t)+2 rank(x_(j-t)))
      >=M'-M>=96/13>2.

The sorted guard is no smaller. For the eight shortcut phases,
x_(r)+floor(3r/2)<=842/13 also holds directly. Hence the dual ordered guard
at a nonrotation target maximum is at least 144/13>1, at every carry span.

There is therefore no failed source-spacing inequality to identify in this
example: that inequality actually holds. The missing object is a jointly
admitted target. Increasing only the carry span cannot produce a guarded
same-count output on this control. This does not prohibit a different
ordinary-only supplier.

The other prescribed controls give the same precise separation:

| Source, in unit normalization where appropriate | Exact rejection |
| --- | --- |
| Forcing-five least nonconstant word (1,2,2) | The other (3,5) necklace has maximum gap 12/5. B_odd(4)=19/8<12/5 excludes odd spans through four. B_dual(4)=57/32<18/5 excludes dual spans through four. |
| Native 3x-1 through 5 | There is only one necklace at (K,A)=(2,3), so there is no nonrotation same-count target at any span. |
| Negative unit reflection | The same necklace fact applies; the positive-unit spacing proof is not copied to the negative domain. |

As a positive check of the actual mechanism, the held p=186793 certificate
was reconstructed, not merely cited. Source (1^12,2,3,7), target
(1,2,1,2,2)^3 and carries

    (0,2,0,2,0,2,0,0,3,0,2,1,0,2,1)

give strictly positive coefficients with denominators coprime to the full
D=2428309. Every forward, inverse and literal target row passes. The modular
multiplier is 7*186793, the reduced denominator drops to 13, and actual
primitive period drops from 15 to 5. Both retained guards pass. This remains
a rational control, and does not supply an ordinary source.

The failure lies in joint target availability, not in the source-spacing
inequality. A supplier must use more than this size or spacing information.

## Residual-factor seam

Consider the specific fallback ansatz, with R=Z[1/6],

    C_v-D'*(lambda*x+beta)=q*(D*x-C_w),
    lambda,beta,q in R.

**Proved conditional restriction.** If gcd(D,D')=1, comparing x coefficients
gives -D' lambda=qD. Since D' is prime to 6, reduction modulo D' is legal
in R and forces q=0 modulo D'. The constant coefficient then forces
C_v=0 modulo D'. Thus this pure residual-multiple ansatz needs the full
target cancellation already; it does not obtain it from a newly chosen
nonintegral target.

An exact instance uses D=13, C_w=319. Target (3), with D'=5 and C_v=1,
cannot have this identity with localized coefficients. Target (4), with
D'=13, does have the identity displayed above. The latter bypasses the
coprime premise and closes literally, but gives a constant target.

Adding a nonzero localized remainder does not close the seam at X; its
value must also be proved zero. State-dependent residue tests or nonlinear
vanishing terms are outside the pure polynomial ansatz. No universal
barrier against those operations is inferred.

**Failure point:** source residual zero, without a construction that also
controls the remaining target residual, is insufficient. The clean-target
variant reduces to the open target-word cancellation. The general
source-conditioned seam supplier stays open.



## Finite rejection does not imply divergence

A cap rejection states only that a particular finite rule rejects the seed.
Ordinary seed 27 exceeds odd value 100 but reaches 1 after 41 odd steps,
with odd maximum 3077. Thus bounded tests of the 5x+1 controls do not establish
divergence. A deterministic bounded integer trajectory is eventually periodic;
that fact does not prove that every proposed source-derived seed must reach a
useful lower cycle or that all native-iteration selection is impossible.

The positive-convolution comparison uses
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|the exact crossing and ordinary spacing guard]],
while the reversed-clock comparison uses
[[theory/g0_cycles/L2795_dual_clock_spacing_descent/_index|the shortcut spacing guard]]. The full prime witness
is checked in the same evidence entry point, with its actual primitive root.
The half-mean obstruction and its tested multiplier-power repair are given in
[[research/g0_cycles/nonaffine_words/literal_returns/weighted_means|the weighted return analysis]].

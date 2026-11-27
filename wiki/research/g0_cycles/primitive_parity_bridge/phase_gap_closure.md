---
name: research/g0_cycles/primitive_parity_bridge/phase_gap_closure
desc: "Literal phase-gap reconstruction, its successful controls, full-conductor obstruction and unresolved integer closing lemma."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/primitive_parity_bridge/phase_gap_closure

***

For a positive ordinary source C with primitive odd period K and maximum
M, form seeds oddpart(abs(x_i-x_j)) and oddpart(abs(2*x_i-x_j)),
i!=j. Discard zero and seeds at least M. Every remaining seed is a
positive odd integer. Iterate the actual odd map, retaining every exact
valuation, and admit a nontrivial first-return cycle only if its primitive
period is below K, or it has the same K and remains in the omitted-parity
class with a strictly smaller maximum. A transient may be allowed if all
its states remain positive and below M. Fixed points are rejected.

The finite tests use K steps with no transient, or at most 2K total steps
including a transient. For an intermediate same-period reduction they
retain the same A, a stronger guard than remaining in the omitted class.
They are constructions and finite tests, not a uniform closing theorem.

## Conditional consumer and ordinary controls

If every globally least omitted ordinary source admits one of these
outputs, the parity bridge follows. A smaller primitive period contradicts
leastness. Otherwise repeated same-period reductions give a strictly
decreasing sequence of positive integer maxima, impossible. Equivalently,
choose the least maximum among globally least sources in the omitted
class. This argument uses actual integer discreteness and preserves the
original K throughout. It does not classify the supplier as a strictly
weaker problem.

The ordinary control descents are literal:

- For 3x-1 through 17, (37-17)/4=5 gives the cycle (5,7), reducing
  primitive period seven to two. The least control (5,7) yields no
  admitted output; its fixed-point possibilities are rejected.
- For 5x+1 through 13, abs(2*33-83)=17 gives (17,43,27), still with
  counts (3,7) but maximum 43 below 83. Then oddpart(43-27)=1 gives
  (1,3), of primitive period two. The least control (1,3) gives no output.
- Negation gives the corresponding negative 3x+1 control behavior.
- On the rational period-seventeen source of
  [[theory/g0_cycles/L2384_conjugated_quadratic_reconstruction/_index|the conjugated reconstruction]],
  the seed rule finds both smaller cycles (19,31,49)/5 and
  (23,37,29)/5. No ordinary source is inferred from that example.

All source rotations give the same seed set. The rule genuinely uses one
ordinary source when asserting that its seeds and their iterates are
integers. That fact alone does not force a return, preserve the size bound,
or exclude the trivial basin.

## The full forcing defect

The small seed set is not invariant: for (13,33,83) it is
{5,7,17,25,35,53,57}, but the successful seed 17 maps to 43 outside it.
A finite-set pigeonhole proof therefore fails even on a successful
ordinary control.

An exact enlarged state is y_n=u_n*x_(i+n)+v_n*x_(j+n)+c_n. If f_n is
the actual valuation of m*y_n+b, then

```text
u_(n+1)=u_n*2^(e_(i+n)-f_n),
v_(n+1)=v_n*2^(e_(j+n)-f_n),
c_(n+1)=(m*c_n+b*(1-u_n-v_n))/2^f_n.
```

Substitution into the two source rows proves this identity, with the
additive forcing retained. It does not give bounded coefficient data.
If the seed already lies on a target with counts (k,a), put L=lcm(K,k)
and eta=2^((L/K)*A-(L/k)*a). For c_0=0 the exact joint returns are

```text
(u_(rL),v_(rL),c_(rL))
  =(eta^r*u_0,eta^r*v_0,(1-eta^r)*y_0).
```

This follows by multiplying the first two recurrences and then evaluating
the returned y_0. For 3x-1 through 17, the successful seed (37-17)/4
has eta=2 and triples (1/2,-1/2,-5), (1,-1,-15), (2,-2,-35).
For 5x+1 through 17, the successful seed (43-27)/16 has eta=1/2;
its triples have denominators 32,64,128 while the constant terms are
1/2,3/4,7/8. Bounded values do not imply bounded coefficients or bounded
denominators. Periodic nonzero unrenormalized coefficients would require
matching slopes; a different reanchoring operation is outside this statement.

Quotienting triples by their equal evaluation returns exactly the actual
map on y. If it were bounded and integral, that state set would be finite,
but its cardinality is controlled by the value bound rather than K, and it
includes fixed-point basins. Neither boundedness nor a nontrivial return
below the original period follows from this quotient.

## Transients and the conductor obstruction

For (1^12,2,3,7), denominator q0=2428309, the 2K transient test gives
three targets with the same counts (15,24) and maxima
205971893/q0, 219603221/q0 and 1376838233/q0, each below the source
maximum 2188171493/q0. Repeating this exact test yields a complete
14-vertex graph with 13 edges, eight sinks and maximum depth four.
All vertices still have counts (15,24) and denominator q0. The graph
closes within its finite declared cap, but a sink means only that the
specified 2K test finds no output.

[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|The full-conductor theorem]]
removes the time-horizon limitation: every bounded dyadic two-phase seed
retains p=186793, while any positive cycle whose denominator divides q0
and retains p has period at least 15. Cancelling p would require a
relative dyadic exponent at least 3109; the real size bound permits less
than 33. Arbitrary transients and any number of permitted same-period
maximum reductions cannot repair this witness. The same-period exponent
sum is automatically 24, even without that explicit guard.

This is rational-source scope. It does not refute the ordinary-only seed
supplier. The next support-size repair x_i+x_j-x_k gives 1412 seeds on
the original long source, all retaining p. Its 2K test gives 24 distinct
same-period targets and none shorter. This finite negative test does not
exclude a ternary cancellation on a later different cycle. No identity
forces such a cancellation or its literal closing property.

## Why order and alternate decoding do not close the construction

Opposite return-defect signs across valuation branches do not give an
integer zero: T(3)-3=2 and T(5)-5=-4 for ordinary 3x+1, with no odd
fixed point in [3,5]. Within a fixed exponent word of total a, actual
odd starts lie in one residue class modulo 2^(a+1). Their return defects
change by -2D per step on that lattice, D=2^a-3^k. For (1,1,3), starts
55+64n have defects -8-10n, always 2 modulo 10. The missing root is
the rational 19/5.

Continuous interpolation also changes the map. Interpolate the 5x+1
cycle 13->33->83->13 on [13,33] and [33,83]. The two slopes are 5/2
and -7/5, and it has the exact period-two orbit 257/9 <-> 647/9.
Actual iteration sends the second value to 811/9. Thus the shorter
interpolated return preserves neither the full rows nor integrality.

For the fine clock of (1,1,3), write pi=sqrt(6), theta=8-3*pi and
S_0=(49+19*pi)/5. Its forcing numerator is B_0=10+pi. Keeping B
fixed and replacing theta by its conjugate gives
S'_0=(31-11*pi)/5. This is not conjugation of S_0. Applying the same
replacement to all phases and decoding with the original scalings gives
fine states (-11,2,1,62,31,8,4,-22)/5. Their M,D,M,D,M,D,D,D row
defects are (7,0,59/5,0,-17,0,-48/5,0). The candidate fails both
unit signed M forcing and a zero-forcing D row. Simply negating one half
strand instead introduces negative multipliers at its seams. Neither
operation is a mixed 3x+1/3x-1 orbit with the original positive multipliers.

An explicit word desubstitution has a different failure. Encode exponent
e by 1 followed by e-1 zeros. When ones dominate, invert 0->10,1->1;
when zeros dominate, invert 1->01,0->0, up to cyclic rotation. The
inverse requires no adjacent minority letters. The minus control through
5 has word 110 and inverse 10, which reconstructs the fixed point -1
of 3x-1: integral, but the wrong sign and period one. The control through
17 and all three positive multiplier-five controls are outside this first
inverse's domain. Replacing them by balanced mechanical words with the
same totals loses integrality: the multiplier-five examples give (9,13)/7
at counts (2,5), and (61,77,97)/3 at (3,7); the minus control at (7,11)
gives denominator 139. These failures apply to the specified inverse and
projection, not every non-affine word substitution.

## Remaining obligation

The ordinary-only closing lemma is open: some source-derived integral seed
must have a bounded nontrivial literal return with smaller primitive period,
or an omitted-parity maximum reduction. The tested repairs give no mechanism
forcing this from positive 3x+1 integrality and leastness. The coprime case
still needs a supplier or direct exclusion; variable trace mass and the
full-source normalizer implication remain open as described in the
[[research/g0_cycles/primitive_parity_bridge/selection_limits|selection analysis]].

A new attempt would need an explicit reanchoring, conductor-changing
relation or word map that preserves actual integer rows and controls the
original period. This identifies the missing mathematics; it is not a
claim that such an operation exists or that every operation is impossible.
The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]]
retains the finite tests above with their stated scope.

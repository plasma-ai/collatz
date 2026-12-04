---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/binary_scope_and_repetition
title: "Original binary scope, repetition and fractional-part limits"
desc: "The necessary binary instance retains its conductor; repetition has a complete source price, while alternating defects do not strengthen the formal-tail window."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:40:00Z
---

# Original binary scope, repetition and fractional-part limits

***

## The original arithmetic class

Put p=243, q=128, D=p-q=115 and

    F(qa+s)=pa+s,  s in {0,1}.

The full binary integer exclusion Z_bin says that no ordinary y0>=2 has an
infinite F-orbit. The original Collatz subproblem GE_bin adds

    y0 = 107 mod 115,
    z0=(36 y0-172)/115,  x0=z0-1.

L4396 and L4579 retain this extra conductor. In particular the justified
implications are

    L528 => GE_bin,
    Z_bin => GE_bin.

**L528 => all-class Z_bin is not proved.**
It cannot be obtained by the displayed conjugacy without a new integrality
argument. The legal one-step source y0=128 maps to 243, but its proposed
original x0 is 4321/115, not an integer. This is a counterexample to the
unqualified integer-conjugacy assertion, not an infinite binary counterexample
and not a disproof of the unknown implication between the two exclusions.

Furthermore y_(n+1)=y_n modulo 115, because p=q modulo 115 and q is a unit
there. Advancing an arbitrary binary source does not repair its conductor.
Clearing that denominator instead gives the different affine system with
constant 115; it does not give an original 3x+1 integer orbit. The
whole-domain affine-commutant result likewise supplies no positive descent
between conductor classes.

**Standing:** GE_bin is a necessary instance at its exact original arithmetic
scope. All-class Z_bin is a stronger sufficient target for that instance. No
strict weakening or reverse implication is claimed. The general-H2 extraction
X is still an additional gap for a binary-only proof of L528.

## A complete repetition consumer

[[theory/g2_divergence/L4586_binary_repetition_primitive_consumer/_index|The repetition theorem]] gives
128^L<=b y0-a<=y0*243^(m+r) for a prefix agreeing L digits with
u v^infinity, |u|=m and |v|=r, and a/b the reduced eventually periodic
value. The original pair is (115b,172b-36a); its gcd is odd and its
positive evaluation has precision at least 7L+2. All coefficients and the
source are retained.

This rules out prefix-repetition ratios above log_128(243) on a fixed
integer path, but it does not force such repetition. The square experiment
has only 2^(m+r) prefix/period choices, not 2^L freely chosen words, so its
numerical slacks do not prove minimum-survivor growth. Repetition remains
an open supplier after its occurrence, source, and full coefficient price.

## The fractional-part comparison

The source comparison is Flatto, Lagarias and Pollington, On the range of fractional parts {xi(p/q)^n}, Acta Arithmetica 70
(1995), 125--147, Theorem 1.4 and Section 3. [[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|The held source]] concerns ordinary fractional-part spread. The account below
identifies the obstruction to applying that mechanism; no external exclusion
theorem is imported as a premise for L528.

Theorem 1.4 concerns the **ordinary** spread of fractional parts. Its proof
does not merely bound the range of an integer defect. At an ordinary interval
of length 1/p, its scaled fractional coordinate stays in [0,q/p). On that
interval the map

    f(x)=frac((p/q)x+alpha)

is a bijection onto [0,1). Its two inverse pieces have slope q/p. If the
forward orbit of zero leaves [0,q/p), successive inverse images of the hole
attach at their boundaries; their complement has finitely many components
and zero measure, hence is finite. The finite surviving symbolic dynamics
is eventually periodic. Matching it to an ordinary integer itinerary would
force two different growing integer parts to have the same entire residue
itinerary, which is impossible: agreement through j steps determines the
starting integer modulo q^j. Equivalently the repeated affine recurrence,
with denominators q^(rj), forces its fixed rational periodic value.

The parameter cylinders on which the itinerary of zero is fixed have slopes
1+beta+...+beta^n, beta=p/q, and their mesh tends to zero. A newly appearing
discontinuity puts an iterate arbitrarily close to one. Thus the parameters
where zero leaves the restricted interval are dense. This gives emptiness
for a dense family of ordinary intervals of length 1/p, and hence the stated
ordinary spread bound. The critical geometric input is the unique inverse
on an interval of length 1/beta, not a putative equality case involving
nonalternating defects.

For a binary integer orbit put y_n=q u_n+s_n and let

    eps_n=xi (p/q)^n-u_n
         =[s_n-(1-r)sum_(j>=1)s_(n+j)r^(j-1)]/p,
    r=q/p.

The proposed window is [-1/p,1/p] in **nearest-integer errors**. In ordinary
fractional parts it is the union [0,1/p] and [1-1/p,1), not a single ordinary
interval of length 2/p. Moreover both binary symbols occur infinitely often
on any positive growing integral path: an eventually constant tail forces
the corresponding state to be 0 or 1. The error is strictly positive for
s_n=1 and strictly negative for s_n=0. Therefore such a hypothetical path
would automatically satisfy

    limsup frac(xi lambda^n)-liminf frac(xi lambda^n)
        >=1-2/p=241/243.

FLP's ordinary spread bound is already satisfied with a large margin. A
rotation of the interval is not a permitted change of the pure multiplicative
orbit without a further argument. Even the naive scaled width would be
2q/p=256/243>1, outside the decoupling coordinate in Proposition 2.1.

**Standing:** the proposed transfer of FLP is false as an application of its
stated interval hypothesis. The intended new digit restriction does not fix it.

## Binary-state repairs and their exact limits

### Keep the sign state and the factor 1-X

For d_n=q u_(n+1)-p u_n=s_n-s_(n+1), all nonzero d_n alternate. But this is
true of every binary word. Conversely the nearest-integer window itself
forces this alternation, as L4579 proves. It is not an additional restriction
on the actual binary class.

For every infinite binary word, the real tails

    x_n=(1-r)sum_(j>=0)s_(n+j)r^j

satisfy x_n in [0,1] and x_n=r x_(n+1)+(1-r)s_n. The errors above obey the
window and the alternating defects for every such word. The two inverse
branches have images [0,r] and [1-r,1], with overlap

    2r-1=13/243>0.

For example x=1/2 has the two possible next real tails 243/256 and 13/256.
Both are in [0,1]. Retaining the binary state does not recover FLP's unique
inverse or force an eventually periodic language.

The exact cylinder of a word w of length n is

    [A(w)/p^n, (A(w)+q^n)/p^n].

Its two children are nonempty, overlap, and cover it. The checker verified
this and the signed error endpoints on all 2,097,151 prefix nodes of lengths
0 through 20. The general statement is the displayed interval identity, not
an inference from that finite check.

### Demand a strict radius improvement or remove periodic tails

The formal word 10^infinity attains eps_0=1/p, while 01^infinity attains
-1/p. To avoid eventual constancy, use an arbitrarily long such prefix and
then a nonconstant tail; the error can be arbitrarily close to the endpoint.
The factor 1-X does not give a smaller uniform radius from binary grammar.
The periodic word (01)^infinity gives the rational two-cycle
128/371,243/371 and errors of size 1/371. Alternation is fully compatible
with periodic formal configurations. Neither example is an original positive
integer counterexample.

### Reinsert the original conductor on every finite prefix

For any word w of length n its source residue is

    R(w)=A(w) p^(-n) mod q^n.

Solve y=R(w) modulo q^n and y=107 modulo 115 by CRT. This always gives a
positive original source, but generally one growing with n. The checker
replays all 140 literal shortcut steps for seven length-20 examples, including
both constant prefixes, both nearly extremal prefixes, an alternating word
and a nonperiodic sample. Thus the original congruence imposes no forbidden
finite word at an unrestricted source height.

This does not refute source-height-dependent exclusion. GE_bin still asks
whether the least surviving original source tends to infinity. The original
finite-height exclusion L9445 is not weakened. These examples expose the
missing simultaneous infinite/fixed-source input; they do not prove that no
such input can be found.

**Post-mortem:** digit sparsity and sign tracking do not add a new inequality
to this FLP route. The exact repair would have to constrain the one ordinary
source quantitatively, rather than the formal tail language. No such fixed-source repair is proved here. The paid actual-clock
carrier is a separate occurrence result, not a repair of this source-height gap.

The exact finite repetition, cylinder, literal-lift and control checks run in
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/binary_exclusion_gap|The source-height account]] retains GE_bin and the priced normal-order gap
without conflating them with all-class Z_bin or an occurrence estimate.

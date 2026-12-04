---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/diagnostics
title: "CRT and periodic-height countermodels"
desc: |
  Exact precision, reflected regularity and formal-word controls identify missing arithmetic hypotheses.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# CRT and periodic-height countermodels

***

## What the circle representation does and does not supply

For already generated literal band sets choose A=2^n and Q=3^k, both
exceeding 2X. Put

```text
x(a) = (a Q^(-1) mod A)/A,
y(p) = (p A^(-1) mod Q)/Q.
```

Their sum modulo one is the full CRT residue divided by AQ. It is in the
arc `[X/(AQ),2X/(AQ))` precisely when a=p: the corresponding CRT integer
in the original band must equal a modulo A and p modulo Q, and each of
these residues has only one possible lift in that band.

For the same ordinary integer z this also gives the exact correlation

```text
y(z) = -x(z) + z/(AQ) mod 1.                        (C1)
```

The two CRT images are therefore not automatically independent real fractals.
Using actual band sets in this representation is valid, but it does not
construct invariant Cantor sets or change the selected alignment.

There is also a precision error if the proposed moduli are read as complete
unrestricted cylinder precisions. A future first crossing has
`b+1<=L<=b+4`; its terminal condition can require `2^(L+4)`, up to
`2^(b+8)`, not always `2^(b+5)`. The actual fixture

```text
b=27, a=205011708,
word=223222322, L=29, terminal=1331477672 (depth 3),
a+2^32=4499979004, same word,
terminal=29225752880 (depth 4)
```

shows that the terminal guard is not determined by b+5 binary digits.
The lift is outside the original band, so this does not refute using the
already computed finite set as a list of residues. For complete words,
use their individual precisions, or common binary precision b+8. Past
first crossings can have K=K_b+2; common ternary precision K_b+2 is a safe
choice, retaining the real bound, current residue, and canonical ownership.
The binary current-depth guard is not a ternary condition.

## Regularity alone does not give transversality

Theorem 1.2 described by the [[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|source card for invariant-set intersections]] needs
closed sets invariant under multiplication by the two independent bases.
Its statement does not replace that hypothesis by porosity and Ahlfors
regularity. No source theorem or source proof is imported as a new premise.

Here is a direct counterexample to that proposed replacement. Let C be the
base-16 Cantor set with digits {0,15}. Its natural cylinder measure assigns
mass 2^-r to each cylinder of length 16^-r. Comparing an arbitrary ball
with the two nearest cylinder levels shows that it is Ahlfors regular of
dimension 1/4, with fixed constants; the gaps give uniform porosity. Those
properties hold at both dyadic and triadic real scales, since they hold at
all real scales. But C and its reflected copy have a fibre with dimension
1/4, although the sum of the two dimensions is 1/2<1.

The finite grid version removes any issue about different meshes. Let C_r
be its 2^r prefixes on the grid A=16^r, and choose the first power Q of
three with Q>=A. For each x in C_r round 1-x upward to the Q-grid,
modulo one, to obtain y. Then

```text
0 <= x+y mod 1 < 1/Q <= 1/A,
number of these selected pairs = 2^r = A^(1/4).
```

Rounding moves each point at most 1/A and preserves uniform regularity down
to the mesh: distinct C_r points are separated by at least 15/A. Thus a
subpolynomial arc bound does not follow from the stated regularity data.
These are a counterexample to the proposed geometric implication, not to
any full P5 arithmetic claim. The fixed-base invariance assumptions that
would exclude this example have not been supplied for the actual CRT sets.

There is a separate quantifier issue: each individual finite dyadic set can
be put in its finite doubling-orbit hull, of dimension zero, and likewise
for a finite triadic set. A dimension conclusion for these changing finite
hulls gives no scale-uniform count. A useful import needs a compatible
fixed invariant construction and quantitative control at the actual mesh.

## Exact-cylinder first tests, including the proposed repairs

`evidence/util/crt_geometry.py` independently generates the complete starred sets,
replays every retained forward and past word, checks canonical ownership,
and checks the common-core guards. It reproduces

| b | Future count | Past count |
|---|---:|---:|
| 12 | 2 | 0 |
| 18 | 1 | 2 |
| 27 | 19 | 6 |
| 40 | 188 | 71 |
| 60 | 9601 | 1550 |

The CRT diagnostics use n=b+5 and k=K_b+1 only as an injective
representation of these already guarded finite sets. The number of initial
real subdivision levels for which **every** box is occupied is:

| CRT-read piece | b=40 | b=60 |
|---|---:|---:|
| full future, dyadic levels | 5 | 10 |
| largest full future type, dyadic levels | 4 | 8 |
| that future type with prefix 233, dyadic levels | 2 | 6 |
| full past, triadic levels | 2 | 5 |
| largest full past type, triadic levels | 1 | 3 |
| that past type with prefix 233, triadic levels | 0 | 2 |

The full band-60 future occupies all 1024 dyadic boxes at level 10, and
the full past occupies all 243 triadic boxes at level 5. The native future
type (14,5) has 467 points and occupies every box through dyadic level 6.
The largest type is chosen descriptively after counting. The fixed-prefix
pieces are all reported in fresh evidence output; no asymptotic extremal
property is inferred from that choice.

These observations contradict small specified coarse-hole assumptions;
they do not prove that no uniform porosity constant exists at arbitrary
labels. Fixed counts and short fixed prefixes do not automatically restore
a scale-uniform digit-tree structure. The reflected-set example already
refutes the stated regularity-only implication.

The native nonzero pair
`1496361244528650920, 2286524905468081880` is retained and remains equal
modulo `16*3^9`. Thus the construction has not discarded the required
nonzero control. For the five labels the exact nonzero 3-adic gcd masses,
restricted to pairs equal modulo 16, are 0,3,163,15522,45939351. These are
finite diagnostics, not a missing uniform moment theorem.

## The quinary exponent

The same stopping-word upper bound for multiplier q has

```text
alpha_q=log_2(theta)+log_q(phi),
theta^4=theta+1, phi^3=phi+1.
```

Thus alpha_5<alpha_3<17/30. Numerical values, only for orientation, are
0.4624799062 and 0.5437196701 respectively. The proposed expectation that
the quinary exponent might be at least one is false. The negative heuristic
exponent does not distinguish these systems. A P5-only quinary conclusion
would not itself exclude arbitrary 5x+1 divergence; that is a much larger
language. This argument has no quinary exclusion: ternary dyadic
occupancy and the later 27<32 pd-tail argument are separately identified
hypotheses which do not transport.

## Fixed-source rigidity and the periodic-height failure

## Scope of the word-window comparison

At labels of ratio 3/2 the real-size estimates in the proposed overlap argument do leave a gap
between the lower future window and the higher past window. But the claim
that a connecting segment of *one infinite P5 source* may contain non-pd
descents is false: the whole source is a strictly growing P5 chain.
That concern applies to unrestricted H2, not to P5.

For sufficiently close labels one can in fact force overlap conditionally
on a P5 source. Put

```text
kappa = log_2(9/8)/3,
beta = 3/(2 log_2 3).
```

The lower future endpoint has logarithm at least `(1+kappa)b+O(1)`.
The higher past oldest point has logarithm at most `beta b'+O(1)`.
Hence overlap follows for `b'/b<(1+kappa)/beta`, approximately 1.116.
Monotonicity of one P5 source turns real overlap into time overlap.
This establishes overlap under the stated condition; it does not show that arbitrary hits
chosen from different bands belong to that source, and gives no repetition
or positive count amplification. The source-consistency estimate remains
missing. Simply making the labels closer is not an arithmetic proof.

## A formal countermodel to generic periodic-height forcing

[[theory/g2_divergence/L4976_positive_periodic_approximation/_index|L4976]]
supplies the positive numerator bound at its stated scope. It does not force a generic P5 word to
have a forbidden periodic approximation. This can be shown quantitatively,
without assuming an external complexity theorem.

Choose an infinite block word independently and fairly from {2,3}. Let U
have r blocks, V have s>=1 blocks, and compare the word with UV^infinity.
For templates that match the initial U,V, write ell for the number of
additional matching whole blocks. The first differing blocks share exactly
two initial parity bits, so their binary agreement length satisfies

```text
L <= J(UV)+4 ell+2.
```

The exact rational periodic approximant in x coordinates is -A/D, where
A>0 and `D=3^O(U)(3^O(V)-2^J(V))`. Every P5 block expands by at least
9/8, so

```text
D >= 3^O(UV)/9,
O(UV)log_2 3-J(UV) >= (r+s)log_2(9/8) > (r+s)/6.
```

If `2^L>ND+A`, these inequalities force

```text
ell > (log_2 N-6)/4 + (r+s)/24.                     (P1)
```

For fixed r,s the probability of ell further matching prescribed blocks is
2^-ell: after revealing U,V, each new block has one required value. No
factor counting all possible V is owed, since V is the already observed
first period. Templates that already mismatch inside U,V cannot violate
the inequality when N>=9. Therefore the union bound gives

```text
Pr(any violation) <= 2^(3/2)N^(-1/4)
                     sum_(r>=0,s>=1) 2^(-(r+s)/24)
                  < 4096 * 2^(3/2)N^(-1/4).         (P2)
```

The exact comparisons `9^6>2*8^6` and `2*63^24>64^24` justify the
rational constants used here. At N=2^80 the right side is below 1/64.
Thus there are nonperiodic formal P5 words satisfying **every** such
block-aligned exact height inequality at one numerical N. This disproves
generic-word forcing by these inequalities alone.

The distinction persists after a nonempty ordinary prefix is retained.
Take N=2^256-5 and condition the first ten blocks to be twos. These are
the actual first 30 parity bits of that same positive N. Conditioning costs
at most a factor 2^10 in (P2); the bound is still below 2^-39. Hence some
infinite continuations retain the fixed ordinary 30-bit prefix and avoid
all periodic-height violations. They are not asserted to retain the
congruence to N at every precision. That infinitely increasing congruence
requirement is exactly the missing integer-specific input.

This control concerns block-aligned templates and the particular unreduced
denominators appearing in this attempt. It does not rule out further
arithmetic reduction of those denominators or a different rationality input.

The finite first test checks 4160 U,V comparisons on a retained 512-block
fixture with that ordinary 30-bit prefix; all exact inequalities hold.
The same checker rejects N=3 with a 15-bit constant-two agreement, and
checks the sharp actual source N=2^40-5 against the 40-bit periodic
prefix, where ND+A=2^40. These controls ensure that the test reads the
actual numerator rather than a detached success threshold.

**Post-mortem.** The periodic bound remains useful for restricted repetition
classes. A generic P5 attack needs additional information forcing a
violation for the word of the same positive integer. No such dichotomy is
proved here. The formal countermodel does not refute an integer-specific
one, and it is not an infinite orbit.

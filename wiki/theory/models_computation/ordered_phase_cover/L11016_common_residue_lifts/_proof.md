---
name: theory/models_computation/ordered_phase_cover/L11016_common_residue_lifts/_proof
desc: "Complete author argument with original-unit integrality and exact limits."
tags: []
sources: []
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:05:00Z
---

# theory/models_computation/ordered_phase_cover/L11016_common_residue_lifts/_proof

***

## Full-conductor common residue lifts at arbitrary height

Let w be a complete positive rational 3x+1 profile, with full D>0,
all numerators C_i, and at least one exponent a_j=1. Every hypothetical
nonterminal ordinary source has that exponent at its minimum. Put
W=ceil(M-h), a_max=max a_i, and choose a power Q=2^B with

    Q > (2^a_max+3)(3W+1)+1.

Compute every canonical residue

    R_i=C_i D^(-1) mod Q.

The inverse exists because D is odd. D has not been replaced by Q:
the complete original C_i/D determines each residue, and the proof uses
the full native recurrence. Let sigma_Q be the length of the shortest
circular arc containing all R_i, namely Q minus the largest circular
gap between their sorted distinct residues.

**Common-lift theorem (proved here, author).** sigma_Q<=W if and only if
the original vector C_i/D is integral.

If the vector is integral, its ordinary phases already form a lift of
span M-h<=W<Q. Conversely, lift all R_i across the same cut to integers
z_i of span <=W. All discrepancies

    F_i=2^a_i z_(i+1)-3z_i-1

are multiples of Q. Choose j with a_j=1 and set y_i=z_i+F_j. This is
a common integer translation by a multiple of Q. Its j-th discrepancy
is zero because the coefficient of a common translation on that row is
2-3=-1. In particular

    y_j=2(z_(j+1)-z_j)-1,
    |y_i|<=3W+1 for every i.

Every remaining discrepancy has absolute value at most
(2^a_max+3)(3W+1)+1<Q and is divisible by Q, so it is zero. The full
cyclic affine system has unique solution C_i/D because D!=0. Therefore
y_i=C_i/D for all i: they are ordinary positive odd integers at the
original unit input. Positivity follows from equality with the original
positive profile, and oddness from the odd C_i and D. There is no
substitution of independent phase realizers or of denominator-many inputs.

This is an equivalence criterion, not a proof of sigma_Q>W for every
nonterminal positive word. Such a universal assertion would exclude the
remaining original-unit sources and is still open. No smaller cycle is
constructed: uniqueness reconstructs the same cycle if a common lift exists.

The same criterion with 1 replaced by |c| works for 3x-1 and correctly
reconstructs its controls. The common translation anchor 2-3=-1 is
specific to multiplier three; it is not substituted into multiplier five.
The simpler necessary span/order test is sound for all odd native maps
and preserves both specified 5x+1 cycles. Thus no false universal
odd-multiplier exclusion is being inferred from this criterion.

### Failed first design and repair tests

The first design took the least Q>M-h and required distinct residues,
the same cyclic ordering as real phases, and sigma_Q<=M-h. These are
necessary for an ordinary cycle but do not force it. For (1,1,3),

    phases=(19,31,49)/5, Q=8, residues=(7,3,5),
    real phase order=(0,1,2), one cyclic descent, sigma_Q=4<=6=M-h.

It passes despite denominator five. This is the exact counterexample.
The repaired criterion chooses B=8; sigma_Q=106>W=6, so it rejects it.
The 5/7 profile is rejected too, with B=6, W=1, sigma_Q=10.

Both complete long witnesses were reconstructed with every numerator
and the complete D. The prefix-pair certificate still has zero violations.
The common residue constraints give:

| Word | Original gcd | First-spread modulus | Cyclic descents | Repaired B | W | sigma_Q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| wide_word | 1 | 2^35 | 159 | 43 | 23624647553 | 8653787578542 |
| prime_word | 929 | 2^29 | 148 | 37 | 425837110 | 134352625272 |

Both fail sigma_Q<=W. The minus-sign controls pass and are reconstructed
as their complete actual positive integer vectors. The terminal unit
cycle is handled separately; it has a=2 and no a=1 anchor.

Exhaustive band subset first tests at (3,5),(5,8),(8,13),(17,27),(29,46),
and 512 sampled subsets each at (41,65),(306,485), found only the 19/5
survivor of the weaker first design. These are finite tests,
not a uniform all-J estimate. For cells that are not good cells, a
generated J is a full rational word and is not automatically asserted
to have the intended actual rank ordering.

Remaining construction: pair valuations discard most of the residue information.
The sorted common-residue cover keeps correlations they miss, as both
long witnesses demonstrate. Its first shallow design fails. Enlarging
the modulus and anchoring the single shared translation gives a proved
consumer with all native equations, but does not show that every source
fails that consumer. The next task is an actual bound on the largest
residue gap for this structured cyclic vector, or an equivalent exact
empty common-lift construction, not another independent phase count.

The exact replay is in `util/residue_lifts.py` and `util/integer_checks.py`
under the [[research/models_computation/ordered_phase_cover/evidence/_index|evidence owner]].

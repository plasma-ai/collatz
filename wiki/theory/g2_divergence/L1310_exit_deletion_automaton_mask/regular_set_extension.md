---
name: theory/g2_divergence/L1310_exit_deletion_automaton_mask/regular_set_extension
desc: |
  A sufficient regular-set condition for transporting residual
  matrix values to guarded automata, its finite-halt-layer examples,
  and the unproved obligation for arbitrary later removals.
created: 2026-10-24T10:50:44Z
updated: 2026-10-24T10:50:44Z
---

# theory/g2_divergence/L1310_exit_deletion_automaton_mask/regular_set_extension

Let S be any subset of the labelled rule catalogue in the
[proof](_proof.md), and let J weakly orient S. Write V for its
canonical scalar value. Let H be a set of positive integers whose
canonical binary expansions are accepted by a finite automaton.
The following conditions suffice to extend its comparisons to the
full guarded numerical domain n>=9, n not equal to 7 modulo 8:

1. If such an n lies in H, then T(n) lies in H.
2. If neither n nor T(n) lies in H, there is a derivation from
   can(n) to can(T(n)) using only S. Retention of the specified
   canonical derivation is sufficient; a different proved derivation
   would also suffice.

Then W(n)=V(n)[n not in H] is a finite ordinary nonnegative-integer
digit-automaton value and W(T(n))<=W(n) throughout the guarded
domain. To realize it, take the product of the canonical-value
automaton with a deterministic automaton accepting H and zero the
terminal vector at its accepting states. Determinize first if
necessary. Each digit word has exactly one state path in the
deterministic factor, so this changes no multiplicity in the
weighted value. The comparison follows by three cases: a target
in H has zero value; a source in H and target outside H is excluded
by condition 1; and when both are outside, condition 2 and weak
matrix orientation give the original comparison.

The same argument works after reversing all strings: transpose the
homogeneous matrices to put the scalar back into forward digit
order, then form the finite-state product. Transposition is used
only to represent values; a transposed homogeneous matrix need not
itself be an affine interpretation.

For a small-value obstruction one needs a further condition: its
required family of positive integer derivations must survive in S,
and the mask must leave their initial values unchanged. Keeping
the whole family outside H is a convenient sufficient condition.
Any growth or small-value theorem is an additional premise, at its
own standing. The construction does not prove that premise.

## Finite halt layers

For k>=0 put

\[
H_k=\{n\ge1:T^j(n)=7\pmod8\text{ for some }0\le j\le k\}.
\]

This set depends only on n modulo 2^(k+3). Indeed two starts in
that residue class have equal parities through k steps, and their
j-th images agree modulo 2^(k+3-j), hence modulo 8. In particular
Hk is binary regular. If a guarded input n belongs to Hk, its
first visit occurs after at least one step and its image belongs
to H_(k-1), so condition 1 holds.

The first two sets are H0 and H1 of the claim. The next is

\[
H_2=H_1\cup\{n:n=9\text{ or }28\pmod {32}\}.
\]

This follows by solving T(n)=14 modulo 16: even inputs are 28
modulo 32 and odd inputs are 9 modulo 32. Thus the two explicit
scalar stages delete precisely the available steps whose sources
lie in H2 outside the original halt set. This observation does not
assert that every later layer can be removed as a whole labelled
rule at the fixed modulus 16.

More generally, a stage whose missing canonical steps all have
target in some Hk satisfies condition 2 for that Hk. The mask then
repairs the comparison. This is a sufficient condition on the
actual missing steps, not an inference from their number or from
survival of selected trajectories.

## Matched positive segments

The blocks U=10110110 and W=10110110110 are parity words. Fix a
nonempty block prefix sigma0 of length s, extend it to a block word
sigma of length m, and write

\[
T^m(r_\sigma+2^m t)=c_\sigma+3^{a_\sigma}t.
\]

Here r_sigma is the unique residue realizing the parity word and
a_sigma its number of odd steps. Choose t>=2^m and impose

\[
c_\sigma+3^{a_\sigma}t=r_{\sigma_0}\pmod {2^s}.
\]

Such t exist arbitrarily large because 3^a is odd. Every segment
is the orbit of one actual positive integer. The parities through
time m+s-1 are sigma followed by sigma0. No three consecutive
bits are 111, including across block joins. For the shortcut map,
three consecutive odd steps are equivalent to the starting value
being 7 modulo 8. If s>=k+3, every point at times 0 through m
lies outside Hk: even its next k steps have controlled three-bit
parity windows. This proves the required equality W=V on the
family for every fixed finite halt layer.

For the prefix-modulo-16 labelling, an odd dynamic label is
determined by n modulo 128 and an even label by n modulo 32.
The seven-bit parity windows of concatenations of U and W are
therefore enough to determine every dynamic label. A window meets
at most two blocks, so the complete list follows from the 38
positions in UU, UW, WU, WW that begin in the first block:

\[
fR@9,\ fR@11,\ fftR@4,\ fftR@7,\ fftR@15,\
fttR@13,\ fttR@15.
\]

Endpoint matching with s>=7 controls the final windows too. None
of E0 or E1 occurs. The evidence enumerates the 38 windows by
inverting the parity congruence, independently of a numerical
orbit sample.

## The unresolved induction

A claim covering arbitrary later matrix-removal stages must show
that every permitted residual system has a suitable regular set H
and a surviving obstruction family, or provide another extension
of the residual values. Neither is established here. The forward
closure requirement is substantial.

For example, deleting fR@0 would leave all seven displayed dynamic
labels intact. A canonical numeral for 32m has no other applicable
rule, so its step to 16m has no alternative derivation. Condition 2
forces at least one endpoint into H; condition 1 then forces the
target into H in either case. Hence H must contain every positive
multiple of 16. Forward closure under the four even steps
16m -> 8m -> 4m -> 2m -> m then forces H to contain every m>=9.
No large matched family remains outside it. The same argument on
numbers prime to 3 forces every m>=9 prime to 3 into H.
This shows why family survival alone does not supply this mask
criterion. It is not a certificate removing fR@0, nor a
counterexample to the assertion that every *legitimately obtained*
residual system has a different suitable extension.

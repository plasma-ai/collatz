---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/window_interface
desc: |
  An exact physical-address cover by nonzero determinant halos implies a
  dyadic residue floor. Finite first-pair covers are instruments only;
  compatible unimodular pairs refute an unconditional constant zero-run cap.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/window_interface

**Standing: author-recorded mathematics by Plasma AI, tier 0.** The
zero-run dictionary is already given by
[[research/g2_divergence/coset_minimum_reduction_l568/leads/window_zone_localization/_index|window-zone localization]].
The additional interface here specifies exactly which physical addresses
a retained determinant witness covers. L884 supplies uniform coverage
for a specific source-compatible near-critical family; the full consumer
family still needs its actual event selection.

## A sufficient cover, with the address kept

Let D>1 be odd, 0<b<D, and let b_n=[b 2^(-n)]_D be the canonical
representative, with theta_n=b_n mod 2. Indices in this statement are
integers; the forward reciprocal-strip implementation supplies only its
declared nonnegative digit range. Negative digits require a separately
justified extension or boundary state. The doubling convention has
physical exponent t=-n, without reducing t modulo an order.

For every L>=1,

\[
 b_n<D/2^L
 \quad\Longleftrightarrow\quad
 \theta_{n-L}=\cdots=\theta_{n-1}=0.                \tag{1}
\]

Indeed zero bits give L successive halvings from b_(n-L)<D. Conversely,
if b_n<D/2^L, all L backward doublings stay below D, so they are the
canonical predecessors and the displayed bits vanish. This is the same
valuation/zero-run equivalence as the cited lead, not a new repulsion
bound.

If a signed Toeplitz determinant S_(m,k) is nonzero, not all digits
in its halo [k-m,k+m] are zero. Its halo lies inside the zero block
on the right of (1) exactly for

\[
 k+m+1\le n\le k-m+L.                             \tag{2}
\]

Thus it covers that closed interval of inverse-digit addresses. Empty
intervals, arising when 2m+1>L, cover nothing. If retained nonzero
witnesses have intervals (2) covering every n in a finite integer set J,
then

\[
 \min_{n\in J} b_n\ \ge\ \lceil D/2^L\rceil.      \tag{3}
\]

A nonzero residue S modulo 2^q is sufficient to certify S!=0. The
exact-zero flag is unnecessary for this implication; a zero residue is
inconclusive, not an exact-zero assertion. Parity can certify odd
witnesses, but it misses even nonzero ones. This distinction preserves
the original warning that the F_2 wall does not recover valuations.

For a physical doubling window I, take J=-I as an exact set of
integers. Keep the same anchor b, sign and three-shift. No full-period
coset substitution, boundary reduction or sign exchange occurs in (3).
A subset of selected chain heads inherits an already proved floor on J;
the argument does not place those heads inside J or prove their
inventory.

## Which cover construction is worth pursuing

For this particular floor implication, every higher-row witness can be
replaced by a row-zero witness with at least as much coverage. Indeed,
S_(m,k)!=0 implies that some h in [k-m,k+m] has theta_h=1:
otherwise its entire defining matrix would vanish. The row-zero witness
S_(0,h)=1 covers [h+1,h+L], and

\[
 [k+m+1,k-m+L]\subseteq[h+1,h+L].                 \tag{4}
\]

This follows from h<=k+m and h>=k-m. Replace every determinant
witness in a cover this way to obtain a row-zero cover with the same L
and therefore the same floor. Conversely, a row-zero cover is already a
determinant cover. Thus existence of an unrestricted determinant cover,
existence of a row-zero cover, and exclusion of length-L zero blocks at
all addresses in J are equivalent.

This comparison chooses the next route. Higher-row propagation can be
useful if a source-specific substitution proves the occurrence of its
nonzero witnesses. The general finite-halo evaluator alone gives no
stronger floor than the ones already present in its digit input. The
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|source-height invariant of L884]]
does supply one-bit covers with a growing floor on its stated
near-critical physical windows. Its additional input is a 3-adic
two-logarithm estimate and a proved source height bound. Selecting that
family on the actual common cofinal events remains open; specifying
the desired cover on a larger family as an extra hypothesis would
only restate the target.

## Finite first-pair instrument

The retained covers use J={64,...,95}, hence I={-95,...,-64}.
They are strict finite tests in that coordinate, not an identification of
any L568 consumer window. For D=7153 and both b=2201,4952:

- A row-zero cover with L=4 gives the certified floor 448.
- A cover using rows at least 2 with L=7 gives the weaker floor 56.
  It includes S_(2,86)=2 for b=4952, a valid witness modulo 256
  that parity alone does not certify.
- Independent remainder controls give actual minima 627 at n=72 for
  plus and 569 at n=83 for minus. These are finite checks of the
  cover calculation, not rung-uniform bounds.

The evidence retains every (m,k) witness, its expected exact value and
the domain it must cover. It regenerates the target digits through the
reciprocal strip, certifies each residue by L796's empty-state halo code,
checks its determinant independently, extracts a row-zero cover by (4),
then verifies the unreduced intervals (2). Removing the last witness leaves a tested
uncovered address; a modulo-period relocation is not accepted as a
physical-address proof.

## Why the strip alone supplies no constant zero-run cap

Here is an explicit family of compatible unimodular exponent pairs with
unbounded initial zero runs. This tests the proposed unconditional
constant cap, not the actual near-logarithmic canonical spine and not a
fixed divergent orbit.

For s>=1 put r=4s+1, K=2^r and A=(8K-1)/5. These are integers,
and

\[
 8K-5A=1,\qquad A\equiv3\pmod{12},\qquad
 K\equiv2\pmod3.                                 \tag{5}
\]

Let Q=2^A-3^K. It is positive: at s=1 it is
2^51-3^32>0, and increasing s by one changes (A,K) to
(16A+3,16K), preserving the inequality. Equation (5) gives
Q=8-9=-1 modulo 13. Hence P=13, g=1, sigma=+1 and
b=(Q+1)/13 are compatible anchors in (1) of L789, with
b=13^(-1) modulo Q in (0,Q).

For r>=1,

\[
 v_2(3^{2^r}-1)=r+2.                              \tag{6}
\]

At r=1 the value is v_2(8)=3. Every further squaring factors the
new difference into the old difference and 3^(2^r)+1; the latter
is 2 modulo 8, so its valuation is one. This proves (6) by induction.
Since A>r+2 and 13 is odd,

\[
 v_2(b)=v_2\bigl(2^A-(3^K-1)\bigr)=r+2.           \tag{7}
\]

The target digit stream consequently begins with exactly r+2 zero
bits followed by a one. Every local reciprocal-strip equation and the
unimodular exponent condition hold, while r+2 is unbounded. The two
retained finite controls are (A,K)=(51,32),(819,512), with initial
zero runs of lengths 7 and 11. The proof, not those two samples,
establishes unboundedness.

**Post-mortem and reopening.** These pairs tend to slope A/K=8/5,
not log_2(3), and do not assert an eligible divergence-only window
family. The failure rules out a uniform constant cap deduced from the
strip rules and unimodularity alone. It leaves scale-dependent bounds and
the actual selected window family open. A new positive attempt must use
that family's asymptotic eligibility and physical location. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/_index|rung-transfer break]]
already shows why merely imposing the required wrap-run cap restates the
window-minimum target. The strip is a constructive carrier of the missing
information, not a theorem that this information is repelled from zero.

## Remaining consumer obligation

For eligible events e, produce actual covers J_e with lengths L_e such
that ceil(D_e/2^(L_e)) eventually exceeds the single orbit-dependent
C(n,V), on the same common cofinal event set used for the bounded signed
lifts and strict physical addresses. L884 supplies a candidate family
of such covers, with all signs and coordinates fixed. Its canonical
one- and two-copy events lie inside; it proves no selection of them.
The [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/proof_map|proof map]]
records the failed extensions to long repetitions and the remaining
source-selection step. Neither local determinant identities, finite
covers nor complete-period membership fills that gap. The inventory
and conditional transfer gaps of L568 and L567 remain explicit.

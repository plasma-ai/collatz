---
name: research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/certificate_class_strictness
title: 'Why the corpus certificate classes do not presently yield an equivalence'
desc: |
  Scoped obstruction record, not an impossibility theorem: per
  certificate class, the held direction and the exact obstruction
  to equivalence -- tag-termination theoremically empty (L19), the
  small P1 automatic class killed at every threshold (L347),
  validity decides no semantics (L91), L48/L91-only grammars
  sign-blind (L146/L147), fixed-r slices nonuniform (L274/L275).
  The common unpaid bridge: a sign-reading, relative, uniform
  proof-system completeness theorem. Tier-0 composition.
tags: []
sources: []
created: 2026-07-30T03:48:00Z
updated: 2026-10-07T21:27:39Z
---

# Why the corpus certificate classes do not presently yield an equivalence

[[research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|..]]

***

**Author-recorded (tier 0).** A scoped obstruction record, not an
impossibility theorem for all proof systems. Each row below is a composition
of named in-tree results; the cited rows retain their live tiers.

The tempting equivalence has the form

\[
  \text{named Collatz fragment }C
  \quad\Longleftrightarrow\quad
  \exists\text{ certificate in class }\mathcal K .
\tag{*}
\]

Soundness normally supplies only the right-to-left implication.  The missing
left-to-right implication is **proof-system completeness**: truth of \(C\) must
force a certificate in the chosen syntactic class.  None of the corpus's
classes carries that completeness theorem, and several classes are already
excluded in their stated scope.

## Scoped obstruction table

| Candidate class / complexity statement | Named fragment | Direction actually held | Exact obstruction to equivalence |
|---|---|---|---|
| A well-founded termination interpretation for De Mol's tag system \(D\) on **all** configurations | Termination from the unary encodings \(a^n\), equivalent to Collatz through L17/L18 | A sound global interpretation would imply encoded termination | L19 (tier 0) exhibits immortal configurations outside the invariant \(R\).  Hence the global certificate target is false independently of encoded behavior.  It must be relativized to a step-closed encoding superset such as \(R\); L19 does **not** kill that relative target. |
| A P1 automatic descent certificate with at most four complete-DFA states | No nontrivial shortcut-map cycle (the certificate's soundness target) | Certificate existence would imply the fragment | L347 (tier 0) proves that no such certificate exists at any threshold.  An equivalence would therefore amount to a proof that the fragment is false, not to a positive certificate route.  \(N=5\) and other obligation classes remain open. |
| “The NFA-presented word family is valid” | Convergence / descent coverage | Validity is only one necessary syntactic condition | L91 (tier 0) decides validity in polynomial time, but explicitly excludes annotations, thresholds, semantic coverage, and certificate semantics.  The empty or tiny valid family is a counterexample to validity \(\Rightarrow\) convergence.  Conversely, convergence supplies no NFA family. |
| L47 survival-transfer statistics or any theorem derived solely from that structure | Convergence of \(3n+1\) | At most weaker-but-informative counting structure | L48 (tier 1) proves exact \(b\)-blindness and gives a \(3n-1\) positive cycle with the same survival quantities.  L146/L147 (tier 0) locate the sign datum in value/threshold identities and exhibit a schema true at \(c=+1\), false at \(c=-1\).  A grammar restricted to the L47 coefficient layer cannot be equivalent to that sign-consuming fragment. |
| Per-fixed-\(r\) Büchi/automaton certificate or decider | An unbounded trajectory/cycle fragment | Each fixed-\(r\) slice is decidable | L274 (tier 0) proves only per-\(r\) definability and explicitly disclaims a uniform-in-\(r\) sentence; L275 (tier 0) realizes only \(r\le4\).  The unbounded quantifier is the missing bridge, so a fixed-slice complexity statement is strictly weaker in scope. |

## Direction discipline

It would be an overclaim to say that L19 or L347 alone proves
\[
 C\not\Rightarrow\exists K\in\mathcal K.
\]
The truth of the relevant \(C\) is open.  What they prove is sharper for route
triage and weaker logically:

* the proposed global/small-class certificate statement is already false;
* therefore a theorem of the form (*) for that statement could only resolve
  the Collatz fragment negatively;
* it cannot serve as a positive proof-certificate route;
* to recover a live candidate one must change the class (relative domain,
  more states, a new obligation type), at which point a new completeness
  bridge is owed.

Likewise, L91's decidable **validity** layer is not itself stronger than the
fragment; it is too weak because coverage and thresholds are absent.  The
stronger-side object is “there exists a valid, semantically sound,
fragment-covering certificate family,” whose soundness implication is clear
but whose completeness implication is entirely open.

## Sign barrier, with scope kept exact

L146's datum is the coupled value \(\delta_F=-c/q\), each of its presentations
carrying the additive constant \(c\) against a positive weight; L147
proves that the backward-window schema
\[
 2^E v_0>q^r
\]
holds for every \(c=+1\) backward chain and fails for \(c=-1\).  Thus any
putative equivalence to a fragment consuming that schema must read an oriented
atom or the threshold/value channel.

L91's word-validity test reads only \(m^{a_p}<2^{|p|}\), and L48's survival
structure reads only coefficient-layer data.  They are blind in exactly their
stated scopes.  This does **not** imply that every automatic certificate is
blind: a full certificate can put \(c\) into its threshold relation or
annotation.  The correct closure is conditional:

> Any certificate statement whose entire grammar factors through L91 validity
> and L48 survival data cannot be equivalent to an L146/L147 sign-consuming
> Collatz fragment.

The reopening condition is equally exact: exhibit a certificate class whose
soundness proof reads the \(+1\) through a value/threshold atom and prove a
completeness theorem from the named fragment into that class.

## The global reachability/search-length barrier

The most direct predecessor-tree candidate also fails for a precise reason.
Let \(R(n,w)\) say that \(w\) is a step-by-step Collatz trajectory from \(n\)
to \(1\).  Checking \(R\) is polynomial in the **written trajectory length**.
The Collatz conjecture is exactly

\[
 \forall n\ \exists w\ R(n,w),
\]

but it supplies no polynomial bound on \(|w|\) as a function of the bitlength
of \(n\).  Standard FNP/TFNP relations are polynomially balanced.  Therefore

\[
 \text{“the trajectory search problem lies in TFNP”}
\]

asserts a polynomial stopping-time bound and is stronger than Collatz, with no
converse bridge in the corpus.  Encoding a time bound in unary makes bounded
reachability polynomial-time by direct simulation, but that classification is
unconditional and says nothing about the existence of some bound.  Encoding
the time in binary restores succinct input but loses the polynomial witness:
no corpus row gives a verifier for \(T^t(n)=1\) that avoids the \(t\)-step
parity-dependent walk.

This explains why the L568 finite-window object is the right place to probe:
there an offset \(j<\operatorname{ord}_D(2)<D\) has \(O(\log D)\) bits
and modular exponentiation verifies it without a walk.  Even there, however,
the only exact all-instance equivalence is emptiness of the resulting NP
counterexample language — the shape-barrier normal form — and NP membership
itself remains unconditional.

## Published-frontier placement

The in-tree
[[research/models_computation/trajectory_forcing_kill_l41/leads/yah_encoding_boundary/_index|yah_encoding_boundary]]
lead records Yolcu–Aaronson–Heule,
“An Automated Approach to the Collatz Conjecture” (CADE-28 2021; JAR 2023), as
SAT search over additive/natural-matrix/arctic interpretation classes on mixed
binary–ternary rewriting encodings.  It reports successes on weakened variants
and failure on the full system.  L41/L51 prove impossibility for corresponding
classes on De Mol's different unary/tag encoding; the transport to the
mixed-base encoding is explicitly open.  Therefore this obstruction record is
not a re-derivation of the published result and must not claim that the
in-tree kills cover YAH's full search space.  The paper is carded at
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu–Aaronson–Heule (2021/2023)]]
(claims checked in the arXiv v3 long version and the CADE author copy; no
proof or SAT-found certificate verified there); this record reads it only
through the L41 lead and consumes no numbered statement.

## Verdict

No equivalence exists **within the exact candidate statements above as a
positive route**:

* some certificate statements are theoremically empty (L19 global class,
  L347 small P1 class);
* some omit semantic coverage (L91 validity);
* some are sign-blind (L48/L91-only grammars);
* some are nonuniform finite slices (L274/L275).

This is not a universal no-go theorem for complexity equivalents.  The common
unpaid bridge is a sign-reading, relative, uniform proof-system **completeness**
theorem — and the
[[research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/shape_barrier|shape barrier]]
pins which completeness: class-level over a named family containing the
fragment, never per-sentence.  That bridge, rather than decidability of
certificate checking, is the correct price of any future certificate-class
equivalence.

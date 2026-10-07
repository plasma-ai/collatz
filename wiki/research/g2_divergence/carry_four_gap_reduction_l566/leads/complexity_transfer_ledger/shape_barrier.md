---
name: research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/shape_barrier
title: 'The shape barrier: instance-side complexity typings of Pi-1 fragments transfer nothing'
desc: |
  The shape barrier for the complexity costume: every Pi-1 fragment
  with a coNP matrix is equivalent to emptiness of an NP language --
  so an instance-side complexity equivalent of such a fragment
  transfers nothing. Closes the emptiness slot, states what the two
  survivors owe (TFNP typing owes a polynomial stopping-time bound;
  proof-side typing owes proof-system completeness), and supplies
  the shape kill that screens candidates before probing.
  Author-recorded; the normal form is folklore.
tags: []
sources: []
created: 2026-07-30T03:48:00Z
updated: 2026-10-07T21:27:39Z
---

# The shape barrier: instance-side complexity typings of Pi-1 fragments transfer nothing

[[research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|..]]

***

[[research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/evidence/_index|evidence/]]:
the shape kill executed in exact arithmetic — one typing construction erected
over four \(\Pi_1\) sentences from three unrelated subject matters at both
truth values, and over the section window at floors straddling each toy coset
minimum.

***

**Author-recorded (tier 0).** The result is elementary and its normal-form
ingredient is folklore in proof complexity; what is recorded here is the
consequence for this ladder's costume table and the screen it yields.

## The normal form

Call a predicate \(\varphi\) *coNP-matrixed* when
\(\varphi(x)\equiv\forall j<\ell(x)\,\psi(x,j)\) with \(\psi\) polynomial-time
decidable and \(\ell\) polynomially bounded in \(|x|\).

**Normal form.** For \(\Phi=\forall x\,\varphi(x)\) with \(\varphi\)
coNP-matrixed, \(\Phi\iff L_\varphi=\varnothing\), where
\(L_\varphi=\{x:\exists j<\ell(x)\,\neg\psi(x,j)\}\in\mathrm{NP}\).
If \(\varphi\) is itself polynomial-time decidable, the same holds with
\(L_\varphi\in\mathrm P\). The proof is de Morgan and the definition of
\(L_\varphi\); nothing else is consumed.

## The barrier

Say a typing \(\Phi\mapsto S(\Phi)\) is *shape-determined* when \(S(\Phi)\) and
the proof of \(\Phi\iff S(\Phi)\) read only \(\Phi\)'s quantifier prefix and
the complexity class of its matrix, transcribing the matrix itself only as an
uninterpreted predicate — the checkable form of this is proof-invariance: the
construction and its correctness proof are unchanged under substituting any
other matrix of the same class.

**Shape barrier.** The normal-form typing is shape-determined. Hence it is
universal (every coNP-matrixed \(\Pi_1\) sentence of any subject matter admits
it), truth-value blind (construction and proof are identical for true and false
\(\Phi\)), and transfer-free: an equivalence
"named fragment \(\iff L=\varnothing\) for \(L\in\mathrm{NP}\)" carries no
hardness, no bound, and no evidence in either direction, because the
construction never reads the fragment. Any hardness that followed from it would
follow verbatim for a false sentence of the same shape.

## Hardness polarity

The barrier says the typing transfers nothing. This says what the one thing a
complexity equivalent was meant to deliver — hardness — would actually mean.

**Hardness polarity.** Let \(F\) be a \(\Pi_1\) fragment with coNP matrix and
\(L_F\) its counterexample language, so \(F\iff L_F=\varnothing\).

1. If \(L_F\) is NP-hard under many-one reductions, \(F\) is **false**,
   unconditionally.
2. If \(L_F\) is NP-hard under Turing reductions, \(F\) is false or
   \(\mathrm P=\mathrm{NP}\).
3. If the witness-counting function is \(\#\mathrm P\)-hard under Turing
   reductions, \(F\) is false or \(\mathrm{FP}=\#\mathrm P\).

*Proof.* If \(F\) holds then \(L_F=\varnothing\). No nonempty language many-one
reduces to \(\varnothing\), and NP contains nonempty languages, so
\(\varnothing\) is not NP-hard: (1). For (2), \(\varnothing\in\mathrm P\) gives
\(\mathrm{NP}\subseteq\mathrm P^{L_F}=\mathrm P\). For (3), the counting
function is identically zero on promised instances, hence in \(\mathrm{FP}\),
giving \(\#\mathrm P\subseteq\mathrm{FP}\). \(\square\)

So the instance-side slot is *polarized*: hardness of a counterexample language
is a refutation instrument and can never be a proof instrument, because the
truth of the fragment makes that language trivial by definition. A costume
proposing to import hardness leverage onto a named fragment is proposing, on its
face, to disprove it. Read the row that way, or not at all.

The complement is symmetric, so the slot closes from both sides. If \(F\) holds
then \(L_F^{\,c}=\Sigma^*\); no non-trivial language many-one reduces to
\(\Sigma^*\), and coNP contains non-trivial languages, so \(L_F^{\,c}\) coNP-hard
forces \(F\) false as well. "The fragment is coNP-complete" is not a statement
anyone can want.

**Abundance.** The refutation such a result would deliver is also grossly
over-strong. If \(L_F\) is NP-hard under many-one reductions then, by Mahaney's
theorem, either \(\mathrm P=\mathrm{NP}\) or \(L_F\) is non-sparse — so the
hardness route's success condition is that counterexamples are *abundant across
instance lengths*, not that one exists. A fragment of this kind that fails at
all is expected to fail rarely, which is the shape of the density record this
ladder cites. The instance-side hardness hope is therefore dead twice over:
wrong polarity, and wrong magnitude. (Mahaney cited, not re-proved. These are
statements about the counterexample language, not evidence for or against the
fragment.)

The windowed coset-minimum fragment of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] is coNP-matrixed once
its instance family is explicitly encoded, so its NP-emptiness typing — and its
\(\#\mathrm P\) witness count — are instances of the normal form. This is the
mechanism behind the transport-only brick recorded on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/_index|succinct_witness_form]]:
that lead is dead by shape, not by accident of its floor.

## The three slots and what each owes

| Slot | Complexity statement | Barrier / obligation |
|---|---|---|
| Instance-side emptiness | \(L=\varnothing\) for \(L\in\mathrm P/\mathrm{NP}\) | **Closed** by the shape barrier. Record as bookkeeping; never treat it as an instrument. |
| Search / totality typing | the trajectory search relation lies in TFNP | Not shape-determined, but taxed: TFNP demands polynomial balance, so the typing asserts convergence **and** a polynomial total-stopping-time bound — strictly stronger than the fragment, with no converse in this tree. The obligation is nameable and undischarged. |
| Proof-side typing | soundness/completeness or automatizability of a certificate class | Not shape-determined and untaxed by balance: the one live slot. Its obligation is a **class-level** completeness theorem, spelled out below — three obligations, not one. |

**The quantifier note that makes this a closure rather than a complaint.** The
full convergence statement is \(\Pi_2\); this tree's reductions yield \(\Pi_1\)
fragments with bounded matrices. That reduction is exactly what activates the
first row: the moment a fragment is \(\Pi_1\) with a poly-checkable matrix, its
instance-side complexity typing is a normal form. The \(\Pi_2\) original escapes
the barrier only to land in the second row and owe the balance tax. There is no
shape at which instance-side typing is both barrier-free and toll-free.

## What the proof-side obligation actually is

The sibling certificate-class record names the unpaid bridge as *completeness*.
Two elementary fences say which completeness, and the distinction is the
difference between a dischargeable obligation and a restatement of the goal.

**Per-sentence completeness is vacuous.** Let \(K\) be a sound certificate
class and \(F\) a single fixed sentence. Read at that one sentence,
\(F\Rightarrow\exists K\text{-certificate}\) is vacuous when \(F\) is false and,
when \(F\) is true, asserts exactly that a certificate exists — the thing a
route must *produce*, not a bridge that helps produce it.

**The Gödel fence on the family.** No sound certificate class with a decidable
certificate relation is class-level complete for all true \(\Pi_1\) sentences.
In full generality: such a class certifies a recursively enumerable set of
sentences, sound hence consisting of truths; were it complete for all true
\(\Pi_1\) sentences, the set of true \(\Pi_1\) sentences would be recursively
enumerable — but that set is co-r.e.-complete (it encodes non-halting), a
contradiction. For classes that are recursively axiomatized proof systems
interpreting enough arithmetic, the classical witness is Gödel's second
incompleteness theorem: \(\mathrm{Con}(S)\) is a true \(\Pi_1\) sentence with
no \(S\)-certificate.

So the bridge must be class-level over a *named* family, and that family must
thread a needle: narrow enough to escape the Gödel fence, wide enough to contain
the fragment, and — by this ladder's sign discipline — read by a class whose
soundness proof consumes the \(+D\) section carry, since a grammar factoring
through the \(b\)-blind layers cannot be complete for a sign-consuming fragment.
That is also the exact form every known negative result takes: the
natural-matrix-interpretation impossibility for Zantema's unary rewriting system
([[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu–Aaronson–Heule]]
Theorems 3.8 and 3.10, arXiv v3 pages 15–16; the authors record the question
open for their mixed binary–ternary system),
[[theory/models_computation/L347_automatic_certificate_kills/_index|L347]]'s kill of
\(\le 4\)-state P1 certificates at every threshold, and the De Mol-encoding
kills — each a statement about a class over a family, never about one sentence.

**Corrected obligation, one line.** Not "a completeness theorem", but: a named family
containing the fragment, a class sound over it whose soundness reads the
sign-site, and class-level completeness for that class over that family. Three
obligations; this tree holds soundness for some classes and neither of the
other two.

## The shape kill (screen)

A fourth screen beside covariance, creature, and rename-of-live-lane, decided by
reading the construction before any probe is written. A proposed equivalence
"fragment \(\iff S\)" is transport-only when all three hold:

1. **Shape-determined** — \(S\) is produced from the fragment by a construction
   reading only its prefix and matrix class;
2. **Proof-invariant** — the equivalence proof is unchanged when the fragment is
   replaced by any sentence of the same shape, including a false one;
3. **Unconditional side** — the complexity membership \(S\) asserts holds
   whether or not the fragment is true.

## Sign-site

The barrier is sign-blind by construction, and says so: the normal form is
erected identically at \(c=+1\) and \(c=-1\), which is precisely why it cannot
be an instrument. Its use is defensive — it tells a costume proposal that its
observable never reaches the \(+D\) section carry, before the cost of a probe is
spent.

## Fences

Compass and screen only: no instrument proposed, no margin consumed, the L566
RIDER untouched. The barrier closes one slot of the placement table; it is not
an impossibility theorem for complexity equivalents, and the TFNP and proof-side
slots stay live with their obligations stated. Novelty of the screen is not asserted:
the normal form is folklore and no literature sweep for prior statements of the
screen was run.

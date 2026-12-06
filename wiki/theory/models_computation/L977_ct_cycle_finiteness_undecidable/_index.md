---
name: theory/models_computation/L977_ct_cycle_finiteness_undecidable
desc: |
  L977 (cycle finiteness in CT(Z) undecidable): for words in class
  transpositions, no algorithm decides whether the permutation of Z has
  only finite cycles ({2,3}-smooth moduli) or has no finite cycle
  ({2,3,5,7}-smooth moduli), answering Kourovka 21.74 (b) and (c) in the
  negative by compiling complete reversible counter machines
  (Kari-Ollinger 2008, Theorems 3 and 6) into class transpositions.
  Proved; tier 0.
tags: []
sources: []
id: L977
statement: |
  For integers 0 <= r < m write r(m) = {r + km : k in Z}. For two
  disjoint residue classes r1(m1) and r2(m2) the class transposition
  tau_{r1(m1),r2(m2)} is the permutation of Z that sends r1 + k m1 to
  r2 + k m2 and r2 + k m2 to r1 + k m1 for every k in Z and fixes every
  other integer; CT(Z) is the group they generate (Kourovka Notebook
  17.57). An input is a finite word in class transpositions, each letter
  given by its two classes; it denotes the product permutation g of Z,
  and its moduli are the moduli of the classes of its letters. A cycle of
  g is a g-orbit of an integer, finite when it contains an n with
  g^t(n) = n for some t >= 1. (i) No algorithm decides, for every such
  word whose moduli have no prime factor other than 2 and 3, whether g
  has only finite cycles. (ii) No algorithm decides, for every such word
  whose moduli have no prime factor other than 2, 3, 5 and 7, whether g
  has no finite cycle; moreover the words of this kind whose permutation
  has no finite cycle do not form a recursively enumerable set. These are
  negative answers to Kourovka 21.74 (b) and (c) for elements given as
  words. [map: class transpositions of Z; source theorems Kari-Ollinger
  2008, Theorem 3 for (i) and Theorem 6 for (ii); no claim about any
  particular element]
status: proved
tier: 0
depends_on: []
created: 2026-11-03T17:47:04Z
updated: 2026-12-01T16:42:50Z
---

# theory/models_computation/L977_ct_cycle_finiteness_undecidable

[[theory/models_computation/_index|..]]

[[theory/models_computation/L977_ct_cycle_finiteness_undecidable/_proof|_proof]]: Proof of L977: complete reversible counter machines compiled into words
in class transpositions through prime-exponent payloads and two
interleaved copies, so that periodicity of the machine becomes "only
finite cycles" (primes 2, 3) and a periodic configuration becomes a
finite cycle (odd payload 2x + 1, primes 3, 5, 7); Kari-Ollinger's
Theorems 3 and 6 then give (i) and (ii).

[[theory/models_computation/L977_ct_cycle_finiteness_undecidable/evidence/_index|evidence/]]: Compiler checks for L977: small complete injective counter machines
compiled into words in class transpositions in both payload modes, with
canonical classes, partitions, disjoint images and supports and smooth
moduli checked exactly on whole residue classes, and the word compared
with forward and predecessor steps on finite windows; exit 0 = every
check passed, no undecidability proved.

***

**Significance.** Kourovka Notebook problem 21.74 (S. Kohl) asks whether it is
decidable if an element of CT(Z) (a) permutes a nontrivial partition of Z
into residue classes, (b) has only finite cycles, (c) has no finite cycle.
This claim answers (b) and (c) in the negative and leaves (a) open, as
[[problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|the
problem page records]]. It is
the permutation analogue of the Conway and Kurtz-Simon fences, which make
"every input reaches 1" undecidable for the many-to-one generalized Collatz
maps
([[../library/kurtz_simon_2007_generalized_collatz_undecidability/_index|Kurtz-Simon
2007, claims checked, the Π^0_2-completeness of that question]]): here
cycle finiteness is undecidable on the residue-class-wise affine
permutations that class transpositions generate, already on CT_{2,3}(Z)
for (i), the subgroup that holds Kohl's Collatz group G_T and, by Kohl's
factorization,
[[problems/collatz/collatz_1932_permutation/_index|Collatz's 1932
permutation]]. The nearest print on
permutations,
[[../library/lehtonen_2009_undecidable_permutation_natural_numbers/theorem_1|Lehtonen's
2009 permutation with an undecidable finite-cycle question]], fixes one
permutation built on recursive sets rather than residue classes, and asks
about a point rather than an element. The claim fences uniform algorithms
only: it says nothing about Collatz's permutation, G_T or the 3n + 1 map
themselves.

**Construction.** The proof compiles a complete reversible counter machine T
into a word. Counter values are prime exponents of a payload integer, so the
zero tests are residue conditions and a unit step is a multiplication by a
prime or by its inverse; each rule becomes a bijection between residue
classes with canonical representatives, and every nonzero payload value
decodes to a configuration together with an inert cofactor, so the compiled
map is a disjoint union of copies of T. Two interleaved copies of the configuration
space turn it into a word: a product A of class transpositions with pairwise
disjoint supports exchanges each configuration in one copy with its successor
in the other, and a product B of copy swaps brings it back, so the word runs
T forwards on one copy and backwards on the other, even when T is not
surjective. For (i) the payload is the integer itself with counter primes 2
and 3; for (ii) it is 2x + 1 with odd counter primes 3, 5 and 7, which leaves
no exceptional integer and makes the periodic integers exactly the codes of
periodic configurations.

**How to verify.** [_proof.md](_proof.md) gives both reductions with the
residue-class arithmetic in full; their undecidability inputs are the two
Kari-Ollinger theorems as carded, which the kernel also proves (Standing). `evidence/main.py` compiles small machines
with the formulas of the proof and checks, exactly on whole residue classes,
the structural facts the proof uses: canonical representatives, the source
classes of each state partitioning Z (pairwise disjoint, total density one),
pairwise disjoint target classes, pairwise disjoint supports of the letters
of A, and the prime factors of every modulus; it compares the word with
independent counter steps, forward and backward, on finite sets of encoded
configurations and integer windows. It proves no undecidability. From the
repository root, in under a second:

    uv run --no-sync python wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable/evidence/main.py

The fragment landing named under Standing builds with the corpus:
`lake build` and `lake exe audit --check` from `lean/`.

**Provenance.** No other claim is a premise. Two published theorems are:
[[../library/kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|Kari-Ollinger's
Theorem 3 supplies the source problem of (i): whether a complete reversible
two-counter machine is periodic is undecidable]], and
[[../library/kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_6|their
Theorem 6 supplies that of (ii): whether a complete reversible three-counter
machine has a periodic configuration is undecidable]]. Both are carded at
claims checked, proofs not verified; the kernel proves both statements from
Mathlib's halting problem, by constructions of its own, over a promise class,
well-formed tables whose step is total, deterministic and injective, which
holds every complete reversible machine; it does not state them for complete
reversible machines alone (Standing). The compilation into class transpositions, the inert-label
encoding and the two-copy word are the proof's own.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the machine view of the Collatz family, with L17-L19's tag
system D; this claim adds the computability fence for the bijective
residue-class family]].

**Standing.** Proved, author-recorded at tier 0; the result is credited to
Plasma AI. No independent review has examined the reductions. (i) and the
first clause of (ii) are kernel-proved, with Mathlib's `Computable` as the
notion of algorithm, by a fragment landing in
`namespace Collatz.CtCycleFiniteness` under
`lean/Collatz/ModelsComputation/L977_CtCycleFinitenessUndecidable/`:
`undecidable_onlyFinite` and `undecidable_noFinite` in `Main.lean`.
`reduction_b` and `reduction_c` prove that, for every machine table meeting
the promise (well-formed, complete and deterministic, injective step), the
compiled word is a word in class transpositions with {2,3}- or
{2,3,5,7}-smooth moduli whose permutation has only finite cycles, or a
finite cycle, exactly when the machine is periodic, or has a periodic
configuration, and `primrec_compileB` and `primrec_compileC` prove both
compilers primitive recursive. `ko3` and `ko6` (`KariOllinger.lean`) prove
the two Kari-Ollinger statements over that promise class from
`ComputablePred.halting_problem`, without the conversions their published
proofs cite from Morita
([[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead records that those conversions are not
stated by Morita]]): one register machine that halts exactly when a code's
evaluation is defined (`exists_halting_rm`) runs inside a reversible
simulation with a growing budget (`bennett`), which is compiled into two
counters by prime-exponent coding (`toTwo`) and swept forwards and backwards
into a complete machine (`sweep2`, `sweep3`); every configuration of each
intermediate machine is accounted for. The non-r.e. clause of (ii) is
prose-side, and no fidelity audit has compared the landing's statements with
this card.

## Roadmap

- [x] (i) and (ii) proved by the reductions on [_proof.md](_proof.md),
  author-recorded; the evidence checks the compiler's structural facts.
- [x] Source chain: Kari-Ollinger's Theorems 3 and 6, over the promise class
  named under Standing, which holds every complete reversible machine,
  kernel-proved from Mathlib's halting problem without the Morita step their
  published proofs rely on.
- [ ] Problem 21.74 (a), whether g permutes a nontrivial partition of Z into
  residue classes, is not touched;
  [[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
  lead's gap G3 records its logical shape]].
- [ ] Not established here: hardness of (i) beyond the Σ^0_1-hardness the
  source theorem gives as its proof reads (the property is Π^0_2), and (ii)
  for words whose moduli use fewer than four primes.
- [ ] Tier 1: needs an independent fresh-context review of both reductions
  filed under `evidence/verify/`.
- [x] Kernel: both reductions, the compilers' computability, Kari-Ollinger's
  two statements, and (i) and the first clause of (ii), in the fragment
  landing named under Standing.
- [ ] Kernel: the non-r.e. clause of (ii), which needs the word's action on
  Z as a computable function.

---
name: research/models_computation/native_seam_return
title: "Native return after an overlong seam translation"
desc: "A whole-cycle exclusion sketch with exact native branches, integer decoders, height charges and the unresolved return link."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:56:05Z
---

# Native return after an overlong seam translation

[[research/models_computation/_index|..]]

[[research/models_computation/native_seam_return/evidence/_index|evidence/]]: Rerunnable domain, height, decoder and control checks with exact integer and rational arithmetic.

[[research/models_computation/native_seam_return/local_preliminaries|local_preliminaries]]: Elementary arithmetic of translated native cycles, including full height charges and the terminal-cylinder obstruction.

[[research/models_computation/native_seam_return/renewal_repairs|renewal_repairs]]: Boundary valuations, changed total exponent and the precise remaining decoder obligation.

[[research/models_computation/native_seam_return/source_decoder|source_decoder]]: A unique word-peeling algorithm, its exact return semantics and matched-width height witnesses.

***

The target is exclusion of every nonterminal positive integer Collatz cycle,
the statement of [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
This approach uses the native trajectory of one translated ordinary integer.
It does not prove or refute the target. The local results are author-recorded;
there are no imported source theorems, independent reviews or formal proofs.

## Whole-target sketch

Assume a nonterminal positive odd 3x+1 cycle C of least whole maximum
M(C)=max_i(3x_i+1), including the unhalved productions. Such a least value
exists if any countercycle exists. For its word a_1,...,a_n set
E=sum a_i, Q=2^{E-a_n}, D=2^E-3^n and
S=sum_{j=0}^{n-1}3^{n-1-j}2^{a_1+...+a_j}. Original closure is Dx_0=S.

1. **Held:** D>1, n>=3 and E<2n for a countercycle. Indeed its labels are
   all at least 3, so 2^E=product_i(3+1/x_i)<4^n. A one-label cycle is
   terminal; a two-label nonconstant cycle would give (2^{a+1}-9)x=5
   at its smaller label, with neither positive odd divisor x=1,5 yielding
   a power of two. If D=1 and n>=2, reduction of 2^E=3^n+1 modulo 8
   contradicts the possible exponent E.
2. **Held:** let b be the order of 2 modulo D. Every
   t_k=(2^{kb}-1)/D and z_k=x_0+Qt_k is an ordinary integer. The
   original least-order translate is k=1; replacing it by k>1 changes the
   integer and supplies no relation between their eventual fates.
3. **Held:** the complete first deviation and finite shadow are exact, as
   are the return-domain and whole-height formulas in
   [[research/models_computation/native_seam_return/local_preliminaries|the local arithmetic]].
   They give no bound after the controlled prefix.
4. **Held:** some phase has outgoing exponent at least 2. There v=1<q
   because n>=3. For kb>=E,
   [[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000 gives an actual branch to a smaller anchor and parameter]],
   together with the complete intermediate maximum.
5. **[GAP 1: native fate]** Prove that a specified z_k reaches a cycle
   C' with smaller whole maximum. Boundedness, changed-word closure and
   the height inequality are all missing after the exact prefix.
6. **[GAP 2: terminal recovery]** Prove that a terminal image forces C
   terminal. This is separate from boundedness and is unknown on the sparse
   canonical integer family. Congruence-cylinder versions fail.
7. **Alternative [GAP 3: direct cycle decoder]:** construct a positive
   integer cycle with smaller whole maximum directly from the source's
   normalized neighbor or a justified replacement. A successful fixed-type
   decoder is automatically nonterminal since E<2n. It need not prove
   that z_k itself lands on that cycle. Original integer closure supplies
   the integral anchor, but neither its native return nor its height bound.
8. **Held conditionally:** either GAPs 1 and 2, or GAP 3 with all its
   conditions, contradicts least M(C). The sufficient source-wide selectors
   are also vacuous if L526 holds; no strictly weaker keystone is asserted.

## What the repairs decide

The shadow retains the original nontrivial odd denominator. Same-family
contracting branches lose their congruence domain. The source-closed
[[research/models_computation/native_seam_return/source_decoder|word decoder]]
is exact, but succeeds precisely when the named native return already exists;
its carry identity supplies no existence theorem. Choosing the source maximum
fails because its neighbor is divisible by 3. Rational matched-width examples
show that smaller anchor and compatible family width do not bound the whole
cycle maximum.

Even conditional on a successful decoded cycle,
[[theory/models_computation/L8001_matched_family_renewal_obstruction/_index|L8001 shows that automatic native renewal fails by parity]].
Rephasing and repetition do not fix the stable overlong family. A
[[research/models_computation/native_seam_return/renewal_repairs|lower-exponent repair]]
admits one further branch conditionally, then loses its next dyadic domain.
Tuned equalities remain qualified exceptions, not supplied decoders.

[[theory/models_computation/L8002_terminal_block_completion/_index|L8002 constructs smaller rational cycles with full height control]]
by appending exponent-two steps. Integrality is equivalent to a fixed
nonzero numerator being divisible by an increasing denominator. This completely
finite test has no solution on the named coefficient-three controls. Source
closure does not force a successful completion, and fixed-point closure does
not prove native landing.

The exact broken link is an integer-only implication from original source
closure to a native merging word or a direct positive nonterminal integer
cycle decoder with smaller whole maximum. None of the constructions here
supplies it. The failure concerns these mechanisms and their specified repairs,
not every arithmetic trajectory method. A general adaptive return theorem is
a description of the missing input, not a construction presently available.

## Reopening conditions and a different question

A new construction must supply an admissible integer word and its whole-height
bound together, or an actual merging word plus terminal transfer. A divisor
identity alone, a larger trajectory census, or finite endpoint descent would
leave the same gap. The source's ordinary integer quotient must enter the
argument: the rational and signed controls explicitly rule out several
versions that omit it.

One distinct question is the exponential Diophantine classification of the
tuned order exceptions D dividing 2^E-1 or 2^{E+E'}-1, with
D=2^E-3^n>0 and 0<2^{E'}-3^n< D. The exact first test at 2<=n<=32,
n<=E<=2n finds no example among 234 source types and 983 lower-type pairs.
An order-classification argument would be a different input; even a positive
example would still owe a native decoder and height bound. This question is
not retained as an unrefuted native-return construction.

For contextual comparison,
[[research/models_computation/arithmetic_frieze/seam_repairs|the short-seam constructions]]
and L5623-L5625 concern different eligibility conditions. Their operations
are not assumed to decode the overlong native orbit here.

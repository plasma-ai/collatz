---
name: research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program
desc: |
  Closed (refuted): positive-entropy Collatz empirical laws carry only a
  branch-affine split balance, not joint times-2/times-3 invariance;
  Bernoulli parity laws are non-Haar positive-entropy countermodels,
  while every positive-Haar finite residue cylinder recurs on positional
  H1 words -- the corridor's full-shift enemy, and the guarded corridor
  w* whose H1 proof is four inequalities. The surviving
  integral-origin program owes two nonlocal theorems, AIR+ and H1
  avoidance. Weaker-but-informative.
tags: []
sources:
  - "D. J. Rudolph, Times 2 and times 3 invariant measures and entropy, Ergodic Theory Dynam. Systems 10 (1990), 395-406."
  - "M. Tal, Furstenberg's Times 2, Times 3 Conjecture (a Short Survey), arXiv:2110.05989."
research_state: closed
review_status: unreviewed
created: 2026-07-31T00:00:00Z
updated: 2026-10-07T20:37:44Z
---

# research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/_index|evidence/]]: Exact finite probes for the dead rj_affine mechanism: the positive
Haar frequencies of the finite-horizon shallow-record proxy with a
firing drift mutation, non-Haar Bernoulli affine-balance laws with a
firing carry-sign mutation, and the guarded-corridor control verifying
the w* claims on an exact prefix with a firing short-guard mutation.
Stdlib only; exact rational predicates.

***

**Status: dead as posed; tier 0.** The original two-leg mechanism is refuted,
not merely stalled. A repaired integral-origin program remains a designed
lead on this page, but it is two new open problems and supports nothing until
both are proved. This entry is **weaker-but-informative** toward
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: at best it kills only the
positive-entropy stratum of H1, per orbit and ineffectively. It says nothing
about zero entropy or G2'.

**Independent verification status (candidate; frozen on 2026-07-31, verifier
report of 2026-08-01).** Two surfaces are distinguished. The frozen WSTAR
package was **refutation-failed** under a structurally disjoint local-guard
and residue-inversion pass. The guard-drop, pd-depth, horizon,
repeated-language, and finite-cylinder claims survived; the page's
positive-integer nonclaim was respected. This candidate verdict attaches only
to the frozen bytes and asserts no promotion. The integer-restricted successor
remains open and inherits no conclusion from the positional witness.

Since the review, the Rudolph passage under "The surviving repaired program
and bridge price" has been restated from the source (the p = 2, q = 3 circle
statement for a Borel probability measure invariant under both multiplier maps
and ergodic for their semigroup, with positive entropy for one generator), and
the broader wording "positive entropy for a semigroup element" has been marked
as not supported by the inspected source; the WSTAR verification recorded
under `evidence/verify/` (record of 2026-08-01) read the earlier text.

## Would deliver

For a positive-integer orbit satisfying H1, extract a positive-entropy
empirical limit, classify it as Haar by an affine analog of
Rudolph--Johnson, and contradict H1 by Haar recurrence. Per-orbit ineffective
exclusion is lawful currency for this horn by the sibling
[[research/spine_potential/g1_tower_kill_l527/leads/ineffectivity_quantifier_note/_index|ineffectivity_quantifier_note]].
The zero-entropy complement remains the
[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|strip_zero_entropy_closure]]
cell; no coverage across that seam is claimed.

## Reduction and the two obstructions

Let \(T_c(x)=x/2\) on even \(x\) and \((3x+c)/2\) on odd \(x\),
\(c=\pm1\). Every empirical limit \(\mu\) is \(T_c\)-invariant and hence
satisfies only

\[
 (\times2)_*\mu=({\rm id})_*\mu_0+(x\mapsto3x+c)_*\mu_1,       \tag{AB}_c
\]

where \(\mu_i\) is the restriction to parity \(i\). This is L146(P3)'s
affine carry after averaging. It is not invariance under \(\times2\) or
\(\times3\).

**Obstruction O-a (proved at candidate rung; naive statement disproved).** Via
the parity-vector conjugacy, every Bernoulli \(p\)-shift law pulls back to an
ergodic \(T_+\)-invariant measure satisfying \((AB)_+\), with entropy
\(-p\log p-(1-p)\log(1-p)>0\). For \(p\ne1/2\) it is not Haar because its
odd mass is \(p\). Thus "positive entropy + affine balance implies Haar" is
false. The missing ingredient is not a better rigidity citation; it is the
global fact that the law comes from one positive integer at all scales.

**Obstruction O-NEW (candidate proof; finite sufficiency disproved on the
positional universe).** L260(T1)'s finite parity-vector bijections identify
modulo-\(2^N\) cylinders with length-\(N\) word cylinders. The explicit
\(w_{FS}\) on
[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/_index|full_entropy_corridor]]
has H1 in the tending form and contains every finite word in every sufficiently
long plateau. Its 2-adic realizer therefore visits every nonempty finite
cylinder infinitely often while satisfying H1. Hence no positive-Haar finite
cylinder implies \(\neg H1\); the guarded corridor \(w^*\) below reaches the
same corollary with a self-contained four-inequality proof. This does not
exhibit a positive-integer H1 orbit. What follows as a theorem is narrower: an
implication restricted to positive integers cannot be proved by a purely
positional argument (a positional proof would prove the refuted
\(\mathbb Z_2\) statement), and integer origin is invisible at every fixed
level — positive integers are dense in \(\mathbb Z_2\), so a level-\(M\)
condition satisfied by all positive integers is satisfied by the realizer too,
and L582 says more: every fixed nonzero word has a convergent positive-integer
completion. The stronger reading — that an integer-restricted successor
*must* consume nonlocal cross-scale coherence — is a prose judgment about all
possible proofs, recorded with that label, not a theorem.

## The obstruction's witness at elementary cost

O-NEW's witness need not carry the corridor's full package. The corollary
consumes exactly two properties — positional H1 in L577(E)'s tending form,
and every finite word occurring infinitely often — and the following word
buys both with a four-inequality proof, removing the dependence on the
corridor's candidate-rung construction.

Let \(u_1, u_2, \ldots\) enumerate the finite binary words so that every
finite binary word occurs infinitely often (pass \(m\) lists all words of
length \(\le m\) in shortlex; concatenate the passes). Put \(q_j=|u_j|\) and

```text
D_1 = 1,        D_{j+1} = 2 q_j + 2 j + 2,

w* = 1^{D_1} 0 u_1 0   1^{D_2} 0 u_2 0   1^{D_3} 0 u_3 0   ...
```

Block \(j\) is the guard run \(1^{D_j}\) followed by the gadget region
\(0\,u_j\,0\).

> **Guarded-corridor theorem (candidate proof; the frozen WSTAR package
> was refutation-failed by an independent pass, a candidate verdict that
> promotes nothing).** \(w^*\) satisfies positional H1 in L577(E)'s tending
> form, and every finite binary word occurs in \(w^*\) infinitely often.
>
> **Corollary (candidate proof).** With \(Q\) the parity-vector map (L260(T1),
> tier 0) and \(\xi^* = Q^{-1}(w^*)\): \(\xi^*\) satisfies positional H1 and
> enters every nonempty finite residue cylinder infinitely often. Hence no
> nonempty event decided at any finite 2-adic level satisfies "hits \(E\)
> infinitely often \(\Rightarrow\neg\)H1" on the positional/2-adic universe.

**Proof.** Notation is L577's: \(a_k\) is the length of the 1-run starting at
\(k\), \(B_k = 3a_k - 2k\), and by L577(A) \(k\) is pd iff \(B_k \ge B_\rho\)
for every anchor \(\rho > k\) — so \(k\) is *not* pd as soon as some later
anchor \(\rho\) satisfies \(3a_\rho - 2(\rho-k) > 3a_k\). Write \(r_j\) for
the guard anchor of block \(j\), \(e_j = r_j + D_j\) for its exit; then
\(r_{j+1} = r_j + D_j + q_j + 2\). The word opens at an anchor
(\(w^*_0 = 1\)), so the blocks tile the times from 0 and L577's
initial-segment fence is satisfied trivially.

*Claim 1 (gadget regions are pd-free).* Let \(e_j \le k < r_{j+1}\). Then
\(a_k \le q_j\), since the run starting at \(k\) is cut by the 0 at
\(e_j+q_j+1\); and \(r_{j+1}-k \le q_j+2\). The letter before \(r_{j+1}\) is
0, so \(r_{j+1}\) is an anchor, of depth \(D_{j+1}\). Hence

```text
B_{r_{j+1}} - B_k = 3 D_{j+1} - 3 a_k - 2(r_{j+1} - k)
                  >= 3 D_{j+1} - 3 q_j - 2(q_j + 2)
                  =  3 D_{j+1} - 5 q_j - 4
                  =  (6 q_j + 6 j + 6) - 5 q_j - 4
                  =  q_j + 6 j + 2  >  0,
```

so \(k\) is not pd. ∎

*Claim 2 (guard-run pd times are deep).* Let \(k\) lie in guard run \(j\)
with \(a = a_k\), so \(k = r_j + D_j - a\) and \(r_{j+1} - k = a + q_j + 2\).
If \(k\) is pd then \(B_k \ge B_{r_{j+1}}\), i.e.
\(3a \ge 3D_{j+1} - 2(r_{j+1}-k)\), i.e.

```text
5 a >= 3 D_{j+1} - 2 q_j - 4 = 4 q_j + 6 j + 2 >= 6 j + 2.   ∎
```

*Claim 3 (H1, tending form).* Given \(V\), pick \(J\) with \((6J+2)/5 > V\)
and set \(K = r_J\). Every \(k \ge K\) lies in a guard run or a gadget region
of some block \(j \ge J\). Gadget-region times are not pd (Claim 1); guard-run
pd times satisfy \(a_k \ge (6j+2)/5 \ge (6J+2)/5 > V\) (Claim 2). So every pd
time \(\ge K\) is deeper than \(V\) — L577(E)'s tending form. ∎

*Claim 4 (full language, infinitely often).* \(u_j\) occurs verbatim at
positions \(e_j+1 \ldots e_j+q_j\), and each finite word equals \(u_j\) for
infinitely many \(j\). ∎

*Corollary.* If \(E \ne \emptyset\) is decided mod \(2^N\), pick an accepted
length-\(N\) word \(u\); by Claim 4 \(\sigma^k w^*\) begins with \(u\) for
infinitely many \(k\), so \(T^k \xi^* \in E\) infinitely often, while
H1\((\xi^*)\) by Claim 3. Every nonempty union of residue classes mod
\(2^N\) has Haar measure \(\ge 2^{-N} > 0\), so "nonempty" and "positive
Haar" coincide at finite level. ∎

**Trade against \(w_{FS}\), stated so neither page supersedes the other.**
\(w_{FS}\) on
[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/_index|full_entropy_corridor]]
remains the stronger *object* — it also lies in `DIV* ∩ H1` with polynomial
positional height and controlled appearance, none of which \(w^*\) claims.
\(w^*\) is the cheaper *proof*: the identical corollary from L577 (tier 1)
and L260(T1) (tier 0) alone, L260 the only author-recorded input. Promoting the
O-NEW wall through \(w_{FS}\) costs an audit of the whole corridor
construction; through \(w^*\) it costs checking the four displays above.

**Open increment (not part of the theorem).** \(w^*\) also appears to be
positionally divergent, which would extend the corollary to the
divergence-hypothesized variant "divergent and hits \(E\) i.o.
\(\Rightarrow\neg\)H1" — the form the horn wants. Measured one-density
\(0.9837\) against \(\log_3 2 = 0.6309\); per-block minima of
\(\lfloor\log_2 P_N\rfloor\) nondecreasing over the last 100 blocks at the
probed size. Sketch: over block \(j\),
\(\Delta\log_2 P \ge D_j(\log_2 3 - 1) - q_j - 2 \to \infty\). Rung:
computational evidence plus a sketch. The corridor's `DIV*` non-vacuity
clauses are unaudited here, and one normalization visibly fails on \(w^*\) as
written (\(\lfloor\log_2 P_N\rfloor\) dips to \(-2\) on the opening blocks,
so the \(P \ge 1\) band does not hold there; repairable by lengthening
\(D_1\), but unaudited). Anyone promoting this increment owes that audit.

## The surviving repaired program and bridge price

The honest replacement for O-a is the open statement:

> **AIR+ (integral-origin affine rigidity).** If an ergodic component \(\mu\)
> of a weak-* empirical limit of one positive-integer \(T_+\)-orbit has
> positive \(T_+\)-entropy, and the orbit is divergent and satisfies H1, then
> \(\mu\) is Haar on \(\mathbb Z_2\).

AIR+ is not a consequence of Rudolph--Johnson as presently formulated. Its
bridge must construct a commuting jointly invariant \(\times2,\times3\)
system, transfer entropy to one generator, reflect Haar back to the
\(\mathbb Z_2\) marginal, and use integer origin to exclude every Bernoulli
countermodel. Separately, the endgame must prove **nonlocal H1 avoidance**:
Haar weak-* behavior contradicts H1 through an unbounded-coherence event or a
uniform tail estimate, never through one finite sufficient cylinder. Until
both AIR+ and nonlocal avoidance are proved, the program is two open problems.

Rudolph's p=2, q=3 circle statement (printed p. 395 / PDF p. 1; measure
conventions in section 3, printed p. 399 / PDF p. 5) applies to a Borel
probability measure invariant under both multiplier maps and ergodic for
their generated semigroup: positive entropy for at least one generator
forces Lebesgue measure. The broader wording
"positive entropy for a semigroup element" is not supported by the inspected
source scope and would need a separately justified formulation. The
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|primary source account]]
distinguishes this circle statement from the lifted Theorem 4.9 (printed
p. 405 / PDF p. 11) and retains its notation and point-mass qualifications.
Its statements are claims checked; source proofs are not verified.
Tal's survey states that theorem and Host's
pointwise \(q^k\)-equidistribution theorem for positive-entropy ergodic
\(\times p\)-invariant measures. Neither accepts \((AB)_+\) instead of its
invariance hypotheses. Targeted searches located no Collatz-carry affine/skew
variant meeting AIR+'s statement; this is a survey-limited located absence,
not a proof of novelty.

## First increment / probes

The finite local shadow tested is

\[
 E_{\rm loc}(V,W)=\{a_0\le V,\ 3a_j-2j\le3a_0\ (1\le j\le W)\},
\]

where \(a_j\) is the one-run length at \(j\), hence \(v_2(T^j x+1)\) by
the plus run law. It is decided at finite level and decreases to the genuine
shallow-pd event as \(W\to\infty\). Exact Haar frequencies are positive on all
408 requested cells and stable by \(W=60\), but the universal cylinder
obstruction proves that positivity cannot be upgraded to sufficiency. The
second probe exhibits the \(p=1/3\) affine-balance countermodel. The third
leg is the guarded-corridor control: it builds \(w^*\) on an exact finite
prefix, verifies all four claims there (conservatively — an anchor beyond the
prefix can only add a pd killer, so "not pd" on the prefix is definitive and
the per-block pd-depth minima are under-estimates), and carries a
load-bearing mutation (a short guard \(D_{j+1}=q_j\) violates
\(3D'>5q+4\) and destroys H1 in most blocks). See `evidence/` for all three
runnable legs.

## Kill tests

- **Creature:** AIR+ consumes one realized positive-integer orbit. The ghost
  and arbitrary 2-adic Bernoulli laws cannot board. The dead finite proxy did
  not consume this datum; that is exactly why it failed.
- **Covariance:** parity conjugacy generates the Bernoulli countermodels. Any
  repaired theorem factoring only through the word shift is pre-killed.
- **Rename:** the nearest
  [[research/spine_potential/no_nontrivial_t_cycles_l526/leads/odometer_full_group_boundary/_index|odometer_full_group_boundary]]
  entry concerns amenability of multiplier-one piecewise translations, not
  empirical-measure classification. The present mechanism and obstruction are
  different.
- **Horn:** bounded-depth pd recurrence is Haar-typical, so this route cannot
  kill G2'. Zero entropy is outside AIR+.
- **Cover/carry-collapse:** neither test applies; no interval cover or
  cycle-carry collapse is claimed.

## Sign story

The +1 enters at the only lawful pinch: \((AB)_c\)'s odd branch is
\(x\mapsto3x+c\), and L577's depth coordinate comes from
\(T_+(x)+1=3(x+1)/2\). The wrong-sign mutation in the evidence fails beyond
modulus 2. The twin carries \((AB)_-\) and reads \(v_2(x-1)\), so AIR+ does
not silently transport. The false naive statement nevertheless remained too
covariant: once it forgot integer origin, both signs admitted the same
Bernoulli family.

## Reopening condition

Reopen this entry only with **both** (i) a proved integer-origin step excluding
the Bernoulli countermodels and furnishing the required higher-rank invariant
system (or a direct proof of AIR+), and (ii) a proved nonlocal Haar-vs-H1
avoidance theorem. A new finite cylinder, a restatement of \((AB)_+\), or a
bare citation of Rudolph/Host does not meet the obstruction and must not
resurface this route.

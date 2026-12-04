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
updated: 2026-12-04T06:52:07Z
---

# research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/_index|evidence/]]: Exact finite probes for the dead rj_affine mechanism: the positive
Haar frequencies of the finite-horizon shallow-record proxy with a
firing drift mutation, non-Haar Bernoulli affine-balance laws with a
firing carry-sign mutation, and the guarded-corridor control verifying
the w* claims on an exact prefix with a firing short-guard mutation.
Stdlib only; exact rational predicates.

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/failed_edges_on_cyclic_lists|failed_edges_on_cyclic_lists]]: A report on the cyclic lists of this lead's second barrier, for
every de Bruijn order of the cells. With E the number of edges whose
next term is not the image under the shortcut map, B E/N tends to
infinity for all free letters. With U the number of wrong letters,
B U/N tends to infinity for the balanced letters and B^2 U/N for
letters of bounded excess. A count of small integers that follow
long words gives all three. A second reader judged that they stand.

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

## Reported: binary digits of a confined segment

This section reports another use of Rudolph's theorem. It does not reopen
this lead, and it proves nothing about an orbit. The mechanism above asked a
\(T_+\)-invariant law on \(\mathbb Z_2\) to be Haar, and had only the balance
\((AB)_+\). The report puts the ordinary binary digits of finitely many
values of one orbit on the circle and averages over the digit position. For
those circle measures the even branch cancels in the balance, so their limits
are invariant under \(\times2\) and under \(\times3\), and Rudolph's circle
statement applies as printed. The outcome is a necessary condition for a long
confined stretch on a divergent orbit with H1: one Fourier coefficient must
differ by a fixed amount between the low digits and all the digits. No upper
bound for that difference is proved, so no orbit is excluded.

*Report, not derived here.* The statements come from two working texts. The
first holds Statements 1 and 2 and the first barrier. A second reader judged
that part correct as written, and added three things. The ranks \(J_i\) of
Statement 2 exist, but the argument gives no rate for them, for the weak
convergence, or for the approach to the constant. The ergodic decomposition
for the joint action and the affinity of entropy over it are used as standard
facts; neither the author nor that reader checked them against a text, and
the library's page for Rudolph's theorem does not state them. And that
reader repeated the exact replay of the first barrier for \(d=5\) and
\(d=10\) with a program of its own. The second text holds Statements 3 and
4, the second barrier and the further statements at the end. No second
reader has read its arguments. The finite replays are computed; no program
for them is in the repository, and the figures were not rerun. The
verification recorded under `evidence/verify/` did not read this section,
and nothing in it has a tier.

**Notation.** Letters in this section are local to it. \(T=T_+\),
\(\alpha=\log_2 3\), \(H_2(x)=-x\log_2x-(1-x)\log_2(1-x)\), \(m\) is Lebesgue
probability on the circle \(\mathbb R/\mathbb Z\), and \(\delta_0\) is the
point mass at 0. \(B\) is a bit length, not the score \(B_k\) of the proof
above. For a finite set \(S\) of positive integers whose set \(U\) of odd
elements is not empty, put

\[
 \varepsilon(S)=\frac{|S\setminus T(S)|}{|S|},\qquad
 \nu_{S,r}=\frac1{|U|\,r}\sum_{x\in U}\sum_{j=1}^{r}\delta_{x/2^j\bmod1},
 \qquad C_r(S)=\int\cos(2\pi z)\,d\nu_{S,r}(z).
\]

\(\varepsilon(S)\) is the share of the points of \(S\) that have no
predecessor in \(S\); \(N\) distinct consecutive values of one orbit have
\(\varepsilon\le1/N\). The binary expansion of \(x/2^j\bmod1\) is the digits
\(j-1,\ldots,0\) of \(x\), so \(\nu_{S,r}\) reads the lowest \(r\) digits of
the odd points, and \(C_r(S)\) is its first cosine coefficient. On an orbit
\(x_t=T^t(n)\) the depth is \(a_t=v_2(x_t+1)\): it is the run length \(a_k\)
above, and it is written \(d_t\) on the pages of L13495. The pd times and H1
are those of L527, and \(R_n(X)\) is the length of the longest run of
consecutive values at most \(X\), as on L13495's page. A **segment** is a set
of \(N\) distinct successive values \(x_0,\ldots,x_{N-1}\) of one orbit of
\(T\). The **quadratic statement** is that every divergent orbit with H1 has
\(R_n(X)/\sqrt X\to0\).

**Statement 1 (two invariances and a Lebesgue part).** Let \(S_i\) be finite
sets of positive integers with \(\varepsilon(S_i)\to0\) and
\(\liminf_i|U_i|/|S_i|>0\). Then for every sequence of integers
\(r_i\to\infty\), every weak limit of the measures \(\nu_{S_i,r_i}\) is
invariant under \(\times2\) and under \(\times3\). If also
\(S_i\subset[1,2^{B_i})\) with \(B_i\to\infty\), and \(r_i=B_i\), then every
such limit \(\nu\) satisfies \(\nu\ge\delta\,m\) as measures, where
\(\delta=\liminf_i\log_2|U_i|/B_i\).

**Statement 2 (one divergent orbit with H1).** Let the orbit of \(n\) be
divergent and satisfy H1. Suppose that there are intervals of times
\([s_i,s_i+N_i)\) with \(N_i\to\infty\), and reals \(X_i\), such that
\(x_t\le X_i\le C N_i^2\) on the interval, for one constant \(C\). Such
intervals exist exactly when \(R_n(X)/\sqrt X\) does not tend to 0. Let
\(S_i\) be the set of the \(N_i\) values and
\(B_i=\lceil\log_2(X_i+1)\rceil\). Then \(|U_i|/N_i\to1/\alpha\); every weak
limit of \(\nu_{S_i,B_i}\) dominates \(m/2\); there are integers
\(J_i\to\infty\) with \(J_i=o(B_i)\) such that every weak limit \(\lambda\) of
\(\nu_{S_i,J_i}\) satisfies \(\lambda\ge(2\alpha/5)\,\delta_0\); and for
these \(J_i\)

\[
 \liminf_i\big(C_{J_i}(S_i)-C_{B_i}(S_i)\big)\ \ge\ \frac{2\alpha-3}{4}
 =0.04248...\ >\ \frac1{24}.
\]

**Statement 3 (a larger gap).** Let \(\theta_0=0.4516320444...\) be the root
in \((0,1/\alpha)\) of

\[
 (1-\theta)\,H_2\!\Big(\frac{1/\alpha-\theta}{1-\theta}\Big)=\frac12 ;
\]

it is the number written `f*` in section 7 of L13495's proof page. In the
setting of Statement 2, pass to a subsequence along which the laws of the
parity words of the segments converge (the laws \(\mu_{S_i}\) of the
argument below) and \(C_{B_i}(S_i)\) converges, to a limit \(b\). Then
\(b\le1/2\), for each fixed rank \(r\) the numbers \(C_r(S_i)\) converge to a
limit \(c_r\), and

\[
 \liminf_{r\to\infty}c_r\ \ge\ \frac{\alpha(2-\theta_0)}{4},\qquad
 \liminf_{r\to\infty}(c_r-b)\ \ge\ G_0=\frac{\alpha(2-\theta_0)}{4}-\frac12
 =0.11352...\ >\ \frac19 .
\]

Consequently there are integers \(J_i\to\infty\) with \(J_i=o(B_i)\) and
\(\liminf_i(C_{J_i}(S_i)-C_{B_i}(S_i))\ge G_0\) along that subsequence. The
low-rank measures, with the limits taken in this order, keep the atom of
Statement 2, of mass at least \(2\alpha/5=0.633985...\) at 0, and have in
addition a Lebesgue part of weight at least \(1-\alpha\theta_0=0.284180...\).

**Statement 4 (the digits of a parity law of positive entropy).** Let \(\xi\)
be a stationary ergodic law on two-sided binary sequences \((w_t)\) with
positive entropy. Read \(w_0,w_1,\ldots\) as the parity word of a point
\(z\in\mathbb Z_2\), write \([z]_j\) for the residue of \(z\) in \([0,2^j)\),
and let \(\nu_{\xi,r}\) be the law of \([z]_j/2^j\bmod1\) when \(z\) is drawn
under \(\xi\) conditioned on \(w_0=1\) and \(j\) is uniform in
\(1,\ldots,r\). Then \(\nu_{\xi,r}\to m\) as \(r\to\infty\).

**What a bound would give.** Statements 2 and 3 are lower bounds for the
difference \(C_J-C_B\) on a hypothetical orbit. An upper bound on segments
would therefore exclude such an orbit. Two forms are stated.

- From Statement 2. Suppose that for some \(\kappa<(2\alpha-3)/4\) the
  following holds: for every \(c>0\), every sequence of segments
  \(S_i\subset[1,2^{B_i})\) with \(B_i\to\infty\) and
  \(N_i\ge c\,2^{B_i/2}\), whose starts may change with \(i\), and every
  sequence of integers \(J_i\to\infty\) with \(J_i=o(B_i)\), one has
  \(\limsup_i(C_{J_i}(S_i)-C_{B_i}(S_i))\le\kappa\). Then the quadratic
  statement holds. The first text proposed \(\kappa=1/25\).
- From Statement 3. It is enough to have the following for some
  \(\kappa<G_0\), and the second text states it with \(\kappa=1/9\). Take
  segments as before that also satisfy, for each fixed \(k\ge1\),
  \(\liminf_iN_i^{-1}\#\{t<N_i:2^k\mid x_t+1\}\ge2/5\). On every subsequence
  along which \(C_{B_i}(S_i)\to b\) and \(C_r(S_i)\to c_r\) for each fixed
  \(r\), one has \(\liminf_{r\to\infty}(c_r-b)\le\kappa\).

In both cases the reason is the same. If the quadratic statement fails on a
divergent orbit with H1, the intervals of Statement 2 are segments with
\(N_i\ge c\,2^{B_i/2}\) for a fixed \(c>0\), because
\(2^{B_i}\le4X_i\le4CN_i^2\). They satisfy the condition on \(2^k\mid x_t+1\)
by the count of pd times and H1, as the argument for Statement 3 shows. Then
Statement 2 or Statement 3 contradicts the bound. Neither bound is proved,
and the corpus has no proof of the quadratic statement:
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0) bounds the residence of a divergent orbit with H1 by the exponent 0.5768..., which is above 1/2]].

**First barrier (unions of pieces of orbits).** The bound \(1/25\) is false
for sets that are not single segments, even when \(B_i\varepsilon(S_i)\)
stays bounded. There are sets \(S_i\subset[1,2^{B_i})\) of positive integers,
with \(B_i\to\infty\), \(|S_i|/2^{B_i/2}\to\infty\),
\(|U_i|/|S_i|\to1/\alpha\) and \(B_i\varepsilon(S_i)\to68/3\), and integers
\(J_i\to\infty\) with \(J_i=o(B_i)\), such that

\[
 \liminf_i\big(C_{J_i}(S_i)-C_{B_i}(S_i)\big)\ \ge\ \frac{25\alpha-36}{48}
 =0.0755...\ >\ \frac1{25}.
\]

Each \(S_i\) is a union of \(2^{B_i/2}\) pieces of orbits of positive
integers, each piece of about \(3B_i/68\) steps. Every pd time of these
orbits among the sampled positions has depth at least \(1/25\) of the length
of the first run of odd values, which tends to infinity.

**Second barrier (cyclic lists that pass every congruence test).** There are
integers \(B\to\infty\) and \(J\to\infty\) with \(J=o(B)\), and cyclic lists
\((y_t)_{t\bmod N}\) of distinct integers in \([1,2^B)\), with the following
properties. Here \(s^*=(3/5)H_2\big((1/\alpha-2/5)/(3/5)\big)=0.576850...\)
is the exponent of L13495.

- \(\log_2N/B\to s^*\), and the number of odd \(y_t\) differs from
  \(N/\alpha\) by at most 2.
- \(T^k(y_t)\equiv y_{t+k}\pmod{2^j}\) for every \(t\) and all integers
  \(j\ge1\), \(k\ge0\) with \(j+k\le B\).
- \(\liminf(C_J-C_B)\ge s^*+2\alpha/5-1=0.2108356...>1/5\), where \(C_r\) is
  computed from the integers \(y_t\).
- At least \(\lfloor N/(4B)\rfloor\) of the \(y_t\) have no predecessor under
  \(T\) in the list.

The \(y_t\) are the residues modulo \(2^B\) of the successive points of one
cycle of \(T\) on the positive rationals with odd denominator, and all the
points of that cycle lie in \([1,2^B)\).
[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/failed_edges_on_cyclic_lists|A later report, which a second reader judged to stand, counts the edges of these lists with \(y_{t+1}\ne T(y_t)\): their number \(E\) has \(BE/N\to\infty\) for every order of the cells and every choice of the free letters, and \(\sum_zg_S(z)^2=2E\)]].

**What a proof must use.** For a cyclic list as in the second barrier put
\(w_t=y_t\bmod2\). For every integer \(y\) of parity \(w\),
\(2T(y)=3^{w}y+w\). So the congruences give
\(2y_{t+1}\equiv3^{w_t}y_t+w_t\pmod{2^B}\), and

\[
 \frac{2y_{t+1}-3^{w_t}y_t-w_t}{2^B}
\]

is an integer. It is 0 exactly when \(y_{t+1}=T(y_t)\). On a segment it is 0
on every edge. On the lists of the second barrier it is not 0 on at least
\(\lfloor N/(4B)\rfloor\) edges, while every congruence with \(j+k\le B\)
holds, the odd fraction is critical and the gap exceeds \(1/5\). So an upper
bound for the gap on segments cannot follow from the two invariances, from
the Lebesgue part and the atom, or from the congruences modulo \(2^j\) along
the list. It must use that this integer vanishes on every edge: the next
value is the ordinary integer \(T(y_t)\), not only its residue.

**Argument for Statement 1.** *Stationarity.* Let \(P\) be the uniform law on
\(S\). The signed measure \(T_*P-P\) has mass
\((\#\{x\in S:T(x)=y\}-1_S(y))/|S|\) at \(y\). It is negative only at the
points of \(S\setminus T(S)\), where it is \(-1/|S|\), and it has total mass
zero. So \(|E_P\phi(Tx)-E_P\phi(x)|\le2\|\phi\|_\infty\,\varepsilon(S)\) for
every bounded \(\phi\).

*Doubling.* Let \(\mu^0\) and \(\mu^1\) be the parts of
\(\frac1{|S|r}\sum_{x\in S}\sum_{j=1}^r\delta_{x/2^j\bmod1}\) that come from
the even and from the odd \(x\), so that \(\nu_{S,r}=(|S|/|U|)\,\mu^1\). The
map \(\times2\) sends \(\delta_{x/2^j}\) to \(\delta_{x/2^{j-1}}\). So
\((\times2)_*\mu^a\) and \(\mu^a\) differ only in the terms of rank 0 and of
rank \(r\), and for a continuous \(f\) their integrals differ by at most
\(2\|f\|_\infty/r\). Every limit is invariant under \(\times2\); this uses
\(r_i\to\infty\) only.

*Tripling.* Let \(f\) be Lipschitz on the circle and apply stationarity to
\(\phi(x)=\frac1r\sum_{j=1}^rf(2x/2^j)\). First,
\(E_P\phi(x)=\int f\,d(\times2)_*(\mu^0+\mu^1)\), which is within
\(2\|f\|_\infty/r\) of \(\int f\,d(\mu^0+\mu^1)\). Next, in \(E_P\phi(Tx)\)
an even \(x\) has \(2T(x)=x\), so the even points give exactly
\(\int f\,d\mu^0\). An odd \(x\) has \(2T(x)=3x+1\), and
\(f((3x+1)/2^j)\) differs from \(f(3x/2^j)\) by at most
\(\mathrm{Lip}(f)\,2^{-j}\), so the odd points give
\(\int f\,d(\times3)_*\mu^1\) up to \((|U|/|S|)\,\mathrm{Lip}(f)/r\). The even
parts cancel, and

\[
 \Big|\int f\,d\big((\times3)_*\mu^1-\mu^1\big)\Big|
 \le2\|f\|_\infty\big(\varepsilon(S)+1/r\big)
 +\frac{|U|}{|S|}\,\frac{\mathrm{Lip}(f)}{r}.
\]

Divide by \(|U|/|S|\), which is bounded below. The right side tends to 0, and
Lipschitz functions determine a measure. This is where the report leaves
\((AB)_+\): the balance is used after the average over the digit position
\(j\), and in that average the translation by \(2^{-j}\) that the \(+1\)
causes disappears.

*The Lebesgue part.* Let \(S\subset[1,2^B)\) and \(r=B\). Write a uniform
point \(x\) of \(U\) as a word \(W\) of \(B\) binary digits, the highest
first, padded with zeros on the left. \(W\) determines \(x\), so its entropy
is \(\log_2|U|\). Append zeros on the right. The digits \(j-1,\ldots,0\) of
\(x\), followed by zeros, are the tail of this sequence from position
\(B-j\), and their binary value is \(x/2^j\bmod1\). So \(\nu_{S,B}\) is the
image under binary evaluation of the law \(\rho_S\) of that tail, when the
position is uniform in \(0,\ldots,B-1\). Fix \(k\). For each of the \(k\)
offsets cut \(W\) into consecutive blocks of \(k\) digits; fewer than \(2k\)
digits are left over at the two ends. Subadditivity of entropy at each
offset, summed over the offsets, gives
\(k\log_2|U|\le\sum_{s=0}^{B-k}H(W_s\cdots W_{s+k-1})+2k^2\). The first \(k\)
letters of the tail at a uniform position have an entropy \(H_k(\rho_S)\)
that is at least the mean over the positions of the entropies at each
position, because entropy is concave. Hence

\[
 H_k(\rho_S)\ \ge\ \frac{k\log_2|U|-2k^2}{B}.
\]

Take a limit \(\rho\) of the laws \(\rho_{S_i}\) along a subsequence on which
\(\nu_{S_i,B_i}\to\nu\). Moving the position by one changes \(\rho_S\) by at
most \(1/B\) in total variation, so \(\rho\) is invariant under the shift.
Probabilities of cylinders pass to the limit, so \(H_k(\rho)\ge k\delta\) for
each \(k\), and the entropy of \(\rho\) under the shift is at least
\(\delta\). Binary evaluation is continuous; it sends \(\rho\) to \(\nu\) and
the shift to \(\times2\). It loses no entropy: the half-open dyadic interval
of length \(2^{-k}\) that holds a point leaves at most two possibilities for
the first \(k\) letters, so \(H_k(\rho)\le H_\nu(\mathcal D_k)+1\) for the
partition \(\mathcal D_k\) into those intervals, which is the join of \(k\)
preimages of \(\mathcal D_1\) under \(\times2\). Hence \(\nu\) has entropy at
least \(\delta\) under \(\times2\).

Now decompose \(\nu\) into components that are ergodic for the joint action
of \(\times2\) and \(\times3\). This needs both invariances.
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|Rudolph's circle statement for the multipliers 2 and 3, as the library holds it, gives entropy zero under each multiplier to every jointly invariant and jointly ergodic Borel probability other than Lebesgue measure]].
Lebesgue measure has entropy 1 under \(\times2\), and entropy is affine over
the decomposition. So the weight of \(m\) in \(\nu\) equals the entropy of
\(\nu\) under \(\times2\), which is at least \(\delta\). The integers enter
at the equality \(H(W)=\log_2|U|\): the points are distinct integers below
\(2^B\).

**Argument for Statement 2.** *The equivalence.* If
\(R_n(X_i)\ge c\sqrt{X_i}\) along \(X_i\to\infty\), take a run of
\(N_i=R_n(X_i)\) values at most \(X_i\) and \(C=1/c^2\). Conversely the
intervals give \(R_n(X_i)\ge N_i\ge\sqrt{X_i/C}\), and \(X_i\ge N_i\) because
the values are distinct.

*The odd fraction and the bit length.* The values of a divergent orbit are
distinct, so \(\varepsilon(S_i)\le1/N_i\). Drop the index \(i\) and write
\(s\) for \(s_i\). The product formula, Lemma 1 of
[[theory/g1_tower/L13495_h1_residence_exponent/_proof|the proof page of L13495, whose Lemmas 1 and 3 hold on every orbit]],
gives

\[
 \log_2(x_{s+N}/x_s)=\alpha|U|-N+\sum_{x\in U}\log_2\big(1+1/(3x)\big).
\]

The left side is \(O(B)\) in absolute value, because \(1\le x_s\le X\) and
\(1\le x_{s+N}\le(3X+1)/2\). The sum is at most \((1+\ln N)/(3\ln2)\),
because the \(x\) are distinct positive integers. And
\(B\le2\log_2N+O(1)\), because \(X\le CN^2\). So \(|U|/N\to1/\alpha\) and
\(\liminf\log_2|U|/B\ge1/2\). Statement 1 applies with \(\delta\ge1/2\).

*The atom.* Lemma 3 of the same page gives at least
\(2N/5-(3/5)\log_2((3X+3)/2)\) pd times in the interval. By H1 the number
\(A_j\) of pd times of depth below \(j\) on the whole orbit is finite for
each \(j\). For large \(i\) let \(J_i\) be the largest integer
\(j\le\sqrt{B_i}\) with \(A_j\le\sqrt{N_i}\). Then \(J_i\to\infty\) and
\(J_i=o(B_i)\), and at least \(2N_i/5-O(B_i)-\sqrt{N_i}\) times of the
interval are pd of depth at least \(J_i\). At such a time
\(x_t\equiv-1\pmod{2^j}\) for every \(j\le J_i\), so \(x_t\) is odd and
\(x_t/2^j\bmod1=1-2^{-j}\). The average of \(\delta_{1-2^{-j}}\) over
\(j\le J_i\) tends to \(\delta_0\). These points are a share at least
\(2\alpha/5-o(1)\) of \(U_i\). The factor \(\alpha\) is the passage from all
times to odd times.

*One coefficient.* Let \(\tau\) be a probability on the circle that is
invariant under \(\times2\) and \(\times3\), and
\(c_\tau=\int\cos(2\pi z)\,d\tau\). Its cosine integrals at the frequencies
1, 2, 3 and 4 are all equal to \(c_\tau\). Integrating
\(\big|\sum_{h=0}^4e^{2\pi ihz}\big|^2\ge0\) gives \(5+20c_\tau\ge0\), so
\(c_\tau\ge-1/4\). The measure \(\lambda-(2\alpha/5)\delta_0\) is positive,
invariant and of mass \(1-2\alpha/5\), so
\(c_\lambda\ge2\alpha/5-(1-2\alpha/5)/4\). And \(\nu\ge m/2\), with
\(\int\cos(2\pi z)\,dm=0\), gives \(c_\nu\le1/2\). Along a subsequence that
attains the lower limit and on which both measures converge, the difference
is at least \(2\alpha/5-(1-2\alpha/5)/4-1/2=(2\alpha-3)/4\). Finally
\(3^{12}>2^{19}\) gives \(\alpha>19/12\), which is the comparison with
\(1/24\).

*The constant is the best that the invariances give.* The measures
\(\nu=(m+\delta_0)/2\) and
\(\lambda=(2\alpha/5)\delta_0+(1-2\alpha/5)m_5\), where \(m_5\) is uniform on
the four nonzero fifths of the circle, are invariant under both maps and
attain equality. So no classification of the invariant measures improves the
constant of Statement 2. Statement 3 improves it by using the parity words of
the segment.

**Argument for Statement 4.** *The parity bijection.* If two points of
\(\mathbb Z_2\) differ by \(2^ay\), they have the same first \(a\) parities,
and their images under \(T^a\) differ by \(3^sy\), with \(s\) the number of
ones among those parities: an even step halves the difference and an odd step
multiplies it by \(3/2\). When \(y\) is odd the two images have different
parities. So the first \(k\) parities of \(z\) determine \([z]_k\) and are
determined by it. This is the finite parity-vector bijection used above.

*Few words are unlikely.* Let \(h\) be the entropy of \(\xi\) and fix
\(0<\gamma<\eta<h\). For \(a\ge0\) and \(k\ge1\) let \(P_{a,k}\) be the
conditional probability, given all the letters before time \(a\), of the word
that occurs at the times \(a,\ldots,a+k-1\). Then \(-\log_2P_{a,k}\) is a sum
of \(k\) shifts of the function
\(-\log_2\xi(w_0\mid w_{-1},w_{-2},\ldots)\), whose mean is \(h\). By
Birkhoff's ergodic theorem \(\Pr(P_{a,k}>2^{-\eta k})\to0\) as
\(k\to\infty\), and by stationarity this probability does not depend on
\(a\). Now let a list of at most \(2^{\gamma k}\) words of length \(k\) be
chosen as a function of the letters before time \(a\). The probability that
the word at time \(a\) is in the list is at most

\[
 \epsilon_k=\Pr\big(P_{0,k}>2^{-\eta k}\big)+2^{-(\eta-\gamma)k}\to0,
\]

because the listed words of conditional probability at most \(2^{-\eta k}\)
have total conditional probability at most \(2^{\gamma k}2^{-\eta k}\).

*From digits to words.* Fix a rank \(j\ge k\) and put \(a=j-k\). The first
\(k\) binary digits of \([z]_j/2^j\) are the digits \(j-1,\ldots,a\) of
\(z\); they are the residue \([y]_k\), where \(z=[z]_a+2^ay\). The letters
\(w_0,\ldots,w_{a-1}\) determine \([z]_a\), and
\(T^a(z)=T^a([z]_a)+3^sy\). So, given the letters before time \(a\), the
residue \([y]_k\) determines \([T^az]_k\) and conversely, and \([T^az]_k\)
corresponds to the letters \(w_a,\ldots,w_{a+k-1}\). A list of at most
\(2^{\gamma k}\) beginnings of length \(k\) of the digit sequence therefore
becomes a list of at most \(2^{\gamma k}\) words at time \(a\), chosen from
the past. Its probability is at most \(\epsilon_k\), and at most
\(\epsilon_k/\xi(w_0=1)\) after conditioning on \(w_0=1\).

*The limit.* Let \(\rho\) be a limit, as \(r\to\infty\), of the laws of the
digit sequences: the digits \(j-1,\ldots,0\) of \(z\) followed by zeros, with
\(j\) uniform in \(1,\ldots,r\) and \(z\) conditioned on \(w_0=1\). The ranks
\(j<k\) have a share \(k/r\to0\), so every set of at most \(2^{\gamma k}\)
cylinders of length \(k\) has \(\rho\)-probability at most
\(\epsilon_k/\xi(w_0=1)\). The image \(\nu\) of \(\rho\) under binary
evaluation is a limit of the \(\nu_{\xi,r}\). It is invariant under
\(\times2\) and \(\times3\) by the argument for Statement 1, applied to the
residues \([z]_j\); there is no stationarity error, because the law of \(z\)
is invariant under \(T\). Suppose that \(\nu\ne m\). By the ergodic
decomposition and Rudolph's statement, \(\nu=\kappa m+(1-\kappa)\sigma\) with
\(\kappa<1\) and \(\sigma\) an invariant probability of entropy 0 under
\(\times2\). So \(H_\sigma(\mathcal D_k)=o(k)\). The intervals of
\(\mathcal D_k\) of \(\sigma\)-mass below \(2^{-\gamma k/2}\) have total
\(\sigma\)-mass at most \(H_\sigma(\mathcal D_k)/(\gamma k/2)=o(1)\). The
other intervals number at most \(2^{\gamma k/2}\), and their preimage under
binary evaluation lies in at most \(2\cdot2^{\gamma k/2}\) cylinders of
length \(k\). For large \(k\) these are at most \(2^{\gamma k}\) cylinders of
\(\rho\)-probability at least \((1-\kappa)(1-o(1))\), which contradicts the
bound \(\epsilon_k/\xi(w_0=1)\to0\). So every limit is \(m\).

**Argument for Statement 3.** *A stationary law from a segment.* For a
segment \(x_0,\ldots,x_{N-1}\) below \(2^B\) put \(w_t=x_t\bmod2\). Let
\(\mu_S\) be the stationary law on two-sided binary sequences obtained by
repeating the word \(w_0\cdots w_{N-1}\) with period \(N\) and starting at a
uniform time. Its windows of length \(B\) that start at the times
\(0,\ldots,N-B\) are the parity words of the \(x_t\). These are distinct,
because distinct positive integers below \(2^B\) have distinct parity words
of length \(B\). So the window of length \(B\) has entropy
\(H_B(\mu_S)\ge\frac{N-B+1}{N}\log_2(N-B+1)\). By stationarity and
subadditivity \(H_B\le(B/k)H_k+k\) for \(k\le B\). Let \(\mu\) be a limit of
the laws \(\mu_{S_i}\) of the segments of Statement 2. Then
\(H_k(\mu)/k\ge\liminf_i\log_2N_i/B_i\ge1/2\) for every \(k\), so the
entropy \(h_\mu\) of \(\mu\) is at least \(1/2\). Also
\(\mu(w_0=1)=1/\alpha\).

*The all-one sequence.* By the count of pd times, at least
\(2N_i/5-O(B_i)\) times of the interval are pd. By H1, for each fixed \(k\)
all but finitely many pd times of the orbit have depth at least \(k\), and a
time of depth at least \(k\) is followed by \(k\) odd values, itself
included. So \(\mu(w_0=\cdots=w_{k-1}=1)\ge2/5\) for every \(k\). By
stationarity the all-one sequence has a \(\mu\)-mass \(\theta\ge2/5\).

*The components of positive entropy.* Decompose \(\mu\) into laws \(\xi\)
that are ergodic under the shift in time. Let \(s\) be the \(\mu\)-probability
that \(w_0=1\) and the component has positive entropy, and \(z_+\) the same
with \(w_0=0\). The entropy of \(\xi\) is at most \(H_2(\xi(w_0=1))\),
entropy is affine over the decomposition, and \(H_2\) is concave. So

\[
 \frac12\le h_\mu\le(s+z_+)\,H_2\!\Big(\frac{s}{s+z_+}\Big)
 \le\Big(s+1-\frac1\alpha\Big)\,H_2\!\Big(\frac{s}{s+1-1/\alpha}\Big).
\]

The last step uses \(z_+\le1-1/\alpha\) and that \((s+z)H_2(s/(s+z))\)
increases in \(z\). It increases in \(s\) as well. At \(s=1/\alpha-\theta\)
the right side is the expression that defines \(\theta_0\), and it equals
\(1/2\) at \(\theta=\theta_0\). Hence \(s\ge1/\alpha-\theta_0\).

*The limits of the digit measures.* For a fixed rank \(r\) the measure
\(\nu_{S_i,r}\) depends only on the parity words of length \(r\) of the odd
values, by the parity bijection. So \(\nu_{S_i,r}\) converges to the measure
\(\nu_{\mu,r}\) that Statement 4 defines, with \(\mu\) in place of \(\xi\),
and \(C_r(S_i)\to c_r=\int\cos(2\pi z)\,d\nu_{\mu,r}\). Conditioning on
\(w_0=1\) gives the component \(\xi\) the weight \(\alpha\,\xi(w_0=1)\). Let
\(r\to\infty\). The components of positive entropy contribute
\(\alpha s\,m\), by Statement 4 and dominated convergence. The all-one
sequence is the parity word of \(z=-1\), whose residues give the points
\(1-2^{-j}\); it contributes \(\alpha\theta\,\delta_0\). What is left has
mass \(1-\alpha\theta-\alpha s\). Every limit of the whole measure is
invariant under \(\times2\) and \(\times3\), and so are \(m\) and
\(\delta_0\); so every limit of what is left is invariant, and its cosine
integral is at least \(-1/4\) times its mass. Therefore

\[
 \liminf_{r\to\infty}c_r\ \ge\ \alpha\theta-\frac{1-\alpha\theta-\alpha s}{4}
 =\frac{5\alpha\theta+\alpha s-1}{4}\ \ge\ \frac{\alpha(2-\theta_0)}{4},
\]

by \(\theta\ge2/5\) and \(s\ge1/\alpha-\theta_0\). The same two bounds give
the masses \(2\alpha/5\) and \(1-\alpha\theta_0\) of the atom and of the
Lebesgue part. At full length Statement 1 gives \(\nu\ge m/2\) for every
limit of \(\nu_{S_i,B_i}\), so \(b\le1/2\). For the last sentence of the
statement choose \(J_i\to\infty\) so slowly that \(J_i=o(B_i)\) and
\(C_{J_i}(S_i)-c_{J_i}\to0\); the convergence at each fixed rank allows it.

*The comparison with 1/9.* \(3^{631}>2^{1000}\) gives \(1/\alpha<0.631\). The
inequality \(545^{545}<2^{500}\,176^{176}\,369^{369}\) says that the
expression that defines \(\theta_0\) is below \(1/2\) at \(\theta=0.455\)
when \(0.631\) replaces \(1/\alpha\). The expression increases with that
parameter and decreases in \(\theta\), so \(\theta_0<0.455\). With
\(\alpha>19/12\) this gives \(G_0>(19/12)(2-0.455)/4-1/2>1/9\).

**Argument for the first barrier.** Let \(d\) run through the multiples of 5.
Put \(g=7d/5\), \(L=d+g\) and \(\ell=L+d+1\). Take the binary word
\(w=1^d\,v\,1^d\,0\) of length \(\ell\), where \(v\) has length \(g\), begins
and ends with 0, and is otherwise a piece of a sequence that is generic for
the Bernoulli law with \(\Pr(1)=(12/\alpha-5)/7\). Then the share of ones
among the first \(L\) letters tends to \(1/\alpha\).

Let \(r_0\in[0,2^\ell)\) be the residue whose parity word is \(w\). Put
\(b=8\ell\), \(B=2b\) and \(Q=2^{12\ell}\). For \(0\le k<2^b\) the start
\(r_0+2^\ell(Q+k)\) has the parity word \(w\) as well, and for
\(0\le t\le L\) its value after \(t\) steps is

\[
 x_t(k)=T^t(r_0)+s_t\,(Q+k),\qquad s_t=3^{o_t}2^{\ell-t},
\]

where \(o_t\) is the number of ones among the first \(t\) letters of \(w\).
The reason is that the difference of two points with the same parity word,
here \(2^\ell(Q+k)\) at the start, is halved at an even step and multiplied
by \(3/2\) at an odd step. Both \(s_t\) and \(T^t(r_0)+1\) are at most
\(3^\ell\). So \(0\le T^t(r_0)+s_tk<Q\) and \(x_t(k)<(3^\ell+1)Q<2^B\).
Dividing \(x_t(k)\) by \(Q\) gives the quotient \(s_t\), whose 2-adic
valuation \(\ell-t\) gives \(t\); the remainder then gives \(k\). So the
values \(x_t(k)\), for \(0\le t\le L\) and \(0\le k<2^b\), are pairwise
distinct.

Let \(S\) be the set of the \(L\,2^b\) values with \(t<L\). The values with
\(t=L\) are not in \(S\), so the points of \(S\) with no predecessor in
\(S\) are exactly the \(2^b\) starts. Hence \(\varepsilon(S)=1/L\) and
\(B\,\varepsilon(S)=16\ell/L=68/3+20/(3d)\). Also \(|S|=L\,2^{B/2}\),
\(|U|/|S|\to1/\alpha\) and \(\log_2|U|/B\to1/2\). Take
\(J=\lfloor\sqrt d\rfloor\). On each piece the positions \(t\le d-J\) have
depth \(d-t\ge J\). As in Statement 2, every low-rank limit then has mass at
least \(\lim d\,2^b/|U|=5\alpha/12\) at 0. Since \(\varepsilon(S)\to0\),
Statement 1 applies, every full-length limit dominates \(m/2\), and the step
with one coefficient gives the gap
\(5\alpha/12-(1-5\alpha/12)/4-1/2=(25\alpha-36)/48\). From \(\alpha>19/12\),
\((25\alpha-36)/48>43/576>1/25\).

*Depths of the pd times.* Position \(L\) starts the second run \(1^d0\) and
has depth exactly \(d\). A pd time \(t\) with \(d\le t<L\) has
\(3a_t\ge3d-2(L-t)\ge3d-2g=d/5\). A pd time \(t<d\) has \(a_t=d-t\) and
\(L-t=g+a_t\), so \(5a_t\ge3d-2g=d/5\). So every pd time among the sampled
positions has depth at least \(d/25\); later values of the orbit can only
remove pd times.

*Computed.* The first text reports an exact iteration for \(d=5\) and
\(d=10\) at the two extreme values of \(k\), for all 32 and all 4096 words
\(v\) with zero ends: the parities, the bound \(2^B\) and the quotients by
\(Q\). The second reader repeated it with a program of its own, at
\(L=12\), \(B=288\) and at \(L=24\), \(B=560\). Neither program is in the
repository, and the figures were not rerun.

**Argument for the second barrier.** *Cells.* Let \(L\) run through the
multiples of 5 for which the fractional part of \(L/\alpha\) lies in
\([1/4,3/4]\); there are infinitely many, because \(1/\alpha\) is irrational.
Put \(d=2L/5\), \(g=L-d-4\) and \(a=\lfloor L/\alpha\rfloor\). A **cell** is
a word \(1^d\,0\,v\,0\,e\,0\) of length \(L\), where \(v\) is any word of
length \(g\) with \(a-d\) ones and \(e\) is one letter, the **free letter**.
For large \(L\), \(a-d<d\), so a run of \(d\) ones occurs only at the start
of a cell. Let \(A=\binom{g}{a-d}\) be the number of words \(v\). Then
\(\log_2A/L\to s^*\).

*The tape.* Put \(n=L\), \(B=(n+2)L\), \(M=A^n\) and \(N=LM\). Arrange the
words \(v\) along a cyclic de Bruijn sequence of order \(n\) over the
alphabet of the \(A\) words: a cyclic sequence of \(M\) cells in which every
\(n\)-tuple of words \(v\) occurs exactly once in consecutive cells. It
exists by an Euler circuit on the graph of overlaps. Then a window of
\((n+1)L\) letters of the cyclic tape determines its position, whatever the
free letters are: a run of \(d\) ones gives its phase in the cell, it holds
\(n\) complete cells, and their words \(v\) occur at one place only. Choose
the free letters so that the tape has \(K=\lfloor N/\alpha\rfloor-1\) ones.
Then \(K-aM\) cells have \(e=1\), a share \(\beta\) that lies in
\([1/5,4/5]\) for large \(L\). Place them as
\(e_i=\lfloor(i+1)\beta\rfloor-\lfloor i\beta\rfloor\) in cell \(i\), so that
any \(c\) consecutive cells hold between \(c\beta-1\) and \(c\beta+1\) free
ones.

*The list.* Let \(y_t\in[0,2^B)\) be the residue whose parity word is the
\(B\) letters of the tape from position \(t\). It is positive, because the
word contains a one. The words at \(t\) and at \(t+k\) overlap in \(B-k\)
letters, so \(T^k(y_t)\equiv y_{t+k}\pmod{2^{B-k}}\) for \(k<B\), which
gives every congruence with \(j+k\le B\). The \(y_t\) are distinct modulo
\(2^{B-1}\), because \(B-1\ge(n+1)L\). Exactly \(K\) of them are odd. And
\(\log_2N/B=(\log_2L+L\log_2A)/((L+2)L)\to s^*\). All this holds for every
choice of the free letters.

*Broken edges.* Cut the cells into consecutive groups of \(4(n+2)\) cells. A
group has \(4B\) letters, and there are \(\lfloor N/(4B)\rfloor\) groups. In
each group take the ten consecutive cells that begin \(n+2\) cells after the
start of the group. Their free letters are not all equal, because their sum
is within 1 of \(10\beta\), which lies in \([2,8]\). Take two adjacent cells
among them with different free letters, and let \(u\) be the position of the
first of these two letters. The residue \(y_{u-B}\) depends only on the \(B\)
letters before \(u\), which lie in the same group. Exchange the two letters,
if needed, so that the letter at \(u\) differs from the parity of
\(T^B(y_{u-B})\). This keeps the number of ones. If \(y_{t+1}=T(y_t)\) held
for every \(t\) from \(u-B\) to \(u-1\), then \(y_u=T^B(y_{u-B})\) would have
the parity of the letter at \(u\). So some edge in that range has
\(y_{t+1}\ne T(y_t)\). Then \(y_{t+1}\) has no predecessor in the list: a
predecessor \(y_s\) would give
\(y_{s+1}\equiv T(y_s)=y_{t+1}\pmod{2^{B-1}}\), hence \(s=t\). Different
groups give different points. So at least \(\lfloor N/(4B)\rfloor\) points
have no predecessor, and for large \(L\) the list is not a segment in any
order.

*The gap.* Take \(J=\lfloor L^{1/3}\rfloor\). Apart from \(O(J)\) positions
in each cell, the \(J\) letters from a position lie inside a run \(1^d\) or
inside a word \(v\). Inside a run, \(y_t\equiv-1\pmod{2^J}\), and the digits
at the ranks up to \(J\) give a law that tends to \(\delta_0\). At a fixed
offset inside \(v\), the \(J\) letters are drawn without replacement from
\(g\) letters with \(a-d\) ones, because each word \(v\) occurs equally
often. That law is within \(J(J-1)/(2g)+O(J/L)\), in total variation, of
\(J\) independent letters with \(\Pr(1)=(1/\alpha-2/5)/(3/5)\). The digits of
\(y_t\) at the ranks up to \(J\) depend only on these \(J\) letters. So, by
Statement 4 for that Bernoulli law, the odd points inside the words \(v\)
contribute Lebesgue measure. The runs hold a share \(d/L=2/5\) of all the
positions and \(2\alpha/5\) of the odd ones. Hence the low-rank law tends to
\((2\alpha/5)\delta_0+(1-2\alpha/5)m\), and \(C_J\to2\alpha/5\). At full
length the argument for Statement 1 applies to the list: it uses only the
congruence \(2y_{t+1}\equiv3^{w_t}y_t+w_t\pmod{2^B}\) at the ranks up to
\(B\), with no stationarity error on a cyclic list, and the entropy
\(\log_2K\) of \(K\) distinct integers below \(2^B\). So every full-length
limit dominates \(s^*m\), and \(\limsup C_B\le1-s^*\). For the comparison
with \(1/5\): \(3^{63}<2^{100}\) gives \(1/\alpha>0.63\), then
\(60^{60}>2^{57}\,23^{23}\,37^{37}\) gives \(s^*>0.57\), and
\(2\alpha/5>19/30\).

*The rational cycle.* The exchanges change the number of free ones in a run
of whole cells by at most 2. So an arc of \(\ell\) letters of the tape holds
a number \(o\) of ones with \(|o-(K/N)\ell|\le2L+3\). Since
\(N-2\alpha<\alpha K\le N-\alpha\), the multiplier \(3^K/2^N\) of the whole
tape lies in \((1/9,1/3]\), and the multiplier \(3^o/2^\ell\) of an arc lies
between \(2^{-cL}\) and \(2^{cL}\), with an absolute constant \(c\). Read
from position \(t\), the \(N\) branches of \(T\) along the tape compose to an
affine map with slope \(3^K/2^N\) and with constant term half the sum, over
the \(K\) odd steps, of the multipliers of the arcs that follow them. Its
fixed point \(\zeta_t\) is that constant term divided by \(1-3^K/2^N\),
which lies in \([2/3,8/9)\). So \(\zeta_t\) lies between \(K\,2^{-cL}/2\)
and \(N\,2^{cL}\), hence in \([1,2^B)\) for large \(L\), because
\(\log_2N/B\to s^*\) with \(0<s^*<1\) and \(L=o(B)\). \(\zeta_t\) is a
rational with the odd denominator \(2^N-3^K\), and the parity of its
numerator is the letter at \(t\). The branch of \(T\) for that letter sends
\(\zeta_t\) to \(\zeta_{t+1}\), because fixed points are unique. So the
\(\zeta_t\) form one cycle of \(T\) on the positive rationals with odd
denominator, their parity word is the tape, and their residues modulo
\(2^B\) are the \(y_t\). The cycle is not integral: if it were, each
\(\zeta_t\) in \([1,2^B)\) would equal \(y_t\), and every edge would be
exact.

*Computed.* For \(L=15\) and order \(n=2\), with ten words \(v\), \(B=60\),
\(N=1500\) and 945 odd points, the second text reports an exact replay: all
90,000 congruences at the largest modulus, distinctness modulo \(2^{59}\),
the confinement and the closure of the rational cycle, and 894 broken edges
with six groups. The program is not in the repository. The count of 894
edges and the six groups were computed again for the page on the failed
edges of these lists; the other figures were not rerun.

**Further statements of the second text.** No second reader has read these
three.

*An upper bound for every choice of ranks.* For the segments of Statement 2
and every sequence \(J_i\to\infty\) with \(J_i=o(B_i)\), every low-rank limit
dominates \((1-\alpha/2)\,m\), and
\(\limsup_i(C_{J_i}-C_{B_i})\le\alpha/2+1/8=0.91748...\). The argument: the
window of length \(J\) of the periodic word has entropy at least
\(J/2-o(J)\), by the bound on \(H_k\) in the argument for Statement 3. The
true windows of the segment differ from it at fewer than \(J\) starts, which
costs at most \(1+J^2/N\) bits. Conditioning on the first letter costs at
most one bit, and the even starts, a share \(1-1/\alpha\), have entropy at
most \(J\). So the \(J\) lowest digits of the odd values have entropy at
least \(J(1-\alpha/2)-o(J)\). The argument for the Lebesgue part of
Statement 1, at rank \(J\), then gives the weight \(1-\alpha/2=0.2075...\).
Hence \(c_\lambda\le\alpha/2\), and \(\nu\ge m/2\) with the bound \(-1/4\)
gives \(c_\nu\ge-1/8\). So the pair of measures that attains equality in
Statement 2 does not occur on segments.

*The case of equality at the exponent of L13495.* If segments on a divergent
orbit with H1 have \(\log_2N_i/B_i\to s^*\), their low-rank limits, in the
order of Statement 3, are exactly \((2\alpha/5)\delta_0+(1-2\alpha/5)m\).
The entropy bound of that argument now reads \(s\ge1/\alpha-2/5\), and the
atom gives \(s\le1/\alpha-\theta\le1/\alpha-2/5\). The lists of the second
barrier have this low-rank limit.

*A measure of what the lists miss.* For a set \(S\subset[1,2^B)\) of \(N\)
points put \(g_S(z)=\#\{x\in S:T(x)=z\}-1_S(z)\) and \(e(v)=e^{2\pi iv}\).
All the points \(x\) and \(T(x)\) lie in \([0,2^{B+1})\), so orthogonality of
the characters modulo \(2^{B+1}\) gives

\[
 \frac{N^2}{2^{B+1}}\sum_{h=0}^{2^{B+1}-1}
 \Big|E_S\big[e(hT(x)/2^{B+1})-e(hx/2^{B+1})\big]\Big|^2=\sum_zg_S(z)^2 .
\]

The right side is at most 2 for a segment. It is at least
\(2\lfloor N/(4B)\rfloor\) for the lists of the second barrier, because
\(g_S\) has integer values and total 0. The text has no estimate that
relates the gap of a segment to this quantity.

**Where each hypothesis enters.** The second reader and the second text
record these controls.

- *Positive integers.* They are used twice: at \(H(W)=\log_2|U|\), and at
  the atom, where an integer of depth at least \(j\) has
  \(x/2^j\bmod1=1-2^{-j}\). For a positive rational with odd denominator
  \(q\) the same depth puts \(x/2^j\) near a multiple of \(1/q\). The
  rational \(x=(2^d-5)/5\) has the parity word \(1^d0\), and the law of its
  real points \(x/2^j\bmod1\) over the ranks \(j\le\sqrt d\) tends to
  \(m_5\), not to \(\delta_0\). A point of \(\mathbb Z_2\) has no height,
  and many points agree modulo \(2^B\).
- *The map.* For \(5x+1\) the cancellation gives invariance under
  \(\times2\) and \(\times5\); the uniform law on \(\{1/3,2/3\}\) is
  invariant under both and has cosine integral \(-1/2\), and the count of pd
  times fails. For \(3x-1\) the depth is read at \(x-1\), and the cycle 5,
  7, 10 repeats its values.
- *Divergence* gives the distinct values. *H1* is used once, for the atom
  at 0, through the finiteness of the pd times of bounded depth.

**What the report does not give.**

- No upper bound below \(G_0\) for the gap of a segment. The only upper
  bound stated is \(0.91748...\). The first text asks whether the bound
  \(1/25\) holds for sets, not only segments, with
  \(B_i\varepsilon(S_i)\to0\); neither text decides it, and the first
  barrier has \(B_i\varepsilon(S_i)\to68/3\).
- Nothing at a finite size. The statements are per orbit and not effective:
  no rate is given for \(J_i\), for the weak convergence or for the
  constants.
- Not L527. Even the quadratic statement would exclude only the divergent
  orbits with H1 that have \(R_n(X)\ge c\sqrt X\) for arbitrarily large
  \(X\).
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527, the open claim that no divergent orbit satisfies H1]],
  would remain open for the others.
- Not AIR+, and not the reopening condition below. The report gives an
  invariant system for \(\times2\) and \(\times3\) in which the integer
  origin enters, but only for the circle measures of binary digits. It says
  nothing about a law on \(\mathbb Z_2\) being Haar, and it has no theorem
  that contradicts H1. By Statement 4 every ergodic parity law of positive
  entropy, the Bernoulli laws of O-a included, has Lebesgue digit limits. So
  the digit measures do not separate those laws from Haar measure, and O-a
  stands as stated.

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

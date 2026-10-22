---
name: research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge
desc: |
  The carry run-compresses into pure 2-3-S-units: the cofinal
  alignment family becomes S-unit forms with one fixed integer
  coefficient and O(log^2 t) terms on tower geometry. One open
  obligation remains, a growing-term-count p-adic finiteness
  theorem; the non-degeneracy obligation is discharged for both
  tower words, and the injectivity clause is refuted as stated
  and replaced by a class-count clause. Ineffective conclusions
  suffice; the route kills only the few-run subspace jaw, not
  L527 whole.
tags: []
sources: []
status: open
created: 2026-07-31T17:35:00Z
updated: 2026-10-22T02:27:14Z
---

# research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence/_index|evidence/]]: Exact stdlib-only evidence for the S-unit alignment bridge: the
53-word run-compression battery and deletion mutation; exhaustive
four-block counts and controls; the w* block-5 modular MITM,
block-6 window, and explicit global trim; four w** blocks; the affine
cluster ledger; the pre-registered 4.9-billion-pair search reduced
without sampling to one maximum-attaining residue per time; and the
nondegeneracy leg machine-checking THEOREM ND, CLASSIFICATION C, and
FACT PI.

***

**Status: open route (tier 0 throughout, author-recorded). Standing: a
posed route, not yet taken up as an attack. The L527 program owns any
prosecution; the route shares its engine with the complexity-floor
reformulation. Implication direction: weaker-but-informative relative to
L527, and conditionally sufficient only for the few-run subspace jaw
defined below.**

## The identity and its exact presentation

The carry sum RUN-COMPRESSES into pure \(\{2,3\}\)-S-units:

\[
C_N=\sum_r 3^{A_r}2^{j_r}(3^{d_r}-2^{d_r}).
\]

Here \([j_r,j_r+d_r)\) are the maximal one-runs in the prefix and
\(A_r\) is the number of ones after run \(r\).  Expanding each bracket
gives exactly \(2\#\{r\}\) distinct monomials: their powers of two are
the strictly ordered run starts and ends.  This is also a direct proof
of distinctness, not an inference from the finite probe.  The evidence
rebuilds the recurrence \(C\leftarrow3C+2^j\) and checks the identity on
53 words, including all nine recorded block-end prefixes of \(w^*\);
deleting one monomial breaks every one of the 53 identities.

For a fixed positive integer coefficient \(m\), put
\[
F_N(m)=m3^{O_N}+C_N+2^N.
\]
If \(N=t+L\) ends an all-one run of length \(L\), the last negative
monomial is \(-2^N\), which cancels the displayed target \(+2^N\), and
\[
F_N(m)=3^L\bigl(m3^{O_t}+C_t+2^t\bigr).
\]
Thus deleting literal opposite pairs is a lossless normalization of the
alignment form.  H1's cofinal alignment family is consequently a family
of S-unit forms

\[
m3^{O_t}+\sum_{i\le 2Z(t)}\!\pm2^{a_i}3^{b_i}+2^t,
\]

with at most twice the prefix run count plus two terms.  The fixedness of
\(m\) is load-bearing: a theorem allowing a new coefficient at each \(t\)
does not address an integer orbit.

## The two bridge obligations, quantified

For an infinite word \(w\), let \(A(w)\) be its cofinal set of H1
alignment-record starts \(t\), and let \(Z_w(t)\) count the maximal one-runs
in \(w_{[0,t)}\).  Let \(\mathcal T_K\) denote the declared few-run side of
the seesaw:
\[
 \mathcal T_K=\{w: A(w)\text{ is cofinal and }
 Z_w(t)\le K\log^2(2+t)\text{ for every }t\in A(w)\}.
\]
For the normalized displayed tuple \(U_t(m)=(u_{t,1},\ldots,u_{t,n_w(t)})\),
write \(H_w(t)=\max_i\log_2\max(2,|u_{t,i}|)\), and write \([U_t(m)]\) for
its projective class under common nonzero rational scaling.  Put
\(ND_t\) for the assertion that this tuple has no nonempty proper vanishing
subsum.  A consumer must separately prove a fixed \(\eta>0\) for which its
alignment demand gives
\(v_2(\sum_i u_{t,i})\ge\eta H_w(t)\) cofinally.  The bridge consists of the
following two statement-shapes.

**G1 (growing-\(n\) p-adic finiteness).**  The required quantifier order is
\[
\forall K>0\ \forall\eta>0\ \forall m\in\mathbb Z_{>0}\
\ \forall w\in\mathcal T_K:\quad
\#\{[U_t(m)]:\ t\in A(w),\ n_w(t)\le 2K\log^2(2+t)+2,\ ND_t,\
v_2(\textstyle\sum_i u_{t,i})\ge\eta H_w(t)\}<\infty.
\]
The finite exceptional set may depend on \(K,\eta,m,w\); neither its
cardinality nor its last element need be effective.  What it may not do
is fix \(n\) before \(t\) varies.  L611 (tier 1 read live) imports the
Evertse--Schlickewei--Schmidt bound
\(\exp((6n)^{3n}(r+1))\) for each fixed \((n,r)\), uniformly in the
coefficients, and states explicitly that it neither locates nor bounds
the last solution.  The fixed-\(n\) bounds of that literature
therefore do not supply the displayed growing-\(n\) finite set: applying
one ever-larger bound at each \(t\) gives no common exceptional set.
No claim that the literature proves G1 is made.

**G2 (normalized non-degeneracy: discharged for this family; and the
class-count clause that replaces injectivity).**  Non-degeneracy is not an
open obligation on the tower family at this page's tier: THEOREM ND below
(candidate proof, tier 0) proves that for every
finite word whose one-runs satisfy the gap condition — for every \(r<R\) with
\(g_r\) even, \(1+v_3(g_r)<d_r\), vacuous when every gap is odd — and for
**every** fixed integer \(m\ge1\), the normalized form has no nonempty
vanishing subsum.  Every gap of \(w^*\) and of \(w^{**}\) is a single zero, so
every block of both words is covered, including the block-6 global form whose
exhaustive sign-split enumeration is declined below.  What a degeneracy would
have to be is also classified in general (CLASSIFICATION C), which makes the
question decidable for any word by a finite search instead of an unbounded one
over \(m\).

The second clause must NOT be read as time injectivity.  Inside a one-run the
normalized tuple only rescales, \(U_{t+\ell}(m)=3^{\ell}U_t(m)\), so all
alignment times sharing a one-run share one projective class: "distinct
alignment times give distinct projective tuples" is false whenever the
alignment set meets a run twice, which it does at any fixed demand \(\eta\)
(FACT PI records a 217-time instance on \(w^*\)).  What the consumer needs, and
gets for free, is the class count: the normalized tuple has \(2Z_w(t)\)
entries, nondecreasing in \(t\) and unbounded on any word with infinitely many
one-runs, so cofinally many alignment times realize infinitely many distinct
projective classes.  G1's finiteness then still contradicts realization.
(Words in \(\mathcal T_K\) with only finitely many one-runs need no G1 at all:
past the last run the form's valuation is frozen —
\(F_{t+\ell}=3^{\ell}F_t\) inside a run, a fixed integer plus \(2^t\) beyond
it — while the height grows, so the consumer's fixed-\(\eta\) comparison
already contradicts realization there.)  No unstated third gap appears: the
uncompressed carry is all-positive by L146(P3), tier 0 read live, so the only
degeneracies at issue are those the signed run compression could introduce,
and those are exactly what THEOREM ND excludes.

G1 is new mathematics, not a conclusion of the computations below.
Ineffective subspace/Ridout conclusions are non-anchored and
would suffice: the route asks only for finiteness, so the anchored-body
effectivity fence does not attach.

## G2 probe record (exact finite scope)

Every global count in this record uses the registered fixed coefficient
\(m=1\), and every localized window count uses local coefficient \(X=1\).
These are evidence at those coefficients, never universal G2.

- On \(w^*\), localized \(X=1\) window forms at blocks 1--6 have respectively
  \(6,6,8,10,12,14\) terms and zero proper vanishing subsums, exhaustively.
- At \(N_4=1061\), the raw global 32-term form has exactly one vanishing
  subsum,
  \((-2^{1061}3^0)+(+2^{1061})=0\).  The normalized 30-term form has zero,
  by exact meet-in-the-middle over 32,768 subsets per half.  Shifting the
  target to \(2^{1062}\) removes the raw artifact; reinserting the pair
  recreates exactly one zero subsum.
- At \(N_5=2282\), the normalized global form has 42 terms (22 positive,
  20 negative).  All \(2^{22}-1=4,194,303\) positive and
  \(2^{20}-1=1,048,575\) negative nonempty subsets were enumerated modulo
  both registered odd moduli; the residue-pair sets are disjoint.  Exact
  equality would imply equality modulo both, so this is an exact
  zero-subsum exclusion, not a probabilistic hash test.
- The normalized block-6 global form has 56 terms.  Its exhaustive sign split
  is **NOT EXECUTED** — it would need \(2^{29}-1=536,870,911\) positive and
  \(2^{27}-1=134,217,727\) negative subsets — and it is **not needed**: the
  block-6 form satisfies THEOREM ND's hypothesis, which settles it, and every
  later block with it, by proof rather than by enumeration.  The block-6
  localized window is executed exhaustively.
- On \(w^{**}=1^{63}0\prod_i1^{L_i}0\), with
  \(L_i=\lceil5t_i/8\rceil\), the normalized global forms at blocks 1--4
  have \(4,6,8,10\) terms and zero proper vanishing subsums, exhaustively.

The evidence tree below rebuilds every word and term; committed report
bytes have no evidentiary weight.

## THEOREM ND and CLASSIFICATION C (the discharged clause)

Write the normalized form of a word of length \(N\) ending in a one-run as
\[
U_N(m)=\bigl[m3^{A_0}\bigr]\cup\bigl\{+2^{j_r}3^{A_{r-1}}\bigr\}_{r\le R}
\cup\bigl\{-2^{j_r+d_r}3^{A_r}\bigr\}_{r\le R-1},
\]
where \([j_r,j_r+d_r)\) are the maximal one-runs, \(A_r\) counts the ones after
run \(r\), \(A_0=O_N\), and \(g_r=j_{r+1}-(j_r+d_r)\ge1\).  The last minus
monomial is \(-2^N\) and cancels the displayed target, which is the endpoint
identity \(F_{t+L}(m)=3^LF_t(m)\) read monomial by monomial.

**Step 1 (2-adic separation).**  The run monomials' 2-adic valuations are the
run starts and ends \(j_1<j_1+d_1<j_2<\dots<j_R\), strictly increasing because
run maximality forces \(g_r\ge1\); they are therefore pairwise distinct, so any
nonempty subset of run monomials has \(v_2\) equal to its unique minimum and
cannot vanish.  Hence **every vanishing subsum contains the seed**, and
\(\sum_T=-m3^{A_0}\) for a nonempty subset \(T\) of run monomials.

**CLASSIFICATION C.**  Consequently the degenerate coefficients of a word are
exactly \(\{-\sum_T/3^{A_0}\}\) over nonempty \(T\) with \(\sum_T<0\) and
\(3^{A_0}\mid\sum_T\): a finite, computable set.  Deciding whether any \(m\) is
degenerate is a finite subset search, never a search over \(m\).

**Step 2 (3-adic levels).**  \(v_3(+2^{j_r}3^{A_{r-1}})=A_{r-1}\),
\(v_3(-2^{j_r+d_r}3^{A_r})=A_r\), and \(A_{r-1}=A_r+d_r\); so the monomials sit
on the strictly decreasing levels \(A_0>A_1>\dots>A_{R-1}\), level \(A_0\)
holding only \(P_1\) and level \(A_r\) holding exactly \(\{M_r,P_{r+1}\}\).
Write \(\sum_T=\sum_r c_r3^{A_r}\); a touched level has \(c_r\ne0\) because
\(2^{j_{r+1}}\ne2^{j_r+d_r}\).  Let \(r^*\) be the largest index with
\(c_{r^*}\ne0\).  If \(r^*=0\) then \(T=\{P_1\}\) and \(\sum_T>0\),
contradicting \(\sum_T<0\).  Otherwise
\(\sum_T=3^{A_{r^*}}(c_{r^*}+3^{d_{r^*}}X)\) with \(X\in\mathbb Z\), and
\(c_{r^*}\) is either \(\pm2^a\) or \(2^{j_{r^*}+d_{r^*}}(2^{g_{r^*}}-1)\),
whose \(v_3\) is \(0\) for odd \(g\) and \(1+v_3(g)\) for even \(g\) by lifting
the exponent at 3.  Under the hypothesis \(v_3(c_{r^*})<d_{r^*}\), so
\(v_3(\sum_T)=A_{r^*}+v_3(c_{r^*})<A_{r^*-1}\le A_0\), contradicting
\(3^{A_0}\mid\sum_T\).

**THEOREM ND.**  Under the gap hypothesis, for every integer \(m\ge1\) the
normalized form has no nonempty vanishing subsum.  Every gap of \(w^*\) and
\(w^{**}\) equals 1, so every block of both is covered.  *Candidate proof,
tier 0, route-local; machine-checked by the `nondegeneracy.py` leg.*  Step 2
also shows the hypothesis's failure is NECESSARY for a degeneracy (the lowest
touched level must hold both \(M_{r^*}\) and \(P_{r^*+1}\)); it is not
sufficient, and a bounded exact search over roughly \(3\times10^5\)
hypothesis-failing shapes found no degenerate word at all, so whether ANY word
admits one is open and route-irrelevant.

**FACT PI.**  If \(t\) and \(t+\ell\) lie in one one-run then
\(U_{t+\ell}(m)=3^{\ell}U_t(m)\) entrywise, since \(O\) and every \(A_r\)
(\(r<R\)) rise by \(\ell\) while the truncated last run absorbs the rest.  At
\(w^*\) block 4 (\(n=470,t=805,N=1061,L=256\)) with the least prefix realizer,
\(v_2=1062\) at all 256 interior times while \(H\) runs \(2312\to2716\); with
\(\eta=2/5\), 217 of those times meet \(v_2\ge\eta H\) and, checked entrywise,
\(U_{807}=3U_{806}\).  *Proved statement, tier 0, route-local; machine-checked.*

## G1 first strike: affine roots and the cluster ledger

For a \(w^*\) window of span \(s\), \(q\) ones, and local coefficient
\(X\), the alignment polynomial is affine:
\[
f(X)=3^qX+C_{\mathrm{win}}+2^s.
\]
Its derivative \(3^q\) is a 2-adic unit.  Therefore it has exactly one
root in \(\mathbb Z_2\), and for every \(h\ge1\)
\[
v_2(f(X))\ge h\quad\Longleftrightarrow\quad
X\equiv-(C_{\mathrm{win}}+2^s)3^{-q}\pmod {2^h}.
\]
This is the exact Strassmann conclusion in this affine case: no multiple
root or cluster multiplicity can amortize the demanded bits.

Using the least finite-prefix representative solely to display the
cancellation, the partial valuation after each chronological run cluster
equals the next cluster's start; after the last cluster it equals \(s\).
Only the final cancellation against \(+2^s\) carries the extra \(L\) bits:

| block | \(s\) | \(L\) | partial valuations after clusters | final \(v_2(f)\) | required \(s+L\) |
|---:|---:|---:|---|---:|---:|
| 1 | 32 | 32 | 13, 32 | 69 | 64 |
| 2 | 62 | 64 | 24, 62 | 126 | 126 |
| 3 | 152 | 128 | 29, 75, 152 | 281 | 280 |
| 4 | 335 | 256 | 34, 89, 181, 335 | 592 | 591 |
| 5 | 709 | 512 | 41, 107, 218, 402, 709 | 1223 | 1221 |
| 6 | 1466 | 1024 | 49, 129, 262, 483, 852, 1466 | 2490 | 2490 |

The pre-registered falsification box is
\(64\le t\le4772\), \(1\le m\le2^{20}\), on the functional
\[
R(m,t)=v_2(m3^{O_t}+C_t+2^t)/t
\]
and bands \(3/5,3/4,9/10\).  It is exhausted without sampling: for each
\(t\), the unique residue modulo \(2^{20}\) maximizes the valuation over
the whole \(m\)-box.  Thus 4,937,744,384 pairs are covered exactly.  No
pair reaches \(3/5\); the maximum is \(25/64\), attained at
\((m,t)=(839678,64)\).  This finite result does not prove G1.  It says the
first six-block prefix supplies no small-coefficient near-violation and
locates all demanded depth in one simple-root cylinder per cluster.

## Implication and first increment

If a declared subclass \(\mathcal T_K\) supplies (a) the fixed-\(\eta\)
height comparison, (b) G2 as stated above, and (c) G1, then no fixed
positive integer \(m\) realizes a word in that subclass: realization
supplies cofinally many high-valuation forms, non-degeneracy (THEOREM ND
on the tower words; clause one of G2 in general) admits them into G1's
count, the unbounded run count spreads them over infinitely many distinct
projective classes, and G1 says only finitely many exist — while words
with finitely many one-runs die at (a) directly, by the frozen valuation.
This excludes the few-run subspace jaw only.  It does **not** exclude the
lock-favorable many-run jaw, the linear-zero-count middle, every H1 word,
or L527.

**First increment.**  The all-block G2 classification for \(w^*\) at
arbitrary fixed \(m\) is DONE (THEOREM ND and CLASSIFICATION C above,
with the `nondegeneracy.py` leg); the injectivity half is retired and
replaced by the class-count clause of G2, which is immediate.  The front's
first increment is therefore the G1 subproblem itself, restricted to the one
explicit word: show that one fixed positive integer cannot lie in the cofinal
sequence of affine root cylinders of \(w^*\) at the required depth.  That is
the genuine growing-\(n\) wound, and it is the route's ONLY open
obligation besides the consumer's fixed-\(\eta\) height comparison.  A
fixed-\(n\) theorem with its constants renamed does not touch it.

For the literal tower, the
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/quality|raw and one-tail approximation screen]]
does not provide a replacement for this growing-dimension input.
With ordinary reduced rational height, raw truncation quality tends to
`1/log_2(3)` and the maximal one-tail completions have uniform limsup
`5/(4log_2(3))<1`. Thus the two-coordinate approximation attempt lacks
a positive valuation-over-height excess, while the displayed S-unit
attempt still lacks uniform finiteness across increasing term counts.
These are different missing hypotheses. Neither the tower's finite
digit complexity nor the fixed-dimensional S-unit theorem supplies G1.
A renewed tower attack needs new control on the cofinal cylinder roots;
the named approximation and complexity screens have not supplied it.

## Lens

Sign-site: the \(+2^t\) monomial and deposit positivity in L146(P3),
tier 0 read live.  Positivity makes the uncompressed carry all-positive;
on the \(3n-1\) twin the deposits reverse sign and that non-degeneracy
base is lost, so this instrument honestly cannot kill the twin's
realized ray.  The ghost of L34 (tier 1) has no orbit-integral carry or
cylinder root, so it does not satisfy the hypotheses.  CV1-clean at the
stated scope: G1 asks for an ineffective finite exceptional set only.

## How to verify the finite record

From the repository root:

```sh
python3 wiki/research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence/main.py
python3 wiki/research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence/nondegeneracy.py
```

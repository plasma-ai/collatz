---
name: cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey
title: "Cipollini (2026): Optimality of Wouter van Doorn's Upper Bound for the Mayer–Erdős Farey Problem"
desc: |
  An AI-assisted 2026 preprint, not refereed, claiming that the minimum
  number f(n) of Farey fractions of order n strictly between a badly ordered
  pair is (1/4 + o(1)) n, through a uniform count of Farey fractions in the
  intervals (a/b, (a+1)/(b-1)). Weak context for the Farey adjacency of
  L411's Christoffel-word exclusion; not consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-18T16:10:00Z
updated: 2026-11-27T00:33:58Z
---

# Cipollini (2026): Optimality of Wouter van Doorn's Upper Bound for the Mayer–Erdős Farey Problem

[[_index|..]]

[[cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey/cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey.pdf|cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey.pdf]]: ...

[[cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey/theorem_1|theorem_1]]: The claimed main theorem of the 2026 Cipollini preprint: the minimum number
f(n) of Farey fractions of order n strictly between two badly ordered
fractions satisfies f(n) = (1/4 + o(1)) n; an AI-assisted preprint, not
refereed, compiled at statement depth only.

***

Ricky Cipollini, *Optimality of Wouter van Doorn's Upper Bound for the
Mayer--Erdős Farey Problem*, arXiv:2607.23302v1 [math.NT] (25 July 2026), 16
pages; the manuscript is dated July 25, 2026 on its first page. The abstract
page lists one version and no journal reference, and no journal record exists
(Crossref bibliographic query, 2026-09-18): a preprint.

The retained
[folder-name PDF](cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey.pdf)
is the arXiv PDF of version 1 (16 pages, complete text layer), read on the
rendered page images of pp. 1--2 and 16 and in the text layer elsewhere.
Provenance: retained from the repository's survey download set (the download URL
was not recorded; the identifier is <https://arxiv.org/abs/2607.23302>, printed
on every page). The arXiv record
(https://arxiv.org/abs/2607.23302, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

Provenance declared by the manuscript (p. 16, "Acknowledgments and contribution
statement"): the paper was written by an AI system; the author and an AI system
are credited with the mathematical results and the proof strategy; the upper
bound $f(n)\le n/4+O(1)$ and the conjecture that $1/4$ is the optimal constant
are van Doorn's; the author thanks an automated proof system and van Doorn for a
Lean 4 formalization of the proof, linked there. The systems are named in the
manuscript and are not named here. This card records that statement as the
source's own provenance and claims no independent check of the argument.

Semantic Scholar lists one citing record, the Wang--Xie--Zhao preprint of
August 2026.

Read status: claims checked for the abstract, the definitions of Section 1,
[[cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey/theorem_1|Theorem 1]],
the reduction (2.1), the statements of Lemmas 2--5, the Section 5
construction and the Section 6 conclusion (pp. 1--2 and 16 on the page
images, the rest in the text layer); the proof of the lower bound
(Sections 3--4, pp. 3--14) was read for structure and not checked step by
step; nothing here is independently reviewed.

## Contents

- Section 1, Introduction (pp. 1--2). $\mathcal F_n$ is the increasing
  sequence of reduced $a/b\in[0,1]$ with $b\le n$; two fractions
  $a/b<c/d$ are *badly ordered* if $a<c$ and $b>d$ ("Equivalently, the pair
  is not similarly ordered in the sense of the Mayer--Erdős problem", p. 1);
  $f(n)=\min\#\{$Farey fractions of $\mathcal F_n$ strictly between a badly
  ordered pair$\}$. Mayer and Erdős [1, 2] and van Doorn's
  $f(n)\le n/4+O(1)$ and conjecture [3]. Theorem 1 (p. 2):
  $f(n)=(\frac14+o(1))n$. The proof "is elementary but somewhat
  delicate" (p. 2): every badly ordered pair is reduced to an elementary
  interval $(a/b,(a+1)/(b-1))$, argued to contain at least $n/4-o(n)$ Farey
  fractions of order $n$ uniformly in $a,b$; "The key point is a robust
  one-dimensional increment estimate for a weighted totient sum" (p. 2).
- Section 2 (p. 2): for a badly ordered pair $a/b<c/d$, $1\le a\le b-2$ and
  $(a+1)/(b-1)\le c/d$, so the pair contains $I_{a,b}=(a/b,(a+1)/(b-1))$;
  the target (2.1): $N_n(a,b)=\#(\mathcal F_n\cap I_{a,b})\ge n/4-o(n)$
  uniformly for $1\le a\le b-2$, $(a,b)=1$, $b\le n$.
- Section 3 (pp. 3--8): Lemma 2 (primitive progressions: the solutions of
  $hq-sp=e$ with $(p,q)=1$ in a range number $\frac{\varphi(e)}e\frac{B-A}s+O(\tau(e))$);
  Lemma 3 (uniform Farey count $\#(\mathcal F_n\cap J)=\frac3{\pi^2}|J|n^2+O(n\log n)$);
  Lemma 4 (consecutive fractions of $\mathcal F_Q$ satisfy $h's-hs'=1$ and
  $s+s'>Q$); Lemma 5 (totient increments: for
  $S(x)=\sum_{1\le e<x}(1-e/x)\varphi(e)/e$, $S(x+y)-S(x)\ge y/4$ for
  $x,y\ge1$, and $S(m)\ge m/4$ for integers $m\ge2$), "the engine behind the
  constant $1/4$" (p. 5).
- Section 4 (pp. 8--14): the lower bound (2.1), by cases according to
  whether a rational of small denominator lies inside the interval, ending
  with the uniform bound $N_n(a,b)\ge n/4-o(n)$.
- Section 5 (pp. 14--15): the upper bound, van Doorn's construction
  argued again: with $m=\lfloor n/4\rfloor$, $L=(2m-1)/(4m)$ and
  $R=2m/(4m-1)$ are badly ordered and $\#(\mathcal F_n\cap(L,R))=m+O(1)$,
  so $f(n)\le n/4+O(1)$.
- Section 6 (p. 15): $f(n)\ge n/4-o(n)$ and $f(n)\le n/4+O(1)$ give
  $f(n)=(\frac14+o(1))n$.
- References (p. 16): Mayer 1942 (48--57), Erdős 1943, van Doorn
  arXiv:2509.00121.

## Compiled scope

The whole manuscript was read. Theorem 1 is compiled as a claim page with
the manuscript's proof pointer; no step of the lower-bound argument was
checked.

## Formal artifacts (read statically, not built)

Two Lean 4 developments claim to formalize the theorem; both were read as
text through the GitHub API on 2026-09-18 (about 15:35Z) at the commits
named, neither was built or kernel-checked here, and no statement-fidelity
review exists here.

- The file the manuscript links, `ErdosProblem1005.lean` in the repository
  `Woett/Lean-files`, last changed at commit
  `d30552f64c55686d40b928a0a3b8e2396357a4ee` (4 August 2026; the
  repository's head on 2026-09-18 was `17d88dc1f122640d4a0101d1bcf04cb8682f7935`
  of 10 September 2026): 175,924 bytes, 2,557 lines, `import Mathlib`, a
  header naming Lean `v4.28.0` and this manuscript, and attributing the
  formalization to an automated proof system (named there). It defines `IsFarey n q` ($0\le q\le1$ with denominator at most $n$),
  `betweenCount n x y` (the number of Farey fractions strictly between),
  `BadlyOrdered n x y` ($x$ and $y$ such fractions with $x<y$, the numerator of
  $x$ less than that of $y$ and the denominator of $y$ less than that of $x$)
  and
  `fVal n` (the infimum of `betweenCount` over badly ordered pairs), and
  states at line 2551
  `theorem erdos_1005 : Tendsto (fun n : ℕ => (fVal n : ℝ) / n) atTop (nhds (1 / 4))`
  with a proof from
  `fVal_upper_bound : ∃ C : ℝ, ∀ n : ℕ, (fVal n : ℝ) ≤ (n : ℝ) / 4 + C`
  (line 825) and `fVal_lower_bound` (for every $\varepsilon>0$, eventually
  $(1/4-\varepsilon)n\le$ `fVal n`; line 2530). The file contains no
  `sorry` and no `axiom` declaration; its closing `#print axioms erdos_1005`
  (line 2555) carries no recorded output. The repository states no license; this
  card's term, CC BY 4.0, is the paper's.
- The repository `mrricky22/erdos-1005-lean`, head
  `b0b308115cd6502baae120c085b09861e45e7d1e` (4 July 2026): a Lake project
  whose `RequestProject/` folder holds fourteen Lean files; `Statement.lean`
  gives the same four definitions and `Main.lean` states the same
  `erdos_1005`, with a proof from the same two bounds. Nine of the fourteen
  files (1,787 lines, `Statement`, `Main`, `Assembly`, `Density`, `Farey`,
  `FareyGap`, `Lower`, `LowerCore`, `LowerFinal`) were read as text and
  contain no `sorry` and no `axiom` declaration; the five others
  (`PrimProg`, `Reduction`, `TotientIncrement`, `TotientSum`, `Upper`) were
  not fetched.
  The repository's README attributes its editing to an automated proof
  system (named there).

Both developments state the theorem for the manuscript's intervening-count
$f(n)$; the similarly-ordered question is also posed with the largest
guaranteed index gap, and
[[cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey/theorem_1|the Theorem 1 page]]
records the equality of the two conventions as an authored remark.

**Results.**

- [[cipollini_2026_optimality_van_doorn_upper_bound_mayer_erdos_farey/theorem_1|Theorem 1]]
  (p. 2): $f(n)=(\frac14+o(1))n$.
- Lemma 5 (p. 5): the totient-increment inequality $S(x+y)-S(x)\ge y/4$,
  the source of the constant $1/4$ (statement read; not compiled as a
  page).

## Bears on

**Bears on.**
[[../wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411]]
states its Christoffel-word exclusion for Farey-adjacent pairs of slopes,
|p_1 q_2 - p_2 q_1| = 1, and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/center_gate_descent_transfer/_index|the center_gate_descent_transfer route]]
draws its conductor asymptotics along the principal and intermediate
convergents of log2(3) from the Farey-interval bound together with the
effective irrationality measure L328. This paper's tools are elementary Farey
facts of the same kind: the consecutive-fraction identity h's - hs' = 1 with
s + s' > Q (Lemma 4) and the uniform count (3/pi^2)|J| n^2 + O(n log n) of
Farey fractions in an interval J (Lemma 3). It is weak context, not a consumed
result: it counts Farey fractions between badly ordered pairs and says nothing
about Christoffel words, the integers rho_c(w) and D(w) of L411, or the
rational approximations of log2(3).

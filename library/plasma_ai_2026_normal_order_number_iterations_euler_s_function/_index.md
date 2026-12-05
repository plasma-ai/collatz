---
name: plasma_ai_2026_normal_order_number_iterations_euler_s_function
title: "Plasma AI (2026): The normal order of the number of iterations of Euler's function"
desc: |
  The number of iterations of Euler's function needed to reach $1$ has normal
  order $\alpha\log n$ for a constant $\alpha\in[1/\log3,1/\log2]$, with a
  variance bound, proved without the Elliott--Halberstam-type hypothesis of
  Erdős, Granville, Pomerance and Spiro; Lean formalization held and replayed.
  A stopping-time analogue for the divergence area's log-time results.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-14T20:20:13Z
updated: 2026-12-05T06:57:10Z
---

# Plasma AI (2026): The normal order of the number of iterations of Euler's function

[[_index|..]]

[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/evidence/_index|evidence/]]: The held Lean formalization of Plasma AI's preprint on the iterations of
Euler's function, as the repository's tree at its pinned commit without the
paper, and this corpus's verification records of it.

[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/plasma_ai_2026_normal_order_number_iterations_euler_s_function.pdf|plasma_ai_2026_normal_order_number_iterations_euler_s_function.pdf]]: ...

[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/theorem_1_1|theorem_1_1]]: The number $f(n)$ of iterations of Euler's function needed to reach $1$ has
normal order $\alpha\log n$ for a constant $\alpha\in[1/\log3,1/\log2]$:
the variance about $\alpha\log n$ up to $x$ is
$O(x(\log x)^2/(\log\log x)^5)$, so $f(n)/\log n\to\alpha$ on a set of
natural density one; its Lean formalization is rebuilt and kernel-replayed
here.

***

Plasma AI, *The normal order of the number of iterations of Euler's function*,
preprint, October 14, 2026, with its Lean formalization, in the repository
[plasma-ai/erdos-408](https://github.com/plasma-ai/erdos-408) at
[8ff35f2](https://github.com/plasma-ai/erdos-408/tree/8ff35f2226e581306b082f30f383afe92e04b4a2)
(2026-12-05 UTC). The paper is
[`paper/totient_iterates.pdf`](https://github.com/plasma-ai/erdos-408/blob/5b02bf9ab59fd813af8f19c604ba70254fced08d/paper/totient_iterates.pdf),
posted at commit 5b02bf9 (2026-10-14) and unchanged since, with its TeX source
beside it; the held PDF is retained as
[plasma_ai_2026_normal_order_number_iterations_euler_s_function.pdf](plasma_ai_2026_normal_order_number_iterations_euler_s_function.pdf).
The repository is released under the Apache License 2.0, read in its root
`LICENSE` at commit 8ff35f2 on 2026-12-05, whose copyright line is left as the
license's template placeholder; the paper carries no license or copyright
statement of its own and is held under the repository's license. The
formalization is held as
[evidence/assets/erdos_408_formalization.tar.gz](evidence/assets/erdos_408_formalization.tar.gz),
the repository's tree at commit 8ff35f2 without its `paper/` folder, made by
`git archive 8ff35f2 -- . ':(exclude)paper' | gzip -n`. Commit 4ea44bf
(2026-10-19 UTC) moves the development to Lean and Mathlib `v4.35.0-rc3` and
to Lean's module system and adds a Palomar preflight workflow. The two commits
after it change two files and no other: `README.md` gains a sentence on the
formalization's registration in Palomar, and `formalization.yaml` names Plasma
AI in its author and responsible-maintainer fields. The `Challenge.lean` and
`comparator.json` of 8ff35f2 are byte for byte those of 5b02bf9.

```bibtex
@misc{PlasmaAI:Erdos408,
  author = {{Plasma AI}},
  title = {{The normal order of the number of iterations of Euler's function}},
  howpublished = {Preprint with Lean formalization,
                  \url{https://github.com/plasma-ai/erdos-408}},
  year = {2026}
}
```

The result is credited to Plasma AI, the paper's author line. The
repository's `formalization.yaml` names Plasma AI as the formalization's
author and its responsible maintainer, and records that it was written with
Claude Code (model `claude-opus-5-5`) and parallel subagents.

**The paper.** Section 1 states
[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/theorem_1_1|Theorem 1.1]]:
a constant $\alpha\in[1/\log3,1/\log2]$ with
$\sum_{n\le x}(f(n)-\alpha\log n)^2\ll x(\log x)^2/(\log\log x)^5$, and the
$n\le x$ with $|f(n)-\alpha\log n|>\log n/\log\log n$ numbering
$O(x/(\log\log x)^3+\sqrt x)$, so that $f(n)/\log n\to\alpha$ on a set of
natural density one. The value of $\alpha$ is not determined. The paper counts
iterations from $\varphi_0(n)=n$, so its $f(1)=0$. The proof follows the moment
method of
[[erdos_1990_normal_behavior_iterates_arithmetic_functions/_index|Erdős, Granville, Pomerance and Spiro]]:
the completely additive $F$ with $F(2)=1$ and $F(p)=F(p-1)$ satisfies
$|f-F|\le1$, and estimates for the prime factors of $p-1$ relate the first
two moments of $F$ over primes to harmonic sums of its prime values. Their
Elliott--Halberstam-type hypothesis is replaced by Theorem 2.1, a quantitative
rectangle estimate for tuples of prime factors of $p-1$ with bounded weights
and an explicit error, which extends Theorem 7.1 of OpenAI's
[[openai_2026_poisson_dirichlet_law_prime_predecessors/_index|Poisson--Dirichlet manuscript]]
and rests on the zero-free half-plane of
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|OpenAI's Quasi-Riemann Hypothesis manuscript]]
and the graph arguments of its
[[openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|weighted-dilation-graph manuscript]].
Section 3 sums over an auxiliary prime factor, Sections 4--5 deduce the prime
moments and the normal order, and Section 6 outlines the proof of the
rectangle estimate. Section 7 records a consequence of Ford, Konyagin and Luca
(2010, Theorem 5): for every integer-valued $k(n)\to\infty$, the largest prime
factor of $\varphi_{k(n)}(n)$ is $n^{o(1)}$ on a set of natural density one.

**The formalization.** Lean 4 at `v4.35.0-rc3` with Mathlib `v4.35.0-rc3`.
`Challenge.lean` states three theorems with deliberate `sorry` bodies:
`Erdos408.normal_order_rate`, Theorem 1.1's two bounds, and
`erdos_408.parts.i` and `erdos_408.parts.ii`, the questions whether
$f(n)/\log n$ has a distribution function and whether it is almost always
constant, as formal-conjectures states them at its commit of 2026-10-14, with
`f` copied
verbatim and formal-conjectures' `Set.HasDensity` inlined relative to all of
$\mathbb N$. `Solution.lean` proves the three through the development
`Erdos408/` (274 files), with vendored copies, each under the Apache License
2.0 with its provenance recorded, of OpenAI's Lean proof of the zero-free
half-plane (`openai/math`), Yao Xu's `totient-fibers-lean4` for the
weighted-dilation-graph results, and code from `PrimeNumberTheoremAnd` and
`rellich-kondrachov`. `comparator.json` permits only the axioms `propext`,
`Quot.sound` and `Classical.choice`. The repository's README and the
`blueprint/` folder write up the method in prose, module by module.

Attestation, recorded as the source's own statements and not as this
corpus's review: `formalization.yaml` gives the review status as
self-assessed, a `sorry` count of zero and the three standard axioms, and
records that its Comparator check, run with the toolchain's `lake comparator`,
accepted the three theorems with the Lean, NanoDa and con-ron kernels, and in
its paranoid mode also with lean4lean and con-leche, on macOS without
Comparator's sandbox. This corpus rebuilt the formalization, as the tree at
commit 4ea44bf, in its own sandbox on 2026-10-19, checked it with Comparator
and replayed its three theorems in the kernel
([[plasma_ai_2026_normal_order_number_iterations_euler_s_function/evidence/verify/replay_receipt|the replay receipt]]), and its
[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/evidence/verify/statement_fidelity/_index|statement-fidelity audit]]
passed, graded, on 2026-10-14. The held archive is the tree at 8ff35f2, and
the replay was not run on it. It differs from the tree the replay examined in
the two files named above, `README.md` and `formalization.yaml`, neither a
Lean source nor a build file. All 3,938 Lean sources, `lakefile.toml`,
`lean-toolchain`, `lake-manifest.json` and `comparator.json` are byte for byte
those of that tree. The paper's own proof is not independently reviewed.

Read status: claims checked for Theorem 1.1, read clause by clause in the TeX
source (`paper/totient_iterates.tex`, Section 1), and the statements of
`Challenge.lean` read against formal-conjectures'
`FormalConjectures/ErdosProblems/408.lean` and its `Set.HasDensity` at the
commit of 2026-10-14; the proof was not read.

## Methods

The proof combines four inputs, each recorded on its own card or section:

- **The Erdős–Granville–Pomerance–Spiro moment method.** The completely
  additive $F$ with $F(2)=1$ and $F(p)=F(p-1)$ satisfies $|f-F|\le1$ and
  $\log n/\log3\le F(n)\le\log n/\log2$. Since $F(p)=F(p-1)$, the first two
  moments of $F$ over primes satisfy relations through the prime factors of
  $p-1$, and solving them gives the normal order. In
  [[erdos_1990_normal_behavior_iterates_arithmetic_functions/_index|the 1990 paper]]
  ([[erdos_1990_normal_behavior_iterates_arithmetic_functions/theorem_2_2|Theorem 2.2]])
  the relations rest on a strong Elliott–Halberstam hypothesis. Here they rest
  on the next three inputs, so the conclusion holds without it.
- **The quantitative rectangle estimate (Theorem 2.1 of the paper).** For
  $1\le k\le3$ prime intervals $I_i=(x^{u_i},x^{v_i}]$ with
  $u_i\ge c(\log\log x)^{-20}$ and $\sum v_i\le1-c(\log\log x)^{-20}$, and any
  coefficient $b(q_1,\dots,q_{k-1})$ of absolute value at most $1$, the
  average over primes $p\in(x,2x]$ of the sum of $b$ over distinct
  $q_i\in I_i$ with $q_1\cdots q_k\mid p-1$ equals the harmonic sum
  $\sum b/(q_1\cdots q_k)$ up to $O((\log\log x)^{-300})$. It extends
  [[openai_2026_poisson_dirichlet_law_prime_predecessors/theorem_7_1|Theorem 7.1 of the Poisson–Dirichlet manuscript]]
  in two ways: to weights that depend jointly on all but one of the prime
  factors, and to an explicit error near the boundary of the region. Section 3
  of the paper then sums over an auxiliary prime factor, to handle arbitrary
  bounded weights on one or two prime factors.
- **The weighted-dilation-graph transference.** The graph and ideal-kernel
  estimates of
  [[openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|the weighted-dilation-graph manuscript]],
  carried through the Poisson–Dirichlet manuscript's extraction of primes,
  with the changes Section 6 outlines for the weights and the error term.
- **The zero-free half-plane.** The Dirichlet part of
  [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|Theorem 1.1 of the Quasi-Riemann Hypothesis manuscript]],
  $\operatorname{Re}s>7/8$, supplies the analytic input to the rectangle
  estimate. That input is also a consequence of the Riemann hypothesis for
  Dirichlet $L$-functions, which
  [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof]]
  makes a theorem with the half-plane $\operatorname{Re}s>1/2$, so the
  paper's proof does not need the unrefereed manuscript for it. This
  transfer is the corpus's own reading and is not independently reviewed.
  The standing of Theorem 1.1 here does not rest on it: the formalization
  proves the half-plane through its vendored Lean proof and does not use the
  Lean proof of the Riemann hypothesis.

The formalization proves the inputs as it uses them. It vendors Lean proofs of
the half-plane, from `openai/math`, and of the weighted-dilation-graph
results, from `totient-fibers-lean4`. Extensions of the Poisson–Dirichlet
manuscript's Theorems 3.1 and 6.1 are proved inside `Erdos408/`.

## Bears on

**Bears on.** Context, not a consumed result. The source is a stopping-time
theorem for another arithmetic map: iterating Euler's function reaches $1$
after $f(n)$ steps, and $f(n)$ has normal order $\alpha\log n$ with
$1/\log3\le\alpha\le1/\log2$, proved unconditionally and formalized in Lean.
The Collatz analogue in the corpus is
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]],
in [[../wiki/theory/g2_divergence/_index|the divergence area]]: a fixed
positive proportion of the starts below every large $X$ reaches $1$ within
$(523/50)\log n$ ordinary Collatz steps. The theorem here works at the same
logarithmic scale in a stronger form, a normal order on a set of density one
with a variance bound, and its proof rests on a structure with no Collatz
counterpart in the corpus: the completely additive $F$ with $F(p)=F(p-1)$
satisfies $|f-F|\le1$, which turns the step count into a sum over prime
factors controlled by estimates for shifted primes $p-1$. It shows what a
density-one logarithmic stopping-time theorem looks like when such additivity
is available, and establishes nothing about Collatz stopping times; no lead or
claim consumes it.

The card draws one further inference, which the paper does not state and which
is not verified here.
[[erdos_1990_normal_behavior_iterates_arithmetic_functions/theorem_2_1|Theorem 2.1 of the 1990 paper]],
the average order $\alpha\log n$ of $f$ under hypothesis $A_\epsilon$, follows
from Theorem 1.1 without the hypothesis, by Cauchy–Schwarz, since
$\bigl|\sum_{n\le x}(f(n)-\alpha\log n)\bigr|\le
\bigl(x\cdot Cx(\log x)^2/(\log\log x)^5\bigr)^{1/2}=O(x\log x/(\log\log x)^{5/2})$.

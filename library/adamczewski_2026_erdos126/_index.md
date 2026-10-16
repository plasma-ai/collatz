---
name: adamczewski_2026_erdos126
title: "Adamczewski (2026): A two-copy proof of Erdős Problem 126"
desc: |
  Proves that a finite set of nonnegative integers whose sums of two
  distinct elements have r prime factors in all has O(r^2) elements, by a
  signed-laminar estimate and a two-copy matching: a bound on sets whose
  pairwise sums are S-units, context beside Erdős–Stewart–Tijdeman on the
  S-unit shelf.
tags: []
sources: []
license: unstated
created: 2026-09-05T05:03:38Z
updated: 2026-10-16T00:44:01Z
---

# Adamczewski (2026): A two-copy proof of Erdős Problem 126

[[_index|..]]

[[adamczewski_2026_erdos126/logarithmic_kernel|logarithmic_kernel]]: Proves that the logarithm of a sum of two positive coordinates defines
a conditionally negative semidefinite kernel.

[[adamczewski_2026_erdos126/main_theorem|main_theorem]]: Proves a square-root lower bound for the number of primes dividing
off-diagonal pair sums.

[[adamczewski_2026_erdos126/proposition_1|proposition_1]]: Bounds the number of vertices by three times the square of the number
of signed laminar families under a negative-kernel condition.

[[adamczewski_2026_erdos126/two_copy_matching|two_copy_matching]]: Assigns each vertex another member of its smallest laminar support,
with every assigned vertex used at most twice.

***

*A Two-Copy Proof of Erdős Problem 126* (2026), three-page preliminary
exposition generated from a GPT-6 Astra formal proof and supplied by Thomas
F. Bloom. Tom Adamczewski maintains the original proof repository as part of
the FrontierMath Erdős work with Bloom. The source slug identifies that
repository's maintainer.

**Canonical source.** The three-page PDF was downloaded 2026-09-05 from
[erdosproblems.com's proof
link](https://www.erdosproblems.com/static/126-proof.pdf). All three pages were
inspected. Bloom's [proof-claim
note](https://www.erdosproblems.com/forum/thread/126/proof-claims#proof-claim-244),
submitted 2026-09-03, identifies this as a preliminary exposition pending a
proper writeup. The source is not a refereed paper. No notice is printed in the
file, and the hosting site states no copyright, license or terms
(https://www.erdosproblems.com/, read 2026-10-02); the formal-proof repository
is licensed under the Apache License 2.0 (https://github.com/tadamcz/erdos126,
read 2026-10-02) but does not hold this exposition; the term is unstated.

## Result and proof structure

For a finite set $A$ of nonnegative integers, let $S(A)$ be the set of
primes $p$ with $p\mid a+b$ for some $a\ne b$ in $A$. The exposition proves
$|A|\ll|S(A)|^2+1$ with an absolute implied constant (p. 1), and concludes
that the extremal function $f(n)$, the least $|S(A)|$ over $n$-element sets,
satisfies $f(n)\gg\sqrt n$, so $f(n)/\log n\to\infty$. Its constants are
not printed; the result pages derive $|A|\leq3|S(A)|^2+2$, and $n\leq3r^2$
for $n\geq2$ positive integers. No matching square-root upper bound or
optimum exponent is claimed.

The result pages, with labels and pages from the print:

- [[adamczewski_2026_erdos126/proposition_1|Proposition
  1]] (p. 1, proof pp. 1–2): a signed family of laminar families whose
  crossing kernel is conditionally negative semidefinite and strictly
  exceeds the same-sign kernel off the diagonal has $n\ll r^2$ vertices.
- [[adamczewski_2026_erdos126/two_copy_matching|Two-copy
  matching]] (p. 2, displays (3)–(4)): smallest supports in a laminar family
  satisfy Hall's condition for two copies of the vertex set.
- [[adamczewski_2026_erdos126/logarithmic_kernel|Logarithmic
  kernel]] (p. 3, display (9)): $\log(x_i+x_j)$ is conditionally negative
  semidefinite for positive $x_i$.
- [[adamczewski_2026_erdos126/main_theorem|Main
  theorem]] (p. 1, proof §2, p. 3): prime-power negation orbits supply the
  laminar families, and Proposition 1 gives $|A|\ll r^2+1$.

Each result page states its result, records its read depth (claims checked
against the print, nothing independently reviewed) and sketches the proof
in the corpus's words. The pages add what the print leaves implicit: the
constant $3$, the convergence in the kernel identity, and the sets with at
most one positive element. Hall's marriage theorem is the external
dependency.

## Formal source and scope

The [proof repository](https://github.com/tadamcz/erdos126/tree/abd42394bc47d58440dd3db4c3bd1ffa19b403de)
is pinned at commit `abd42394bc47d58440dd3db4c3bd1ffa19b403de`.
The square-root argument is in
[`Erdos126_104usd_15h.lean`](https://github.com/tadamcz/erdos126/blob/abd42394bc47d58440dd3db4c3bd1ffa19b403de/Erdos126/Resolutions/Erdos126_104usd_15h.lean).
Its `signed_family_card_bound`, `card_le_three_sq`, and `quadraticBound` have
the signed-laminar and prime-support conclusions used above. The principal
definitions and theorem statements were inspected against the PDF. This was not
a line-by-line audit of every Lean tactic.

The [pinned public
CI](https://github.com/tadamcz/erdos126/actions/runs/33813859367) reported
successful build and Comparator jobs when checked on 2026-09-05. The
[formalization metadata](https://github.com/tadamcz/erdos126/blob/abd42394bc47d58440dd3db4c3bd1ffa19b403de/formalization.yaml)
distinguishes the primary compared proof from the three alternate modules.
Comparator checks the requested limit statement, using the primary
`Erdos126_132usd_25h` module and its exponent $1/8$. It does not compare the
stronger square-root estimate itself. The alternate square-root module is built
separately in that repository. No Lean build or kernel replay was performed for
this compilation, and public formal checking is separate from independent expert
refereeing of the preliminary exposition.

The formal statement's extremal function is nonvacuous: the least support
cardinality exists, and its greatest universal lower-bound formulation is
equivalent. All off-diagonal sums are positive even when zero belongs to
the set. The source's README and metadata contain a misleading phrase
about removing zero changing the prime support by at most one; it is the
set's cardinality that changes by at most one. Prime support can decrease
by more than one. The proof uses only its inclusion under zero removal.

## Other methods and remaining coverage

The repository includes four complete formal modules. Its documentation
attributes exponent $1/3$ to a reduced-denominator/Cauchy-determinant
argument, $1/5$ to a logarithmic gcd-distance and height argument, and
$1/8$ to a signed-laminar pruning argument. The pinned repository keeps
those files for later comparison, but their full mathematical arguments are
not reconstructed here. Counting files or exponents does not establish
how many methods are materially distinct.

The historical
[[erdos_1934_problem_elementary_theory_numbers/_index|Erdős–Turán
paper]] remains separately filed. Its original proofs and all later bounds
have not been fully compiled in this source unit.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** S-unit and smooth-value context, not a consumed result. The
[[adamczewski_2026_erdos126/main_theorem|main theorem]] is a statement about
S-units: if every sum $a+b$ of two distinct elements of a finite set $A$ of
nonnegative integers is composed of primes from a set $S$ of $r$ primes, then
$|A|\leq3r^2+2$, with the constant derived on that page. It sits on the
[[diophantine_s_unit|S-unit shelf]] beside
[[erdos_stewart_tijdeman_1988_many_solutions/_index|Erdős–Stewart–Tijdeman (1988)]],
whose Theorem 4 goes the other way for one equation: for $s>s_0(\varepsilon)$
it builds a set $S$ of $s$ primes for which $x+y=z$ has at least
$\exp((4-\varepsilon)(s/\log s)^{1/2})$ coprime solutions composed of primes
from $S$. The corpus's nearest question,
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/smooth_support_exclusion/_index|the smooth-support exclusion lead]]
on L580's bounded-bank approaches, bounds how many hops of a divergent orbit
have both endpoint mantissas smooth over a fixed prime set, through a
four-term S-unit equation and an exponential count. The bound here is
polynomial in the number of primes, but it concerns the pairwise sums of one
set, not a chain of hop equations, and it gives no input to that lead or to
any claim. The exposition is unrefereed, and its statements are claims checked
only.

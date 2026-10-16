---
name: pomerance_1989_two_methods_elementary_analytic_number_theory
title: "Pomerance (1989): Two methods in elementary analytic number theory"
desc: |
  Survey of a Rankin-type upper bound method and a combinatorial lower bound
  method, applied to smooth numbers, factorizations, Euler-function fibers and
  pseudoprimes, including an upper bound for Carmichael numbers; a counting
  technique for the corpus's parity-vector and smooth-conductor estimates.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T17:21:06Z
---

# Pomerance (1989): Two methods in elementary analytic number theory

[[_index|..]]

[[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_2_1|theorem_2_1]]: Pomerance's elementary proof that the number of y-smooth integers up to x
is x exp(-(1+o(1)) u log u), u = log x/log y, uniformly for y between
exp((log x)^epsilon) and exp((log x)^{1-epsilon}) with epsilon fixed.

[[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_3_1|theorem_3_1]]: The maximum F*(x) of the number f(n) of unordered factorizations of n
over n <= x is x/L(x)^{1+o(1)}, with L(x) = exp(log x logloglog x/loglog
x), the principal result of Canfield, Erdos and Pomerance (1983).

[[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_1|theorem_4_1]]: The maximum N*(x), over n <= x, of the number N(n) of m with phi(m) = n
is at most x/L(x)^{1+o(1)}, with L(x) = exp(log x logloglog x/loglog x),
a result first published by Pomerance in 1980.

[[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_4|theorem_4_4]]: Assuming Hypothesis 4.3, that the primes p <= x with P(p-1) <= exp((log
x)^{1/2}) number x/exp((1/2+o(1))(log x)^{1/2} loglog x), the maximal
number N*(x) of preimages under Euler's function of an n <= x is
x/L(x)^{1+o(1)}.

[[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_6|theorem_4_6]]: With E the supremum of the alpha in [0,1) for which the primes p <= x
with P(p-1) <= x^{1-alpha} exceed a constant times x/log x, the maximal
number N*(x) of preimages under Euler's function of an n <= x is at least
x^{E+o(1)}, a theorem first proved by Erdos in 1935.

[[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_5_1|theorem_5_1]]: A simplified proof that the number C(x) of Carmichael numbers up to x is
at most x/L(x)^{1+o(1)}, with L(x) = exp(log x logloglog x/loglog x), the
bound of Pomerance, Selfridge and Wagstaff improving Erdos's 1956 bound,
with the paper's heuristic for a matching lower bound.

***

Pomerance, Carl, Two methods in elementary analytic number theory. In R. A.
Mollin (ed.), Number Theory and Applications, Kluwer Academic Publishers
(1989), 135--161.

This survey (typescript scan, legible) sets out two elementary techniques and
gives fairly complete proofs of their consequences. The upper-bound method, a
form of Rankin's method, introduces a free parameter to replace a finite sum by
an infinite product and then optimizes the parameter; the lower-bound method is
combinatorial, counting integers built from small primes, or with an extra step,
integers built from primes p all of whose prime factors of p-1 are small. Four
problems are treated: the distribution of smooth numbers psi(x,y) (Section 2,
which recalls psi(x,y) ~ rho(u) x for fixed u = log x/log y, with rho the
Dickman-de Bruijn function, and gives an elementary proof of Theorem 2.1), the
maximal order of the function f(n) counting unordered factorizations of n
(Section 3), popular values of Euler's function phi, that is, how large the
number N(n) of solutions m of phi(m) = n can be (Section 4), and pseudoprimes
and Carmichael numbers (Section 5), where an averaged pseudoprime bound is
applied to the search for large random primes. Section 4 recalls, on printed
pp. 146--147, Erdos's conjecture on N(n). In Section 5, Theorem 5.1 (printed
p. 152) gives a simplified proof of the bound C(x) <= x/L(x)^{1+o(1)} of
Pomerance, Selfridge and Wagstaff (reference [23]) for the number C(x) of
Carmichael numbers up to x, with L(x) = exp(log x log log log x/log log x),
and a heuristic elaborating one of Erdos (printed pp. 155--156) suggests
C(x) >= x/L(x)^{1+o(1)}, which would give C(x) = x^{1-o(1)}, a deduction the
paper does not state. The scan posted on the author's homepage prints "R. A.
Mollin (ed.), Number Theory and Applications, 135–161. © 1989 by Kluwer
Academic Publishers." at the foot of its first page (printed p. 135, read on
the page image), every other right reserved.

Source: <https://math.dartmouth.edu/~carlp/>.

**Results.** Labels and pages are the print's; Section 2 runs pp. 137--142,
Section 3 pp. 143--146, Section 4 pp. 146--151 and Section 5 pp. 151--158.

- [[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_2_1|Theorem 2.1]]
  (p. 138): for fixed $\epsilon>0$ and
  $\exp((\log x)^\epsilon)<y<\exp((\log x)^{1-\epsilon})$,
  $\psi(x,y)=x\exp(-(1+o(1))u\log u)$ uniformly as $x\to\infty$, where
  $u=(\log x)/\log y$ and $\psi(x,y)$ counts $n\le x$ with largest prime
  factor at most $y$.
- [[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_3_1|Theorem 3.1]]
  (p. 143): $F^*(x)=\max\{f(n):n\le x\}=x/L(x)^{1+o(1)}$, where $f(n)$
  counts unordered factorizations of $n$ into factors exceeding $1$ and
  $L(x)=\exp(\log x\log\log\log x/\log\log x)$; the principal result of
  Canfield, Erdős and Pomerance (1983).
- [[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_1|Theorem 4.1]]
  (p. 147): $N^*(x)=\max\{N(n):n\le x\}\le x/L(x)^{1+o(1)}$, where $N(n)$
  counts $m$ with $\varphi(m)=n$; first published by Pomerance in 1980.
- [[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_4|Theorem 4.4]]
  (p. 149), with Hypotheses 4.2 (p. 148) and 4.3 (p. 149): assuming that
  the primes $p\le x$ with $P(p-1)\le e^{(\log x)^{1/2}}$ number
  $x/\exp((\frac12+o(1))(\log x)^{1/2}\log\log x)$, $N^*(x)=x/L(x)^{1+o(1)}$.
- [[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_6|Theorem 4.6]]
  (p. 150), with Definition 4.5 (p. 150): $N^*(x)\ge x^{E+o(1)}$, where $E$
  is the supremum of the $\alpha\in[0,1)$ for which, for some $c_\alpha>0$,
  the primes $p\le x$ with $P(p-1)\le x^{1-\alpha}$ exceed
  $c_\alpha x/\log x$ for all $x\ge2$; first proved by Erdős (1935). The
  paper reports $E\ge1-(2\sqrt e)^{-1}=.69673\ldots$ (Friedlander).
- [[pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_5_1|Theorem 5.1]]
  (p. 152), with Lemma 5.2 (p. 154): $C(x)\le x/L(x)^{1+o(1)}$ for the
  number $C(x)$ of Carmichael numbers up to $x$, a bound of Pomerance,
  Selfridge and Wagstaff improving Erdős's $x/L(x)^c$, given a simplified
  proof; the page also records the heuristic lower bound (pp. 155--156)
  and the pseudoprime bounds of Section 5, including the averaged bound
  (5.9) (p. 157).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result. The
upper-bound method surveyed here, Rankin's method, bounds a count by a free
parameter that turns a constrained sum into an unconstrained product, then
optimizes the parameter. The corpus uses the same device on parity vectors:
Fact 2 in the proof of
[[../wiki/theory/g2_divergence/b2/L32_class_a_statistics/_index|L32, the class-A statistics]],
bounds the number of parity words of length k with at least 0.55k ones by
2^k exp(-k/200) through an exponential moment over independent bits, with no
literature input. On the divisor side, the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/mcld_start_moment_stratification/_index|start-moment lead on the moving-conductor LCM decay lemma (MCLD)]]
under
[[../wiki/theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
names a smooth-moduli fiber-multiplicity input for the conductors met along an
orbit as its open hole and lists the survivor-conditioned smoothness
probability among what a refutation would need, and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/mcld_start_moment_stratification/evidence/dickman_audit|its Dickman audit]]
records that smoothness alone bounds no conductor's size. Theorem 2.1 here,
psi(x,y) = x exp(-(1+o(1)) u log u) for exp((log x)^epsilon) < y <
exp((log x)^{1-epsilon}), with its Rankin upper bound and combinatorial
lower bound, is the standard count of y-smooth integers that such an estimate
would start from. It counts all integers up to x, not conductors produced
along an orbit, so it supplies neither the conditioned probability nor the
multiplicity input, and the results of Sections 3-5 on factorizations,
Euler's function and Carmichael numbers bear on nothing in the corpus. No
claim or lead cites the source.

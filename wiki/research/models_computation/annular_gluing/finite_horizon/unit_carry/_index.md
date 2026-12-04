---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry
title: "Unit carry and the remaining integer source constraint"
desc: "A whole-conjecture rank sketch with uniform necessary word bounds, tested periodic-height repairs, and the exact unresolved least-residue exclusion."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Unit carry and the remaining integer source constraint

[[research/models_computation/annular_gluing/finite_horizon/_index|..]]

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/_index|evidence/]]: Complete finite core, named integer controls, rational repair examples, and a compact 797-letter witness defeating every primitive periodic height certificate.

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/_index|source_height/]]: Exact mixed-base source cells, finite first-crossing anchor constructions and scoped exclusions, with uniform original-source closure still open.

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/transfer|transfer]]: Exact occupied cylinders and a scaled positive integer cycle refute two proposed transfers; the absolute unit carry removes only the second control.

***

The target is that every positive integer reaches 1. Exact annular
elimination and coupled affine identities leave a global payment
obligation. The construction here uses complete finite valuation
windows to specify that unpaid cost. Its last arithmetic implication
remains open; no proof of Collatz is claimed.

## Complete argument and its standing

For \(n_t=S^tm\), \(A_t=\sum_{i<t}v_2(3n_i+1)\), and
\(w_t=19t-10A_t\), use the definitions of
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007]].
Write \(\lambda_c=10\Lambda_c\), \(U_c=\log_2n+\lambda_c/10\),
\(V_c=7U_c\), and \(R_c=n^{10}2^{\lambda_c}\).

1. **Proved, author standing.** Finite horizons define these quantities
   without assuming a return. The true cumulative inequality, before
   the first hit of 1, is

   \[
   T\le V_c(m)-V_c(n_T)+7\sum_{t<T}X_c(n_t).
   \]

   The signed one-step identity uses
   \(-(7/10)(\mu_{t+1}-\mu_t)\); replacing that signed increment
   by its positive part gives an inequality, not an identity.
2. **[GAP 1.]** Bound the full positive-defect series on each fixed
   integer orbit. This statement is equivalent to Collatz. If finite,
   its remaining tail, multiplied by 7 and added to \(V_c\), yields a
   nonnegative potential decreasing by at least 1.
3. **Proved conditional consumer.** The integer predicate
   [[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/_index|\(P_{16}\)]]
   supplies such a bound by rank-decreasing finite jumps. It gives
   \(\tau(m)\le qL\) and \(\sum X_{16}\le153qL/10\), with
   \(N=m2^{\lceil\lambda_{16}(m)/10\rceil}\),
   \(q=\lfloor(N-1)/2\rfloor\),
   \(L=1+16(\operatorname{bitlength}(N)+1)\), and
   \(N\le2m^{77/5}\). This includes exclusion of infinite climbs.
   **[GAP 2.]** The universal predicate itself is open.
4. **Proved finite interface, author standing.**
   [[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|L5014]]
   gives immediate descent at every nonterminal odd start below
   3080830. A failure of \(P_{16}\) must avoid the core through its
   entire shifted window and meet the all-times constraints below.
5. **Proved necessary bound, author standing.**
   [[theory/models_computation/annular_gluing/L5012_two_window_information_bound/_index|L5012]]
   gives information cost greater than \((7/5)\log_2m-43/10\) for
   every such failure. The absolute unit constant sharpens the bound
   to \((39/25)\log_2m-89/20\) in annuli with index at least 256.
   This is a word bound, not an integer count.
6. **[GAP 3.]** Exclude the least positive integer representatives of
   the coherent failing words from their original real-size annuli,
   or prove an effective bound leaving only verifiable exceptions.
   The cylinderwise and scale-covariant transfers are false at the
   scopes in [transfer.md](transfer.md). Primitive local-period heights
   and their real-interval refinement fail to cover the relaxed class
   by [[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_index|L5013]].
   No uniform supplier for this final implication is established.

The summability target is C-equivalent. The exact residue exclusion is
equivalent to \(P_{16}\), which is sufficient for C; its converse and
strict logical strength are unknown. None of these is assigned a
strictly weaker target label. Necessary word bounds alone imply
neither \(P_{16}\) nor convergence.

## All future addresses on one original integer

Put \(b_t=3^tm+C_t=2^{A_t}n_t\), where
\(C_0=0\) and \(C_{t+1}=3C_t+2^{A_t}\). Let

\[
K_t=A_t+H_c(n_t),\quad
j_t=\max\{s\ge t:A_s\le K_t\},\quad
\mu_t=\max_{t\le s\le j_t}w_s,\quad T=j_1.
\]

The predicate \(P_c\) fails exactly when for every \(1\le t\le T\)
there is an actual index \(s_t\in[t,j_t]\) satisfying

\[
2^{A_{s_t}+(c-1)A_t}\le b_t^c,\qquad
b_t^{10}2^{w_{s_t}}\ge m^{10}2^{19t+\mu_0}.          \tag{A}
\]

The first condition is the horizon constraint; the second follows from
\(R_c(n_t)=b_t^{10}2^{\mu_t-19t}\). Negative exponents are moved to
the other side to obtain integer comparisons. No supporting record
or future word is chosen independently of the original orbit.

For any nondescending rank before 1,

\[
7(\mu_t-\mu_0)>10t,\qquad s_t>j_0,\qquad
K_t\ge A_{j_0+1},\qquad n_t^{77}\ge m^5\quad(c=16).
\]

Indeed
\(U_c(n_t)-U_c(m)=(\mu_t-\mu_0)/10-
(19/10-\log_2 3)t+E_t\), and the local drift before 1 exceeds
\(1/7\). Thus every supporting maximum lies beyond the original
window. These constraints retain the dependence lost by independent
word models.

To make the remaining arithmetic test finite for each word, include
the first step beyond every window used in (A). For its length \(L\),
valuation \(A\), and carry \(C\), compute

\[
r=(2^A-C)3^{-L}\pmod{2^{A+1}},\qquad0<r<2^{A+1}.
\]

For \(2^k\le m<2^{k+1}\), \(A+1>k+1\) in the failure class.
Hence the only possible integer source in that annulus is \(r\)
itself. Evaluate the exact horizons and (A) at that same integer.
Proving that no word passes both tests proves \(P_{16}\). Merely
rewriting the predicate this way supplies no uniform exclusion.

## Tested repairs and post-mortem

The rate-three supplier
[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|G3 is refuted]],
with the canonical exact integer certificate supplied by
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|L5142]].
The coefficient-eight predicates \(P_8,Q_8\) remain open. Numerical
optimization of failure profiles gives upper bounds on their minimum
cost, not the lower bound needed for exclusion. L5012 replaces that
inference by an analytic estimate uniform over all admissible profiles.

The next repair uses the literal unit carry and the no-drop size floor,
not a larger finite residue chart. It excludes the scaled integer
control from its hypotheses. It still admits coherent rational failures
with arbitrarily detailed actual exit addresses; small carry alone is
not an integrality argument.

Closing the word around one periodic center fails on a period-1000
rational example. Retaining every local period, original prefix and
primitive odd factor repairs that example: 1290 of its 34191 forms
exclude the source annulus. This stronger policy still fails on the
compact 797-letter example. Real localization was then tested and also
fails. Exact modular inversion excludes this one word but returns the
same unresolved uniform least-residue question.

No credible uniform arithmetic estimate emerges from these tested
repairs. Repeating the sieve at a larger period or source cutoff does
not address its demonstrated failure. A new input would need to use the
actual low residue of the literal carry polynomial, or supply a
different cumulative bound. No such input is assumed here.

## Conditional logarithmic comparison

For scope, the unproved coefficient-sixteen analogue of G3 would demand
\(\mu_T-\mu_0\le3T\) on core-avoiding positive-defect windows.
If it held universally, the existing finite-core consumer would give

\[
\tau(m)\le2016U_{16}(m)+58
\le\frac{155232}{5}\log_2m+58.
\]

Every good block decreases \(U\) by more than its length divided by
2000, because \(8/5-\log_2(100/33)>1/2000\). Their total length is
at most \(2000U(m)\); the last path to the core has length at most
\(16U(m)+17\), followed by at most 41 odd steps. This is a conditional
comparison only. The actual horizon budget extension is at most 11;
the value 10 already fails at \(39\mapsto59\).

## Integrality and controls

Positivity gives the lower bound on the potential. Exact valuations keep
all ports on one original orbit. Ordinary integer size determines the
horizon and the finite address count in the conditional consumer.
The decisive missing restriction is the integer source in its actual
congruence class, not just a positive rational or a family of words.

The four control cycles have no strict future rank drop from a
minimum-rank state, and their integer periodic center gives zero in the
height test. A unit potential around any such cycle would demand
\(0\le-\text{period}\). For \(5x+1\), the positive drift margin
also fails because \(19/10<\log_2 5\).

The [evidence scope](evidence/_index.md) states the finite domains,
partial named-word checks and exact witness replay. All mathematical
claims here retain author standing.

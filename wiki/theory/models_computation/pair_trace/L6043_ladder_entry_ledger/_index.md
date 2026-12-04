---
name: theory/models_computation/pair_trace/L6043_ladder_entry_ledger
desc: "Every entry to a nonperiodic odd-source orbit is a spine or a 4x+1 ladder rung, with exact relative clocks; finite completion makes reciprocal clocks summable."
tags: []
sources: []
id: L6043
statement: |
  For an odd positive source and a nonperiodic endpoint, the ancestor
  tree is the disjoint union of its initial tree, intervening orbit
  states, the even spines and the up and down 4x+1 rung trees defined
  in the body, with the displayed exact relative clocks. On an
  entirely nonrepeating orbit these give the stated necessary and
  sufficient no-gain criterion. Every finite prefix satisfies
  sum_(s<H) 1/A_s=4(x_H/A_H-n)+1/A_H-1; hence finite completion
  and A_H tending to infinity imply reciprocal-clock summability.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:01:16Z
updated: 2026-10-27T19:08:14Z
---

# theory/models_computation/pair_trace/L6043_ladder_entry_ledger

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6043_ladder_entry_ledger/_proof|_proof]]: First meeting with the orbit classifies every positive ancestor; a reciprocal telescope gives the finite-completion consequence.

[[theory/models_computation/pair_trace/L6043_ladder_entry_ledger/evidence/_index|evidence/]]: Exact finite ancestor classifications and reciprocal-clock identities.

***

For the shortcut positive $3x+1$ map, put $x_t=T^t(n)$ and
$A_t=3^{O_t}/2^t$, with $O_t$ the number of odd inputs before time $t$.
Write $\operatorname{Tree}(z)$ for all positive integer ancestors,
including $z$, and $\kappa(z)$ for the supremum of their incoming clocks.
Assume $n$ is odd and $x_t$ is not periodic. This also excludes a repeated
value in its prefix. For each odd state $y=x_r$, put

\[
 k_r=v_2(3y+1)-1,\quad
 u_j(r)=4^jy+(4^j-1)/3,\quad
 d_i(r)=(y-(4^i-1)/3)/4^i,
\]

where $j\geq1$ and $1\leq i\leq\lfloor k_r/2\rfloor$.
Let $S_r=\{2^m(3y+1):m\geq0\}$. Then

\[
\begin{split}
 \operatorname{Tree}(x_t)={}&\operatorname{Tree}(n)
 \sqcup\{x_1,\ldots,x_t\}\\
 &\sqcup\bigsqcup_{r<t,\ x_r\text{ odd}}
       \left(S_r\sqcup\bigsqcup_{j\geq1}\operatorname{Tree}(u_j(r))\right)\\
 &\sqcup\bigsqcup_{r+2i<t}\operatorname{Tree}(d_i(r)).
\end{split}
\]

All unions are disjoint. A source in an up-rung tree has relative clock
$W(g\to u_j)/(4^jA_r)$; one in a down-rung tree has relative clock
$4^iW(g\to d_i)/A_r$. A spine member $2^m(3y+1)$ has relative clock
$1/(3\cdot2^mA_r)$. An orbit member $x_s$ has relative clock $1/A_s$.
Consequently, on an entirely nonrepeating odd-source orbit, no incoming
source at any horizon has relative clock greater than one exactly when

\[
 \kappa(n)\leq1,\quad A_s\geq1,\quad
 \kappa(u_j(r))\leq4^jA_r,\quad
 \kappa(d_i(r))\leq A_r/4^i
\]

for all the indicated indices.

For every finite prefix, independently of the tree hypotheses, writing
$L_H=x_H/A_H$ gives

\[
 \sum_{s<H}A_s^{-1}=4(L_H-n)+A_H^{-1}-1.
\]

Thus $L_H\to L<\infty$ and $A_H\to\infty$ imply
$\sum_s A_s^{-1}=4(L-n)-1<\infty$. If also $A_s\geq1$, then
$\sum_s A_s^{-2}<\infty$. This does not assert exponential growth.

The [proof](_proof.md) gives the first-entry classification. The
[evidence](evidence/_index.md) replays the 27 and 31 prefixes, including
empty heads and the first smaller source 15 at endpoint 23.

## Standing

Author-recorded, tier 0. The ledger supplies exact tests for a gain;
it does not force one. The
[[theory/models_computation/pair_trace/L6044_conditioned_rung_hazard/_index|conditioned-hazard counterexample]]
shows why its rung thresholds cannot be inserted into an unconditional
Haar tail estimate.

## Roadmap

The fixed-integer supplier and positive-cycle
exclusion remain open.

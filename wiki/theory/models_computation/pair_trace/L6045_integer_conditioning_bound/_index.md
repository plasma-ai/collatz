---
name: theory/models_computation/pair_trace/L6045_integer_conditioning_bound
desc: "Actual positive sources give summable conditional excess-count bounds and ternary density one at an attained incoming envelope."
tags: []
sources: []
id: L6045
statement: |
  On a finite or infinite actual positive orbit whose endpoints are
  nonperiodic, assume J_t=(x_t+1)/A_t is bounded by R. The supremum
  Gamma of all relative incoming clocks is finite and attained.
  For each k>=1 let b_k be the sum of (gamma_m/Gamma)^2 over odd
  positive sources whose incoming odd-count excess is k. The relaxed
  event of a clock greater than Gamma has conditional Haar probability
  at most b_k on n+3^k Z_3, and sum_k b_k<=2R/Gamma-1. Thus the
  relaxed envelope is at most Gamma on a set of ternary density one
  at n. Every bounded same-count boundary price has a finite signed
  source alphabet and stabilizes on an infinite such orbit.
status: proved
tier: 0
depends_on: [L6010]
created: 2026-10-27T19:46:00Z
updated: 2026-10-27T19:52:58Z
---

# theory/models_computation/pair_trace/L6045_integer_conditioning_bound

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6045_integer_conditioning_bound/_proof|_proof]]: A cut at the fixed source's conditioned odd-count excess gives Haar tails on disjoint positive-source classes.

[[theory/models_computation/pair_trace/L6045_integer_conditioning_bound/evidence/_index|evidence/]]: Complete source pools, invariant count classes, full affine cuts and an exact conditional survival certificate.

***

Let $x_t=T^t(n)$ be an actual positive shortcut $3x+1$ orbit,
with $t$ in $0,\ldots,H$ or in all nonnegative integers. Every endpoint
under consideration is assumed nonperiodic. Write $w_t$ for its actual
word, $O_t=|w_t|_1$, $A_t=3^{O_t}/2^t$, and

\[
 J_t=\frac{x_t+1}{A_t}\leq R<\infty.
\]

For a positive source $m$ reaching some $x_t$ after $M$ steps and $P$
odd inputs, define

\[
 \gamma_m=\frac{3^P2^t}{2^M3^{O_t}},\qquad e(m)=P-O_t.
\]

Nonperiodicity and deterministic forward motion make both quantities
independent of the chosen meeting. Let $S$ contain all such sources and
$\Gamma=\sup_{m\in S}\gamma_m$. Then $1\leq\Gamma<\infty$, and
the supremum is attained. For $k\geq1$ put

\[
 b_k=\sum_{\substack{m\in S\text{ odd}\\e(m)=k}}
       (\gamma_m/\Gamma)^2.
\]

Keep the original words fixed while varying only the ternary coordinate:

\[
 \mathcal E=\{\eta\in\mathbb Z_3:
       K(F_{w_t}(\eta))>\Gamma A_t\text{ for some }t\}.
\]

Here $K$ includes every fully guarded inverse word and the empty word.
For normalized Haar measure $\mu$,

\[
 \mu(\mathcal E\mid n+3^k\mathbb Z_3)\leq b_k,
 \qquad \sum_{k\geq1}b_k\leq\frac{2R}{\Gamma}-1.       \tag{1}
\]

In particular $\mu(\mathcal E\mid n+3^k\mathbb Z_3)\to0$.
The complement has ternary density one at the actual integer $n$ and
positive Haar measure. When the actual orbit has no gain, $\Gamma=1$.
This is conditional survival of a relaxed coordinate; it does not
produce or exclude an actual positive integer with an infinite word.

There is also an exact finite alphabet for same-count boundaries.
At price $D=2^\delta$, $\delta\geq0$, a word of count $O_t$ and
length $t+\delta$, starting at an odd source, has

\[
 z=Dn+h,\qquad
 1-Dn\leq h\leq D(J_t-n)-1\leq D(R-n)-1.              \tag{2}
\]

The reachable set at each fixed price increases under original suffix
appending and is finite. Consequently it eventually stabilizes on an
infinite orbit. Offsets can be negative: see
[[theory/models_computation/pair_trace/L6046_negative_boundary_offset/_index|the exact counterexample]].
Neither stabilization nor (1) is a lower bound forcing entry of a
gaining source.

The [proof](_proof.md) retains the full conductor when it cuts at exactly
$O_t+k$ inverse odd steps. The [evidence](evidence/_index.md) checks
complete positive source pools, invariant excess counts, exact finite
boundary sets and a conditional survival bound greater than $8/9$
on $27+81\mathbb Z_3$ through the original time 58.

## Standing

Author-recorded, tier 0. The countable estimate is proved in the text;
finite evidence does not certify an infinite orbit.

## Roadmap

The uniform-in-time
fixed-integer JOIN supplier and positive-cycle exclusion remain open.

---
name: theory/g2_divergence/L13543_signed_two_order_walk_floor/evidence
desc: |
  Exact checks for the signed two-order estimate and the floor for
  one-ratio walks: the step inequalities, the telescoped identity, the
  signed polynomial of walks with few paid edges, the numerical
  margins of the two orders, the sizes of the local count, a control
  for the real hypothesis, the least costs of every m up to 20000
  against the count of far phases and the rounded path, the two
  inequalities behind the explicit form, and the constants of the
  remark on real x.
tags: []
sources: []
created: 2026-12-02T22:10:00Z
updated: 2026-12-03T06:08:14Z
---

# theory/g2_divergence/L13543_signed_two_order_walk_floor/evidence

[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|..]]

[[theory/g2_divergence/L13543_signed_two_order_walk_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13543_signed_two_order_walk_floor/evidence/main.py

Exit status 0 means every check passed. Everything is exact: integers
and rational numbers, with $3/2<\alpha<317/200$ certified by
$2^3<3^2$ and $3^{200}<2^{317}$. The run takes a few seconds; with
`--quick` the least costs stop at $m=4000$.

**What the run checks.** Section numbers are those of the
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_proof|proof page]].

1. **The steps** (section 2), for $x\le3000$: the two inequalities
   (2.1) on every edge; from 1 the next state is 1 or 2 and the edge
   is paid; from 2 only the edge to 3 is free; from 3 or above the
   next state is at least 4.
2. **The identity (2.2)** on 300 walks of 60 steps.
3. **The signed polynomial** (section 3.3) on 600 cases: walks from a
   start of 3 or more with at most three paid edges, at the strides 8,
   12 and 16. The coefficients are integers within $2f\,9^R$, some
   negative; $Z+S(q^d)=2Bq^Ty_T$; its valuation at 2 is at least
   $T+1$; and it is at least $Z/3$.
4. **The margins** of section 1.7 and the inequality of section 1.4,
   from the bounds on $\alpha$ and $md\ge800$.
5. **The sizes** of sections 3.2, 3.4 and 4 at $L\ge1000$.
6. **The control** for hypothesis (ii): $S=X^{100}-1$, $Z=1$,
   $d=100000$.
7. **Least costs** (section 5), for every $m\le20000$: $d(m)$ by
   recursion over predecessors; a least path has at least $t_m$
   edges; $d(m)\le2D_{1/10}(m)+1$; and the rounded path is a walk
   from 1 to $m$ whose cost lies between $d(m)$ and
   $2D_{1/10}(m)+1$. The largest least cost is 14, first at
   $m=9605$.
8. **The explicit form:** $(m+2)/3\ge\sqrt m$ and
   $[v-2]_+^2\ge v^2/2-4$ on samples.
9. **Remark 5.1, on real $x$:** its rational constants, with
   $\ln2<0.693148$; and, on a grid of rational $x$ from 4 to 400 at
   $\varepsilon=1/10$ and $1/25$, the two inequalities of the proof of
   L13516 that it uses, with the sums cut at 60 terms and the rest
   bounded.

**What the run does not check.** Clause (a) needs $m\ge100$ and
clauses (b) and (c) begin at $2^{1000}$ edges; no run reaches them.
The run checks the identities and the inequalities that their proofs
use.

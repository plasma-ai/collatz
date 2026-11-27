---
name: theory/g2_divergence/L4537_selectable_monotone_reset_equivalence/_proof
title: "Monotone reset certificates with selectable bounds \u2014 argument"
desc: "Finite completions characterize selectable-bound certificates by bounded output runs and a strict original normalized completion inequality."
tags: []
sources: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:15:00Z
---

# Monotone reset certificates with selectable bounds — argument

***

The statement is [[theory/g2_divergence/L4537_selectable_monotone_reset_equivalence/_index|L4537]].

**Proposition R (author-recorded).** Let x be an ordinary
positive divergent ternary orbit with finite completion
K_x=lim H_x(t). Let y be a fixed ordinary positive orbit, and assume
finite K_y=lim H_y(s) if y diverges. A certificate of L4534's monotone
type exists, with some positive epsilon, finite M, finite Cmax,
strictly increasing input anchors beginning at zero, a finite first
output edge and one eventual output-edge bound, if and only if:

    y diverges and has eventually bounded odd runs, and
    K_y/(m+1) > K_x/(n+1).                         (R)

The bounds and the clocks in this proposition are existential. It is
not an equivalence for the prescribed M=12, epsilon=1/4, edge-eight
solver, nor for prescribed input anchors or a prescribed lead cap.

**Necessity.** L4534 gives divergence and bounded output runs. Finite
completions then imply P_x(t),P_y(s) tend to infinity. At the anchors,
with g_j in [epsilon,M],

    C_j = [H_y(s_j)+g_j/P_y(s_j)]/H_x(t_j)
        -> K_y/K_x.

Since C is nondecreasing,

    (m+1+epsilon)/(n+1) <= C_0 <= K_y/K_x,

which gives (R). This is an original-source condition. If
D_x=K_x-(n+1) and D_y=K_y-(m+1), it is equivalently D_y/(m+1)>
D_x/(n+1), with a positive margin needed for a specified epsilon.

**Sufficiency.** Suppose (R), and let R bound output odd runs on a tail.
Choose gamma>0 small enough that

    gamma <= (2/3)^R/4,
    C_0=(m+1+gamma)/(n+1) < K_y/K_x.

Take output anchors just after successive even steps on that tail.
Between successive anchors the output word is 1^r0, with 0<=r<=R.
Define L_j=H_y(s_j)+gamma/P_y(s_j). Direct iteration gives

    L_(j+1)-L_j
      = [(1+2gamma)(2/3)^r-gamma]/P_y(s_j) > 0.   (3.1)

Thus L_j increases to K_y. Choose the first tail anchor so late that
L_1>C_0 K_x; the edge from s_0=0 to this anchor is one finite edge.
For each j>=1 choose t_j>t_(j-1) so late that

    H_x(t_j) >= K_x L_j/L_(j+1).

This is possible because L_j<L_(j+1) and H_x tends to K_x.
Set C_j=L_j/H_x(t_j). Then

    C_j <= L_(j+1)/K_x <= C_(j+1),   j>=1,
    C_1 >= L_1/K_x > C_0,
    0<C_j<K_y/K_x.

The gap is exactly -gamma at every anchor, including time zero.
Take epsilon=M=gamma and Cmax=K_y/K_x. Output increments are
eventually at most R+1; all input anchors are finite and increasing.
These are L4534's hypotheses, using its finite-completion branch,
not its extra input-clock growth branch. This proves the converse.

**First test and limits.** The exact program tests (3.1) on literal
positive branches 1^r0 for every 0<=r<=12. No divergent positive output
is asserted by the test. The proof uses the ternary shifted deposit
identity; the signed and quinary odd branches have deposit -1 under
x+1, so the monotonicity calculation is not their analogue.

**Post-mortem.** The broad monotone interface still encodes an already
divergent bounded-run output, now with an additional strict normalized
completion comparison. This neither proves nor refutes the much more
specific fixed-source invariant sought for L4534. Finite passing
prefixes do not supply any of these whole-future facts. An identity is
one possible supplier, not a proved necessary form of every supplier.

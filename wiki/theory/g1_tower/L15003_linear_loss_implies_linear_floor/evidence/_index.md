---
name: theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence
desc: |
  Exact checks of the constants of the claim, of the identities and
  inequalities of its proof on orbits with their measured loss, and of
  the starts to 2^20. The hypothesis itself is open, so no instance of
  it is tested.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence

[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_index|..]]

[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root.

    uv run --no-sync python \
        wiki/theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence/main.py

The full run takes a few seconds, and `--quick` one or two. The
program uses the standard library and the repository harness.
Identities are checked with integers. Each logarithm is an enclosure of
width $2^{-64}$ with integer ends, from repeated squaring.

**What is checked.**

- *Constants.* The inequality $2^g-1\le3^{g-1}$ for $g\le400$, with
  equality at 1 and 2 only, and the failure of the lemma on gaps with
  $A=3/2$ in place of $A^*$. The value $1/2$ of the constant of (a) at
  $A=2(1-\varepsilon)$, as an identity of forms in $\log_23$, for
  $\varepsilon=1/100$, $1/10$ and $1/5$. The signs of $\theta$ at
  $\varepsilon=1/100$ for $A=2.682$ and $A=2.683$. At the same
  $\varepsilon$, the constant of (a) is above $c_0$ for $A=2.6782$ and
  below it for $A=2.6783$.
- *The cycle $\{1,2\}$.* The data of its chains, up to 59 hops. At the
  same three $\varepsilon$ and the least slope $2(1-\varepsilon)$, the
  equality in display (14), as an identity of forms in $\log_23$, and
  $1/\theta>2$.
- *Starts to $2^{20}$.* Each start above 1 reaches a smaller value.
  Both modes run this check in full. It is the finite input of (c).
- *Identities.* On the orbits of 1 to 2500 and of six starts $2^m-1$,
  the law of each hop with toll $2^g-1$, the product formula for the
  height of a chain, and the bound (16) for distinct even terms. The
  quick mode stops at 150 in place of 2500.
- *Inequalities.* On the same orbits, up to 40 steps past the first
  repeat, displays (6), (7), (8) and (15), for 14 pairs
  $(\varepsilon,A)$. Display (15) is tested up to the first repeat, the
  others at every time. The program uses an upper bound for the
  least nonnegative $B$ that covers the tested chains from the
  first anchor. No uniform bound on $B$ is assumed.
- *Strength of these tests.* Display (6) is tested with the exact terms
  $d_0+(1+\varepsilon)\log_2m_0$ at the first anchor in place of
  $2b(n)$. The test of (15) is weak: the losses $\delta(g)$ that it
  drops leave room for a smaller $A$. It follows from (6) by
  $\delta(g)>0$, so the test of (6) is the one that can detect a wrong
  coefficient there. As controls, with $B$ kept, (6) with
  $A$ lowered by $1/10$ and (6) with the sign of $\varepsilon J_t$
  reversed are each seen to fail. So is a floor with the constant $0.51$.
  The orbit tests do not separate $A^*$ from $A$: with $A$ in place of
  $A^*$ they pass too, because the measured $B$ absorbs the difference.
  That the maximum is needed in display (4) is shown only by the exact
  check at $g=2$ and $A=3/2$.

**What is not checked.** Whether one pair $A,B$ serves every orbit is
the open hypothesis. Clause (c) is therefore not tested on an instance;
the limits in Section 5 of the [proof](../_proof.md) are arguments, and
only their constants and the case of the cycle $\{1,2\}$ are computed.

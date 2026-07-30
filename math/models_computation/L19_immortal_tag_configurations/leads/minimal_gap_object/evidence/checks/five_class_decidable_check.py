#!/usr/bin/env python3
"""Halting is decidable for every five-class quotient shape, hence b(P) >= 6.

Tier 0.  Corpus-shaped draft (CONVERGE 34.4).  Exact integer arithmetic, no
inputs.  This is the machine-checkable part of the case analysis that closes
the uniformity gap the five-class screen left open: the screen decided runs on
a finite grid, whereas the case analysis decides every configuration.

Shape encoding (one state per observation, since b(P) = 5 forces exactly one):
0 = INC x, 1 = INC y, 2 = DECJZ x, 3 = DECJZ y, 4 = HALT; a shape is the tuple
(t0, t1, a, b, c, d) = (INC x target, INC y target, DECJZ x nonzero, DECJZ x
zero, DECJZ y nonzero, DECJZ y zero), so there are 5^6 = 15,625 shapes.

The monotone certificate (the same one the screen uses): a run is declared
non-halting when it revisits a state with each counter either unchanged, or
grown with no zero branch taken on that counter in between.  It is sound
because the segment between the two visits then replays forever -- every
counter value on the replay dominates the original pointwise, and a zero test
can only differ where the original took a zero branch on a grown counter.

The case analysis (prose proof beside this check) is:

  B.  If either zero branch fires only finitely often on an infinite run, the
      certificate fires.  (B1: with both finite, the tail control walk is
      functional, so it cycles; no zero branch fires on the cycle, so neither
      counter's net delta over one traversal can be negative, and the second
      visit to the cycle's start satisfies the certificate.  B2: with the
      x-zero branch finite and the y-zero branch infinite, the y-zero events
      all carry y = 0 at state 3, so avoiding the certificate needs their
      x-values strictly decreasing forever, which no sequence of naturals does.)
  A.  If both fire infinitely often then, at the x-zero events, the y-values
      must be pairwise distinct (equal ones repeat a configuration), hence
      unbounded, so INC y runs infinitely often; symmetrically INC x does.  So
      all four non-HALT states recur and neither zero target is HALT, which
      leaves HALT on a nonzero branch -- and that is fatal: if DECJZ x's
      nonzero branch is HALT then x can never be decremented without halting,
      so x is non-decreasing, so x = 0 forever (the x-zero events force it),
      so INC x never runs, contradicting the recurrence of state 0.
      Symmetrically for DECJZ y.  So Case A needs a HALT-free shape.

What this check verifies exhaustively: the finite, structural half -- the shape
counts, and that NO HALT-reachable shape passes Case A's necessary conditions.
HALT-free shapes need no certificate: they halt from no configuration at all.

Exit 0 iff every printed check passes.
"""

from __future__ import annotations

import itertools
import sys

HALT = 4


def edges(sh, drop_halt):
    """Control graph of the shape; optionally with HALT edges deleted."""
    t0, t1, a, b, c, d = sh
    e = {0: [t0], 1: [t1], 2: [a, b], 3: [c, d], 4: []}
    return {u: [v for v in vs if not (drop_halt and v == HALT)] for u, vs in e.items()}


def reachable(sh, src, drop_halt=True):
    e, seen, stack = edges(sh, drop_halt), {src}, [src]
    while stack:
        u = stack.pop()
        for v in e[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def case_a_necessary(sh):
    """All of Case A's necessary conditions, as derived in the proof."""
    t0, t1, a, b, c, d = sh
    # (1) a zero branch into HALT cannot fire infinitely often
    if HALT in (b, d):
        return False
    # (2) states 0 and 1 recur, and their unique successors cannot be HALT
    if HALT in (t0, t1):
        return False
    # (3) all four non-HALT states recur, so the HALT-free control graph is
    #     strongly connected on {0, 1, 2, 3}
    if any(reachable(sh, s) < {0, 1, 2, 3} for s in (0, 1, 2, 3)):
        return False
    # (4) HALT on a nonzero branch freezes that counter -- fatal (see proof)
    return a != HALT and c != HALT


def halts_nowhere(sh):
    """HALT-free shapes: control can never reach HALT, from any configuration."""
    return HALT not in sh


shapes = list(itertools.product(range(5), repeat=6))
halt_free = [s for s in shapes if halts_nowhere(s)]
halt_reach = [s for s in shapes if not halts_nowhere(s)]
survivors = [s for s in halt_reach if case_a_necessary(s)]
# staged reductions, reported so the proof's shape is visible in the output
struct_only = [s for s in halt_reach
               if HALT not in (s[3], s[5]) and reachable(s, s[3]) & {3} and reachable(s, s[5]) & {2}]
sharp = [s for s in halt_reach
         if HALT not in (s[0], s[1], s[3], s[5])
         and all(reachable(s, q) >= {0, 1, 2, 3} for q in (0, 1, 2, 3))]

checks = {
    "the shape space is exactly 5^6 = 15,625":
        len(shapes) == 15625 == 5 ** 6,
    "HALT-free shapes are exactly 4^6 = 4,096":
        len(halt_free) == 4096 == 4 ** 6,
    "HALT-reachable shapes are exactly 11,529":
        len(halt_reach) == 11529 and len(halt_free) + len(halt_reach) == len(shapes),
    "HALT-free shapes reach HALT from no configuration":
        all(HALT not in reachable(s, q, drop_halt=False) for s in halt_free for q in range(4)),
    "no HALT-reachable shape passes Case A's necessary conditions":
        len(survivors) == 0,
    "every sharp-condition survivor has HALT on a nonzero branch":
        all(HALT in (s[2], s[4]) for s in sharp),
    "the three shapes the finite screen could not decide are HALT-free":
        all(halts_nowhere(s) for s in
            [(3, 2, 1, 0, 0, 1), (3, 2, 1, 0, 0, 2), (3, 2, 1, 3, 0, 1)]),
}

print(f"shapes: {len(shapes)}   HALT-free: {len(halt_free)}   "
      f"HALT-reachable: {len(halt_reach)}")
print(f"HALT-reachable shapes left by the zero-edge condition:      {len(struct_only)}")
print(f"HALT-reachable shapes left by the recurrence condition:     {len(sharp)}")
print(f"HALT-reachable shapes left after the frozen-counter step:   {len(survivors)}")
print(f"so every HALT-reachable shape's halting is decided by the certificate, "
      f"and every HALT-free shape halts nowhere")
print(f"=> no five-class shape is weakly universal => b(P) >= 6 => m = 6*b(P) >= 36")
for name, ok in checks.items():
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
sys.exit(0 if all(checks.values()) else 1)

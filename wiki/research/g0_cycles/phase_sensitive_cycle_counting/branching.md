---
name: research/g0_cycles/phase_sensitive_cycle_counting/branching
desc: "Common-displacement branching is exact transport of bounded return displacements; it recovers the retained finite exclusions and control cycles but supplies no zero-coefficient estimate."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/branching

***

The [whole-target argument](./_index.md) needs
\([X^0]Q_{N,K}<N\) in every cell. Globally this is equivalent to L526,
as is the assertion that no window path survives to depth \(J\) in any
cell. These are not claimed to be equivalent tests within one cell:
shorter cycles can reappear in a multiple of their type.
This page derives the exact relation between starts with a common
displacement, tests it on the retained \((46,29)\) groups, and records
why it does not supply the estimate.

## The transport relation

Keep the notation of [the integer windows](integer_windows.md):
\(S=S_{N,K}\), \(\delta(a)=T^N(a)-a\),
\(A_d=\{a\in S:\delta(a)=d\}\) and \(h(d)=|A_d|\).
[[theory/g0_cycles/L1111_displacement_transport/_index|L1111]] proves
the following.

- **Forward.** \(T(a)\in S\) iff \(\delta(a)\) is even. Then
  \(\delta(T(a))=3^{a\bmod2}\delta(a)/2\).
- **Backward.** \(b\in S\) has a preimage in \(S\) iff either
  \(T^{N-1}(b)\) is even and \(2b<B\), or \(T^{N-1}(b)\) is odd and
  \(b\equiv2\pmod3\).
- **Survival.** \(T\) is injective on \(S\), and
  \(a,\ldots,T^m(a)\in S\) iff \(2^m\mid\delta(a)\).
  So the valuation profile \(C_m\) counts survivors of \(m\) transport
  steps. The depth-\(J\) survivors are exactly the cycle points of the
  cell.
- **Branching.** For \(d\ne0\) with \(v=v_2(d)\), the starts in \(A_d\)
  split by their first \(v\) parities \(u\). \(T^v\) maps each part
  injectively into the odd class \(A_{3^{|u|_1}d/2^v}\). An odd class is fed
  backward from \(2d\), and from \(2d/3\) when \(3\mid d\). The remaining
  starts of an odd class begin their chains.

Two starts \(a\ne a'\) in one class agree on exactly
\(j=v_2(a-a')\) leading parities. After them,
\(T^j(a)-T^j(a')=3^k(a-a')/2^j\) is odd, and the remaining suffix words
satisfy \(\rho(v)-\rho(v')=D(a-a')/2^j\).

Every transport chain other than a cycle has at most \(J\) elements.
A cycle is the only chain of unbounded length.

## Test on the retained groups

At \((46,29)\), \(D=1738366812781\), \(B=5174657\), \(R=127833\) and
\(J=17\). The whole height window, not only the retained subset, was
enumerated. It has 28037 bounded paths and no zero displacement. Its
multiplicity spectrum is

| Group size | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Number of classes | 18529 | 3554 | 622 | 99 | 25 | 1 | 1 |

The ordered collisions total 12600, against
\(N(N-1)=2070\).

The retained subset of
[[theory/g0_cycles/L1149_bounded_path_collision_bound/_index|L1149]]
has two six-start groups:

- \(d=-431\) is odd. All six of its starts are terminal; five are fed
  from \(-862\) by doubling.
- \(d=-1864\), with \(v_2=3\), has seven starts in the whole window. The
  retained search had omitted 80595. Branching gives
  \(h(-1864)=2+2+3\). The prefix \(000\) carries two starts into class
  \(-233\). The prefixes \(010\) and \(100\) carry one start each into
  \(-699\). The prefixes \(011\), \(101\) and \(110\) carry one start each
  into \(-2097\).

The transport profiles reproduce the finite exclusions:
\((16,10)\) gives \(30,16,6,3,1,0\), and
\((27,17)\) gives \(482,235,111,48,17,7,3,1,0\).
At \((46,29)\) the survivors are

\[
28037,14079,7060,3504,1753,878,444,224,113,61,32,16,8,4,1,0.
\]

These complete windows are finite checks of the operation, not a
uniform zero-count estimate.

## Why the relation is not an estimate

Class zero is the unique fixed class of the transport, so the branching
relation reads \(h(0)=h(0)\) there. The relation holds with the same
proof for \(5x+1\) in its cells with \(2^N>5^K\). There it transports
the 14 points of the cycles through 13 and 17 at \((7,3)\). It equally
transports the \(3x-1\) cycles through 5 and 17. An argument that uses
only these relations would therefore prove too much.

What remains is a survival estimate: some depth \(m\le J\) with
\(|S_m|<N\), uniformly. Each level is one parity comparison forward.
Backward, it is a residue modulo three together with the last parity. At
\((46,29)\), 6968 of the 20913 starts whose last window parity is odd are
\(2\bmod3\), against 6971 expected. This near-equidistribution is
observed, not proved. Even exact halving would give only
\(h(0)\lesssim|S|2^{-J}\le B2^{-J}\approx2^N/D\), which L328 bounds by
a polynomial in \(K\), not by \(N\).

## Small-block calibration

Run forcing is the transport's local content. At the start of an odd run
of length \(a\), a cycle point is \(\equiv-1\pmod{2^a}\). At its end it is
\(\equiv-1\pmod{3^a}\), hence at least \(3^a-1\), giving the necessary
condition \(3^a\le B\). Comparing successive phases within that run
also gives an agreement with \(a-1\) odd steps, to which the exact RF
inequality in the [calibration](calibration.md) applies. It excludes one and
two blocks beyond the retained thresholds,
subject to the same Rhin qualification. For three or more blocks it gives
only \(a\le(\log(3/2)/\log3)K+O(\log K)\), which balanced words satisfy.


## Dependence and the failed decay suppliers

Write \(F_u=S_u\) and \(G_v=T^v(S_v)\). Injectivity gives
\(|F_u\cap G_v|=C_{u+v}\), with marginal sizes \(C_u,C_v\).
There is no independent second constraint gained merely by describing
forward survival modulo two and backward survival modulo three.

[[theory/g0_cycles/L1112_bounded_survival_counterexamples/_index|L1112
supplies two counterexamples within the actual bounded family]]. At
\((46,29)\), \(C_6C_0=12448428>12361362=C_1C_5\).
At \((35,20)\), \(C_0=192,C_{11}=1\), contradicting
\(C_{11}\le2\,2^{-11}C_0=3/16\). Its witness is the bounded path
\(2290\mapsto242\), of displacement \(-2048\), weight 20 and maximum
state 3266 below \(B=3700\). The full orbit is retained with L1112.
The prefactor needed just at these two depths is \(32/3\).

The same claim records residue counts \((8,6,9)\) among the 23
tail-odd starts at \((16,10)\). No permutation of those starts can
cyclically advance their residue modulo three. Preserving the full first
\(N-1\) parity tail would fix the start in that height window. A coarser
tail construction with a proved error bound remains unknown.

## Exact component accounting and its limitation

Let \(z=h(0)\), and let \(n_l\) count the finite components with
\(l\) vertices. The transport theorem gives

\[
C_m=z+\sum_{l=1}^J\max(l-m,0)n_l,\qquad
n_l=C_{l-1}-2C_l+C_{l+1}.
\]

Each nonzero-displacement vertex maps injectively to its terminal vertex
and its displacement valuation. If \(O\) is the terminal set, then
\(|S|-z\le J|O|\). This rearranges to a lower bound on z, not the
desired upper bound. Cycle vertices have no terminal to which this
orbit-transport map could charge them.

At \((35,20)\), the counts for lengths \(1,2,3,4,5,6,12\) are
\(62,28,11,3,1,2,1\). The unique 12-vertex component begins at 2290,
ends at 2450 with displacement -2187, and next maps to 1225 outside S.
It accounts exactly for the long survival tail. The same accounting
retains 3 cycle points at the \((3,2)\) 3x-1 control, 11 at its
\((11,7)\) control, and 14 at the \((7,3)\) 5x+1 control.

Boundary differences \(C_m-C_{m+1}\) count finite chains only. Adding
a disjoint cycle to an abstract partial injection changes every
\(C_m\) by one constant and leaves all these differences unchanged.
This is a limitation of boundary-only information, not a counterexample
to the literal integer map. Knowing C_0 and all component lengths
determines z, but a uniform proof needs finite-chain mass greater than
\(C_0-N\), or a new arithmetic charge that leaves a cycle's own orbit.
Neither follows from transport alone.

## A tested charge using adjacent swaps

A parity swap can leave the original orbit while retaining N and K.
For u10v versus u01v the numerator difference is
\(-2^{|u|}3^{|v|_1}\). However,
[[theory/g0_cycles/L1115_adjacent_swap_isolation/_index|L1115 proves an
interval obstruction]]: if an integer interval has diameter W and
\(L=\lfloor\log_2 W\rfloor\), the inequalities

\[
3^{L+1}W+2^L<2^N,\qquad W<2^{N-2}
\]

exclude any cyclic adjacent-swap edge between its bounded N-step paths.
The proof uses a nonzero small numerator difference divisible by
\(2^N\), with a separate argument for the last/first swap.

At (35,20), W=3698 and L=11 meet both inequalities. The entire
192-start family therefore has no such edge. In particular all 20
distinct swapped words of the exceptional 2290-to-242 path fail to
have an admissible bounded integer start. The check includes every
canonical lift in the interval and every intermediate state, and
distinguishes rotations from other words. The literal control cycles
are preserved. Thus a charge of that chain using one admissible
adjacent swap is unavailable. A charge with a different operation or
codomain would need its own construction and bound.

A bound on \(\max_d h(d)\) would be sufficient for exclusion, but its
reverse implication from L526 has not been proved. Only the global
zero-coefficient bound has the stated equivalence. Uniform control of
the number of weight-K starts in the short integer window is also open;
it is a potential helper for a decay argument, not a replacement for
the missing zero-class estimate.

The [signed auxiliary construction](auxiliary_relations.md) is a
different repair of this exact gap. The [proper-factor test](run_factors.md)
retains canonical carry information lost by separate run minima.

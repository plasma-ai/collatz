---
name: research/g0_cycles/source_context_carries/carry_firing
desc: "Admitted target execution is complete; ordinary useful-checkpoint selection survives terminal and two-envelope obstructions."
tags: []
sources: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T12:12:20Z
---

# research/g0_cycles/source_context_carries/carry_firing

[[research/g0_cycles/source_context_carries/_index|..]]

[[research/g0_cycles/source_context_carries/carry_firing/evidence/_index|evidence/]]: Portable exact replay of stable carries, prescribed firing paths, and complete declared rotation spans.

[[research/g0_cycles/source_context_carries/carry_firing/finite_experiments|finite_experiments]]: Complete declared stable-carry and rotation-span tests separate admitted execution from ordinary useful-profile selection.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
the exclusion of nontrivial positive ordinary cycles. This route extends
the [[research/g0_cycles/source_context_carries/joint_profiles/_index|joint-profile
sketch]] from binary heights to Mersenne charges of arbitrary nonnegative
height. All statements here retain author standing; no independent tier
or weaker keystone is claimed.

Three complete author arguments separate execution from selection:

- [[theory/g0_cycles/L13114_ordinary_firing_prefix_bound/_index|L13114]]
  bounds every legal firing prefix on an ordinary source and excludes
  terminal stabilization as a minimum-reducing constructor.
- [[theory/g0_cycles/L13115_admitted_partial_firing_realization/_index|L13115]]
  realizes every already-admitted same-count target by a partial script
  after a common height lift. It takes the target as input.
- [[theory/g0_cycles/L13116_two_rotation_envelope_bound/_index|L13116]]
  excludes all real signed two-rotation envelope constructors on primitive
  ordinary binary sources. Positive lattice expressions in any number of
  rotation profiles are also minimum-preserving by its cone argument.

The [finite experiments](finite_experiments.md) give the tested repairs,
their complete declared domains, and the remaining gap. The
[evidence](evidence/_index.md) regenerates those domains from portable inputs.

## Whole-target argument

1. A hypothetical nontrivial ordinary cycle has a primitive positive
   exponent word $e$, length $K$, total $A$, and $D=2^A-3^K>0$.
   Its odd integer states satisfy $2^{e_i}x_{i+1}=3x_i+1$.
   All states exceed one, so multiplying the rows gives $K<A<2K$.
   Choose a countercycle with globally least positive minimum and
   rotate it so that $x_0=m=\min x$. Then $e_0=1$.
2. Set $(Mu)_i=2^{e_i}u_{i+1}-3u_i$. For nonnegative integer heights
   $H$, put $C_i=2^{H_i}-1$. If $u=M^{-1}C$ is integral and
   $f_i=e_i+H_{i+1}-H_i\ge1$, define
   $y_i=(x_i+u_i)/2^{H_i}$. The positive inverse gives $u\ge0$,
   and substitution gives $2^{f_i}y_{i+1}=3y_i+1$.
3. These $y_i$ have only dyadic denominators. If a phase had negative
   two-adic valuation, the next valuation would be smaller by $f_i$,
   since adding one to $3y_i$ leaves a negative valuation unchanged.
   Following the cycle is impossible. Thus all $y_i$ are integers;
   the literal equations make them odd.
4. If $u_0<(2^{H_0}-1)m$, then $y_0<m$. The new word keeps $K,A$,
   so it cannot be an all-base presentation, which would have $A=2K$.
   Removing any repetition yields a nontrivial ordinary cycle of smaller
   minimum, contradicting the source choice.
5. Put $p_i=2^{e_i}$ and $(Lv)_i=p_i v_i-3v_{i-1}$, with
   $v_i=u_{i+1}$. Starting from constant charge $q\mathbf1$, every
   legal firing prefix with counts $n$ has charge $C=q\mathbf1-Ln$
   and original carry $u_i=qx_i-n_{i-1}$. On an ordinary source this
   automatically pays the full determinant admission.
6. **[GAP23-C]** Select $q\ge0$ and a legal finite prefix ending at
   a Mersenne charge with legal heights and the strict inequality of
   step 4. The acting tool would be a source-conditioned choice of
   stopping counts, or a signed profile identity which determines those
   counts without assuming the desired target.
7. Steps 2--4 consume such a choice and prove L526. Conversely L526
   makes the source class empty. Hence GAP23-C as quantified here is
   equivalent to the target, not a certified weaker statement.

The binary selector GAP19-D and the separately admitted strict-return
selector GAP19-U remain alternatives with their original conditions.
No change of coordinates discharges either supplier.

## Exact failure points and repairs

Terminal stabilization cannot solve step 6: L13114 leaves carry at least
$x$, whereas terminal height at the minimum is at most one. Repetition
does not change the stable-carry period. Partial scripts of larger height
escape this obstruction, and L13115 proves their execution once an
admitted useful target is specified.

Execution alone gives no choice of target. Three fixed legal orders fail
on large native examples even at loads where the useful target is
provably reachable. All unit states, including those inside bulk firings,
are covered by the finite check. This refutes those order selectors only.

Source rotations provide admitted profiles without an external target.
Their positive envelope expressions preserve the minimum. Allowing signed
real coefficients of two envelopes still fails on an ordinary binary
source by L13116. Consecutive triples give exact small native controls,
but their complete stated finite tests find no descent on the larger
seventeen- and forty-letter examples. No uniform triple supplier is held.

The [[research/g0_cycles/source_context_carries/profile_selection/_index|profile-selection
extension]] completes two all-shift triple families on the declared
guards and replaces the peak restriction by a complete normalized-height
optimization. Its native repeated returns pay their larger determinants
but leave ordinary useful-profile existence open. L13114's period
obstruction still covers the ordinary stable range $H_i\le e_i$;
the proposed new-period selector must leave that range.

The missing statement is a rule selecting a useful full-determinant
profile or stopping vector from one closed ordinary source. Larger signed
constructions and source-conditioned adaptive scripts remain outside the
proved obstructions. Their uniform usefulness, not their executability,
is the unresolved issue.

## Integrality and controls

Ordinary integrality supplies both the firing-prefix lattice and the
one-unit crossing obstruction. Native rational cycles need not satisfy
either condition. All comparisons in the finite evidence retain their
native conductor and forcing. The explicit forcing-five $23\to19$
minimum repair is not an ordinary countercycle.

The multiplier-five $17\to13$ repair is retained and increases the maximum.
Positive $3x-1$ cycles have negative cyclic determinant, and negative
$3x+1$ cycles violate positivity. Thus these method barriers and the
conditional realization theorem do not exclude the required controls.

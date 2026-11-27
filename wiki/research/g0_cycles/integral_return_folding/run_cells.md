---
name: research/g0_cycles/integral_return_folding/run_cells
desc: "Complete ordinary inverse rows for interspersed P,Q runs, their coupled height bound, and the remaining closed-source problem."
tags: []
sources: []
created: 2026-10-27T14:52:14Z
updated: 2026-10-27T16:20:01Z
---

# research/g0_cycles/integral_return_folding/run_cells

***

The single-transposition supplier has an ordinary inverse formulation
that retains all run lengths. Put P=(1,2), P'=(2,1), Q=(1,2,2).
Consider a cyclic concatenation of positive P runs and positive Q runs,
with one P replaced by P'. This is a restricted part of the full
folding sketch, not a new decomposition of all positive cycles.

[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_index|The
complete inverse-row exclusion]] proves that such a source cannot have
at most sixty-four Q runs. Its premise is L2921 at author standing.
There is no bound on the lengths of those runs, or on intermediate
heights relative to the minimum. No least-exit assumption is used.

## What the ordinary source supplies

In u=x+5 and v=5u-48, the P, P', Q rows are respectively

    u -> (9/8)u,       u -> (9/8)u+1/4,
    u -> (27/32)u+3/2;

    v -> (9/8)v+6,     v -> (9/8)v+29/4,
    v -> (27/32)v.

Every endpoint of a Q run is an even integer u=15 mod27. At one such
endpoint, h=v_3(5u-48) determines the whole preceding Q run:
s=floor(h/3), with h=3s or 3s+1. The value h=2 mod3 is impossible.
The preceding peak is

    u_peak=(32^s((5u-48)/27^s)+48)/5.

If v_3(u_peak) is odd, the preceding run consists of exactly
(v_3(u_peak)-1)/2 normal P blocks. If it is even, half that valuation
counts the P blocks after P'; undoing P' then recovers the number before
it from another odd valuation. The previous endpoint is unique or
impossible. The full formulas and every divisibility guard are in
[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_proof|the
inverse-row proof]].

This is a complete partial map on ordinary endpoints, with unbounded
run lengths. Its source-specific state is an actual integer, not a
normalized alias, a residue chosen independently at each cut, or a
bounded family of affine targets. It supplies a genuine coverage result
for this alphabet, but does not by itself exclude its closed paths.

## Coupling unequal heights

Let t be the number of Q runs, S their total length, v_* the smallest
valley offset, and c=log32/log27. Terminal integrality and one complete
backwards row give

    27^s <= v_new,        v_old < (32/27)^s v_new.

Therefore, with E_t=sum_(j=0)^(t-1)c^j,

    S <= E_t log(v_*)/log27.                       (1)

No terminal is silently substituted for the minimum: (1) propagates the
height through all the original endpoints. A cut at a minimum prefix
product of the run slopes also gives

    v_* < (48t+5/4)/(1-exp(-Lambda)),
    Lambda=(3R+5S)log2-(2R+3S)log3.                (2)

Together with L2921, these inequalities bound the period for each fixed
t. For t<=64, two explicitly certified rational approximations reduce
the smallest ordinary valley to 65542<=u_*<2^26. The exact inverse map
then resolves all 1241543 eligible integers, following larger endpoints
without a cutoff. This closes the indicated family.

## The unbounded continuation and its failed shortcut

A uniform bound on the number of legal backwards rows before rejection
is false, even with one defect and every valley above the ordinary
minimum floor. For any length L, take L copies of PQ and replace one P
by P'. For a positive word w of totals K,A and numerator N, the
ordinary valuation cylinder is

    x=(2^A-N) (3^K)^(-1) mod 2^(A+1).

Combine it with x+5=15 mod27. The moduli are coprime, so this gives
arbitrarily large positive integer starting values. Choose one large
enough that all L valleys exceed 65542. The PQ row in u is
(243/256)u+3/2; the exceptional P'Q row adds a further 27/128.
Both decrease at such heights. Hence the inverse map has L consecutive
strictly increasing valleys, with only one exceptional row. It rejects
neither by the minimum guard nor by the defect guard along this path.
The evidence constructs and reverses examples through L=128 exactly.

This counterexample only concerns finite open paths. It preserves the
closed-source distinction rather than refuting a cycle argument.
Equations (1)-(2) still contain E_t, which grows exponentially with t,
and the numerator in (2) grows with t. They provide no fixed height
interval when t is unbounded. The missing input is a closed-source
constraint on the unique exceptional row and its entire integer return
orbit, or a descending ordinary fold compatible with that orbit.
The [[theory/g0_cycles/L2446_cluster_window_literal_descent/_index|cluster
descent]] removes the case where the defect ends its P run from a
least-exit source, at arbitrary t. The
[[theory/g0_cycles/L2447_equal_total_mixture_exclusion/_index|equal-total
charge exclusion]] removes a single defect in any repeated fixed-run
background, without a restriction on t. For nonperiodic backgrounds
with at least one P after the defect, no uniform closed-source
implication is proved here.

An unrestricted inverse search would simply restate that missing input.
A credible continuation must use the cyclic congruence across the
exception, or the complete predecessor cells, instead of extrapolating
the finite termination table. The full folding target additionally owes
multiple defects and returns outside this alphabet. These remain open;
the restricted exclusion does not change the standing of L526.

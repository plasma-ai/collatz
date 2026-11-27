---
name: research/g0_cycles/nonaffine_words/residue_transducer/graph_failures
desc: "Exact one-lap, primitive-rank, monotonicity, contraction and signed-drift counterexamples for the integer residue graph."
tags: []
sources: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:30:00Z
---

# research/g0_cycles/nonaffine_words/residue_transducer/graph_failures

The [[theory/g0_cycles/L2793_lowbit_mechanical_clock/_index|deterministic integer map]]
is F_c(V)=(3V+lb(V))/2^c, with a positive integer successor required.
The following failures block specific coverage arguments. The
[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|exact evidence checks every listed trajectory and fixed-point row]].

## Period is not the number of clock laps

At forcing 295, the three-phase source (1,1,3) has maximum 2891.
The clock (4,2,4) has a two-lap component with gauge coordinates
(1954,1613,2567,1999,1573,2507). All odd target phases are below
2891, but their true primitive period is six. Thus finding an arbitrary
finite graph cycle is not the required one-lap rank decrease. Conversely
the reverse move has period six to three and maximum 2567 to 2891;
it is a valid lexicographic decrease which a maximum-only filter misses.
Both aspects must be respected by a complete search.

## Order and its anchored repair are false

For unit forcing with clock powers (4,4,2),

    112 -> 88 -> 68 -> 104,
    114 -> 86 -> 65 -> 98.

Every coordinate is integral and positive with odd part above one;
the return nevertheless reverses order. A proposed repair anchors at
minimum clock height, making both endpoints odd and requiring the
true word to satisfy S_j>=ceil(Aj/K), S_K=A. Every cyclic word has
such a rotation, so this repair addresses every hypothetical source.
It still fails:

    (K,A)=(5,8):
    161 -> 121 -> 91 -> 137 -> 103 -> 155,
    165 -> 31 -> 47 -> 71 -> 107 -> 161.

The words (2,2,1,2,1) and (4,1,1,1,1) satisfy the upper-section
inequalities. Input gap four becomes output gap six, refuting
nonexpansion and strict contraction on this domain. At (8,13),

    10901 -> 511 -> 767 -> 1151 -> 1727 -> 2591 -> 3887 -> 5831 -> 8747,
    10909 -> 4091 -> 6137 -> 4603 -> 6905 -> 5179 -> 7769 -> 5827 -> 8741.

Their words (6,1,1,1,1,1,1,1) and (3,1,2,1,2,1,2,1) also satisfy
the upper-section condition, but reverse order. These are actual unit
positive integer trajectories. They refute neither L526 nor a new
argument using the complete periodic-point hypothesis; they refute the
stated return-map assertions before that extra hypothesis is used.

Uniform negative drift is also false: the least positive upper-section
residue at (17,27) is 257, whose word
(2,2,2,3,2,1,1,1,1,2,2,1,2,1,1,2,1) returns to 263.

## Signed arithmetic survives, without a selector theorem

[[theory/g0_cycles/L2794_exact_branch_drift/_index|The branch identity]]
uses r in [1,2^(A+1)), return y and J=(y-r)/2. Its exact fixed-input
criterion is J=D t for t>=0. In particular J need not be zero.
The forcing-295 cell gives J=D,2D,3D at positive fixed branches.

| Unit counts | Upper-section words | Range of J | Negative / zero / positive | Positive integer fixed inputs |
| --- | ---: | --- | --- | ---: |
| (8,13) | 99 | [-1624,-16] | 99 / 0 / 0 | 0 |
| (15,24) | 58040 | [-2428303,-12] | 58040 / 0 / 0 | 0 |
| (17,27) | 312455 | [-5077559,6] | 312451 / 0 / 4 | 0 |

The full nine-cell check also recovers the native minus cycles, the
5x+1 cycles through 13 and 17, the two forcing-five period-17 cycles,
and the forcing-thirteen primitive period-five and period-fifteen
cycles. These finite cells test the proposed mechanism; they are not
a new asymptotic or uniform cycle bound. At (17,27), residues 589
and 733 have J=2 and -7: a sign crossing skips zero.

The next arithmetic attempt must handle these sign changes while
excluding nonnegative multiples of D for a hypothetical nontrivial
ordinary source, or construct a lower-rank target from the same
fixed-point equation. That input is unknown. No claim of strict
weakness relative to the whole target is warranted.

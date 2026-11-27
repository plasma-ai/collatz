---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/middle_states
title: "Nonpaying middle states and complete terminal continuation"
desc: "A specified panel of 64 whole inverse middle states fails every terminal E/O continuation at the original price; no all-three-block exclusion follows."
tags: []
sources: []
created: "2026-10-30T01:25:00Z"
updated: "2026-10-30T01:25:00Z"
---

# Nonpaying middle states and complete terminal continuation

***

Keep the unchanged positive ordinary data

    t=7429+2^2048, N=527+243*2^3940*t,
    n=(512*2^N-1129)/729.

The actual source cut X_d=3^(d+1)*2^(N-d-1)-1 has the inverse
E^4 O intermediate y_d=3^d*2^(N+4-d)-11: the forward word OE^4
maps y_d to X_d. The middle-state experiment asks whether a further
nonpaying inverse block can make a final paying block possible. It
retains full divisibility and price instead of requiring every block
to decrease the current state.

## Exact middle states

Choose 1<=d<=8 and 1<=e<=4 and put b=d+e. Let a_0 be the least
positive exponent satisfying 2^a_0*y_d=-1 modulo 3^b. The two tested
representatives are a=a_0 and a=a_0+2*3^(b-1). The resulting ordinary
state after inverse E^a O^b is

    C=(11*2^a-1)/3^d,
    Y=2^(a+e+4)*2^N/3^e - 2^(d+e)*C/3^e - 1.

Every retained state satisfies v3(11*2^a-1)=d and the complete
post-crossing guard. The forward word O^b E^a maps Y to y_d. All 64
states satisfy Y>=n+1, so the middle block itself does not pay.

For a terminal inverse E^s O^v, its candidate original is

    q=2^v*(2^s*Y+1)/3^v-1.

The complete forward word is O^v E^s O^b E^a O E^4. The exact
[[theory/models_computation/source_elimination/L13042_terminal_exponent_closure/_index|terminal-exponent closure theorem]]
decides every s,v for each fixed Y, using 1<=s<v<N for a payer.
The least positive exponents in the ternary lift are monotone; reaching
N excludes all remaining exponents. No truncation of an unresolved
terminal search is recorded as a negative answer.

## Finite result and its scope

Of the 64 middle states, 24 are divisible by 3 and admit no terminal
odd inverse. Each of the other 40 reaches its exact terminal closure
between ternary precisions 3784 and 3787. There are 15 candidates
requiring an original-price comparison; all are too expensive.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/_index|portable evidence entry point]],
with --group middle, recomputes all roots and all terminal decisions.
It also compares 1275 literal ordinary compositions with the symbolic
formulas. Arithmetic is exact, including comparisons with the enormous
unchanged original; 2^N is not expanded and no output cache is read.

This author-recorded finite panel tests a repair of the
[[theory/models_computation/source_elimination/L13043_fixed_original_two_block_exclusion/_index|first-length-four two-block exclusion]].
It does not exclude other middle residues, further representatives,
larger d or e, all three-block words, or later source cuts. In fact the
[[theory/models_computation/source_elimination/L13047_guarded_original_merger/_index|same original has a later native merger with a smaller original]].
The remaining problem is a constructor for every original, not a claim
that this already paid fixture stays unpaid.

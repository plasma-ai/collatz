---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/valuation_limits
desc: "Bounded-defect decisions, exact growth and harmonic countercontrols, and the surviving source-conditioned gaps."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/valuation_limits

***

## Macro bounds do not control arbitrary defect count

L2366 gives terminal and eligible bounds with exponent (log2 3)^(n+1)
after n preceding nonunit letters. It includes arbitrary ones runs and
does not require eventual orbit closure. Its exponent nevertheless grows
with n, leaving arbitrary mixed prefixes and possibly infinite seed orbits
unresolved.

The proposed stronger replacement Z_(j+2)<=Z_j^(8/5) is false even on
an actual-height integer seed path. Take H=19,d=524287,v=112905. The
successive macro states Z=Y+d are

    411382, 570680, 1225166, 1181018, 680192,
    8978432, 2948962532.

The last two macro parameters (r,o,delta) are (8,2657,1) and (16,137,1).
Exactly 2948962532^5>680192^8. The reaching word is
(2,1,1,2,2,4,1^7,2,1^15,2). No high event or ordinary closed source
is asserted. This refutes that state-growth estimate, not a joint eligible
valuation/order bound. An exponent still greater than one would not bound
arbitrarily many macros anyway. Simultaneous valuation information or
complete-source arithmetic remains needed; no general method barrier follows.

## The complete finite cylinder algorithm

At a prefix of total P and length j, let R_(j+1)=3R_j+2^P. The next
exact letter a puts the initial seed in the class

    v = d R_(j+1) 3^(-(j+1)) modulo 2^(P+a),
    v != d R_(j+1) 3^(-(j+1)) modulo 2^(P+a+1).

These classes are disjoint and cover the seeds of the parent prefix.
The implementation recurses through classes with many seeds, pruning a
class only when its current low letter would exceed the allowed nonunit
count. Small classes are simulated from their original seeds through the
next nonunit letter. A high letter encountered in recursive pruning is an
explicit failure; it cannot silently disappear. The final exact seed
partition must hold, and overflow or step-cap use is a failure.

The retained C source is evidence/util/defect_cylinders.c. Its arguments are
H,d,nmax,T0; T0=4 is the retained partition threshold. It uses unsigned
modular prefix arithmetic and guarded signed 128-bit simulation. The default
Python evidence compiles it into a temporary directory, checks 20 complete
event lists against arbitrary-precision brute force, and checks explicit
rejection of the artificial H=5,d=3949 threshold. It also checks 2829 brute
events against integer relaxations of L2366 using log2(3)<8/5.

The following larger author calculations are retained as bounded-domain
observations, with their exact reproducible inputs. They are not repeated
by the default evidence and supply no unbounded theorem.

| H | d | nmax | events with letter greater than H |
|---|---:|---:|---|
| 49 | 4432676798593 | 5 | none |
| 37 | 616318177 | 5 | none |
| 31 | 2147483647 | 4 | four resets, each with output one |

Compile the C file with a C compiler supporting __int128, then run its
executable with each row's H,d,nmax and T0=4. The H49 row partitions
738779466432 odd seeds: 7415071720 are simulated and 731364394712 pruned;
it visits 1379464600 prefix nodes. It is an expensive finite calculation,
not a denominator-range or complete-orbit census. The small validation
does not independently certify that large result. The held H49
one-exceptional-letter certificate is separately recomputed by the default
evidence: 507 parameter pairs, 490 size cuts and 1067 cylinders, no event.

For H=5,11,17,23,29,35 the actual-height reset is exact:

    d=2^H-1, v=(2^H-5)/9,
    v --1--> -(2^H+1)/3 --(H+1)--> -1,

followed by reversal to the small seed one. These are local actual-height
paths, not complete ordinary forcing-one sources. H31's long closed normal
walk has no supplied ordinary sum. H37 retains the guarded denominator
616318177 and the held Lambda=17 result. No broader denominator cutoff is
inferred or extended.

## Harmonic charge and its relaxed counterexample

L2370 gives u_i L>6(B-1)|w_i|/(B+1), and an eligible reversal charges
u_i L by at least 2(B-1)(2^ell-3)/(3(B+1)). It is a lower bound.
Positivity, a primitive sum and the coarse guards do not give the attempted
upper bound. Take H=5,t=675,a=1070 and r=19 blocks, where

    N_j=floor((j+1)675/19)-floor(j675/19),
    A_j=floor((j+1)1070/19)-floor(j1070/19),
    block_j=(1^(N_j-1),A_j-N_j+1).

Reverse at every block end. This complete primitive rational source has
every literal phase above 51, maximum above 5847404578, and maximum/minimum
above 113621910>B^3. Both coarse gcd guards hold, with values 11 and 31.
It has ten eligible events; one satisfies u_i L/B>1865338. The denominators
of u_0,w_0 have 1067 and 1071 bits. Actual sum and difference cancellation
therefore fail. The exact evidence constructs this word and its entire
source, rather than sampling unrelated positive quantities.

The counterexample refutes only those relaxed upper bounds. The missing
input remains a bound conditioned on actual q_M cancellation and the same
complete unsigned word. A lower bound on a cycle minimum would not be an
upper bound on this mass or the maximum.

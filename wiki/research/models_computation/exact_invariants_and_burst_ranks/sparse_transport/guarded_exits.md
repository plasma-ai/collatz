---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/guarded_exits
title: "Guarded exits to the original smaller companion"
desc: "Actual half-rank mergers with exact quotient costs, periodic and mixed-block logarithmic suppliers, and a concrete uncovered exit."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Guarded exits to the original smaller companion

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|positive-source transport sketch]]
needs literal smaller-source partners with their original-record costs.
Excluding an infinite formal return code does not itself give that cost.
The construction here proves two conditional logarithmic-cost suppliers;
covering every original integer is open. All new results are tier0,
author-recorded.

## Original entry and terminal merger

Start at H=R-1, R=2^j v>2, gcd(v,6)=1, and retain p=R/2-1
as its smaller companion throughout. Their actual odd prefixes lead to
X=3Y+2 and Z=Y+8=3^(j-1)v+7. The original bound is Z+100<8R^2.
The companion's canonical rank is at most R/2, including j=1 when
its initial even run is removed.

[[theory/models_computation/sparse_transport/L5181_guarded_companion_mergers/_index|L5181 gives the exact merger and both original clocks]].
Use closed returns C_k, k>=7, with all their binary guards. If a
closed return exits at odd Z, its exact common odd run has
s=v2(Z-7)>=1 and update

    G_s(Z)=7+3^s(Z-7)/2^s.

If Z=2 mod4, the upper EE and lower EO meet after two steps.
Otherwise the new pair may enter another closed return or may miss
this representation. One block C_k followed optionally by G_s has map

    B_(k,s)(Z)=(3^(k+s)Z+B)/2^(k+s+11),
    B=2^k[2343*3^s+14336*2^s], s=0 for no odd run.

After C_k, v3(Z-7)=1; after its common odd run it is s+1. These
conditions are coupled to the exact binary guard on the same integer.

For t closed returns, h nonempty odd runs, and a terminal merger,
let epsilon indicate a nonempty common halving tail at the meeting.
The quotient clocks from the original states are

    q_X=6t+1,
    q_Y=4t+1+h+epsilon-1_(j=1).

The two orbit sums give an exact coboundary correction of norm
at most g=q_X+q_Y<=11t+3. It retains every unequal-time meeting.
For t<=4, g<=47 and 9^47<2^149 pay the half-rank merger by L5162.
No bound on the individual centers or odd-run lengths is needed.

The word C19 O3 C20 O8 C21 O2 C19 O11 attains norm47 and
clocks(25,22), before any forward original-rank payment. Five C19
blocks give norm53 and fail that particular eighth-power guard.
This limitation has a logarithmic-cost repair.

## Two logarithmic-cost classes

[[theory/models_computation/sparse_transport/L5182_logarithmic_guarded_mergers/_index|L5182 proves both cost bounds]].

For repeated copies of one B_(k,s), k>=19,s>=0, the positive
integer I=(A-D)Z+B satisfies I'=AI/D. Its binary reserve gives

    p(k+s+11)<(k+s)log2(3)+log2(Z_0+100).

Thus every such terminal merger has correction norm less than
2 ln R+22, uniformly in the repeated block and the number of copies.
This uses the terminal merger hypothesis as well as the periodic reserve.

For changing blocks, each legal block with k+s<=18 contracts Z
by a factor less than3/4. The proof uses the least permitted odd
residues in the exact closed-word guard, not density. Every legal
block also has output at most Z^4. Consequently, if at most four
blocks have k+s>=19, a rescaled logarithmic potential bounds the
number of contractions and yields

    g<22528 ln R+33839.

Both classes therefore meet L5167: the new canonical rank is at
most R/2 and the correction cost is logarithmic in the original R.
The full source-weighted correction sum is finite. Its constants are
deliberately loose; improving them would not establish coverage or
control the positive tail after the last reset.

The finite evidence includes345 complete original/companion mergers,
all78 contraction parameter inequalities, and four changing histories.
It includes12 C7 blocks,12 C7 O11 blocks, and a16-block history
with one effective expanding block. Some examples pay forward earlier;
the actual clocks and these earlier payments are retained.

## Exact complementary exits

Leaving the expanding grammar need not pay the original rank.
The original R=2752071630848 executes C19 and exits at literal
clock45 with

    Z=434821824893101,
    canonical rank=579762433190792>R.

Its first forward payment occurs at clock63. Its common odd run
has s=1 and reaches Z'=652232737339648, center8, but the required
closed guard has remainder128 instead of0. It meets neither the
terminal merger nor a legal C8 return. This is an actual uncovered
original, not a rational or free-word counterexample to coverage.

Odd exit can also re-enter legally without prior original-rank payment.
The original R=1458405621293729898856448 executes C19, exits at
Z=230425177374424994518051501, takes one common odd step, and
re-enters C20 at Z'=345637766061637491777077248. The eventual
terminal merger is paid by the new construction. Finite CRT realization
of such words does not imply one source realizes every extension.

The unchanged principal and triple originals (16,28223) and
(24,1104508127) have no site of the earlier closed-return grammar
on their complete226- and433-step literal paths. They are terminating
scope diagnostics. No new supplier claims to cover them.

The next coverage attempt is to keep the original companion through
the failed center8 guard, derive its actual mismatched-parity return
or merger, and count the additional Q clocks. The clock63 forward
payment supplies a finite comparison on that source. A rule for its
whole source-conditioned residue family would need to preserve both
prime conditions and prove a logarithmic original-record cost. Neither
such a rule nor a universal bound on the number of effective expanding
blocks is proved here. The all-source positive-energy gap stays open.

The terminal two-step merger fails literally for native3x-1 and5x+1
at (X,Y)=(8,2). Their cycles still force quadratic positive energy;
the infinite ray still forces linear energy. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/_index|exact continuation evidence]]
checks those controls and the claimed source/cost witnesses.

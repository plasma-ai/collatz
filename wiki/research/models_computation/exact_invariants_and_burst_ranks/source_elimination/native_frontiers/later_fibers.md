---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/later_fibers
title: "Complete later negative power fibers"
desc: "All negative shifts are excluded through a stated actual cut; factorization gives a finite-prefix restriction with26 spare even letters."
tags: []
sources: []
created: "2026-10-30T11:13:50Z"
updated: "2026-10-30T11:13:50Z"
---

# Complete later negative power fibers

***

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/_index|The owner fixes the exact ordinary input and its full original price]].

[[theory/models_computation/source_elimination/L13055_later_cut_power_factorization/_index|Later-cut factorization supplies the exhaustive reduction to power exits and the unchanged complete nonnegative banks]].

[[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|Constant-fiber rescheduling supplies uniqueness at each odd count and the native binary guard]].


Every possible negative power shift in the stated equal-length constant fiber is tested. A test of one matched donor would not give this completeness.

At source cut r after S_N, let the actual word W have odd count a and shifted
constant C:

    T^r(S_N)+1=(3^(N+a)+C)/2^r.

A negative shift s=a-o<0 in the constant fiber supplies the positive donor
q=2^(N+s)-1<n. Its initial N+s O letters reach S_(N+s), then the alternative
r-letter word with odd count o and the SAME C reaches the source endpoint.
The full clocks are N+9+r and N+s+r. The exact price is

    n-q=[(512*2^d-729)*2^N-400*2^d]/(729*2^d)>0,
    d=-s>=1.

For every o=a+1,...,r, decode the unique native candidate at positive
S_(N+a-o). Its initial residue modulo2^(r+1) determines every letter. If
its count is o and its entire shifted constant is C, it is a certificate;
otherwise that odd count is excluded. All possible negative shifts are
covered by this finite list. The uniqueness and later-cut interpretation
are the retained L5281/L13055 interfaces, not a new completeness assumption.

The implementation groups16,18 or20 literal steps. Each table row is the
exact action T^k(x)=(3^o*x+B)/2^k for one residue x mod2^k. The table is
built recursively;120 independent small/large literal panels per run test
the action and odd count. A separate exhaustive audit compares all1048576
rows of the20-letter table and all262144 rows of the18-letter table against
two independently literal half blocks. Candidate pruning uses only impossible final
odd counts, never a state or time cap. GMP arithmetic computes the actual
power residues without expanding3^N. The full native word and constant are
independently replayed for a hit.

The distinct positive calibration t*=7429+2^2048 is recovered at r7359,
s=-1, counts3644/3645, source clock N+7368 and donor clock N+7358.

On the prescribed hard input:

| r | actual odd count a | all negative counts tested | result |
| --- | ---: | ---: | --- |
|32768|18065|14703|complete, no negative shift|
|131072|67173|63899|complete, no negative shift|

The larger test completes204182345 block applications without an unfinished or capped candidate. Exact block acceleration makes the full calculation practical.

By append-only monotonicity of the constant-fiber shift support, no negative
shift occurs at any earlier actual cut through r131072 either. Appending
the same later source letters to a putative earlier equality preserves its
shift and its common endpoint relation.

Combining this with the complete nonnegative banks used in
L13055 gives a precise extended bounded-budget consequence. At r131072,
source even count is63899, so D=63899+29=63928. Every donor with at mostD E
letters factors under N>=3D+8r+10. Its nonnegative shift s<=29 would use
one of the already excluded banks with residual even budget29-s; a negative
shift has just been completely excluded. Therefore no originally cheaper
donor reaches that cut within63928 E letters. The original itself uses
63902 E letters. Appending the remaining source path rules out any earlier
meeting through full clock N+131081 whose donor has at most26 more E letters
than the source at that meeting.

This is an extension of a finite-prefix restriction, not a universal
acquisition theorem. Greater even excess, other native banks,
long numerical tails and later cuts survive. Extending this census again
without a mechanism forcing a useful shift would not close the universal acquisition gap.



## Current verification

The finite fibers, exact block tables and separate positive calibration are
recomputed by this owner's evidence. The extended prefix consequence consumes
the complete nonnegative banks retained with L13055; those unchanged banks
remain a substantive dependency with their own rerunnable evidence. The
factorization inequality N>=3D+8r+10 is checked at D=63928,r=131072.
All deductions remain author-recorded. No unrestricted no-merger claim follows.

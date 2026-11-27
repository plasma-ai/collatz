---
name: theory/g0_cycles/L11644_native_pair_excursions/_proof
desc: "Complete source words, native half admission and exhaustive pair-return certificates for the two excursion controls."
tags: []
sources: []
created: 2026-10-29T03:56:06Z
updated: 2026-10-29T03:56:06Z
---

# theory/g0_cycles/L11644_native_pair_excursions/_proof

***

For a positive exponent word w set K=len(w), A=sum(w),
D=2^A-3^K and C=sum_i 3^(K-1-i)2^(sum_(j<i)w_j).
The anchor at forcing d is dC/D. Directly iterate it with the prescribed
valuations, checking that all phases are positive odd integers, all are
distinct, and the next phase equals the anchor. This verifies the entire
primitive source, rather than a word or a partial congruence alone.
Native admission is the full identity D/gcd(D,C)=d.

For equal-count halves at a rotation, with counts (t,R), put
E=2^R+3^t. Plus linkage means E divides the difference of their carries.
The code checks this at an actual equal-clock cut and checks min(x)>3d.

## A maximum obstruction with a successful period decrease

Use d=24917 and

    w=(1,1,1,1,1,1,1,1,1,1,3,3,1,3,1,1,1,2,3,1,
       1,2,1,2,1,2,1,2,1,1,3,1,2,2,1,2,1,1,2,6).

The original counts are (40,64), minimum 95915 and maximum 6942865.
The conductor is 24917. At cut 6, the two carries are 26653925041
and 57780931829; their difference is divisible by 2^32+3^20.

Form every oddpart(x_i+x_j), i<j, and deduplicate. This gives 768 seeds.
Iterate each literal positive integer until its first repeat. The complete
counts by actual target period and maximum are:

| K | M | Seeds |
| ---: | ---: | ---: |
| 1 | 24917 | 16 |
| 20 | 7077541 | 10 |
| 20 | 10401157 | 2 |
| 20 | 11902981 | 1 |
| 40 | 6942865 | 10 |
| 40 | 19425289 | 2 |
| 40 | 29726905 | 2 |
| 2937 | 32941921 | 725 |

Every seed actually repeats before the 50000-row computation guard.
First repetition identifies the primitive cycle, and determinism then
proves that its future stays on that cycle. Thus the table settles every
seed, including all future times. After rejecting x=d, every maximum is
at least the source maximum, but exactly 13 seeds decrease period.

For example, oddpart(x_14+x_32)=149753 has transient 49 and target word

    (1,1,2,1,1,1,2,3,4,3,1,1,1,1,1,1,1,1,1,4).

The target has counts (20,32), minimum 144043, maximum 7077541 and
conductor 24917. This is an original-period decrease with increased
maximum, not a shortening of a repeated presentation.

## A compulsory long transient

Use d=14303 and

    w=(1,1,1,1,3,1,3,1,1,1,1,1,1,1,1,4,1,
       1,2,1,2,1,1,3,1,3,2,1,2,1,4,1,2,2).

The original counts are (34,54), minimum 635969 and maximum 18212155.
Its conductor is 14303. Cut 10 has equal counts and carries 310119683
and 1363551247, whose difference is divisible by 2^27+3^17.

There are 552 distinct pair seeds. Exhaust every one through step 168,
checking for the first repeated state at each time, including step 168.
Reject the distinguished fixed point and every cycle of rank at least
(34,18212155). No successful first repeat occurs before 168; one does
occur there. An unfinished seed at step 168 is used only to exclude a
successful certificate at an earlier time, never to assert nonclosure.

The witness oddpart(x_24+x_32)=1655723 has transient 151 and target word

    (2,2,1,2,1,2,1,2,1,2,1,1,1,3,1,1,3).

This target has period 17, clock 27, maximum 6435619 and conductor 14303.
The first-repeat time 151+17=168 exceeds 4*34. This refutes a four-period
certificate bound on the stated native domain while retaining actual
pair-supplier success.

## Replay and scope

The two functions in
`wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/util/native_controls.py`
implement the source reconstruction, every pair, and each literal row
directly from these words. The owner entry point runs them under Python
optimization as well; no bare assertion carries a check. The claim uses
only these finite exhaustive verifications and the deterministic-cycle
argument above. Generalized controls and repairs are described in
[[research/g0_cycles/nonaffine_words/source_coupling/native_excursions|the source-coupling analysis]].

Both sources have conductor greater than one and lack full ordinary
admission. They refute native strengthenings, not an ordinary-specific
theorem using both half cancellations.

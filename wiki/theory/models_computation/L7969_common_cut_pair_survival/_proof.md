---
name: theory/models_computation/L7969_common_cut_pair_survival/_proof
desc: |
  A bounded no-AA separation selector, common-base CRT lifting and
  finite phase margins give arbitrarily long common-cut native pairs.
tags: []
sources: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-27T23:17:52Z
---

# theory/models_computation/L7969_common_cut_pair_survival/_proof

***

For any finite word without AA, choose one following letter without
introducing AA. Assign entering separation 3 at A and 2 at B.
At A choose the lower state to be 0 modulo 3. Both inputs then
pass the guard and their output separation is 2. At B the exact rule is

    B(x+2)-B(x)=3 when x=0 or 1 modulo 3,
    B(x+2)-B(x)=2 when x=2 modulo 3.

Choose lower residue 0 when the next letter is A, and 2 when it is B.
These choices realize the assigned separation through the terminal time.

They are simultaneously realizable by one ordinary input for any
finite length. Inductively write its class and image as

    x=r+3^j h,    G_prefix(x)=v+2^s h.

The next residue condition chooses exactly one h=t modulo 3, since
2^s is invertible modulo 3. Replace h by t+3u and continue. This
is a single coherent original residue class; lower residues at different
times are not chosen from incompatible paths. Its final free lift can
make x positive, even, and arbitrarily large. The modulus is odd.

For the anchored code c of
[[theory/models_computation/L7969_common_cut_pair_survival/_index|the statement]],
the first letter is B, so the starting separation is 2. Its exponents
have no AA: two A steps would subtract 2 log2(3)-2>1 from the
normalized logarithmic phase in [0,1), which is impossible.

For each of the finitely many positive times j<=k, the pure multiplier
r_j=2^s_j/3^j lies strictly between 1 and 2. At every decision
time it differs from 3/2. The lower path is m r_j plus a bounded
correction determined by its finite residue choices; the upper path
differs from it by at most 3. Taking the free even lift m sufficiently
large makes both corrections smaller than every one of these finitely
many boundary and cut margins. At time zero m and m+2 are also
in the annulus and below the cut for sufficiently large m. Both paths
therefore follow the same F_m cut and stay in [m,2m).

The finite witnesses m=59474 for k=5 and m=43058324 for k=8
are replayed with every guard, intermediate value, separation and cut in
[[research/record_depth_duality/evidence/_index|the evidence]].
The argument deliberately changes m with k; a compatible infinite
3-adic class is not identified with one finite positive integer.

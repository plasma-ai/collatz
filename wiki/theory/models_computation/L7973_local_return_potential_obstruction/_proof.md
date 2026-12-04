---
name: theory/models_computation/L7973_local_return_potential_obstruction/_proof
desc: |
  Three native source families force incompatible signs and contradict uniform local decrease.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# theory/models_computation/L7973_local_return_potential_obstruction/_proof

***

Use the maps from
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]].
All single-U families can start at the anchored phase t=32/27.
Let the bound on the extra term be independent of source, phase and
history. Its change over any whole path is then uniformly bounded.

For positive h divisible by4 set z=(3^(h+2)-1)/8. This is an odd
integer prime to3, and U(z)=3^h. The binary valuations at both ends
are zero; the ternary valuation increases by h. The logarithmic size
change stays bounded. The proposed inequality forces b<=0.
The first instances are91->81 and7381->6561.

For positive h divisible by18 set z=2^h. Since 2^h=1 modulo27,
U(z)=(2^(h+3)+1)/9 is odd and equals1 modulo3. Both ternary
valuations are zero and the binary valuation falls from h to0, with
bounded logarithmic change. The proposed inequality forces c>=0.

Take the first n returns of the anchored phase word. Put k_i=1 for U
and2 for V, Q=sum(k_i+1) and P=sum(2k_i+1). The prescribed integer
z_0=3^Q follows the whole word with every correction zero and ends
at z_n=2^P. At each step sufficient powers of3 remain for all guards.
Every state exceeds2. The phase stays in [1,4/3), so

    3/4 < z_n/z_0 < 4/3.

The total change in the proposed potential is

    a log(z_n/z_0) - b Q + c P + O(1).

With b<=0 and c>=0 this expression is bounded below independently
of n. Summing the required decreases makes it at most -epsilon*n,
a contradiction. This also covers any bounded history correction:
only its endpoint difference was used.

The finite checks use h=4,8,12,16 in the first family, h=18,36,54
in the second, and n=5,10,20 for the zero-correction paths. The proof
covers the full families; no finite maximum is extrapolated. Their
original size grows exponentially with h or n, so they do not refute
a logarithmic lifetime estimate or a cumulative charge with additional
unbounded arithmetic information.

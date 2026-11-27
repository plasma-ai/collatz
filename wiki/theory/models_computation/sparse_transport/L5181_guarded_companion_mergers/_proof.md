---
name: theory/models_computation/sparse_transport/L5181_guarded_companion_mergers/_proof
title: "Proof: Guarded original-companion mergers and their exact cost"
desc: "Closed returns and maximal common odd runs end in a literal merger with the original half-rank companion, with both quotient clocks retained."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Guarded original-companion mergers and their exact cost

***

For the shortcut map T, E denotes its even step n/2 and O its odd
step (3n+1)/2. Starting from H and p, the exact odd prefixes O^j
and O^(j-1) reach

\[
X=3^jv-1=3Y+2,\quad Y=3^{j-1}v-1,\quad
Z_0=Y+8=3^{j-1}v+7.
\tag{1}
\]

When j=1, p is even and its initial even run is removed in forming
its quotient state. Its rank is at most R/2 in every case, with
equality for j>=2. Since R>=4 and 3^(j-1)v<=R^2,
Z_0+100<=R^2+107<8R^2.

For any positive pair X=3Y+2 put Z=Y+8. If Z is odd, then
s=v2(Z-7)>=1 is the exact common initial odd-run length, since
X+1=3(Y+1). Direct iteration of O gives

\[
G_s(Z)=7+3^s(Z-7)/2^s.
\tag{2}
\]

Both outputs are even and still satisfy X'=3Y'+2. If instead
Z=2 mod4, write Y=2w with w odd. Then X=6w+2 and

\[
T^2X=(3w+1)/2=T^2Y,
\tag{3}
\]

with words EE and EO. After (2), condition (3) is equivalently
3^s(Z-7)/2^s=3 mod4. An odd exit alone does not imply it.

The closed word C_k has map
F_k(Z)=(3^k Z+C2^k)/2^(k+11), C=16679, and exactly the guard
k=v2 Z>=7, 3^(k-6)(Z/2^k)=1025 mod2048. A legal block C_k
followed by (2), or no odd run when s=0, has map

\[
B_{k,s}(Z)=\frac{AZ+B}{D},\quad
A=3^{k+s},\quad D=2^{k+s+11},\quad
B=2^k(2343\,3^s+14336\,2^s)>0.
\tag{4}
\]

Every intermediate parity guard is required. In particular s is an
actual valuation, not a free parameter imposed after changing sources.
The identity 2048(F_k(Z)-7)=3^k(Z/2^k)+2343 gives
v3(F_k(Z)-7)=1; after G_s this valuation is s+1. Both primes are retained.

To count quotient clocks, a completed maximal even block after an odd
run is one Q step. In the upper C_k word there are six even blocks;
in the lower word there are five. Upper words end OO and the next
starts E, so their blocks never join. Lower words end EE and the next
starts EEE; two adjacent lower words share one even block unless an
odd run separates them. The final EE/EO contributes the last blocks.
Extending the common meeting through its full halving tail adds no new
upper block and adds one lower block exactly when epsilon=1.
The j=1 lower initial even block is already removed by pi(p).
These facts give

\[
q_X=6t+1,\qquad q_Y=4t+1+h+\epsilon-\mathbf1_{j=1}.
\tag{5}
\]

They are clocks from the original sources, even if an earlier forward
rank decrease or a different merger also occurs.

Let x=pi(H), y=pi(oddpart(p)), and kill the absorbing state. The two
orbit sums up to the common endpoint give

\[
\delta_x-\delta_y=(I-L)
\left(\sum_{i<q_X}L^i\delta_x-\sum_{i<q_Y}L^i\delta_y\right).
\tag{6}
\]

Thus the correction norm is at most q_X+q_Y, including any cancellation
from unequal-time meetings. Since h<=t and epsilon<=1, it is at most
11t+3. For t<=4, this is at most47, and 9^47<2^149 proves
9^g<=2^(3g+8); using the half-rank bound proves payment by L5162.

The bound is attained by the retained word
C19 O3 C20 O8 C21 O2 C19 O11 at
R=15281228208204564109940953923153777909916590178304:
its clocks are (25,22), its correction norm is47, and there is no
forward rank decrease before the merger. Five C19 words at
R=387664151537897049892589599340631690959551029346304 have
clocks (31,22), norm53, and fail the eighth-power guard for this
correction. The evidence checks every earlier meeting in these two
prefixes. This says nothing about other partners or later certificates.

The merger uses literal 3,+1 arithmetic. At (X,Y)=(8,2), the two
native iterates are (2,1) for 3x-1 and (2,3) for 5x+1, so (3)
does not transfer to these controls. Their positive cycle atoms remain.

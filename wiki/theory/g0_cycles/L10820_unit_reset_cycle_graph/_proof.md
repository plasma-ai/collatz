---
name: theory/g0_cycles/L10820_unit_reset_cycle_graph/_proof
desc: "Dyadic source bands give a finite unit-reset graph containing every available native cycle at some scale, with an exact strict-minimum flow criterion."
tags: []
sources: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T03:54:00Z
---

# theory/g0_cycles/L10820_unit_reset_cycle_graph/_proof

***

Fix s=2^J. Every positive odd y<2s*x_i has exactly one nonnegative dyadic
multiple U in [s*x_i,2s*x_i): double y until it first reaches the lower
endpoint, or use y itself if it already lies in the band. Thus the graph
is a finite partial function and its described successor is well-defined.
For a retained edge, the actual odd map gives

    3U+c2^h=2^(h+a)y'=2^(h+a-h')U'.

This proves the row with nu=h+a-e_i-h'. To bound nu, use the actual
source equation and put F_i(U)=(3U+c2^h)/2^e_i. Then

    F_i(U)/(s*x_(i+1))
      = (U/(s*x_i)) (3+c/y)/(3+c/x_i).

Both x_i and y exceed c, so 3<3+c/x_i,3+c/y<4. The right side lies
strictly between 3/4 and 8/3. Dividing by
U'/(s*x_(i+1)) in [1,2) shows 2^nu is strictly between 3/8 and 8/3.
Only 1/2,1,2 are powers of two in that interval. Hence |nu|<=1.
The source-clock exponent e_i+nu can be zero; the actual target exponent
a=e_i+nu+h'-h is always positive and must not be confused with it.

Every graph cycle advances the source phase once per edge and therefore
has lK edges for an integer l>=1. Summing the exact target exponent
identity around it yields A_target=lA+sum nu. The represented odd
states obey every actual 3x+c row and the entire cyclic seam. Their
positive integer closure pays the complete target determinant, which
may differ from 2^(lA)-3^(lK) when the reset sum is nonzero.

Conversely take any finite target cycle wholly above c. Repeat the source
and target to a common odd length and choose J large enough that every
target state is below 2s*min_i x_i. Their unique band representatives
then make every target edge a retained edge. The resulting closed walk
is periodic in the deterministic phase graph and represents that target.
This proves representability, not the existence of another native cycle.

Let bad(v)=1 when the represented state is below m. A cycle meeting bad
gives a circulation of positive bad mass. Conversely a nonnegative
circulation decomposes into nonnegative multiples of directed cycles:
follow positive edges until a vertex repeats, subtract the least edge
weight on that cycle, and continue. Conservation ensures that positive
bad mass occurs in at least one cycle of the decomposition.

If there is no bad cycle, define Phi(v) as the number of bad visits on
its forward path before exit or entry into its eventual bad-free cycle.
This is a finite nonnegative integer and satisfies
Phi(v)-Phi(Fv)=bad(v), with Phi(exit)=0. On any bad cycle those equations
would sum to 0=sum bad>0. This proves the dual equivalence.

At c=1 the target guard gives every odd state greater than 1, so its
primitive cycle is nontrivial and has the same minimum as its presented
cycle. A smaller target minimum contradicts the well-ordering choice of
a globally least nontrivial ordinary source. There is no bound on target
period or its density in this consumer.

For completeness the exact moment identity keeps the reset contribution.
Let a circulation have common per-phase mass n, and define

    Q_i=sum_v flow(v) U_v,       P_i=sum_v flow(v) 2^h_v,
    R_i=sum_(edges from i) flow(edge) (2^nu-1) U'.

Flow conservation identifies the unweighted next-state sum with Q_(i+1).
Summing the literal edge equations therefore gives

    2^e_i (Q_(i+1)+R_i)-3Q_i=cP_i,
    L_e(Q-nx)=c(P-n)-2^e R.

Negative Q_i-mP_i is sufficient to detect a smaller represented state
on a circulation. It is not necessary, and moment solutions do not by
themselves lift to a circulation. The R term cannot be discarded.

**Verification record.** Author-recorded proof with no external premise.
The exact evidence reconstructs two complete native graphs, every target
word, the nonzero reset moment, local ordinary binary exits and a separate
54-row lift. It establishes no uniform ordinary source-to-flow supplier.

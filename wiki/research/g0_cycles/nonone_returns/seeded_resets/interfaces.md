---
name: research/g0_cycles/nonone_returns/seeded_resets/interfaces
desc: "Adaptive ordinary cylinders and safe loops, with the two unresolved first-left-one domains and the full source-conditioned gap."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T10:53:49Z
---

# research/g0_cycles/nonone_returns/seeded_resets/interfaces

***

## Exact adaptive cylinders

For a native left prefix alpha with division sum A, the exact cylinder
is X=r mod2^(A+1). It fixes Z=17X-C modulo that same power.
If v2(Z)=v is already determined, the right shifted value has
precision N=e+v. Jump n complete pure periods with 6n<N, then the
at most three remaining pure rows. At a cut with right division sum B,
the remaining known precision is e+A+1-B. The shifted residue is

    3^t * (Z/2^v) * 2^(e+v-B)
        modulo 2^(e+A+1-B).

After the jump, every tested row is literal native arithmetic modulo
the remaining power of two. If that precision does not decide the next
row, extend the left cylinder by each grammar edge. If it forces a
forbidden right exponent, prune the entire cylinder. A finite complete
cover proves a uniform-in-height termination bound at that fixed
parameter. It does not prove that every parameter has such a cover.

`cylinders.py` implements this exact procedure. It never creates
2^e when e is huge; modular powering jumps the known pure interval.
Its initial tests cover 700 parameter/phase cases in the T families,
90 high-valuation exceptional parameters, and then all 1600 cases
from 100 successive admissible debts in every row of the full table.
1599 of the latter terminate by a finite cover. The remaining case
is the known safe common-22 loop described next, not a cone exit.

Separate literal native replays in `cylinder_checks.py` cover
204 parameter/phase cases and 1026 ordinary positive lifts of the
terminal cylinders. The lone known loop is checked as unclosed rather
than falsely certified. These checks run with Python optimization
enabled; no proof obligation in the new checker is a removable assert.

### A seeded neutral loop must be retained

At e=6,C=4,p=q=O1, the state is (6,-21,O1,O1). A common one
reaches (6,-63,O2,O2), then common 22 reaches (6,-63,B,B).
Common 22 now repeats. The complete forward component has 13 states,
and every branch stays in the cone. The unresolved left cylinder
shrinks to the rational point X=1/3, Y=1/3 at the initial state;
both first reach 1, then take twos forever.

Every finite loop word has ordinary positive lifts. Thus a blanket
claim that all initial-high-reset paths terminate, or that fixed-depth
left cylinders always close by a right grammar exit, is FALSE.
This is consistent with [[research/g0_cycles/nonone_returns/seeded_resets/face_radius|the all-path-depth counterexample]].
Cycle erasure for a shortest face witness remains valid.

## Ordinary shadows and the first left one

[[theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows/_index|Unbounded ordinary shadows]] refute a fixed look-ahead
bound in the initial C=2,T family. The left-all-two case has the stronger
invariant M<2^d. [[theory/g0_cycles/L8629_first_left_one_interfaces/_index|The first-left-one reduction]] retains
the actual input X=1+2^(2j+1)v and gives two necessary interfaces:
s=1 mod4 with 2j+2>s, or 2j+2=s, where s=7+v2(m).

The coupled continuation enforces the left paired grammar through the same
right critical cut while keeping m and v coupled. The exact formula
Ycrit-1=(90/17)(3^(16m)-1)+2^(2j+2)*3^(16m+1)*v
is already tested on 936 ordinary seed cases. It gives 831 forced exits,
81 instances of the first interface and 24 of the cancellation interface.
Neither exceptional domain is excluded in full. The
[[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|division budget]]
confines their frozen interval without requiring an exit-time bound.
The [[theory/g0_cycles/L8633_paired_cover_parameter_progressions/_index|progression covers]]
handle infinitely many parameters in both interfaces, and the
[[theory/g0_cycles/L8634_normalized_first_one_residue_cover/_index|normalized cancellation cover]]
handles 80 of 128 classes in interface (II), uniformly in the valuation
parameter and ordinary residual. The exact
[[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|remaining residual branches]]
still need an adaptive paid continuation. Replacing v by an independently
chosen residue, or erasing the carry at a release, would lose that input.

## Full gap and alternative mechanisms

The other initial rows C=1,4 at right phase O1 and C=7 at O2 remain
open uniformly. Later internal resets are not classified by the initial
eight-row list. The full goal is still to exclude every first exit from
the seeded cone, or supply another source-conditioned estimate sufficient
at debt one. The [[research/g0_cycles/nonone_returns/seeded_resets/face_radius|shortest-witness route]] is a
different sufficient repair, with a finite first test but no universal
condensation bound.

While the left follows R2, Z=17M+h_p*2^d=U+h_q evolves by native
3Z-17 dynamics. The finite survey of positive odd block starts up to
2000000 closes every explored component; its only observed paired cycle
is 73,101,143,103. The longest transient has six blocks, starting at
400101 with labels 1,1,0,2,0,0. This is a first test of a conditional
shadow bound, not a uniform escape theorem. Mixed left defects and
unbounded reset-conditioned Z remain its missing inputs.

Neither an open-pair lift nor a rational shadow supplies the two
ordinary half-conductors. The separate bounded-clock consumer L8619
still lacks its all-time clock bound, primitive lap ratio and strictness.
Those gaps are not declared false using examples outside their antecedents.

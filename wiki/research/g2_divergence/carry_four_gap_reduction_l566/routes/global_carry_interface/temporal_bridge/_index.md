---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/temporal_bridge
desc: |
  Open DEEP attack through two actual repeated segments and their
  intervening carry. A bounded-lift, bounded-defect S-unit consumer
  is proved at tier 0. The guaranteed pd-separated deep-run
  inventory has growing defect, leaving the forcing step open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-20T21:30:00Z
updated: 2026-10-20T21:42:44Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/temporal_bridge

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

***

## Target and current argument

This is an alternative attack on the unbounded-depth branch of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]]. Fix one positive starting integer `n` and a finite
`V` with `Div(n), H2_V(n), NT(n)` and unbounded odd depths. All
event bounds below must hold on this one orbit, with constants allowed
to depend on `n,V` but not on the events.

The proposed argument has three links:

1. Produce cofinally many ordered, disjoint actual repeated segments
   `u_j^(r_j)` and `v_j^(s_j)`, keeping the complete actual word
   `h_j` between them. All four parent length/weight coordinates
   must tend to infinity along a common selected set.
2. On that same set, bound the absolute values of both nonzero signed
   integer lifts by one finite `C`, and `|W_h|` by one finite `H`.
   A bound on its part prime to six would suffice as well.
3. Apply [[theory/g2_divergence/L881_bounded_lift_bridge_cells/_index|L881's
   bounded-coordinate theorem]] to contradict the first link.

The third link is proved at author tier 0 using L611's tier-1 import.
The first two links are open. No mechanical-word requirement is needed
by this arithmetic consumer, but an inventory cannot be inferred from
unbounded depth alone. Overlapping event segments also need a separate
identity before they could be consumed here.

This route does not require a window floor once its own hypotheses
are supplied. It does not supply the physical window, sign or
three-power shift of the original forcing joint, and is not a
relaxation of that joint. Either complete forcing argument could serve
the DEEP branch. Neither is complete, and SAT still owes its separate
infinite recurrence argument.

## The bridge retains information that a coset loses

For a word `w` with length `A`, weight `K` and carry `c_w`, set
`delta_w=2^A-3^K`. At an actual repetition of `w` for `r` copies,

\[
 y_w=\frac{\delta_w x-c_w}{2^{rA}}\in\mathbb Z.
\]

Write `(A,K,c_u)` and `(B,N,c_v)` for the two words, `(L,J,c_h)`
for the bridge, and `y,z` for the two lifts. L881 proves

\[
 \delta_u2^{L+sB}z-\delta_v3^{J+rK}y=W_h,            \tag{B}
\]

with

\[
 W_h=\delta_v3^Jc_u+\delta_u\delta_vc_h
                         -\delta_u2^Lc_v.          \tag{D}
\]

All signs and actual elapsed exponents remain in these identities.
There is no replacement of an address by a congruent representative.
For bounded nonzero integer lifts and sufficiently large `B,K`,
L881 also proves

\[
 W_h\ne0,\qquad v_2(W_h)=v_2(y),\qquad
 v_3(W_h)=v_3(z).                                  \tag{V}
\]

Thus large powers of two or three cannot conceal an unbounded defect
once the lifts are bounded: a bound on the part prime to six gives
`|W_h|<=C^2 H`. This is a necessary arithmetic condition, not
a dynamical bound.

For an empty bridge, (D) is the ordinary Wronskian
`c_u*delta_v-c_v*delta_u`. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/_index|author-recorded
unimodular transport]] proves this Wronskian is a positive product of
powers of two and three for canonical mechanical neighbors. That
factorization is not preserved by inserting a connecting word.

There is also a precise adjacency test. For canonical lower mechanical
words with `AN-BK=-1`, the Wronskian has the closed form

\[
 c_u\delta_v-c_v\delta_u=2^{B-1}3^{K-1}.             \tag{A}
\]

This follows from the same descent as the linked transport proof.
At `K=N=1` one has `B=A+1` and Wronskian `2^A`. If `v=ut`,
the descent multiplies the smaller Wronskian by `2^A`; if `u=tv`,
it multiplies it by `3^N`. Substitution of the shorter cells gives
the exponents in (A) in both cases, and the sum of the weights
strictly decreases to the base.

For an actual unseparated pair `u^r v^s`, reducing (B) modulo
`2^B` and using (A) gives exactly `v_2(y)=B-1`. Consequently
small lifts cannot persist with growing `B` on adjacent canonical
neighbor pairs. An event inventory using separated pairs must keep
the bridge term; the adjacent identity does not control it.

The actual positive seed `19` has

\[
 u=110,\quad h=0,\quad v=11010,
 \qquad 19\longmapsto22\longmapsto11\longmapsto10.
\]

The two cells are `(3,2)` and `(5,3)`, their determinant is `-1`,
their carries are `5,23`, and their conductors are `-1,5`. The
unseparated Wronskian is `48`, whereas the actual separated defect
is `71`. Its lifts are `y=-3,z=1`. Both single copies are maximal,
since the lifts are odd. This is a convergent finite control showing
why the bridge carry cannot be discarded, not a counterexample on
a divergent orbit.

The L881 proof also preserves every degeneracy. In particular,
the positive `1,2` cycle realizes the exceptional pair with
`u=(10)^k1`, `v=0(10)^ell`, `y=-1,z=1`, and an empty bridge.
All parent coordinates grow as `k,ell` grow, but its defect is
`2^(A+B)-3^(K+N)`. Bounded lifts alone cannot replace the defect
hypothesis. These words need not be mechanical neighbors.

## A guaranteed inventory and its failed bound

The first orbit construction uses the objects DEEP really supplies:
maximal odd runs. At a run start `a` of depth `d`, write

\[
 x_a+1=2^dm,\qquad m\text{ positive and odd}.
\]

This is an actual repetition of the word `1`, with lift `-m`.
After the run choose a bounded-depth pd checkpoint, then a later
maximal odd run of larger depth. H2 and DEEP permit these choices
recursively on the fixed orbit. No freely chosen parity stream or
residue model is substituted for that orbit.

[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|L882 proves
the resulting inventory and its bridge growth]]. In the coordinate
`U=x+1`, odd steps multiply `U` by `3/2` and even steps send it
to `(U+1)/2`. The bridge has the positive deposit

\[
 Q_h=c_h+2^L-3^J
 =\sum_{i:h_i=0}2^i3^{\sum_{j>i}h_j}.
\]

For the selected run pair, `h` starts and ends in zero,

\[
 2^{L+d'}m'-3^{J+d}m=Q_h,\qquad
 Q_h\text{ odd},\qquad Q_h\ge2^L-1.                \tag{R}
\]

The pd checkpoint between the two runs has depth at most `V`, so

\[
 L\ge\left\lceil\frac{3(d'-V)}2\right\rceil,
 \qquad Q_h\ge2^{\lceil3(d'-V)/2\rceil}-1.
                                                               \tag{G}
\]

On this inventory `W_h=Q_h`, and the selected next depths tend to
infinity. Thus the construction supplies defect growth, rather than
the upper bound needed by the proposed argument. An independent
bounded-defect theorem on this same inventory would itself exclude
the hypotheses; no such theorem is supplied. The two parent cells
are also fixed at `(1,1)`; a long odd run is not a growing mechanical
parent. No boundedness of the odd cores is known either.

**Post-mortem.** The pd cone controls the elapsed time needed to
reach a deeper run. Every even step makes a positive deposit in the
`x+1` coordinate, and that time control gives a lower bound on the
defect. It does not give the upper bound the consumer needs. Increasing
the depth threshold makes this conflict stronger. A further scan of
this same inventory cannot repair it. Reopening this construction
requires a different consumer that tolerates these deposits, or a
different orbit inventory with an actual cancellation theorem.

This is a conditional growth theorem for the selected one-letter
inventory, not an example of an orbit meeting H2 and DEEP. It does
not refute the general temporal forcing question, the mechanical-shadow
inventory, or the original interior-window joint.
For general words, the exact identity

\[
 W_h=\delta_u\delta_vQ_h
        +3^J\delta_vQ_u-2^L\delta_uQ_v,
 \qquad Q_w=c_w+\delta_w,                            \tag{C}
\]

can have canceling terms, with signs depending on the conductors.
The positive lower bound for `Q_h` alone is not a lower bound
for this general `W_h`.

## Actual controls with a proved infinite-future pd separator

The local scope can be tested by a family of positive natural seeds,
without guessing their convergence. For every integer `D>=2` put
`ell=ceil(3D/2)` and prescribe the finite word

\[
 v=1\,0^\ell\,1^D\,0.
\]

It has `O=D+1>=3` ones. Apply
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829's
positive pd-profile completion]], an author-tier input, to this word.
Explicitly, if `R=|v|`, `C_v` is its carry and `M=R+3O`, choose

\[
 n_D=[-C_v(3^O)^{-1}]_{2^M}.
\]

L829 proves that `n_D` is positive, has actual prefix `v0^(3O)`,
and that the finite depth profile decides pd at every time through
`R` against the entire infinite future. Its proof and endpoint bound
are the consumed input; no convergence assumption is added.

Time `1` has depth zero and absolute pd score `-2`. The next odd
run starts at `b=ell+1` with score
`3D-2(ell+1)<=-2`; the score decreases by five at each subsequent
odd step. Every intervening or following zero in `v` also has
score at most `-2`. L829 therefore proves `pd(1)` on the complete
positive orbit. The initial and next runs have depths `1,D`, and
their bridge is exactly `0^ell`. In particular,

\[
 V=0,\qquad L=\ell,\qquad Q_h=2^\ell-1.
\]

This gives arbitrarily large deposits with a fixed depth-zero pd
separator, and attains the lower bound in (G). It rules out a bound
depending only on that local depth cap for these actual run pairs.
The starting integer varies with `D`: the family does not decide
cofinal H2, global NT or divergence of any member, and does not
refute an orbit-dependent bound under those joint hypotheses.

## Two possible repairs and their remaining debts

Dividing (R) by `2^L` removes the exponential size from its lower
bound, but does not give a finite coefficient set. Since `Q_h` is
odd, `Q_h/2^L` has reduced denominator exactly `2^L`. Even a
bounded real range for these numbers would not permit the finite
coefficient argument in L881. This normalization keeps the same
uncontrolled arithmetic information.

A distinct replacement is to allow unbounded sizes while requiring
one fixed finite set of prime divisors. It has a short valid consumer.
Fix a finite prime set `S` containing `2,3`, and suppose all prime
divisors of `m,m',Q_h` lie in `S`. Normalize (R) as

\[
 X-Y=1,\qquad
 X=\frac{2^{L+d'}m'}{Q_h},\qquad
 Y=\frac{3^{J+d}m}{Q_h}.                             \tag{S}
\]

Both variables lie in the positive `S`-unit group. L611 at `n=2`
and rank `2|S|` gives finitely many pairs `(X,Y)`; nondegeneracy
is automatic. Since `m',Q_h` are odd, `v_2(X)=L+d'`. Hence
`L,d'` are bounded. There are then finitely many binary bridges,
so finitely many `J,Q_h`. The positive value `YQ_h=3^(J+d)m`
bounds `d` and determines `m` once `d,J` are chosen. Finally
`XQ_h=2^(L+d')m'` determines `m'`. Thus only finitely many
full run-bridge configurations have this fixed prime support.

This is a specialization of the existing S-unit method, not a new
source theorem. The
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/smooth_support_exclusion/_index|smooth-support
lead]] already applies that method to consecutive anchor hops;
it is comparison material at author standing, not a premise here.
Its support-escape conclusion has the opposite direction from the
support bound that a forcing proof would need.

**Post-mortem.** Finite prime support tolerates growing defect height,
but no argument here derives fixed support for the odd cores and
intervening deposits from H2, NT and DEEP. No invariant restricting
that support has been constructed. Replacing “bounded defect” by
“fixed support”
without such an invariant only restates the missing forcing step.
It is retained as a possible consumer, not as branch progress or
as a reason to fund a longer factorization scan.

## Evidence, standing and next discrimination

The exact executable controls live with
[[theory/g2_divergence/L881_bounded_lift_bridge_cells/evidence/_index|L881's
bridge theorem]] and
[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/evidence/_index|L882's
pd-separated run theorem]]. The latter uses the verified periodic tail
of each convergent control. The `n_D` family instead uses L829's
symbolic endpoint inequality for the unknown future. Neither treats
a finite horizon as the universal future predicate. The control
`h=00` has `Q_h=3`, so coprimality with three is not a premise.

Both new claims are tier 0. L881 and the fixed-support argument use
the published ESS theorem through L611's tier-1 import; the published
proof is not independently reproduced here. No literature-wide novelty
or independent warrant is claimed for this route.

The arithmetic consumer moved; the required DEEP forcing link did
not. The immediate discrimination is whether a genuinely different
actual event construction can control the mixed-sign expression (C)
while keeping both lifts bounded and the parent coordinates growing.
Such a construction must use additional infinite-orbit information;
the positive-deposit construction above cannot do it. No current
argument supplies that cancellation. The original physical-window
joint remains open in the parent sketch, alongside the SAT recurrence
debt, and neither is replaced by the conditional consumers on this page.

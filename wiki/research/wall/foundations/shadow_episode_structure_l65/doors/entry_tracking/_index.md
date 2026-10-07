---
name: research/wall/foundations/shadow_episode_structure_l65/doors/entry_tracking
desc: |
  Open door: the entry-tracking (recharge) problem -- clause (iii)
  of L65, the deep-arrival lane's live open problem. The window is
  two-sided (entries at depth ~log k up to ~k/poly are untracked);
  the constraint stack is binding: consume 6-specific overshoot,
  no per-class congruence forms, read arrival positions, carry a
  germ-inventory bound, track the actual entry sequence.
tags: []
sources: []
status: open
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T20:57:33Z
---

# research/wall/foundations/shadow_episode_structure_l65/doors/entry_tracking

[[research/wall/foundations/shadow_episode_structure_l65/doors/_index|..]]

***

**Status: open** (the lane's live door; every other deep-arrival page
cross-references this one rather than duplicating it).

**The problem.** Prove that a positive integer orbit cannot
infinitely often arrive at values n with v_2(n - x_{w_i}) = d_i ->
infinity at expanding realizable germs. Arrivals are produced by the
orbit's own affine history 2^{e(k)} n_k = 3^{a(k)} n_0 + rho_k, so
entry at depth d is the diophantine tracking condition 3^{a(k)} n_0 +
rho_k === 2^{e(k)} x_w (mod 2^{e(k)+d}) -- an
equidistribution/non-tracking question about the pair
(3^{a(k)} mod 2^d, rho_k mod 2^d) along the orbit against the germ
targets, never a congruence exclusion.

**The window is two-sided.** The crash-side logarithmic floor (the
drift floor L63 with its crash exclusion L111: prefix discrepancy
along a realized divergent orbit decays at most logarithmically,
and every super-logarithmic decay profile dies) forbids entries that
are too sparse-and-deep, while the budget L65(ii) caps total depth
linearly in time. What remains untracked is exactly entries at depth
~log k up to ~k/poly at C-time k -- an explicit two-sided window, not
a shapeless "re-entry is hard".

**Candidate mechanism on the bench (ord-counting).** The multiplier
3^{a(k)} mod 2^d moves in a cyclic group of order ord_{2^d}(3) =
2^{d-2} (d >= 3), exponentially large in d, while the budget caps the
number of depth->= d entries by ~(2k/3)/d and a(k) <= (k+1)/2 caps
the sample count; the missing arithmetic is a non-degenerate-sampling
statement for the orbit's pair sequence against the germ targets.
Every premise of that mechanism AS STATED is cousin-realized:
ord_{2^d}(3) = ord_{2^d}(5) = 2^{d-2} exactly for d >= 3 (ord is
cousin-blind), 5x+1 orbits obey a same-shape linear budget (only the
coefficient differs), and the believed-divergent 5x+1 orbit of 7
realizes recurring deep germ arrivals with growing depth records
under that budget. The ord identity is elementary, the budget is
L65(ii) read map-generically, and the records (3, 9, 12, 16 at the
germ -1 within 12000 odd steps) are the cousin contrast of
[[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]]'s
evidence; no computation of its own is retained with this door. An
ord-counting argument from those premises alone would prove 5x+1
no-divergence too -- dead on arrival. The mechanism survives only if
its counting couples to the 6-specific wedge below.

**Constraint stack (binding admissibility conditions on any (iii)
mechanism).**

1. *Consume the 6-specific overshoot.* L65(i)-(ii') are map-generic;
   for 5x+1 the divergence threshold log 2/log 10 sits below the
   natural odd density 1/3, so expansion is typical there and a
   divergent cousin orbit never needs atypically deep re-entry. An
   admissible proof must consume the forced odd-density overshoot of
   the 3x+1 lane (> 1/20, certificate 2^60 > 6^23; the wedge-price
   clause of [[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]] is
   its exchange-rate form). Anything transferring verbatim to 5x+1 proves too
   much.
2. *No per-class congruence forms.* Inside every residue class mod
   2^k there are integers whose itineraries carry expanding periodic
   words with the give-back never firing (the in-class generator
   families of L62); (iii) must quantify along the orbit's entry
   sequence, never per-class.
3. *Read arrival positions, not depths.* At every arrival the depth
   is a deterministic function of the arrival value and the germ
   (d = v_2(qn - r), the dictionary row
   [[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]]), so a
   mechanism whose input is the depth sequence alone reduces to a value read --
   and the 5x+1 orbit of 7 finitely realizes the depth-record configuration, so
   a depth reader is constrained to distinguish what the cousin inhabits. A
   sound mechanism must read WHERE arrivals land: entry residue class, cycle
   phase, the tie condition lead = H of L94.
4. *Carry an explicit germ-inventory bound.* Depth-value locks hold
   at a fixed germ; along germ-varying arrival sequences the per-germ floor is
   vacuous, and a bounded orbit can realize unbounded depth records against
   germs converging to it 2-adically (the witness family of
   [[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]]: germs of
   the words (100)^j (10)^j converge to 1, giving the bounded orbit of 1
   unbounded arrival depths). A depth- or record-reading mechanism carrying no
   stated inventory bound cannot distinguish bounded orbits from divergent ones
   at all. Sound mechanisms need BOTH the position read (3) and a stated
   inventory bound;
   [[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]] is the
   corrected sequence-level form.
5. *Track the actual entry sequence.* Within the strict follow
   horizon the two-germ ledger of L94 is the whole obstruction, and
   at the horizon boundary (halvings consumed = entry depth) every
   (germ, depth) handoff configuration is realized from every point
   of the known negative-cycle germ system whose word has a
   valuation->= 2 slot (the lock-in row L112, stated for the Syracuse
   map on that system; from the fixed point -1 the boundary is
   unreachable -- its word admits no undershoot exit). No connector-class congruence
   obstruction lives at the boundary, so neither depth reads, nor
   class reads, nor any per-configuration test suffices: the
   mechanism must track the orbit's actual entry sequence.

**Relation to the L94 residue.** L94(v) reduces the gap to two
channels -- tie chains (cross- and same-cycle) and exhaustion-priced
cold re-entries -- and prices every cold step at >= d_i halvings; it
asserts nothing about their impossibility. That residue is filed as
L94's own open door and is the concrete shape any attack through this
door must kill.

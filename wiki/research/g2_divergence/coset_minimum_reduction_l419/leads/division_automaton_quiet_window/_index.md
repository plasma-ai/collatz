---
name: research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window
desc: |
  Open lead: the borrow machine B_D -- odd b emits 1 and
  maps to (b+D)/2, even b emits 0 and maps to b/2 -- IS the claim's
  digit recurrence, IS the sign separator's map formula extended
  to q = 1, s = +D, and the windowed coset-minimum bound
  is equivalent to a quiet-window visitation statement for it; mod
  D the carry vanishes, so the object is a section statement, not a
  quotient statement. Tier-0 lead material; identifications
  (i)-(iii) machine-checked at the (19,12) conductor.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-26T09:15:00Z
updated: 2026-10-07T20:57:29Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window

[[research/g2_divergence/coset_minimum_reduction_l419/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window/evidence/_index|evidence/]]: Machine support for the lead's identifications (i)-(iii) at the
(19,12) conductor D = 7153: one complete B_D orbit from the plus
hover anchor b0 = 13^{-1} mod D, the 2-adic word identity and
zero-run law at every cyclic offset, exact agreement with
T_(1,+D) on the whole finite section with every odd carry
consuming exactly +D, and the windowed coset-minimum event
checked equivalent to quiet-window visitation in both
directions over a nonvacuous family of windows and floors.

***

**Status: open.** The zero-run equivalence bridge in both registers -- a
machine reformulation of the missing windowed bound. L419 is refuted as
written; its qualified successor
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] (tier 0,
re-scoped) carries the zero-run law as its unconditional ZERO-RUN DICTIONARY
clause, and "this claim" and its EXACTNESS clause below name L419's text as
the artifact this lead was written against.

**The borrow machine.** For odd D >= 3 define B_D on register values b in
(0, D) with gcd(b, D) = 1: b odd -- emit 1, b <- (b + D)/2 (the CARRY
transition); b even -- emit 0, b <- b/2. Then (author-recorded, elementary
bookkeeping, each leg a finite check at any conductor): (i) B_D is exactly
this claim's digit recurrence -- states are the coset b<2> mod D, the output
stream is the 2-adic expansion of -b_0/D, and zero-runs are quiet stretches
(no carry) of length v_2(b_t) per the EXACTNESS clause; (ii) B_D is exactly
the map T_(1,+D) given by the odd step (qx + s)/2 of
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0 per
the live ledger row) at q = 1, s = +D, restricted to its invariant finite
section (0, D) -- the "1x+D machine" (L321 states its family only for odd
q >= 3 and s = +-1, so this member is an extension of the formula, not a
case of L321); (iii) the windowed coset-minimum lower bound (this claim's MISSING
object) is EQUIVALENT to a quiet-window visitation statement: the machine,
started at the anchor register value, does not visit registers below the
window's floor during the window.

Implication direction: equivalent. Bridge obligation: **discharged, and
it costs nothing.** The identifications (i)-(iii) are verified by the entry's
evidence leg (`evidence/main.py`) at the (19,12) conductor (D = 7153, anchor
b_0 = 13^(-1) = 2201, one complete orbit of period 1705 carrying 843
carries), and the verification establishes something sharper than the
identifications themselves -- (iii) is **definitional**, not merely
elementary:

- (i) is a genuine identity and carries content: the emitted stream is the
  2-adic expansion of -b_0/D, verified at every prefix of the period
  together with the closing identity D*w = b_0 (2^period - 1), and every
  cyclic zero-run has length exactly v_2(b_t).
- The load-bearing mechanical fact behind (ii) is the orbit identity
  b_t = b_0 * 2^(-t) mod D, which follows in one line from the recurrence:
  2 b_(t+1) = b_t + (b_t mod 2) D = b_t (mod D). Section invariance and
  unit invariance are the same order of work. The period equals
  ord_D(2) = 1705, with phi(D) = 6820.
- (iii) is a **tautology of min once the orbit identity is in hand.** The
  windowed coset minimum and the quiet-window visitation event are two
  readings of one list of registers, and min(L) >= F is the definition of
  "every element of L is >= F". The equivalence cannot fail, at any
  conductor and for any window or floor.

**Consequence, and the reason to record this assessment rather than the pass.**
This lead carried two obligations: the bridge, and the quantitative bound.
The bridge is now known to cost nothing. Therefore **the whole of this
lead's difficulty is the quantitative bound**, and no amount of work on the
machine reformulation can approach it -- the reformulation is free because
it is a restatement. Reading the equivalence as evidence of quantitative
repulsion is the specific error this assessment forecloses: the equivalence
transports the question into the section coordinate and does not constrain
the minimum there by so much as one unit.

This sharpens rather than weakens the entry's existing triage rule. The
recorded rule rules out any instrument factoring through the quotient
rotation. The assessment above adds its companion: an instrument that only
re-expresses the section event -- the quiet-window reading included -- is
likewise ruled out in advance, for the same reason at one remove.

**The quotient/section law.**
Mod D the transition is b -> b * 2^(-1) mod D: the carry is INVISIBLE in
the quotient -- quotient dynamics is a zero-entropy group rotation. The
entire content of the windowed object lives in the SECTION coordinate
(the representative in (0, D)); the +D carry is the section's reduction
map. Every instrument stated purely in coset-class terms is blind to the
object -- the conductor-level echo of the corpus law that value-grade,
integer-side inputs are the surviving channel. Triage rule this yields: a
proposed instrument that factors through the quotient rotation is
ruled out in advance here.

**Upgrade.** Run the sign separator's general-(q, s) ledger machinery AT
q = 1, s = +D on the section -- the twin-strip apparatus applied to the
borrow machine itself; whether its positivity mechanism has a q = 1
analog on the section is a sharp, checkable question.

**Evidence leg.** One complete borrow-machine run at the (19,12) rung in
exact integer arithmetic (`evidence/main.py`) verifies (i)-(iii) as above:
the digit stream against the 2-adic expansion at every prefix, zero-run
lengths against v_2, the machine against T_(1,+D) with its section and unit
invariance on every register in (0, D), the exact +D consumption at every
one of the 843 odd transitions, and both directions of the window event
across the full period. The run is deterministic and byte-reproducible.

**What the leg does not do,** stated so no later reader mistakes its scope:
it is one conductor and the concrete windows named in it; it establishes no
bound at any other conductor and, per the assessment above, its (iii) legs
could not have failed anywhere. The quantitative floor is the open work --
see the window-floor material on
[[research/g2_divergence/coset_minimum_reduction_l419/leads/window_zone_localization/_index|window_zone_localization]].

**Registers.** State machine: B_D itself -- the +1 (here the +D carry)
sits in the odd transition, nowhere else. Geometric: quotient rotation
plus section -- quiet stretches are stays in the even half-interval;
a cusp-excursion reading gives the same
picture on the modular surface.

**Sign-site.** The carry transition IS the sign-site: every 1-bit of the
output stream is one +D consumption, and the window statement asks how
long the machine can run carry-free.

**Fences.** Offset-windowed and index-carrying by construction; no
Fourier object; no Baker input beyond the filed routes' licensed use;
dead ground (modulus-averaged family) not re-walked -- the section law
above explains WHY it is dead here.

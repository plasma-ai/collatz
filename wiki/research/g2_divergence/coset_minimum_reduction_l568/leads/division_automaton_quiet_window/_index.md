---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/division_automaton_quiet_window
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
research_state: candidate
review_status: unreviewed
created: 2026-07-26T09:15:00Z
updated: 2026-10-07T20:57:29Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/division_automaton_quiet_window

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open.** The zero-run equivalence bridge in
both registers -- a machine reformulation of the missing
windowed bound.

**The borrow machine.** For odd D >= 3 define B_D on register values b in
(0, D) with gcd(b, D) = 1: b odd -- emit 1, b <- (b + D)/2 (the CARRY
transition); b even -- emit 0, b <- b/2. Then (author-recorded, elementary
bookkeeping, each leg a finite check at any conductor): (i) B_D is exactly
this claim's digit recurrence -- states are the coset b<2> mod D, the output
stream is the 2-adic expansion of -b_0/D, and zero-runs are quiet stretches
(no carry) of length v_2(b_t) per the ZERO-RUN DICTIONARY clause (1); (ii)
B_D is exactly the map T_(1,+D) given by the odd step (qx + s)/2 of
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0 per
the live ledger row) at q = 1, s = +D, restricted to its invariant finite
section (0, D) -- the "1x+D machine" (L321 states its family only for odd
q >= 3 and s = +-1, so this member is an extension of the formula, not a
case of L321); (iii) the windowed coset-minimum lower bound (the missing object
this claim names) is EQUIVALENT to a quiet-window visitation statement: the
machine, started at the anchor register value, does not visit registers
below the window's floor during the window.

Implication direction: equivalent. Bridge obligation: discharged, at no
cost -- the identifications (i)-(iii) are verified by the probed
copy on the predecessor ladder
([[research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window/_index|the probed twin]],
evidence leg at D = 7153: anchor b_0 = 13^(-1) = 2201, one complete orbit
of period 1705 = ord_D(2), 843 carries, both directions of the window
event), with (iii) definitional -- a tautology of min once the orbit
identity b_t = b_0 2^(-t) mod D is in hand.

**The quotient/section law.**
Mod D the transition is b -> b * 2^(-1) mod D: the carry is INVISIBLE in
the quotient -- quotient dynamics is a zero-entropy group rotation. The
entire content of the windowed object lives in the SECTION coordinate
(the representative in (0, D)); the +D carry is the section's reduction
map. Every instrument stated purely in coset-class terms is blind to the
object -- the conductor-level echo of the corpus law that value-grade,
integer-side inputs are the surviving channel. Triage rule this yields: a
proposed instrument that factors through the quotient rotation is
ruled dead here in advance.

**Upgrade.** Run the sign separator's general-(q, s) ledger machinery AT
q = 1, s = +D on the section -- the twin-strip apparatus applied to the
borrow machine itself; whether its positivity mechanism has a q = 1
analog on the section is a sharp, checkable question.

**Cost of the bridge.** The bridge costs nothing because the reformulation is a
restatement: the equivalence transports the question into the section
coordinate and does not constrain the minimum there by so much as one unit,
so the whole of this lead's difficulty is the quantitative bound. Reading
the equivalence as evidence of quantitative repulsion is the specific error
this assessment forecloses, and an instrument that only re-expresses the
section event -- the quiet-window reading included -- is ruled dead in
advance alongside the quotient-factoring ones, for the same reason at one
remove. The probed copy on L419's ladder carries the evidence.

**Registers.** State machine: B_D itself -- the +1 (here the +D carry)
sits in the odd transition, nowhere else. Geometric: quotient rotation
plus section -- quiet stretches are stays in the even half-interval;
a cusp-excursion reading gives the same
picture on the modular surface.

**Sign-site.** The carry transition IS the sign-site: every 1-bit of the
output stream is one +D consumption, and the window statement measures how
long the machine can run carry-free.

**Fences.** Offset-windowed and index-carrying by construction; no
Fourier object; no Baker input beyond the filed routes' licensed use;
dead ground (modulus-averaged family) not re-walked -- the section law
above explains WHY it is dead here.

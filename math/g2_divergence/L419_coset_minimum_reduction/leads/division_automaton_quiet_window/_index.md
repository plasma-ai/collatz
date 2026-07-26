---
name: g2_divergence/L419_coset_minimum_reduction/leads/division_automaton_quiet_window
desc: |
  Lead (worth a note): the borrow machine B_D -- odd b emits 1 and
  maps to (b+D)/2, even b emits 0 and maps to b/2 -- IS the claim's
  digit recurrence, IS the q = 1, s = +D member of the sign
  separator's own map family, and the windowed coset-minimum bound
  is equivalent to a quiet-window visitation statement for it; mod
  D the carry vanishes, so the object is a section statement, not a
  quotient statement. Tier-0 lead material, not probed.
tags: []
sources: []
status: open
created: 2026-07-26T09:15:00Z
updated: 2026-07-26T09:15:00Z
---

# g2_divergence/L419_coset_minimum_reduction/leads/division_automaton_quiet_window

[[g2_divergence/L419_coset_minimum_reduction/leads/_index|..]]

***

**Status: open. Grade: worth a note.** The zero-run equivalence bridge in
both registers -- the survey's machine reformulation of the missing
windowed bound.

**The borrow machine.** For odd D >= 3 define B_D on register values b in
(0, D) with gcd(b, D) = 1: b odd -- emit 1, b <- (b + D)/2 (the CARRY
transition); b even -- emit 0, b <- b/2. Then (author-recorded, elementary
bookkeeping, each leg a finite check at any conductor): (i) B_D is exactly
this claim's digit recurrence -- states are the coset b<2> mod D, the
output stream is the 2-adic expansion of -b_0/D, and zero-runs are quiet
stretches (no carry) of length v_2(b_t) per the EXACTNESS clause; (ii) B_D
is exactly the member T_(1,+D) of the map family of
[[wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 1 per the
live ledger row) at q = 1, s = +D, restricted to its invariant finite
section (0, D) -- the "1x+D machine"; (iii) the windowed coset-minimum
lower bound (this claim's MISSING object) is EQUIVALENT to a quiet-window
visitation statement: the machine, started at the anchor register value,
does not visit registers below the window's floor during the window.

Implication direction: equivalent. Bridge obligation: the identifications
(i)-(iii) -- elementary, author-recorded, unverified by a second reader;
first probe below.

**The quotient/section law (folded from the survey's companion lead).**
Mod D the transition is b -> b * 2^(-1) mod D: the carry is INVISIBLE in
the quotient -- quotient dynamics is a zero-entropy group rotation. The
entire content of the windowed object lives in the SECTION coordinate
(the representative in (0, D)); the +D carry is the section's reduction
map. Every instrument stated purely in coset-class terms is blind to the
object -- the conductor-level echo of the corpus law that value-grade,
integer-side inputs are the surviving channel. Triage rule this buys: a
proposed instrument that factors through the quotient rotation is
pre-priced dead here.

**Upgrade.** Run the sign separator's general-(q, s) ledger machinery AT
q = 1, s = +D on the section -- the twin-strip apparatus applied to the
borrow machine itself; whether its positivity mechanism has a q = 1
analog on the section is a sharp, checkable question.

**First probe.** Verify (i)-(iii) numerically at the (19,12) rung
(D = 7153): digit stream, coset orbit, window event all from one
machine run, exact integer arithmetic. Not probed this pass.

**Registers.** State machine: B_D itself -- the +1 (here the +D carry)
sits in the odd transition, nowhere else. Geometric: quotient rotation
plus section -- quiet stretches are stays in the even half-interval;
the cusp-excursion reading of the companion survey lead gives the same
picture on the modular surface.

**Sign-site.** The carry transition IS the sign-site: every 1-bit of the
output stream is one +D consumption, and the window statement prices how
long the machine can run carry-free.

**Fences.** Offset-windowed and index-carrying by construction; no
Fourier object; no Baker input beyond the filed routes' licensed use;
dead ground (modulus-averaged family) not re-walked -- the section law
above explains WHY it is dead here.

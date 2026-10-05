---
name: research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class
desc: |
  Open. Any impossibility proof uniform in the threshold must find
  obligations that are neither threshold-straddling (a 16-state
  machine satisfies the whole instrumented family; verdicts encode
  one structural bit) nor shared-suffix fooling (empty where
  enumerated at high thresholds). The named candidate: inductivity
  chains — (b)-closure obligations with conditional antecedents,
  where the N >= 5 hardness empirically lives. Carries the corrected
  scoping of the refuted 16-state saturation claim.
tags: []
sources: []
status: open
created: 2026-07-23T21:23:11Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Open** — this is where a uniform-in-threshold impossibility
proof would have to live, and no current instrument exhibits the
required obligation class.

**Both known enemy webs collapse as wall material at high
thresholds.**

1. *The threshold-straddling family web is 16-state satisfiable.* An
   explicit machine — state = (verdict bit, saturating 0-run counter
   0..7); letter 0 increments the counter; a nonzero letter after a
   full counter sets the verdict by its x-bit (letter 1 accepts,
   letters 2 and 3 reject) and resets — satisfies all 5174 family
   obligations of this claim at every large threshold, is
   padding-stable, and avoids EQ. The reason is structural: every POS
   obligation's top block begins with letter 1 and every NEG's with
   letter 2 (the descendant's top block starts strictly lower than
   the ancestor's, and 3^{a_j} is odd), so the family's verdicts
   encode ONLY the depth difference j - i >= 1 — one structural bit.
   Maximum internal (0,0)-runs are 6 inside u and 5 inside v, so a
   width-8 saturating counter reads the straddling run unambiguously.
2. *The shared-suffix fooling web is empty where enumerated at high thresholds*
   — see the
   [[research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance/_index|register_avoidance]]
   door.

**Corrected scoping (a refuted saturation claim, kept as a
warning).** The bare reading "the straddling web saturates at <= 16
states" is FALSE beyond the instrument that produced it. The
saturation holds for the family AS INSTRUMENTED — depth 25, offsets
up to 79. Extending the same instrument to depth <= 63 produces 3,985
POS obligations the 16-state machine REJECTS: deep-shell chains with
pure 3^a top patterns whose anchor zero-run falls below the counter
budget (descendant shells with j + L inside (m-7, m]); at m = 100,
wider offsets regenerate the failing shell. The one-bit reading of
the family is a truncation artifact; the honest statement is the
bracket N* in [5, 16] for the depth-25 family, nothing more.

**Where the machine really fails.** The 16-state machine fails the
EXACT certificate checks, not the family: seed (a) already fails on
plain halving pairs whose tops carry the pattern 11... (witness at
threshold 2^64: the pair (y/2, y) with y about 1.502 x 2^64 puts
letter 2 after the long zero run), and (b) fails similarly. General
descent pairs have ARBITRARY tops; the forced-word instruments
sample only the threshold-straddling shell. The single-step seed —
one regular inclusion — is what any candidate must also swallow.

**The candidate third class.** INDUCTIVITY CHAINS: (b)-closure
obligations whose antecedents are themselves conditional — word
implications acc(x, T(z)) -> acc(x, z) rather than unconditional
verdicts. Empirically the hardness of the N >= 5 instances lives in
these implication webs (the near-boundary instances with 100-300
active obligations where solvers stall, models existing but hard to
find). Concrete first move: extract and analyze the implication-web
structure of the recorded N = 5 hard instances; a family of
implication chains whose satisfaction forces unbounded state growth
uniformly in the threshold would be the honest wall plank — and it
would consume the +1 through the odd-step carry patterns of the
obligation words, as any sound argument must (the mirrored 3n-1
system admits certificates of the complementary kind, so
sign-blindness is fatal — the gate of
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]]).

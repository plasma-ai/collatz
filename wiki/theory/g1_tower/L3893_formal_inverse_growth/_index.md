---
name: theory/g1_tower/L3893_formal_inverse_growth
desc: "Two fixed formal tending-H1 words obey a bounded full source price and real envelope but have exponential inverse tails, even after a fixed-factor repair."
tags: []
sources: []
id: L3893
statement: |
  For d_j=8+floor(log2 j), concatenate odd^d_j, even, odd,
  even^e_j, with either e_j=2 always or e_j=2 for odd j and 3
  for even j. Put N_j=sum_(i<=j)d_i+j-1, B1=1,
  B_(j+1)=2^(e_j+1)*B_j and c_j=2*(2^e_j-1). The complete
  source f=sum_j B_j*q^N_j*(1+c_j*q) is a formal tending-H1
  word. Its source at 2/3 is bounded by 3840/15587 in the fixed
  case and 7936/11491 in the alternating case; the bank Y=256
  satisfies the full real depth envelope in the positive-three,
  signed-three and admissible-five charts. It is not an asserted
  integer realization. At every fixed-case pivot n=N_j, the
  normalized-tail inverse obeys |g_m|>=(1-1/1259710)*6^m
  for all m. Removing 1+6q gives inverse weighted sum at most
  15587/11491, but changes the contact degrees, image and bank.
  At every odd-j alternating pivot, |g_m|>=5^m; with
  D=N_(j+1)-N_j, the deflated inverse obeys
  |[(1+6q)g]_m|>=55*5^(m-D-1) for m>=D+1.
  These facts refute inverse-only subexponential bounds under
  formal H1, bounded full source price and the full real envelope;
  they do not refute an estimate requiring one actual integer bank.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3893_formal_inverse_growth

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3893_formal_inverse_growth/_proof|_proof]]: Fixed formal H1 words with bounded source and full real envelopes have exponential inverse tails, including after a fixed-factor repair.

[[theory/g1_tower/L3893_formal_inverse_growth/evidence/_index|evidence/]]: Exact author checks of L3893, with full input scope and control maps.

***

Author-recorded, tier 0. The [proof](_proof.md) establishes the stated
identities and scope. The [executable evidence](evidence/_index.md)
checks the specified finite instances with exact arithmetic. Neither
constitutes independent verification or a solution of L527.

## Roadmap

The two countermodels and the paid fixed-factor transformation are proved. Their large inverse costs do not lower-bound the complete odd-saturated nonroot minimum.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/_index|The full-prefix sketch states how this result enters the remaining argument and which bridge is open]].

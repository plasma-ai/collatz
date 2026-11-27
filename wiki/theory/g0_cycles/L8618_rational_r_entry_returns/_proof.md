---
name: theory/g0_cycles/L8618_rational_r_entry_returns/_proof
desc: "Complete rational R-entry transients reach strict one-lap primitive targets on three residual paired sources."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8618_rational_r_entry_returns/_proof

***

Compose the paired source rows from $w_0=D/\Delta$ and advance $c$
zero blocks to the specified cut before the two-run. Apply the native
odd rational map, computing every dyadic valuation exactly, from
$R(w)=(17w+13556)/2187$.

| c,r | Source counts | First transient counts | Primitive period counts | Target/source blocks |
|---|---|---|---|---|
| 2,5 | (30,48) | (2133,4194) | (30,48) | 7/18 |
| 4,8 | (46,74) | (7121,14155) | (46,74) | 15/28 |
| 5,11 | (60,96) | (690,1388) | (60,96) | 24/36 |

The complete starts, transient words and primitive period words are in
`wiki/research/g0_cycles/nonone_returns/evidence/assets/r_return_words.json`.
The checker reconstructs each source from its labels, checks the R
starting value, replays every target step, and requires that no value
repeat before the final value returns to the retained period entry.
Thus the recorded transient is the first transient, not just an
arbitrary prefix before a known cycle.

It also reconstructs $\rho(v)/\Delta$ from each period word, checks
the equality with the period entry, verifies denominator containment
using the whole source denominator, and computes the primitive period
directly. Equal primitive counts and strict block loss prove the listed
rank inequalities. No numerical approximation or cutoff is used as
evidence of repetition: every finite witness is replayed to exact
equality.

The first example therefore differs from the U-entry period with counts
$(150,240)$ on the same rational source. Both calculations can hold:
they start at different affine images of the source. Neither supplies
a target for an arbitrary closed ordinary source.

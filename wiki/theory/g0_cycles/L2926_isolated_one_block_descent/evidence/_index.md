---
name: theory/g0_cycles/L2926_isolated_one_block_descent/evidence
desc: "Exact return identities, complete bounded run lists, the guarded switched source, dictionary repairs and signed controls."
tags: []
sources: []
created: 2026-10-27T07:12:28Z
updated: 2026-10-27T07:12:28Z
---

# theory/g0_cycles/L2926_isolated_one_block_descent/evidence

[[theory/g0_cycles/L2926_isolated_one_block_descent/_index|..]]

[[theory/g0_cycles/L2926_isolated_one_block_descent/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2926_isolated_one_block_descent/evidence/main.py`
from the repository root. It uses integers and exact fractions with the
shared Checker and needs no external software or source document. Default
and quick mode run the same finite checks, normally in seconds.

The universal claim rests on the written identities and denominator
intersection, not on a finite census. The checker compares literal words
at h=0,...,12 and r=h,...,h+30; reconstructs every positive-defect run
list of length one through four over {0,1,2,3,4}, excluding the trivial
all-zero lists; and checks every phase, target denominator and block count.
It also replays the fixed four-swap K=800,A=1268 source from
`wiki/research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/assets/run_quotients.json`,
at both h=0 and h=2. The retained JSON is an exact input, not a success
cache. Eight signed or multiplier-five cycles, including the fixed points, are checked
as actual integer cycles.

The accompanying research checks exhaust the finite one-block target
dictionaries for 122,1122,2 and the stated two-macro boundary regroupings.
They retain the primitive (29,46) mixed-return guard and the explicit
failure at 283/13. These refute only the stated common affine repairs.
The periodic carry test constructs a rational correction on that guard;
it does not assert an ordinary countercycle or disprove a selector that
uses full ordinary unit closure.

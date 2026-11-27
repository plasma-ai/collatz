---
name: theory/g0_cycles/L2908_exact_three_split_barrier/evidence
desc: "Complete token input, exact all-phase enclosures and context bounds, interval repair constants, and a delayed-tail split."
tags: []
sources: []
created: 2026-10-26T13:47:01Z
updated: 2026-10-26T13:47:01Z
---

# theory/g0_cycles/L2908_exact_three_split_barrier/evidence

[[theory/g0_cycles/L2908_exact_three_split_barrier/_index|..]]

[[theory/g0_cycles/L2908_exact_three_split_barrier/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2908_exact_three_split_barrier/evidence/main.py`
from the repository root. There is no quick mode. The computation takes
seconds and less than 1 GiB, uses exact GMP integers, and writes no files.
It reads the complete [token word](assets/word.txt) and reconstructs it
from the stated generator. No external data, previous output, or file hashes
are used as acceptance premises.

The theorem-critical finite check covers every cyclic 13-token window and
all 176128 macro phases. Directed dyadic intervals establish the common
gap floor 2^-17. The exact conductor and valuation-context bounds then
cover every pair, as the proof explains. No sampled set of splits is used.

The elementary interval repair checks the two seed slopes, fixed-point
intervals and failure to fix 19. A separate leg recomputes one whole-word
split, its full core, initial nonintegrality and delayed-tail inequality.
Only the recursive-family consequence of that last inequality would consume
the qualified L328 premise through L2906; this program does not verify it.
Signed and alternate-multiplier cycles are accepted by the general identity.

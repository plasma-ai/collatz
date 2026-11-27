---
name: theory/g2_divergence/L4878_quiet_cut_carry_transport/evidence
title: "Quiet-cut consumer evidence scope"
desc: "Both signs of the fixed-phase conjugation, complete central lock sets for K through three, all-sign scaled updates on complete ordinary histories, and signed and quinary controls."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:30Z
---

# Quiet-cut consumer evidence scope

[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_index|..]]

[[theory/g2_divergence/L4878_quiet_cut_carry_transport/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4878_quiet_cut_carry_transport/evidence/main.py`.
Full and quick modes use the same domain, taking a few seconds or less.
Checks use exact integers and fractions, `tools.Checker`, and explicit
exceptions which remain active under `python -O`.

For each K=0,1,2,3 set C=3^K,J=2K,B_0=C(2^J-1)+1. The
native tests use every integer in [-B_0,B_0], together with
-12000,-11987,... up to 12000. The union contains respectively
1,849, 1,867, 2,099 and 4,990 starting values. Every central integer
in the proof is included. The native path is stopped at zero or before
an interruption beyond J. Both signs of every transformed phase,
the entire transformed prefix, integer endpoints and positive centers
are checked. The exact maximum lock delays are 0,4,7,11. The finite
outer samples test the formulas; they do not replace the infinite proof.

Eleven complete ordinary pairs are replayed: 27, 23547, 111, 167,
5535, the frozen 98-bit source of L4879, and the five deterministic
guarded sources from
`wiki/theory/g2_divergence/L4874_half_source_normalized_price/evidence/util/checks.py`.
That file supplies constructors and a pair iterator only. All 14,983
stored states test the general scaled recurrence and forcing bound;
8,059 output-odd steps also test the native map and parity. A repeated
full triple certifies each two-state tail. Cap exhaustion is a failure.

The remaining checks retain 3^33<2^53 and 5^33>2^53, the signed
shadow and positive 3x-1 cycles, and both actual original-floor sign
controls n=2815 and n=111. These distinguish a sign mistake and the
quinary discount failure from the ternary argument.

The code does not compute A_K, validate the imported Subspace Theorem,
or test every ordinary source. The complete-future inequality follows
from the written argument at that explicit premise. Cofinal quiet-cut
selection and the rate of a completed signed tail remain open.

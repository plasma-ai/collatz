---
name: theory/g2_divergence/L4868_single_odd_move_original_price/evidence
title: "Exact original price and finite occurrence for a single odd-letter move — evidence"
desc: "Re-runnable exact finite checks, with their mathematical scope and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# Exact original price and finite occurrence for a single odd-letter move — evidence

[[theory/g2_divergence/L4868_single_odd_move_original_price/_index|..]]

[[theory/g2_divergence/L4868_single_odd_move_original_price/evidence/main.py|main.py]]: ...

***

Run the command on the card from the repository root. Exact integer and
fraction calculations realize the minimal gap d=2*3^p for p=0,...,6,
using u=1^p and the least residue plus one full binary modulus. They check
positive smaller sources, both actual words and the equal endpoints. The
small witness 5/4 uses words 100/001 and common future 2.

Additional finite controls replay point mergers for 27 and 23547, the
3x-1 cycle 5,7,10, positive calm pairs with words (110)^q/(101)^q,
and the real periodic parity sum 5. They refute particular heuristics;
they are not occurrence proofs. The initial large-center exponent family
r=2,...,8 is an exploratory check of an open price bound.

The driver uses the standard library and `tools.Checker`, needs no private
inputs, and runs in under a minute. Quick mode has the same domain. The
finite-occurrence theorem follows from the analytic original-prefix bound,
not from enumerating these witnesses.

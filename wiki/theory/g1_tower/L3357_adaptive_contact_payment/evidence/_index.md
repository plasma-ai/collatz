---
name: theory/g1_tower/L3357_adaptive_contact_payment/evidence
desc: "Exact recomputation of contact borders, block payments, full-prefix content and odd-value filters."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3357_adaptive_contact_payment/evidence

[[theory/g1_tower/L3357_adaptive_contact_payment/_index|..]]

[[theory/g1_tower/L3357_adaptive_contact_payment/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3357_adaptive_contact_payment/evidence/main.py`.
The full grid takes about six seconds, with exact integers, Fraction and python-flint. `--quick` omits formal-word borders, blocks and prefix tests, retaining all actual controls and odd-value layers.

The grid checks 35 actual one-row extensions: fifteen each at seed 27 for 3x+1 and seed 7 for 5x+1, and five at seed 17 for 3x-1. It independently rebuilds the new coefficient kernel, complete odd image and metric. At seed 27, n=18 and N=25 to 26, the elementary precision gain is two bits while the complete image index costs four bits. This refutes an unconditional rowwise payment by elementary precision alone; it does not refute an H1 cofinal bound.

Six further borders use the n=181 formal support retained with L3356. Three actual and three formal blocks check the image-containment exponent and rational trace bound. On the formal block N=288 to 301 the exponent is 13, the precision gain is 27, and the exact rational trace comparison certifies more than six bits of Euclidean margin gain. The blocks 270 to 289 and 270 to 301 do not certify positive gain by this bound. Their negative lower bounds are not counterexamples to a sharper transport rule.

Nine actual and four formal prefix cuts retain the initial source coefficient, both endpoints, the complete odd gcd, the original and moving banks, inherited precision and both full prices. The positive-price ratio is one. The signed absolute-price ratio is at least one and can be strictly greater.

Finally, eighteen odd-value layers check the two transverse bounds for k=0,1,2,4,8,16 and p=a, on the three actual controls. No determinant square-root saving is substituted for their exact value cost. Shared helpers are retained with L3356; all mathematical checks survive `python -O`, and no cached output is read.

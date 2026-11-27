---
name: theory/models_computation/L9234_fixed_tail_capture_normal_form
title: "A finite normal form for fixed-tail paying heads"
desc: "An exact cost test and finite residual reduction decide every fixed tail beyond an explicit threshold."
tags: []
sources: []
id: "L9234"
statement: "Use the literal map and count conventions below. Let T be any finite forward word starting with u or p; write T(-1)+1=C/2^b, a=a_T, c=b-a. Put H=h+2 for positive even h, f_H=op o^H T, and let L_T be the nonnegative integer with (3/2)^L_T <= 6^(c+1)(1+C/2^b) < (3/2)^(L_T+1). For a reduced guarded inverse head G from f_H(-3) to -3, its formal q=12 packet ratio is below one if and only if c_G=b_G-a_G<=c+1. This produces an actual capture when T occurs on that original and the actual reserve condition holds. If H>2c+2+L_T, every such paying head factors G0 V^(H-e-s) J: G0 first takes T(-1) to -1 with counts (a+e,b), 1<=e<=c-1, 0<=s<=H-e, and J takes v=3^s/2^(e+s+1) to v=2 in the coordinate v=-(x+1), with cost c_J<=e+1. Conversely every such guarded factorization pays subject to reserve and literal-tail occurrence. After removing leading V letters from J, s>0 forces J to start P and s<=e-1+floor(log_(3/2)(3^(e-1)))."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T07:09:06Z
---

# A finite normal form for fixed-tail paying heads

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9234_fixed_tail_capture_normal_form/_proof|_proof]]: Guard transfer, complete dyadic recursion, exact cost and a finite fixed-tail residual language.

***

Use \(o(x)=(3x+1)/2\) on odd integers, \(u(x)=3x/4\) on multiples
of four, and \(p(x)=(x-2)/4\) on integers congruent to two modulo four.
On dyadic shadows a forward word denotes its affine composition; its actual
occurrence is a separate hypothesis. Words act left to right.
Forward counts are \(a=\#o+\#u\) and
\(b=\#o+2\#u+2\#p\). Inverse letters are \(P(y)=4y+2\),
\(U(y)=4y/3\) when \(3\mid y\), and \(V(y)=(2y-1)/3\) when
\(y\equiv2\pmod3\). Their counts are \(a_G=\#U+\#V\) and
\(b_G=2\#P+2\#U+\#V\). A dyadic guard means that the output remains a
dyadic rational. A reduced head stops at its first visit to \(-3\); its only
other possible first integer is \(-4\), followed by \(V\).

The ordinary original is \(n=12\cdot8^r-3\), \(r=2^h-1\). The tail \(T\)
must actually occur after its packet and \(op\,o^H\) prefix. Its inverse
reserve condition is \(a_G\le2r+1+a_{f_H}\). The theorem does not assume this
condition for an arbitrary formal word.

The finite residual search through \(e=12\) gives productive excesses
\(1,2,3,4,6,7,9,10\) and nonproductive excesses \(5,8,11,12\).
These are bounded computational statements. In particular productivity is not
monotone in excess, and \(e=9\) needs \(s=1\) although \(s=0\) fails.
The proof is uniform for each fixed \(T\); it does not control growing tails.

**Standing.** Author-recorded proof, tier 0. No independent verification or formal proof is claimed.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/evidence/_index|shared evidence page]] specifies the finite checks
and their limits. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/evidence/main.py
```

## Roadmap

The stated proposition is proved at author-recorded standing. The
[[research/cofactor_approximation/_index|conditional convergence sketch]] keeps its approximation,
actual-cofactor transport and universal occurrence obligations separate.
For the eight displayed productive excesses,
[[theory/models_computation/L9241_normalized_companion_donors/_index|explicit ordinary donor prefixes]] cancel both tail counts
from the reserve and permit any later meeting. This uses the constructive
direction here; it does not make the completeness threshold uniform in a
growing tail.

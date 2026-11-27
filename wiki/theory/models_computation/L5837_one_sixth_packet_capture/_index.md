---
name: theory/models_computation/L5837_one_sixth_packet_capture
desc: "A guarded one-sixth capture cylinder and its delayed stems."
tags: []
sources: []
id: L5837
statement: |
  For the literal S map and guarded inverses defined on this card, put
  R=89478485 and M=134217728. If q>=12, q=12 mod2^32, 3|q,
  and r>0 satisfies r=R modM, the original n=q8^r-3 has a literal
  common-future certificate with smaller endpoint m=(q/6)8^r-3.
  The forward word is (ou)^r opooououopouopoupoopop; the inverse word
  from its endpoint is UPUPPVVVUPUVUVVVUVVVV (UV)^r.
  If additionally q=60 mod243 and r=5 mod18, the integer
  a=(64q8^r-237)/81 follows oouu to n and the same m satisfies 0<=m<a.
  These additional congruences have positive simultaneous solutions.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5837_one_sixth_packet_capture

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5837_one_sixth_packet_capture/_proof|_proof]]: A guarded one-sixth capture cylinder and its delayed stems; exact argument and limitations.

[[theory/models_computation/L5837_one_sixth_packet_capture/evidence/_index|evidence/]]: Exact finite checks with explicit scope and optimization-safe failures.

***

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Statement and scope

For the literal S map and guarded inverses defined on this card, put
R=89478485 and M=134217728. If q>=12, q=12 mod2^32, 3|q,
and r>0 satisfies r=R modM, the original n=q8^r-3 has a literal
common-future certificate with smaller endpoint m=(q/6)8^r-3.
The forward word is (ou)^r opooououopouopoupoopop; the inverse word
from its endpoint is UPUPPVVVUPUVUVVVUVVVV (UV)^r.
If additionally q=60 mod243 and r=5 mod18, the integer
a=(64q8^r-237)/81 follows oouu to n and the same m satisfies 0<=m<a.
These additional congruences have positive simultaneous solutions.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]] explains how this result enters original-preserving capture and which outer links remain open.

## Standing and verification

Author-recorded proof, tier 0; no independent or formal verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5837_one_sixth_packet_capture/evidence/main.py
```

## Roadmap

The local assertion is proved. Universal selection and outer termination remain open.

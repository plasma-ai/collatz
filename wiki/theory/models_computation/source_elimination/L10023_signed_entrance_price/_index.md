---
name: theory/models_computation/source_elimination/L10023_signed_entrance_price
desc: "A full-head entrance-price bound outside four integer germs, and an early moving-cut classification."
tags: []
sources: []
id: "L10023"
statement: "Let T(x)=(3x+1)/2 for odd positive x and x/2 for even x. A canonical head is Q-1 with Q positive, even and not divisible by 3. Put mu=26/9. If B>=3 and e>=0 are integers, c is an integer outside {1,5,7,10}, and y=3^B-c>0, every canonical head reaching y in a native word with at most B+e odd letters has Q>=(2/3)^e*mu^B/max(1,abs(c)). All normalization letters are included. Consequently, for even A>=1024, N=3(A-2)/2 and x_t=T^t(3^A-10), suppose 0<=t,e<=A/256 are integers and a canonical Q-1 with Q<R<2^N meets x_t at head clock s with total odd count at most A+o_t+e, where o_t is the source odd count through t. Then s>=t, and the aligned value T^(s-t)(Q-1)=3^(A+d)-c, with d=o_t-b and b the odd count in the final t donor letters, has c in {1,5,7,10}."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10023_signed_entrance_price

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10023_signed_entrance_price/_proof|_proof]]: A full-head entrance-price bound outside four integer germs, and an early moving-cut classification.

***

Let T(x)=(3x+1)/2 for odd positive x and x/2 for even x. A canonical head is Q-1 with Q positive, even and not divisible by 3. Put mu=26/9. If B>=3 and e>=0 are integers, c is an integer outside {1,5,7,10}, and y=3^B-c>0, every canonical head reaching y in a native word with at most B+e odd letters has Q>=(2/3)^e*mu^B/max(1,abs(c)). All normalization letters are included. Consequently, for even A>=1024, N=3(A-2)/2 and x_t=T^t(3^A-10), suppose 0<=t,e<=A/256 are integers and a canonical Q-1 with Q<R<2^N meets x_t at head clock s with total odd count at most A+o_t+e, where o_t is the source odd count through t. Then s>=t, and the aligned value T^(s-t)(Q-1)=3^(A+d)-c, with d=o_t-b and b the odd count in the final t donor letters, has c in {1,5,7,10}.

The [proof](_proof.md) is author-recorded,
tier 0. There is no independent adversarial verification. The classification is necessary only; it supplies no paying occurrence.



## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/main.py
```

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/_index|shared exact evidence]] states the finite domains,
required inputs and the distinction between computation and uniform proof.

## Roadmap

The stated claim is proved at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/_index|Pointwise original-priced selection]] remains open.

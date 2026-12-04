---
name: theory/models_computation/source_elimination/L10024_odd_reserve_departure_window
desc: "Exact necessary first-departure windows for odd reserve, including all canonical normalization letters."
tags: []
sources: []
id: "L10024"
statement: "Let B>=7 be odd, N=3(B-1)/2, alpha=2^36/3^23, beta=17*2^30/3^23-4, R=alpha*2^N+beta, and y=3^B-10. Read native inverse words from y. Its critical word (OOE)^((B-1)/2)O consumes B odd letters and ends at 2^(N+1)-7. Every first departure before reserve exhaustion has root 2^(N+delta)*3^f-c with either c=20, odd 1<=f<=B, delta=(5-3f)/2, or c=14, even 2<=f<=B-1, delta=2-3f/2. Put (nu,mu_c)=(20,80/27) for c=20 and (9,26/9) for c=14, and K_c(f)=(nu/c)*2^delta*mu_c^f. Every positive canonical endpoint Q-1 of a continuation using at most B+e total odd letters has Q>=(2/3)^e*(K_c(f)*2^N-nu+1). In particular Q<R requires K_c(f)<(3/2)^e*alpha+((3/2)^e*beta+nu-1)/2^N. For e=0,1,2 there are no permitted departures; for e=6,24,32,64 necessary upper bounds on odd f at c=20 are respectively 7,165,235,513 and on even f at c=14 are 54,400,552,1166. These are necessary bounds, also subject to f<=B or B-1."
status: "proved"
tier: 0
depends_on: ["L10023"]
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10024_odd_reserve_departure_window

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10024_odd_reserve_departure_window/_proof|_proof]]: Exact necessary first-departure windows for odd reserve, including all canonical normalization letters.

***

Let B>=7 be odd, N=3(B-1)/2, alpha=2^36/3^23, beta=17*2^30/3^23-4, R=alpha*2^N+beta, and y=3^B-10. Read native inverse words from y. Its critical word (OOE)^((B-1)/2)O consumes B odd letters and ends at 2^(N+1)-7. Every first departure before reserve exhaustion has root 2^(N+delta)*3^f-c with either c=20, odd 1<=f<=B, delta=(5-3f)/2, or c=14, even 2<=f<=B-1, delta=2-3f/2. Put (nu,mu_c)=(20,80/27) for c=20 and (9,26/9) for c=14, and K_c(f)=(nu/c)*2^delta*mu_c^f. Every positive canonical endpoint Q-1 of a continuation using at most B+e total odd letters has Q>=(2/3)^e*(K_c(f)*2^N-nu+1). In particular Q<R requires K_c(f)<(3/2)^e*alpha+((3/2)^e*beta+nu-1)/2^N. For e=0,1,2 there are no permitted departures; for e=6,24,32,64 necessary upper bounds on odd f at c=20 are respectively 7,165,235,513 and on even f at c=14 are 54,400,552,1166. These are necessary bounds, also subject to f<=B or B-1.

The [proof](_proof.md) is author-recorded,
tier 0. There is no independent adversarial verification. The windows do not assert that any endpoint pays.

**Dependency role.** [[theory/models_computation/source_elimination/L10023_signed_entrance_price/_index|L10023 supplies the full-head shadow comparison]], specialized here with the two sharper ancestor minima.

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

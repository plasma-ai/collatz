---
name: theory/models_computation/L12006_source_ordered_natural_reserve
title: "A total source-ordered natural reserve"
desc: "A finite source-order constructor has an unconditional natural bound and pays exactly at certified sources; its global coverage is open."
tags: []
sources: []
id: "L12006"
statement: "For the halted shortcut map, define the finite dictionaries D_N and K by the source-order algorithm with w(n)=2bitlen(n)^2+9*1_{n=27} in the proof. K is total, natural and intrinsic, with K(1)=0, K(2^b)=(b+1)^2 for b>=1, and K(n)<=(bitlen(n)+max_{2<=m<=n}w(m))^2+sum_{m=2}^n w(m) for n>=2. For every n>1, K(n)>=K(Tn)+1 exactly when n belongs to D_n. The stated nonunit-exit extension R pays every halted edge if and only if every ternary unit belongs to its own dictionary; that condition implies C. Every positive source below 2^25 is certified by the retained finite audit and stage-27 prefix. Global unit coverage remains open."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:25:08Z
---

# A total source-ordered natural reserve

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12006_source_ordered_natural_reserve/_proof|_proof]]: A finite source-order constructor has an unconditional natural bound and pays exactly at certified sources; its global coverage is open.

***

**Statement.** For the halted shortcut map, define the finite dictionaries D_N and K by the source-order algorithm with w(n)=2bitlen(n)^2+9*1_{n=27} in the proof. K is total, natural and intrinsic, with K(1)=0, K(2^b)=(b+1)^2 for b>=1, and K(n)<=(bitlen(n)+max_{2<=m<=n}w(m))^2+sum_{m=2}^n w(m) for n>=2. For every n>1, K(n)>=K(Tn)+1 exactly when n belongs to D_n. The stated nonunit-exit extension R pays every halted edge if and only if every ternary unit belongs to its own dictionary; that condition implies C. Every positive source below 2^25 is certified by the retained finite audit and stage-27 prefix. Global unit coverage remains open.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have no independent examination or Lean verification.
No global payment or proof of the Collatz conjecture is asserted.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence/main.py
```

The default check includes the complete declared finite base; `--quick`
omits that base and is not evidence for its coverage. Infinite conclusions
use the written arguments. All checks remain active under `python -O`.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/source_ordered/_index|source-ordered research sketch]]
retains the unbounded coverage, compatible payment and separate block gaps.

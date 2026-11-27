---
name: theory/g0_cycles/L12280_mixed_circuit_native_coefficient_bound
desc: "Two shifted odd/even forms admit a complete finite native-coefficient search with two possible resonances."
tags: []
sources: []
id: L12280
statement: >-
  Let mu be an odd prime, a,b,D be nonzero integers with gcd(D,2mu)=1, and k=epsilon*2^h*mu^ell with epsilon=+/-1 and h,ell>=0. Set u=v_2(a), v=v_mu(a), r=v_2(b), s=v_mu(b), eta=v_2(mu-1), L=2^(u+eta)*mu^(v+1), and T=mu*abs(a)+L*abs(D). If both native norms of (a+kb)/D and (mu*a+kb)/D are below one, with the zero norm defined as zero, then either abs(kb)<T or h=u-r>=0 and ell is one of v-s,v+1-s and is nonnegative. Thus all jointly strict native coefficients are in a finite explicitly enumerable set. The paired actual odd/even forms O+kE and their shortcut shift cannot both vanish when O is a difference of two distinct primitive odd phases.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:29:26Z
updated: 2026-10-29T11:38:38Z
---

# theory/g0_cycles/L12280_mixed_circuit_native_coefficient_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12280_mixed_circuit_native_coefficient_bound/_proof|_proof]]: Two shifted odd/even forms admit a complete finite native-coefficient search with two possible resonances.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated interface. It does not prove a uniform ordinary-source supplier
or the positive-cycle conjecture. No independent verification is claimed.

## How to verify

Read the proof and, from the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/_index|The evidence specifies the finite test domains,
exact inputs, and their limitations]]. The proof supplies the universal
argument; the finite tests do not replace it.

## Roadmap

The stated interface has no open obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/_index|The ordinary closed-source selection sketch]]
states the missing uniform implication and the scope of the controls.

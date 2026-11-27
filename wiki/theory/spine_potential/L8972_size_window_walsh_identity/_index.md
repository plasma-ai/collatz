---
name: theory/spine_potential/L8972_size_window_walsh_identity
desc: "Finite Walsh product and shifted size-window recursion with the original source law retained."
tags: []
sources: []
id: L8972
statement: |
  Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x
  on the positive integers, s=1/4, lambda_t(x)=3^o_t(x)/2^t with o_t(x)
  the number of odd states among x,...,T^(t-1)(x), and parity(y)=y mod 2.
  Put B_H=[2^H,2^(H+1)) intersect the positive integers,
  ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), r(x)=lambda_ell(x)(x)^s
  and (Ga)(y)=sum_(R(x)=y)r(x)a(x).
  Let c0=2^(-1/4), c1=(3/2)^(1/4), phi=(c0+c1)/2 and
  kappa=(c0-c1)/(c0+c1). For a finite set xi of nonnegative integers put
  chi_xi(x)=(-1)^(sum_(i in xi) parity(T^i x)) and a_hat(xi)=sum_x a(x)chi_xi(x).
  For any nonnegative a on the positive integers with finite total mass,
  sum_x a(x)lambda_t(x)^(1/4)=phi^t sum_(xi subset [0,t))kappa^|xi|a_hat(xi).
  If a is supported on B_H, H>=1, then
  (Ga)_hat(xi)=phi^H sum_(eta subset [0,H))kappa^|eta|a_hat(eta union (xi+H)).
  These are finite identities, not a renewal of the source distribution.
status: proved
tier: 0
lean: Collatz.L8972.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/spine_potential/L8972_size_window_walsh_identity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8972_size_window_walsh_identity/_proof|_proof]]: Finite Walsh product and shifted size-window recursion with the original source law retained. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L8972.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
examination is asserted, so the tier stays as recorded (tier 0).

The [complete argument](_proof.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated conditional or structural result is established at author scope. The linked research sketch retains the unresolved full-source estimate.

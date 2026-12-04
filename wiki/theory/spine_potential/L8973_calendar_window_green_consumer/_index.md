---
name: theory/spine_potential/L8973_calendar_window_green_consumer
desc: "A finite calendar boundary and pointwise core payment turn signed band drift into no divergence."
tags: []
sources: []
id: L8973
statement: |
  With T, s, lambda_t, B_H, ell, R, r, G, kappa and the transform a_hat
  as in L8972, put v(x)=2^v_3(x+1)/(x+1)^(5/4) and, for each m>=1,
  tau_0(m)=0 and tau_(j+1)(m)=tau_j(m)+ell(R^j(m)). Put
  A_L(x)=sum_m sum_(j:tau_j(m)<=L)v(m)lambda_tau_j(m)^s 1_(R^j(m)=x).
  Let B_L retain the next window endpoint of every original source after its last
  included start, at its full original coefficient. Then A_L,B_L,GA_L are finite
  measures, GA_L=A_L-v+B_L, and sum_x(1-r(x))A_L(x)=||v||_1-||B_L||_1.
  Every fixed finite core has uniformly bounded mass and a uniformly bounded
  positive part of its flux defect.
  If some H0 and rho<1 give sum_(x in B_H)A_L(x)r(x)<=rho A_L(B_H)
  for all L>=0,H>=H0, then Gtot=sum_j||G^j v||_1<infinity and L529 holds.
  In fact Gtot finite implies the orbit-height bound EXC(8 log_2 3):
  some finite C gives T^t(m)+1<=C(m+1)^(8 log_2 3) for all m>=1 and t>=0.
  If some S0<infinity bounds
  sum_(xi subset [0,H))|kappa|^|xi||A_L,H_hat(xi)|/A_L(B_H)
  for all L and all sufficiently large H with nonzero band mass, then the
  full ordinary-time Green norm M=sum_m v(m)sum_(t>=0)lambda_t(m)^s is
  finite. Here A_L,H is A_L restricted to B_H.
  None of these suppliers is proved.
status: proved
tier: 0
lean: Collatz.L8973.claim
depends_on: [L8972, L13350, L529]
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/spine_potential/L8973_calendar_window_green_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8973_calendar_window_green_consumer/_proof|_proof]]: A finite calendar boundary and pointwise core payment turn signed band drift into no divergence. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L8973.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
examination is asserted, so the tier stays as recorded (tier 0). The Lean
proof uses the finite identities of L8972 and the carry bound of L13350,
and its statement imports L529's statement to state the conclusion.

**Dependency roles.** [[theory/spine_potential/L8972_size_window_walsh_identity/_index|L8972 supplies the finite signed and absolute identities]]; [[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|L13350 supplies the distinct-integer carry bound]].

The [complete argument](_proof.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated conditional or structural result is established at author scope. The linked research sketch retains the unresolved full-source estimate.

- [ ] The statement's sentence "Every fixed finite core has uniformly bounded
  mass and a uniformly bounded positive part of its flux defect" does not
  define "core". The proof reads it as the set of x<N0 for a cutoff N0. A
  definition of the term in the statement would close this.

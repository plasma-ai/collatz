---
name: theory/g1_tower/L10772_bounded_drop_depth_obstruction
desc: |
  At any fixed valuation floor, a bounded number of above-floor letters
  bounds the native depth; two drops at floor one are excluded for d>=213.
tags: []
sources: []
id: L10772
statement: |
  Let Q=3^d>A=2^h, d,h>=1, and let 2^K_i m_(i+1)=Q m_i+s be a positive odd integer cycle of period t with K_i>=h. Assume s=1, or s=-1 and Q-A>=2. Let R count the letters K_i>h, alpha=133/10, theta=log2(3), rho=d theta/h, C=360R/ln(2), and M(t)=log2(1+C(dt)^alpha). Then R>=1, Q-A<C(dt)^alpha for s=1, Q-A-1<C(dt)^alpha for s=-1, and t<M(t)(sum_(j=0)^(R-1) rho^j)/h for either sign. Consequently every fixed h and fixed upper bound on R bound d. For s=1, h=1 and R<=2, no such cycle exists for any d>=213. The certificate page gives further sufficient native thresholds.
status: proved
tier: 0
lean: Collatz.L10772.claim
depends_on: [L328]
created: 2026-10-28T23:23:54Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L10772_bounded_drop_depth_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_proof|_proof]]: Run-coordinate valuation and size identities, the signed bounded-drop
proof, and the necessary growth of drop complexity.

[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/certificates|certificates]]: Exact rational base certificates and monotone infinite tails for native
bounded-drop depth exclusions.

***

## Statement and scope

Put $Q=3^d>A=2^h$, $\alpha=133/10$, $\theta=\log_2 3$ and
$\rho=d\theta/h>1$. Consider a positive odd integer cycle
$2^{K_i}m_{i+1}=Qm_i+s$, with $K_i\ge h$, and assume either $s=1$ or
$s=-1$ with $Q-A\ge2$. If $R$ counts the letters strictly above $h$, then
$R\ge1$. With $C=360R/\ln2$ and $M(t)=\log_2(1+C(dt)^\alpha)$,

$$Q-A<C(dt)^\alpha\quad(s=1),\qquad
Q-A-1<C(dt)^\alpha\quad(s=-1),$$

$$t<\frac{M(t)}h\sum_{j=0}^{R-1}\rho^j.$$

For every fixed floor and fixed upper bound on $R$, the possible depths
are bounded. In the native case, at floor one, at most two drops are
impossible for every $d\ge213$.
[The exact certificates](certificates.md) give the other stated cutoffs.

This excludes two changing drops even when both run lengths and both excesses
grow. It does not exclude cycles with unbounded drop count. In particular it
does not settle the unbounded-depth supplier L10771 or the statements L3789,
L527 and L3797.

**Dependency role.** The only imported numerical premise is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective measure
for log2(3)]], applied at denominator $dt$ without a lowest-terms requirement.

**Standing.** Proved by the author argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L10772.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide); its Lean proof uses L328's effective measure
through that claim's Lean modules, and checks the certificate tuples by kernel
arithmetic. No `Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the card is author-recorded
(tier 0).

**How to verify.** Read the proof and certificates, then run from the repository
root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The [shared evidence page](../../../research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index.md)
states the exact finite domains and limitations.

## Roadmap

The stated theorem has no remaining mathematical gap. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|periodic
construction sketch]] requires a replacement with growing drop count and
retains the independent integer-closure and floor obligations.

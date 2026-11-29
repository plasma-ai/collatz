---
name: theory/models_computation/L9233_exact_cofactor_centers
title: "Exact cofactor centers and actual successors"
desc: "The exact analytic correction resolves ties, while a boundary pair retains the actual ordinary integer cofactor."
tags: []
sources: []
id: "L9233"
statement: "Let A_h(u)=(9^(2^h u)-1)/2^(h+3), L=lim A_h(1), lambda=4L, and eta be the unique even 2-adic root of 3^(eta+3)L=-1. For even integers h>=2 and positive integers u congruent to 1 modulo 8, put E(z)=(exp(z)-1)/z, z=2^(h+3)uL, eta(u)=eta-log(u)/lambda, and x*=eta(u)-log(E(z))/lambda. Then s(h,u)=v2(3^(h+3)A_h(u)+1)-2 equals v2(h-x*), and v2(x*-eta(u))=h. If k=v2(h-eta(u)), then s=k for k<h, s=h for k>h, and s>=h+1 for k=h, with equality attained. The actual even successor after this odd run is 3^s w-1 with w=(3^(h+3)A_h(u)+1)/2^(s+2). For any positive even B=3^s w-1 with s>=0 and positive odd w, epsilon=1 when B=0 modulo 4 and 0 otherwise gives the next boundary pair t=v2(3^(s+epsilon)w+1)-2 and w_next=(3^(s+epsilon)w+1)/2^(t+2)."
status: "proved"
depends_on: []
tier: 0
lean: Collatz.L9233.claim
created: 2026-10-28T03:46:30Z
updated: 2026-11-24T18:27:42Z
---

# Exact cofactor centers and actual successors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9233_exact_cofactor_centers/_proof|_proof]]: Recurrence, root uniqueness, sharp cancellation and ordinary integer successor transport.

***

All logarithms in this claim are 2-adic; \(\lambda=\log(-3)=\log(9)/2\).
An even exponent of 3 means \(3^{2a}=9^a\); odd exponents use the other parity
branch. Let \(v_2(0)=+\infty\). The letters acting on nonnegative integers are

\[
o(x)=(3x+1)/2\quad(x\text{ odd}),\qquad
u(x)=3x/4\quad(4\mid x),\qquad
p(x)=(x-2)/4\quad(x\equiv2\pmod4).
\]

After the \(u\) letter at \(Z=3^{h+2}A_h(u)-1\), exactly \(s(h,u)\) odd
letters reach the stated successor. The letter \(u\) and the parameter \(u\)
are distinguished by their use as a map or as an integer.

The tie lower bound is sharp already at \((h,u)=(2,57)\): \(k=2\) and
\(s=3\). The proposed stronger bound \(s\ge h+3\) is false. For \(u=1\),
the equivalence \(s(h,1)<h\iff v_2(h-\eta)<h\) remains valid.

The boundary formula is an exact closure for \((s,w)\), not for the exponential
family \(A_s(w)\). Substituting the retained \(w\) into that exponential
family would manufacture a different successor.

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L9233.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
verification record is retained, so the card stays author-recorded (tier 0).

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

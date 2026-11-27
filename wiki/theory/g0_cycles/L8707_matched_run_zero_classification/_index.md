---
name: theory/g0_cycles/L8707_matched_run_zero_classification
desc: "L8707: Exact run-path zeros have specified coprime cross contents and force a divisor of the full closure determinant."
id: L8707
statement: >-
  In the actual two-sheet unit physical cycle of an odd R_B padding word, let k=4N+sum a_i, e=8N+sum a_i and D=2^e-3^k>0. Take a subrun of L>=2 exponent-one steps with endpoints X,Y and opposite matching Xbar=2X+1,Ybar=2Y+1. Let u,v be the two cross contents of the rectangle (X,Y,Xbar,Ybar), in cyclic order. With b_L=3^L-2^(L+1) and c_L=3^L-2^(L-1), its normalized partition sum is zero if and only if (u,v)=(b_L,c_L). In this case it vanishes identically on the literal path 2^L(Y+1)=3^L(X+1), and b_L*c_L divides D. For the inverse matching the ordered pair is (c_L,b_L). The factors b_L,c_L are coprime to each other and to 43. This statement concerns positive rational closed sources as well as ordinary integer sources.
status: proved
tier: 0
depends_on: [L8698]
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# theory/g0_cycles/L8707_matched_run_zero_classification

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8707_matched_run_zero_classification/_proof|_proof]]: Literal one-run identities and coprimality classify the surviving zeros.

***

The [proof](_proof.md) classifies a full family of literal-path identities.
A nonconstant endpoint-plane expression need not be a nonzero path
certificate. The result supplies necessary count divisibility, not
an exclusion of these zeros.

**Standing.** Author-recorded, tier 0.

## How to verify

Read the proof and run the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/_index|exact replay]].
Its complete 39-return source has 87 eligible subrun masks, all with
zero path image, while a separate source of minimum above 490 shows
that individual zeros persist at larger heights.

## Roadmap

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/_index|matched-path construction]]
must discard these identities or supply another actual rectangle.
No uniform lower bound on the resulting least common multiple of
count divisors is proved.

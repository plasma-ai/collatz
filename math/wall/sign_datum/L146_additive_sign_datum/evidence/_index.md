---
name: wall/sign_datum/L146_additive_sign_datum/evidence
desc: |
  Machine evidence for L146 (exact arithmetic, exit 0 = green;
  --quick ~0.1 s, full ~0.2 s): P1 branch nodes, preimages,
  displacement -c/q, completeness sweeps; P2 cleared chain law,
  side of 1 = sign(c); P3 display, rho positivity, word-only rho;
  Prop. 1 agreement and one-step c-recovery; cylinder bijection;
  delta_F distinctness -- all four instance maps. A second route
  covers the full-scope P2 box (both parities, sigma_j >= 0),
  matched-pair rho past the fence, three-channel c-recovery.
tags: []
sources: []
created: 2026-07-23T20:12:11Z
updated: 2026-07-24T00:49:06Z
---

# wall/sign_datum/L146_additive_sign_datum/evidence

[[wall/sign_datum/L146_additive_sign_datum/_index|..]]

[[wall/sign_datum/L146_additive_sign_datum/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, ~0.1 s --quick, ~0.2 s full) on all four
instance maps (3,+-1), (5,+-1): the P1 branch-node characterization with
unique odd preimage, displacement -c/q, and completeness against a brute
image sweep; the P2 cleared chain law and cocycle side of 1 = sign(c) on
an exhaustive backward-chain box with a corrupted-chain rejection probe;
the P3 orbit-affine display along 64-step orbits with rho positivity and
word-only rho reproduction; Proposition 1's forward/backward agreement
and one-step c-recovery; the cylinder class-to-word bijection mod 2^N;
and the delta_F coordinate distinctness legs. Fractions only, no floats.

[[wall/sign_datum/L146_additive_sign_datum/evidence/verify/_index|verify/]]:
Independent second verification route for L146: a full-scope P2 box (both root
parities and sigma_j >= 0 — the stratum the main suite's enumerator does not
generate), the matched-pair rho bit-identity past the filed cylinder fence (mod
2^16), and three-channel c-recovery at scale with delta_F distinctness. Shares
no code with main.py; same law (deterministic, exact arithmetic, exit 0).

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.1 s, full ~0.2 s) checks, on all four instance
maps (3,+1), (3,-1), (5,+1), (5,-1): the P1 branch-node
characterization with unique odd preimage, exact displacement -c/q,
and completeness against a brute image sweep (z <= 4000 quick,
z <= 20000 full); the P2 cleared chain law and cocycle side of 1 on
a backward-chain box exhaustive within its stratum — odd roots
v_0 <= 21/41 with sigma_j >= 1 (r <= 4/5, sigma <= 5/6 quick/full;
P2's full quantification, both root parities and sigma_j >= 0, is
exercised by the second route below), with a corrupted-chain
rejection probe; the
P3 orbit-affine display along 64-step orbits of 102 seeds including
10^6 + 1 and 10^9 + 7, rho positivity, and reproduction of rho from
the recorded parity word alone; Proposition 1(b) forward/backward
agreement and 1(a) one-step recovery of c on every enumerated chain;
the cylinder class->word bijection mod 2^N (N <= 8 quick, <= 12
full); and the coordinate legs (same-word cocycle pair 4/3 vs 28/27,
delta_F pairwise distinctness vs bare-bit collision).

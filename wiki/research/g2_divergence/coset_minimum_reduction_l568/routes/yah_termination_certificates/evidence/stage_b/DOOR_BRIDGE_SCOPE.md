---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/DOOR_BRIDGE_SCOPE
title: One-way termination-to-corner bridge
desc: |
  Why certificate soundness does not need the malformed-string
  converse, and the conditional one-way bridge — all-string
  termination plus the filed M2/E-prime interfaces force the corner
  parity event; the quota gap is certified by 3^3419 < 2^5419.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# One-way termination-to-corner bridge

***

**Status: candidate proof, tier-0 lead evidence.** This note isolates the soundness direction needed from a future termination certificate. It does not assert termination, L568, or L528.

## Setup

Let `R` be the 223-rule system in `compact_typed_rules.json`. A well-formed round boundary encodes a current depth `d in {1,2}`, a finite base-3 word for the positive canonical representative, and an arbitrary nonnegative capital on the unbounded little-endian binary tape, padded with leading zero cells to the fixed head width (at least eleven bits). A successful round chooses the next depth `delta`, applies the plus deposit and canonical division, continues only on odd output, and updates capital by

    +581  if delta=2,
    -1419 if delta=1,

with a negative update blocked on underflow.

The general long-division invariant is derived in `ENCODING_LEMMA_AUDIT.md`; the literal macro expansion and the complete typed handoff are exercised in `compact_typed_srs_smoke.py`. Thus the following is the schema's candidate macro-step lemma:

> Every legal transition of the generalized all-odd quota machine expands to a finite nonempty `R`-rewrite between its two boundary words.

Only this direction is used below.

## Exact quota gap

For the first `n` post-onset chosen depths, let `k_2(n)` be the number equal to 2 and put `p_n=k_2(n)/n`. The cumulative counter change is exactly

    Q_n = 581 k_2(n) - 1419(n-k_2(n))
        = 2000 n (p_n - 1419/2000).

The filed M2 bound on an all-late-endpoint-supercritical corner tail is

    p_n > p* - (m_0+2)/((log_2(3)-1)n),
    p* = (2-log_2(3))/(log_2(3)-1).

A one-letter difference between M2's driving-depth indexing and the rewrite's post-onset `delta` indexing changes `Q_n` by a uniformly bounded amount and is absorbed below.

The inequality `p*>1419/2000` is exact. With `mu=log_2(3)`, it is equivalent to

    mu < 5419/3419,

and hence to the integer comparison

    3^3419 < 2^5419.

`bridge_arithmetic_check.py` verifies this exact comparison and records the positive integer difference in the verdict JSON it writes (`output/bridge_arithmetic_verdict.json` by default); no floating-point sign decision is used. Consequently M2 gives

    Q_n > 2000 n (p* - 1419/2000) -
          2000(m_0+2)/(log_2(3)-1) - O(1).

In particular, the integer sequence `Q_n` is bounded below (indeed the displayed lower bound tends to positive infinity). Choose a finite initial capital `c_0 >= -inf_n Q_n`, enlarged for the bounded index shift, and encode it with the required finite zero padding. Then every quota prefix has nonnegative capital, so none of the corresponding subtraction rounds underflows.

## Soundness implication

Assume an infinite plus-lane corner tail is eventually all odd, low-lift, depth-`{1,2}`, and supercritical at every sufficiently late endpoint. Start after that finite onset and preload the finite capital `c_0` above. Oddness supplies every parity continuation, M2 supplies quota admissibility, and the exact canonical transition supplies every arithmetic round. The macro-step lemma therefore concatenates these rounds into an infinite `R`-rewrite.

Contrapositively:

> **If `R` terminates on all finite strings, then no such eventually-all-odd supercritical corner tail exists.**

Therefore a future all-string termination certificate would force `b_N` even infinitely often on this corner class. By the filed `band_to_digit_transfer` clause (E-prime), that parity event is sufficient for the class kill, subject to that clause's tier-0 standing.

## A useful simplification and its limit

The harder assertion in `MALFORMED_FACTORING_CANDIDATE.md`—that every malformed infinite `R`-rewrite factors into an arithmetic path—is **not needed for soundness**. A malformed loop could make the all-string termination search fail even though the corner statement is true, but it cannot make a valid all-string termination certificate prove a false corner statement. Thus malformed-string factoring is a certificate-*completeness/searchability* obligation, not a certificate-soundness obligation.

This bridge lands only the depth-`{1,2}`, low-lift, exactly supercritical corner parity criterion. It does not establish the full L568 `windowed_minimum_bound`, the non-finitary Psi object, the pd-class kill, or L528. Its imported mathematical risks are the candidate macro-step lemma, the filed M2 quantifiers, and the tier-0 E-prime transfer; the exact quota-gap sign itself is certified by the local integer artifact.

## Lens

- **Sign-site:** the rules append the literal ternary encoding of `+1`; the fresh stage-(a) mutation changes all 2,360 outputs when that deposit is removed.
- **Twin:** the implication is about the plus-deposit canonical machine. It does not transport the termination claim to the deposit-flipped twin system.
- **Ghost:** an arithmetic tail must supply the exact integral macro transition before it can enter the rewrite concatenation; a stride ghost supplies no such boundary path.

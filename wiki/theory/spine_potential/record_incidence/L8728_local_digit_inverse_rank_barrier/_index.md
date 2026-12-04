---
name: theory/spine_potential/record_incidence/L8728_local_digit_inverse_rank_barrier
title: "Width-nine separate-envelope inverse ranks cannot reach the needed rate"
desc: "Width-nine separate-envelope inverse ranks cannot reach the needed rate."
tags: []
sources: []
id: L8728
statement: "Let Phi(k)=c log_2 k + sum_{p in {2,3},e in {0,1}} H_{p,e}(k+e) + O(1), where each H is an arbitrary real linear combination of contiguous digit-block counts of lengths at most nine in the ordinary base-p numeral, without leading zeros, and the last term is uniformly bounded. Let ell_{p,e},u_{p,e} bound every stationary mean of the combined block weight. If c+sum ell_{p,e}/log_2 p>=0 and Phi(F^h(k))-Phi(k)>=h for every positive k admitting h steps under F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, for some fixed h>=1, then C=c+sum u_{p,e}/log_2 p>125/44>1/log_2(3/2). Thus this separately certified envelope cannot supply an inverse-depth bound with coefficient at most 1/log_2(3/2)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Width-nine separate-envelope inverse ranks cannot reach the needed rate

[[theory/spine_potential/record_incidence/_index|..]]

[[theory/spine_potential/record_incidence/L8728_local_digit_inverse_rank_barrier/_proof|_proof]]: Positive finite shadows and complete rational digit periods bound every rank in the specified class.

[[theory/spine_potential/record_incidence/L8728_local_digit_inverse_rank_barrier/evidence/_index|evidence/]]: Exact author replay for the stated finite obligations.

***

## Statement and conventions

Let Phi(k)=c log_2 k + sum_{p in {2,3},e in {0,1}} H_{p,e}(k+e) + O(1), where each H is an arbitrary real linear combination of contiguous digit-block counts of lengths at most nine in the ordinary base-p numeral, without leading zeros, and the last term is uniformly bounded. Let ell_{p,e},u_{p,e} bound every stationary mean of the combined block weight. If c+sum ell_{p,e}/log_2 p>=0 and Phi(F^h(k))-Phi(k)>=h for every positive k admitting h steps under F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, for some fixed h>=1, then C=c+sum u_{p,e}/log_2 p>125/44>1/log_2(3/2). Thus this separately certified envelope cannot supply an inverse-depth bound with coefficient at most 1/log_2(3/2).

The partial map is always the literal positive-integer map, with the branch
congruences retained. Counts of finite residues do not assert that one fixed
ordinary source realizes all their depths.

## Standing

Proved at author standing (tier 0). The [full argument](_proof.md) records
its hypotheses and scope. No independent mathematical review or Lean
verification is claimed. The finite checks do not replace the argument's
infinite or asymptotic steps.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L8728_local_digit_inverse_rank_barrier/evidence/main.py
```

The evidence index states the checked scope. The shared full replay takes
about a minute; the selected claim's check is no longer than that.

## Roadmap

The stated proposition has no remaining mathematical obligation at author
standing. Its limitations and role in the still-open exclusion problem are
recorded in the [[research/spine_potential/record_incidence/_index|conditional
counting sketch]].

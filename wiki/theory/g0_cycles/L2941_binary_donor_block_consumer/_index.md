---
name: theory/g0_cycles/L2941_binary_donor_block_consumer
desc: "A positive composition face preserves source-one rows and makes every nonidentity admitted binary-source target save blocks."
tags: []
sources: []
id: L2941
statement: |
  Let e be a nonconstant word over {1,2}, of length K and sum A,
  with Delta=2^A-3^K>0, rho_e=sum_i 3^(K-1-i)2^(sum_(j<i)e_j),
  G=gcd(Delta,rho_e), and b=#{i:e_i=2}. Let f have positive integer
  letters, f_i=1 whenever e_i=1, and sum_(e_i=2) f_i=2b.
  There are binom(2b-1,b-1) such f. If ell=#{i:e_i=2,f_i=1},
  then f has the same K,A and b(f)=b-ell. Moreover ell=0 exactly
  when f=e, sum_i max(e_i-f_i,0)=sum_i max(f_i-e_i,0)=ell,
  and the changed support has size at most 2ell. The reduced
  denominator of the positive rational cycle of f divides that of e
  exactly when G divides rho_f. From a primitive ordinary source,
  any nonidentity admitted f is an ordinary target with smaller
  primitive lexicographic rank (A-K,b), after primitive reduction.
  The subfamily f_i=2+a_i-d_i on source-two positions, where
  a_i=1[e_(i+1)=1], d_i in {0,1}, and sum d=sum a, has ell equal
  to its selected source-22 positions and f=e exactly when d=a.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:14:03Z
---

# theory/g0_cycles/L2941_binary_donor_block_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2941_binary_donor_block_consumer/_proof|_proof]]: Positive compositions, exact denominator containment and primitive reduction for binary-source block descent.

***

**Standing.** Complete author proof, tier 0. The construction is conditional
on full-divisor admission; it does not assert a nonidentity admitted member.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/donors|donor
selection argument]] uses this face to make strict block saving automatic.
Its finite repairs concern rational sources. The ordinary-source existence
assertion remains open, as does coverage of nonbinary sources.

**How to verify.** Read [_proof.md](_proof.md) and run, from the repository
root, `uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/main.py`.
The evidence checks the finite constructions and controls; the general
consumer is the displayed algebraic proof.

## Roadmap

The legal-word and rank consumer is complete at author standing. A
source-forced nonidentity member is the missing implication toward L526.

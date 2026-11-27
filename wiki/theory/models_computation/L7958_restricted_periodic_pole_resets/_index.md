---
name: theory/models_computation/L7958_restricted_periodic_pole_resets
desc: |
  L7958: periodic-pole credits have unbounded local reset even inside the expanding five-step, four-odd block family; zero penalty encodes its unresolved survival question.
tags: []
sources: []
id: L7958
statement: |
  Let T be shortcut3x+1, B the five length-five parity words with
  four ones, and for w in B^j write T^(5j)(x)=(81^j*x+r_w)/32^j
  on its native cylinder. Put rho_w=-r_w/(81^j-32^j) and
  H_beta(n)=sup_{j>=1,w in B^j}(v2(n-rho_w)-beta*j), for positive
  integers n. For beta<0 this supremum is infinite at every n.
  For beta=0 it is finite iff the orbit of n eventually exits the
  consecutive B-block language; after exactly J successful blocks,
  5J<=H_0(n)<=5J+4. For every beta>0, let n_N be the least positive
  seed of parity word b c^N 00000, N>=1, b=11110, c=01111,
  and u_N=T^5(n_N). Both H_beta(n_N) and H_beta(u_N) are finite,
  H_beta(n_N)<=max(5-beta,(5-beta)*N,(5-beta)*(N+1)+1), and
  H_beta(u_N)>=5N-beta. Hence their difference is at least
  min(beta,5)*N-O_beta(1), while log2(u_N/n_N) is bounded.
  Consequently log2(n)+alpha*H_beta(n) has no uniform upper drift
  across all native B-blocks with finite values, for any alpha>0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:36:33Z
---

# theory/models_computation/L7958_restricted_periodic_pole_resets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7958_restricted_periodic_pole_resets/_proof|_proof]]: Proof of L7958, with its hypotheses, controls and exact limitations.

***

The [proof](_proof.md) bounds the infinite catalogue by exact parity
agreement. It does not replace that supremum with a finite search.

**Standing.** Author-recorded proof, tier 0; no independent or formal
verification is claimed. The zero-penalty case is an equivalence with
a survival question, not a supplied finite rank.

**How to verify.** The
[[research/record_depth_duality/evidence/_index|finite research evidence]]
constructs the native reset seeds for $N=1,2,3,4,5,8,12,24$,
checks the exit, and tests the inequalities against all 19530 periodic
words through six blocks. The proof covers every period.

## Roadmap

The local reset obstruction is proved. Its implication for the proposed
FAST route is explained in
[[research/record_depth_duality/fixed_blocks|the expanding-block analysis]].
A different global arithmetic charge would need its own proof.

---
name: theory/g0_cycles/L8665_literal_binary_transport
desc: "L8665: A finite Boolean machine retains the literal cyclic matching and its signed displacement charge."
id: L8665
statement: >-
  For a cyclic positive integer word e of length K with D=2^(sum e_i)-3^K>0,
  the unit rows 3x_i+1=2^e_i x_(i+1) determine a Boolean recurrence
  with sum(e_i)+K state bits: at column zero the current bit and carry
  of every phase are one, with older buffer bits zero; subsequently set
  q_i=b_i+h_i-t_i, b'_i=q_i modulo 2 and h'_i=(q_i+b'_i)/2, where
  t_i is the oldest bit of the length-e_i buffer at phase i+1, and
  shift each buffer to insert b'_i. This recurrence reproduces every
  binary digit of the unique rational unit cycle. Its initial state
  reaches zero if and only if that positive rational cycle is integral.
  Put S_i=sum_(j<i)e_j, W_i=3^(K-1-i)2^S_i, C=sum_i W_i and let
  tau_i read the next-phase buffer with its oldest bit in the units place.
  Then J=sum_i W_i(b_i+h_i-tau_i) satisfies
  2J(next)=J(state)-D b'_0 for every state, and J(initial)=(C-D)/2.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:01:44Z
updated: 2026-10-28T05:11:46Z
---

# theory/g0_cycles/L8665_literal_binary_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8665_literal_binary_transport/_proof|_proof]]: Local binary addition gives the unique digits, and cyclic weighted cancellation gives the charge identity.

***

The [proof](_proof.md) keeps the successor phase in every gate. It gives
an explicit detector and a signed invariant modulo divisors of D.

**Standing.** Author-recorded, tier 0. The construction does not prove
that the initial state avoids zero for all nontrivial unit words. Its
charge recognizes the same denominator obstruction as C/D.

## How to verify

Check the local addition equation and telescoping identity. The
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence]]
compares digits with rational composition, exhausts all states of three
small machines, and retains signed and changed-forcing controls in
their native equations.

## Roadmap

The construction and charge identity have no remaining gap. The
[[research/g0_cycles/shared_integer_values/literal_matching/binary|binary approach]]
still needs a source-specific nontermination inequality. A concrete
floor return defeats a monotone transition invariant; signed
initial-condition arguments are not ruled out by that example.

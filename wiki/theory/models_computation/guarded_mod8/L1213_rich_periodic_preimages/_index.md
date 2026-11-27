---
name: theory/models_computation/guarded_mod8/L1213_rich_periodic_preimages
desc: "Binary periods with a sufficiently large power of three in the denominator contain every fixed word."
tags: []
sources: []
id: L1213
statement: |
  Let E be a nonempty binary word and let R/(3^e d0) be a reduced
  fraction in (0,1), where e>=0 is an integer and d0>=1 is odd and
  coprime to 3. Put r0=ord_d0(2),
  taking r0=1 if d0=1, and v=1+v_3(r0). If 3^(e-v)>2^|E|, the purely
  periodic binary expansion of this fraction contains E cyclically.
  Consequently, for each binary word omega of length r>=1, put
  theta=value(omega)/(2^r-1) in [0,1]. There are a nonnegative integer c
  with c+theta>0 and an even a>=2 such that every fraction
  (c+theta)/3^(ak), k>=1, is in (0,1) and its pure binary period contains E.
  Multiplication by 3^(ak) recovers theta modulo integers, with the
  all-one expansion selected when theta=1. [digits: most significant first]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T19:40:00Z
updated: 2026-10-24T19:52:16Z
---

# theory/models_computation/guarded_mod8/L1213_rich_periodic_preimages

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1213_rich_periodic_preimages/_proof|_proof]]: A principal-unit coset gives a rational remainder mesh meeting every fixed binary cylinder.

***

The [proof](_proof.md) uses exact orders modulo powers of three and
the Chinese remainder theorem. It supplies repeated killing words in
earlier endpoint blocks when a later block is prescribed to be heavy.

## Standing and scope

Author-recorded, tier 0, with an elementary proof independent of the
natural comparison premises. It is a statement about finite rational
periods, not about the accepted support of a weighted automaton.

## How to verify

Check the order, the principal-unit subgroup, and the mesh bound in the
proof. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The finite tests use target words 0, 1, 010, 0011 and 0010011 and killing
word 01001101. They replay exact periods and carry loops; they do not
replace the universal argument.

## Roadmap

No gap remains in this arithmetic statement at author standing. The
[[research/models_computation/guarded_mod8_termination/chain_pumping|conditional chain construction]]
uses it to bound earlier weighted values. Compatible accepted entrance
and exit paths remain a separate open problem.

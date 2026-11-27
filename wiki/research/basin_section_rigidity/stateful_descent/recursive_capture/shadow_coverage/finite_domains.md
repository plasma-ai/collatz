---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/finite_domains
desc: "Exact replay domains, all-parameter reductions, completed orbit checks and diagnostic limitations."
tags: []
sources: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:20:10Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/finite_domains

***

The shared entry point is
`wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/main.py`.
It uses exact Python integers and Fractions, the repository's Checker,
and the held affine/unique-decoder helpers
`packet_interfaces/evidence/util/coupled_runs.py` and
`packet_interfaces/evidence/util/symbolic_decoder.py` relative to the
parent research folder. Their mathematical interfaces are the fixed-count
decoder L5843 and symbolic long-run compiler L5858.
No external services or unproved orbit oracle are used.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/main.py
```

The default runs every section, normally in a few minutes.
`--section` selects `productions`, `fixed_exit`, `residuals`,
`transfer`, `continuation`, `terminal`, or `diagnostics`;
a selected section reports only that scope. The shared parser accepts
`--quick`, but this entry point retains the full selected domain.
Runtime products go only to ignored `evidence/output/`.

## Literal captures and fixed-exit checks

The first-integer query for gamma_j=-1-3^j/2^(j+2) enumerates every
guarded branch until its binary denominator clears, for j=0,...,18,
without pruning. It checks absence of type A and of a type-B price
below 1. L5869's written count reduction proves the all-j result.

The p production is replayed on 400 CRT realizations with H=1,...,100
and t in {1,2,3,7}, plus q=1,t=2^h for even h=0,...,12.
Sixty delayed originals use H=1,...,20 and t in {1,2,3}.
The u production is replayed for H=2,...,64 and t in {1,2,5,16},
and on thirty delayed originals H=2,...,16,t in {1,4}.
The literal hybrid tests use H in {260,1000},t in {1,8,16}.
Every guard, smaller endpoint and common future is recomputed.
These finite tests support implementations of the written unbounded identities.

The calibration checks include UV(6)=5, U^3V(135)=213,
U^5V^2(1215)=2275, rejected cancellation loops 3->4->3 and 3->5->3,
and S^117(135135)=142961=S^3(84717) with 28 odd runs.
Native controls at physical 20,17 run literally until repetition;
an exhausted cap is a failure, never a basin assignment.

The exact retained inputs `assets/shadow_samples.json` are successful
head/tail certificates and bounded-probe outcomes for t=4,...,200:
the ou family at q=1 and the o family at q=1,5. They originate from
finite first-integer shadow discovery. Floating-point display ratios
are omitted. The checker reconstructs each integer original and
replays every successful inverse and meeting. There are 37 type-A
and 132 type-B ou certificates. A recorded direct-descent index j
is before its last step, so the literal descent uses j+1 exit steps.
Unresolved rows are probe outcomes, not certificates of nonexistence.

## All-r residual reduction and reset failure

For each 3<=D<=48 the residual compiler decides every r>=0 using
the finite symbolic reduction in
[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/reset_transfer|the deferred-tail argument]].
It compares 2240 direct queries with those symbolic families over
D=3,...,16 and r=0,...,159. The paying D list is
{3,4,5,7,8,10,11,14,16,28,29,31,35}. This does not classify all D.

The small spectrum test enumerates every word beginning with u of
binary cost at most 18, 87381 words. Its recursive first-integer
search preserves all distinct division counts. The word upppppppu
has spectrum {1,2,7,8}, defeating a bound of three on the first
surplus. This finite test does not force an eventual surplus.

`assets/reset_counterexample.json` holds the exact word B0 and its
affine triple; the checker reconstructs the word and computes its
complete spectrum {54,55,74,75,76,77}. The symbolic residual queries
for D=1,2,21,22,23,24 have no solution for any r. The direct compiler
for p o^H B0 has no eventual productive head at H>=259.
The separate extension test exhausts all three-letter-alphabet words
of each length 1,...,8, with unresolved counts 3^j. It checks only
the reset factorization, not every conceivable later capture.

## Completed-orbit and continuation diagnostics

For t<=512 the terminal check literally completes every needed endpoint
2^k-1, 2^k-3>=0 and 3*2^k-3, with k<=1536: 4606 distinct values.
A repeated nonterminal state or a 200000-step exhausted cap fails.
Using I=B-2A, the necessary fully consumed reset tests are
```text
target -1: m=2^k-1,       I(n)-3t=I(m)-k;
target -3: m=2^k-3,       I(n)-3t=I(m)-k;
one trit:  m=3*2^k-3,     I(n)-3t=I(m)-k-2.
```
Only nonnegative m<n are eligible. The only original in this domain
with no count match is t=2,n=61. Its next post-packet step 78->19
is already a literal descent. Count matches elsewhere are necessary
conditions, not constructed capture words.

The continuation query keeps the symbolic odd-run length H=h+1
for q=1,t=2^h, h in {7,9,11,15,19,23,27,31}. It computes at most
240 further binary bits by modular exponentiation and applies the
complete prescribed common--3 head compiler. No head is found within
that window for h=9 or h=19. At h=11 the suffix uoppoopuooop gives
the uniform 3/8 production. These are restricted-query results;
no absence beyond the queried bits or outside that companion is claimed.

The optional research mechanisms also have retained first tests.
The `diagnostics` section recomputes the joint even-state binary
tree at level 14, where its pruned discovery query reports 3168
unresolved nodes; 1745 have a reported nontrivial deficient return
and 1423 have none. These are diagnostic classifications by that
query, not a proof of complete uncovered basins. The all-length
finite-cover obstruction uses its written unpruned count argument.
The sampled exit excess b-3a/2 and the odd/even o-packet split are
recomputed from the retained literal certificates. Neither is an
outer rank or an exhaustive absence theorem.

Required witnesses and algorithms are retained with this owner.
Cached outputs and finite success banners do not prove the infinite
statements, independent verification, or universal capture.

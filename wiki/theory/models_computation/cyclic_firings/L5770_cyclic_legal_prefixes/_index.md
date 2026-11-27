---
name: theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes
desc: Legal firing prefixes are exactly a bounded balance region; excess nonnegative-state scripts form one explicit translated pocket.
tags: []
sources: []
id: L5770
statement: |
  Let r>=1, m>=1 and Q_i>=2 be integers with D=product(Q_i)-m^r>0,
  and (Lv)_i=Q_i v_i-m v_(i-1), with cyclic indices. From any
  nonnegative integer initial state s, let u be its stabilization
  odometer and f=s-Lu. The legal prefix count vectors are exactly
  {v integral: 0<=v<=u and Lv<=s}. Moreover {v integral: v>=0 and
  Lv<=s} is the disjoint union of that set and
  u+1+{h integral: h>=0 and Lh<=f+m1-Q}.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---

# theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes

[[theory/models_computation/cyclic_firings/_index|..]]

[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_proof|_proof]]: Positive firing potential, least action, the FIFO ideal criterion, and the omitted-pocket decomposition.

***

A firing at site \(i\) consumes \(Q_i\) chips and sends \(m\) to site
\(i+1\). The one-site case includes its own outgoing packet. All vector
inequalities are coordinatewise, and \(\mathbf1\) is the all-ones vector.

The [_proof.md](_proof.md) constructs the FIFO dependency graph and proves
the exact region. Merely leaving a nonnegative state does not imply
legality: the cap \(v\le u\) is essential. For \(Q=(4),m=3,s=(4)\),
the raw region has counts \(0,\ldots,4\), while only \(0,1\) are legal.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
warrant is asserted. The proof includes the specialized halting and
least-action arguments, without importing a general abelian-network theorem.

**Verification.** From the repository root run:

    uv run --no-sync python wiki/research/models_computation/firing_dependencies/evidence/main.py

The [[research/models_computation/firing_dependencies/evidence/_index|shared
finite evidence compares breadth-first legal prefixes with the formula]]
on the exact terminal, rational and positive-control fixtures. The proof,
rather than finite coverage, supplies the universal statement.

## Roadmap

The stated region and omitted pocket are proved at author standing.
[[research/models_computation/firing_dependencies/transfers|Counting and
reflection transfers fail to supply a cycle exclusion]]; no stronger
arithmetic conclusion is included.

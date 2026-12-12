---
name: theory/models_computation/relational_induction/L13792_binary_suffix_closure
desc: |
  Every nonconstant invariant coloring changes in both
  directions under a fixed three-bit extension on each
  sufficiently large interval from M to 2^110 M^(log_2 3).
tags: []
sources: []
id: L13792
statement: |
  Let T(2x)=x, T(2x+1)=3x+2, and let b on the positive
  integers take values in any totally ordered set with
  b(Tx)=b(x). Let M>=1 be an integer. If b(8u+3)<=b(u)
  for all odd u in [M,2^110 M^(log_2 3)], then b is
  constant on [1,M]. The same holds with the order
  reversed. Thus for the basin of 1, closure under this
  binary suffix on such intervals for unbounded M is
  equivalent to full convergence.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T10:18:48Z
updated: 2026-12-12T10:20:25Z
---

# theory/models_computation/relational_induction/L13792_binary_suffix_closure

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L13792_binary_suffix_closure/_proof|_proof]]: The suffix comparison controls an extra odd step.
A fixed pair of paths transfers that order to adjacent
integers after removing factors of three.

***

**Appending 011 to odd inputs tests full convergence. Only
one direction of the implication is needed. The test can
leave arbitrarily large gaps between the intervals.**

## Statement

Write $T(2x)=x$, $T(2x+1)=3x+2$ and $\theta=\log_2 3$.
Let $b$ be a function on the positive integers with values
in a totally ordered set and $b(Tx)=b(x)$. For each integer
$M\ge1$ put
$$
                  I_M=[M,2^{110}M^\theta].
$$
If $b(8u+3)\le b(u)$ for every odd $u\in I_M$, then $b$
is constant on $[1,M]$. The conclusion also holds with
the comparison reversed.

Consequently every nonconstant invariant has both a strict
increase and a strict decrease under $u\mapsto8u+3$ on odd
inputs in each $I_M$ for all sufficiently large $M$.

## Application

Let $G$ consist of the positive integers reaching 1.
Each of the following is equivalent to full convergence.

- For unbounded integers $M$, every odd $u\in I_M$ in $G$
  satisfies $8u+3\in G$.
- For unbounded integers $M$, every odd $u\in I_M$ with
  $8u+3\in G$ belongs to $G$.

In particular finitely many failures of either implication
would suffice. The theorem leaves open whether one can prove
either comparison for this particular set.

## What was on file and what is new

[[theory/models_computation/relational_induction/L8231_guarded_run_merger/_index|L8231]]
gives a merger for $n$ and $2n+1$ under an odd-run condition,
with an additional guard for a smaller input. The present
argument uses a one-sided comparison in the complementary
case and gives an interval of inputs sufficient to force
constancy below a prescribed bound.

**The search behind the comparison.** Searches of the ledger,
theory, research and library covered binary suffixes,
one-sided closure and mergers of adjacent runs. The
comparison is confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof is elementary.

## How to verify

Check the two paths from $256q+137$ and its extension, the
range of each odd comparison during the transfer, and the
choice of the power of two at multiples of three.

## Roadmap

- [x] Reduce constancy on an initial interval to one sign.
- [x] Allow either orientation and finite exceptions.
- [ ] Independent adversarial verification for tier 1.
- [ ] Establish the needed closure for the basin of 1.

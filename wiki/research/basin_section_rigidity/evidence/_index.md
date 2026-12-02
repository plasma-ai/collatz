---
name: research/basin_section_rigidity/evidence
desc: Reproducible finite section normalization, Boolean-model, control-basin, and pair-descent witnesses with no guessed basin labels.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-12-02T17:47:14Z
---

# research/basin_section_rigidity/evidence

[[research/basin_section_rigidity/_index|..]]

[[research/basin_section_rigidity/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/basin_section_rigidity/evidence/main.py

The driver uses exact integer arithmetic. It normalizes all 155 nonempty
joint section words through depth three; checks the explicit Boolean
model on indices 1 through 64; recomputes all twenty control witnesses
from complete finite trajectories; checks the four non-descending control
pairs, the discordant descending pair $(6,7)$, and the exact pair
certificates at 3 and 27; and tests the long-odd-run formulas through
horizon 20. A capped or oversized unresolved trajectory raises an error.
Required inputs are explicit in the driver, and no cached result is read.

For the
[[research/basin_section_rigidity/harmonic_criterion|page on the harmonic criterion]]
it checks, for every odd $n$ below $2^{16}$, that the odd run from $n$
ends at $m=3^r(n+1)/2^r-1$ and the odd run from $2n+1$ at $3m+2$; that
the odd parents of each even $m$ are the numbers $2^r(m+1)/3^r-1$;
the two bounds for the weight $W(m)$ for even $m$ below $2^{12}$; the
identities $T^3(4w+1)=T(w)$ and $T^2(8j+1)=6j+1$; that the label of the
target 13 satisfies $B(2n)=B(n)$ for every $n$ below $2^{16}$ and
$B(2n+1)=B(3n+2)$ except at $n=6$; and the number of its losses on
each block $[2^h,2^{h+1})$, $8\le h\le15$, with the sum of $1/n$ over
them, which lies between 0.07 and 0.10 in each block. These finite
sums do not prove the divergence, which is the proposition of the
page.

The [[research/basin_section_rigidity/_index|research sketch]] states what
each check decides. None proves infinite-dimensionality, global closure,
or universal descent. The separate
[[theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence/_index|guarded
descent evidence]] checks the return maps and valuation barrier instances.
The infinite statements rely on their written proofs. These are author
checks and confer no independent tier.

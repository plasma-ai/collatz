---
name: theory/g0_cycles/L2349_antiperiodic_repeated_row_packing
desc: "Complete signed closure and ordinary lattice packing force exponentially many variable columns in every repeated normalized sum."
tags: []
sources: []
id: L2349
statement: |
  Let a primitive nontrivial positive odd integer 3x+1 cycle have
  original length 2t, exponent total 2a and constant absolute half-height
  H>=1. Write its normalized half-word beta=gamma^k with gamma primitive,
  length n, exponent total b, and h letters greater than H. Assume k>=2.
  Let s count the columns of gamma whose reversal flags vary across the
  k actual copies, and let r be the total reversal count in beta.
  Then 0<s<=min(h,r,kh-r), log2(5s/4)>H+2/5, and s>2^H.
  If k>=3, also log2(s)>H+2/5. For every integer q>=1 with k>2^(q-1),
  s/gcd(s,q)>2^(q(H-1)+2/5). The logarithmic and q-window bounds
  also hold with h in place of s. In particular r>2^H and kh-r>2^H. The conclusion
  uses the same ordinary source, its full signed closure and original
  primitive rank; it uses neither a power-separation estimate nor a
  finite period cutoff. It is a necessary condition, not an exclusion
  of the unbounded repeated-sum branch.
status: proved
tier: 0
depends_on: ["L1069"]
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T11:57:28Z
---

# theory/g0_cycles/L2349_antiperiodic_repeated_row_packing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_proof|_proof]]: Odd-parity closure, all-copy and variable-column lattice packing, and a uniform reset argument with mandatory exponent costs.

***

**Significance.** Packing the actual ordinary rows against their complete
odd-parity difference return gives a uniform lower bound beyond the
height modulus. It leaves the number of high columns unbounded.

**Dependency roles.**
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069 supplies the half-coordinate transport and inverse reconstruction]].
The [proof](_proof.md) derives the signed closure, ordinary spacing and
mandatory-cost reset lemma directly. It does not consume the
power-separation or reversal-count premises used in the weaker finite
high-letter result.

**Standing.** Author-recorded, tier 0. The proof has not been independently
verified. Its changed-forcing analogue retains the factor $f$:
$\log_2(5fs/4)>H+2/5$ and
$fs/\gcd(s,q)>2^{q(H-1)+2/5}$.

For $H=40$ the integer bound is $s,h\ge1160651432670$.
The odd count $r$ is at least $1160651432671$.
Every normalized sum phase is above one; multiplying
$2^\alpha z'=3z+1<4z$ around $\gamma$ gives $b<2n$.
Since $b\ge n+hH$, this implies $n>hH$, hence
$n\ge46426057306801$ at that height.
Applying an existing height exclusion keeps that exclusion's own
source qualifications; the present theorem holds already for $H\ge1$.

**How to verify.** From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/main.py`. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/_index|The evidence contract]] distinguishes the written all-period arguments from finite controls and complete finite seed closures.

## Roadmap

The stated restriction is established at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/_index|The repeated-row sketch]] must still exclude
the surviving arbitrarily large counts, while the primitive-sum
conductor gap has no second ordinary row to pack.

---
name: theory/g2_divergence/L11806_paired_ternary_zero_boundary
title: Paired-prefix ternary-zero boundary
desc: An exact finite boundary certificate excludes originally smaller inverse words of every
  length whose ternary source condition contains zero, for all paired prefixes of one through
  four blocks.
tags: []
sources: []
id: L11806
statement: Let T(x)=(3x+1)/2 for odd positive x and x/2 for even x. For a binary word w let
  L=|w|, A=O(w), and c(w)=sum_{i:w_i=1} 2^i 3^{#{k>i:w_k=1}}. Fix u in {1101110,1110110}^K with
  1<=K<=4, put t=7K, O=5K, C=c(u), and j=max(A-O,0). If b=(2^(L-t) C-c(w))/3^A belongs to Z[1/2],
  then for every positive integer n with literal prefix u and n=0 mod 3^j, the inverse value
  m=(2^L T^t(n)-c(w))/3^A is not in the integer interval 0<m<n. The condition on b means precisely
  that the ternary inverse-source restriction contains zero. There is no bound on L or A. No
  assertion is made for K>4 or for a ternary class not containing zero.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T07:10:42Z'
updated: 2026-10-29T07:12:14Z
---

# Paired-prefix ternary-zero boundary

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11806_paired_ternary_zero_boundary/_proof|_proof]]: A finite dyadic boundary calculation reduces every later inverse word to the positive 1,2 cycle.

[[theory/g2_divergence/L11806_paired_ternary_zero_boundary/evidence/_index|evidence/]]: Exhaustive finite boundary certificates for all 30 paired source prefixes.

***

The result separates a finite cover of a fixed source domain from selection
for one nonzero ordinary original. The inverse length is unrestricted; the
source-prefix family consists of exactly 30 words.

**Standing.** Proved, author-recorded (tier 0). The proof uses the exhaustive
finite boundary calculation in the local evidence and an argument covering
all subsequent inverse steps. No independent review or Lean warrant is claimed.

The [[theory/g2_divergence/L11806_paired_ternary_zero_boundary/_proof|proof gives the finite reduction and its all-length continuation]].
Run the local `evidence/main.py` from the repository root with
`uv run --no-sync python`; its evidence page specifies the complete command.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter supplies the larger positive-orbit setting]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/_index|source-conditioned joining sketch explains why this fixed-domain obstruction leaves ordinary acquisition open]].

## Roadmap

The stated fixed-domain result is closed. Extending the boundary invariant to
arbitrary paired length is open and would still not prove acquisition or
arbitrary-H2 coverage.

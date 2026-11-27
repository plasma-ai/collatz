---
name: theory/g0_cycles/L2794_exact_branch_drift
desc: "The exact odd branch drift retains the whole conductor and tests every nonnegative conductor multiple, not only zero drift."
tags: []
sources: []
id: L2794
statement: |
  Let m>=3 and d be odd integers, and f be a positive exponent word
  with counts (K,A). Put D=2^A-m^K, L=2^(A+1), C=d C_f, where
  C_f=sum_j m^(K-1-j)2^S_j. Let r be the representative in [1,L) of
  (2^A-C)(m^K)^(-1) modulo L, y=(m^K r+C)/2^A, and J=(y-r)/2.
  Then r,y are odd integers. Exactly the positive odd integer inputs
  with word f are r+L t, t>=0; their returns are y+2m^K t. Their
  intermediate values are integers with exact displayed valuations,
  but positivity of all intermediates is not asserted for arbitrary d.
  One has D r=C-L J and gcd(|D|,C)=gcd(|D|,J). A positive integer
  fixed input exists on this branch exactly when J=D t for an integer
  t>=0; its entire fixed orbit is then positive. Every cyclic word has
  a rotation satisfying S_j>=ceil(Aj/K), so restricting fixed-word
  search to this upper section loses no periodic orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:49:13Z
---

# theory/g0_cycles/L2794_exact_branch_drift

[[theory/g0_cycles/_index|..]]

***

## Proof

Closed affine composition on a branch is (m^K x+C)/2^A. Its endpoint
is odd exactly when m^K x+C=2^A modulo 2^(A+1), which gives the stated
unique residue. The carry C_f is odd, so r is odd. This congruence
also forces every intermediate valuation, not only final integrality.
Indeed C_f=m^(K-1)+2^f_0 C_tail. Reduction modulo 2^f_0 first forces
m x+d divisible by 2^f_0. After this division, the remaining congruence
is precisely the endpoint-odd congruence for the tail. It forces the
new input odd; induction establishes every edge. Conversely a literal
word has that congruence by composition. Hence the positive inputs are
exactly r+L t for t>=0, with the stated return.

Since r and y are odd, J is integral. The return equation immediately
gives D r=C-LJ. D is odd, so L is a unit modulo |D|, and the full gcd
identity follows, including every prime power. Subtracting the input
from its return at r+L t gives 2(J-D t). This vanishes exactly as
stated. At a positive fixed input C/D>0. Since every rotated C_f is
positive, all fixed phases d C_(rotation)/D have the same positive sign.

For the rotation assertion, minimize K S_j-Aj on one cyclic traversal
and reanchor there. Every subsequent prefix height relative to that
minimum is nonnegative. Thus S_j>=Aj/K and, because S_j is integral,
S_j>=ceil(Aj/K). This uses no coprimality or even-even condition.

## What the arithmetic criterion does not prove

It is insufficient to test J=0. In the forcing-295 cell (6,10), the
fixed branch with word (2,2,1,3,1,1) has r=519, J=D=295 and input
2567=r+2^11. Other branches have J=2D and 3D. The
[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|exact drift evidence retains and rechecks all these fixed inputs]].

Nor does a sign change imply a zero. In the unit (17,27) upper section,
ordered residues 589 and 733 have J=2 and J=-7. The actual unit trajectory
at the least residue 257 returns to 263, so uniformly downward drift
also fails. These are positive integer finite trajectories, not cycles.

**Standing.** Author-recorded proof, tier 0. The formula is a reformulation
of full fixed-point arithmetic. It preserves the 3x-1 and 5x+1 cycles
and supplies no uniform exclusion of ordinary unit cycles.

## Roadmap

The remaining input is a theorem about the nonnegative multiples J=D t,
or a lower-rank target constructed from a hypothetical least fixed source.
[[research/g0_cycles/nonaffine_words/residue_transducer/graph_failures|Order, contraction and one-lap repairs have explicit failures]];
none eliminates this arithmetic obligation.

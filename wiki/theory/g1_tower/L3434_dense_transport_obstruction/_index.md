---
name: theory/g1_tower/L3434_dense_transport_obstruction
desc: |
  Exact ternary and dyadic resonance laws bound every finitely transported
  affine Padé margin on depth-bit tapes with small support-gap ratios.
tags: []
sources: []
id: L3434
statement: |
  Let b_0=0, b_j in {0,1}, B_j=sum_(i=1..j)b_i, and
  f_b=sum_(j>=0) (2^(2j^2+8j)/3^(2j^2+7j))(2/3)^B_j in Q_2.
  For any consecutive support elements p<p', put k=B_p and transport
  any primitive Gaussian [m-1/n] affine pair, m>=n+1, n>=1,
  through the exact rational affine change retaining the bits through p.
  Clear the least denominator and remove all common integer content,
  obtaining (A,B). Set alpha=log_2(3), T_j^0=2j^2+8j and U_j^0=2j^2+7j.
  Then B f_b-A is nonzero and its margin satisfies
  v2(B f_b-A)-log_2(max(|A|,|B|))
  <=T_(p')^0-alpha U_(p-1)^0-(alpha-1)k+alpha+2.
  If the support is infinite and eventually p'/p<=c for some
  c<sqrt(alpha), these margins tend uniformly to minus infinity as
  p tends to infinity, regardless of m,n. The entire transported family
  has bounded margin and cannot supply a cofinal unbounded-gain family.
status: proved
tier: 0
depends_on: [L3433]
created: 2026-10-26T16:50:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3434_dense_transport_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3434_dense_transport_obstruction/_proof|_proof]]: Two exact resonance calculations give a uniform bound for the entire
finite-prefix transport family on sufficiently dense bit supports.

***

**Standing.** Author-recorded proof, tier 0. This is an obstruction to
one specified approximation family. It neither establishes rationality
of a bank nor excludes other Padé pairs, nonlinear polynomial families,
or short vectors in the full permutation-product lattice.

The proof uses the variable Gaussian identity and exact finite-change
transport derived in
[[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_proof|L3433]].
It treats both resonance cases that a comparison of unequal valuations
leaves undecided. If t=m-n and p=t, the least clearing exponent is
exactly k-1. If the affine error E equals T_(p')^0, the error gains
exactly 1+(n mod 2) bits over E+k.

Alternating bits satisfy the hypothesis, since p'=p+2. The conclusion
permits positive margins at finitely many orders; for example the
transported pair (1633235,1577939) has error valuation 39 and maximum
bit length 21. Its margin 18 does not give a cofinal family.

No support-gap bound for the determinant-defined binary tape is assumed
from a finite prefix. This theorem therefore does not settle that tape.
The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|short-coset route]]
retains its distinct adapted-determinant calculation and the remaining
arithmetic gap for arbitrary H1 tapes. L527 is open.

**How to verify.** The proof is symbolic and has no finite-computation
premise. The linked route's evidence entry point also rebuilds the
ternary resonance and both parities of the dyadic resonance exactly.

**Controls and integrality.** This is a height obstruction, not an
integer-bank exclusion. It makes no claim against the actual constant-bank
cycles of 3x+1, 3x-1 or 5x+1. Every approximation refers to the same
infinite f_b=-243 rho_b; no finite realizer replaces the original bank.
The fixture Delta(s)=9(s-7)/4096 is unchanged.

## Roadmap

The stated resonance laws and finitely transported affine Padé margin bound are closed at author standing (tier 0; no independent review or Lean formalization). Developing adapted-determinant or nonlinear approximations for dense-support and arbitrary H1 tapes in [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|the short-coset route]] remains open.

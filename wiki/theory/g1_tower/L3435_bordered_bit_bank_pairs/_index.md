---
name: theory/g1_tower/L3435_bordered_bit_bank_pairs
desc: |
  Binary-depth Hankel borders give exact primitive error and denominator
  valuations, a joint-content bound, and a quantitative window cutoff.
tags: []
sources: []
id: L3435
statement: |
  Let b_0=0, b_j in {0,1}, B_j=sum_(i=1..j)b_i,
  T_j=2j^2+8j+B_j, U_j=2j^2+7j+B_j and c_j=2^T_j/3^U_j.
  Put f_b=sum_(j>=0)c_j in Q_2 and sigma_j=sum_(k<j)c_k.
  For s>=1,n>=1,m=s+n, let H_(s,n)=det(c_(s+i+j))_(i,j<n),
  a_(s,n)=nT_(s+n-1), e_(s,n)=sum_(i<n)U_(s+2i), and
  D_(s,n)=3^e_(s,n) H_(s,n)/2^a_(s,n).
  Form the two (n+1)-square borders with first n rows c_(s+i+j),
  j=0,...,n, and last row respectively sigma_(s+j) or 1; call
  their determinants A and B. Then
  (I_A,I_B)=3^(e_(s+1,n)+U_(s-1))(A,B)/2^a_(s,n)
  consists of odd integers, with I_A prime to 3. If
  C=gcd(I_A,I_B) and (a,b)=(I_A/C,I_B/C), then
  C divides gcd(D_(s,n),D_(s+1,n))^2,
  v3(b)=U_(s-1), and v2(b f_b-a)=(n+1)T_m-nT_(m-1).
  In particular b f_b-a is nonzero. For m>=9n+5 its margin
  v2(b f_b-a)-log_2(max(|a|,|b|)) is strictly negative.
  For m>=10n+5 that margin is less than -(198n^2+129n)/12.
status: proved
tier: 0
lean: Collatz.L3435.claim
depends_on: []
created: 2026-10-26T17:20:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/g1_tower/L3435_bordered_bit_bank_pairs

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3435_bordered_bit_bank_pairs/_proof|_proof]]: Condensation and polynomial cross identities control both bordered
evaluations before primitive normalization and the infinite dyadic tail.

***

**Standing.** Author-recorded proof, tier 0. The
[[theory/g1_tower/L3435_bordered_bit_bank_pairs/_proof|proof]] derives
the unbordered and bordered condensation identities, the adjacent-pair
cross determinants, and the exact normalization before bounding content.
It uses no finite-computation premise. The declaration named in the
`lean:` field, `Collatz.L3435.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0).

These are the actual [m-1/n] Padé pairs for the binary-depth bank. The
content shared by all coefficient cofactors divides C; evaluation can
introduce an additional factor. The square of the adjacent normalized
Hankel gcd bounds their combined content. This is neither a bound on
successive minima nor a residue-class covering theorem.

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|short-coset route]]
uses the quantitative cutoff to certify finite-order window maxima and
retains separate coefficient and evaluated content measurements. The
remaining cofinal height gain and the arbitrary-H1 arithmetic exclusion
are open. A cutoff at large m does not exclude useful pairs of increasing
n with m comparable to n.

**Controls and integrality.** The bank is the single dyadic value
f_b=-243 rho_b for d_j=4j+5+b_j,g_j=1. No finite realizer replaces rho_b.
The symbolic border identities hold for more general coefficient
sequences; their validity alone cannot exclude the actual constant-bank
cycles of 3x+1, 3x-1 or 5x+1. The binary convex normalization and the
comparison between powers of 2 and 3 are explicit hypotheses. No
integer-bank exclusion is claimed, and Delta(s)=9(s-7)/4096 is unchanged.

## Roadmap

The stated bordered-pair proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|short-coset route]]
keeps the cofinal height gain and the arbitrary-H1 arithmetic exclusion
open; the cutoff here does not decide pairs with m comparable to n.

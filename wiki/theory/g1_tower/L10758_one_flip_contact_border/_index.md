---
name: theory/g1_tower/L10758_one_flip_contact_border
desc: A central character-sign flip gives a full dyadic border image and a lower bound for the first contact grade.
tags: []
sources: []
id: L10758
statement: |
  Let r>=4, T=2^r-1, c=(T-1)/2, and alpha generate F_(2^r)^*.
  Let epsilon_j=(-1)^(Tr(alpha^j)+1_(j=c)), 0<=j<T, and G=sum epsilon_j X^j.
  For n=c+1+b<T with b>=r+1 let K be the integer Q-coefficient kernel
  of QG-R=0 mod X^T, deg Q<=n, deg R<n. Set ell(Q)=sum_(j=1..n)q_j epsilon_(T-j)
  and psi(Q)=(q_0,(q_0+ell(Q))/2). The contact matrix has rank T-n,
  rank K=2b+2, and psi(K tensor Z_2)=Z_2^2. The least nonzero rational
  contact grade max(deg Q,deg R+1) is at least c-r. For any two integer
  contact pairs their cross is even and its X^T coefficient is minus twice
  their psi determinant. If that determinant is odd, the complete primitive
  residual cross has odd constant and is nonzero at every nonzero rational
  clock of positive two-adic valuation.
status: proved
tier: 0
lean: Collatz.L10758.claim
depends_on: []
created: 2026-10-29T00:20:00Z
updated: 2026-11-23T16:45:28Z
---

# theory/g1_tower/L10758_one_flip_contact_border

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10758_one_flip_contact_border/_proof|_proof]]: Trace-pairing arguments prove both bordered row rank and the excluded low-grade columns.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
all stated ranks, the grade bound and the primitive cross certificate.
This is a full-kernel result; it gives no size bound for vectors in two
specified residue classes and does not prove source irrationality or L527.
The declaration named in the `lean:` field, `Collatz.L10758.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded.

**Context.** [[theory/g1_tower/L10757_walsh_cofactor_content/_index|The complete Walsh calculation explains the loss of large guaranteed dyadic content after a sign flip]].
The present border argument does not infer a lower bound on optimal
primitive heights from that loss. It uses the complete integer kernel.

**How to verify.** Read the proof and run the finite author checks at
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence/main.py`
from the repository root. The checks do not confer independent standing.

## Roadmap

The stated algebra is closed at author scope. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/_index|short-space construction retains the unresolved joint size and actual-root problem]].

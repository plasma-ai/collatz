---
name: theory/g1_tower/L3475_complete_plateau_contacts
desc: Summing complete square-root plateaus gives an all-order nonvanishing contact class and a positive cubic volume margin, with its class price open.
tags: []
sources: []
id: L3475
statement: |
  Let f_b=floor(sqrt(b)), S_b=sum_(i<b)f_i,
       h_b=2^(36S_b+15f_b+4b)(3^(14f_b+2)-2^(21f_b+3))
            /3^(29S_b+29f_b+3b+2), and g_k=sum_(b=k^2)^((k+1)^2-1)h_b.
       Put a(k)=24k^3-14k^2+9k, b(k)=(116k^3+279k^2+181k+12)/6.
       Then v2(g_k)=a(k), v3(g_k)=-b(k), and the complete sums of g
       and h at one agree over both the reals and Q_2. At m=4n set
       c_(2r)=2(a(m)-a(m-r))-15r,
       c_(2r+1)=c_(2r)+a(m-r)-a(m-r-1), W_j=2^c_j3^b(m-1-j).
       The saturated integer kernel Lambda_n of the n contact rows
       sum_j W_jg_(m+r-j)u_j=0 has rank n+1 and an odd-last class.
       For Q_j=W_ju_j and P=(QG)_<m, the full norm is at most
       4 sum_j W_j|u_j|, and if nu=v2(u_(2n)) is in {0,...,14},
       the exact error is 2424n^3-322n^2+30n+nu.
       With M_n=covol_2(diag(W)Lambda_n)^(1/(n+1)),
       E_n-log2(M_n)>=[1854-(6641/6)log2(3)]n^3-O(n^2).
       No cofinal bound for a representative of this class is asserted.
       [map: shortcut T]
status: proved
tier: 0
depends_on: [L3474]
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:31:09Z
---

# theory/g1_tower/L3475_complete_plateau_contacts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3475_complete_plateau_contacts/_local_filter|_local_filter]]: The exact primitive geometric plateau filter has a negative cubic precision surplus; retained finite vectors are shifts of that same family.

[[theory/g1_tower/L3475_complete_plateau_contacts/_proof|_proof]]: Exact complete source clocks, disjoint parity pivots and primitive-minor volume bounds give guarded cubic contact precision.

[[theory/g1_tower/L3475_complete_plateau_contacts/evidence/_index|evidence/]]: Exact complete source sums, volume identities, guarded contact vectors and retained geometric-filter witnesses.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3475_complete_plateau_contacts/_proof|written proof]] establishes the stated all-order result.
The [[theory/g1_tower/L3475_complete_plateau_contacts/evidence/_index|exact executable evidence]] checks the finite
instances and formulas stated there. It is not independent verification.

**Significance.** Whole-plateau summation preserves every source term and the original bank. It supplies a class beyond the affine binary template, even though uncompressed plateau interiors have rank one.

**Remaining gap.** The cubic margin is a volume margin. A short member of the guarded class and a supplier for arbitrary H1 both remain open.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3475_complete_plateau_contacts/evidence/main.py`.

## Roadmap

The statement is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/paid_class_geometry|paid-class research argument]] keeps the
conditional consumer, its missing price, and arbitrary-H1 selection separate.

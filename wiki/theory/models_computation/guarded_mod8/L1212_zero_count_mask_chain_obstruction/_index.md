---
name: theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction
desc: "Arbitrarily long guarded chains defeat every finite upper rank above a fixed zero-count mask."
tags: []
sources: []
id: L1212
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n, and put
  Omega_H={n>=H: 3 does not divide n and T^i(n) is not 7 modulo 8
  for 0<=i<=4}. For a finite binary word w let z(w) be its zero-bit
  count and Z_int(w) the sum of 2^r over zero runs between consecutive
  ones, including runs of length zero. Fix m>=1 and nonnegative
  integers c_b,d_b for b modulo m, with some d_b>0, and set
  Y(w)=c_[z(w) mod m]+d_[z(w) mod m] Z_int(w).
  There is an even a>=2 such that for every L>=1 and H>=1 there is
  an odd positive integer t divisible by 3 with endpoints
  n_j=3^(aj)*2^(9+(3a/2)(L-j))*t-5, 0<=j<=L, all intermediate
  shortcut steps in Omega_H, parity (110)^(a/2) between consecutive
  endpoints, and Y(bin n_0)<...<Y(bin n_L). Consequently no function
  U with finite image in a totally ordered set makes (U(n),Y(bin n))
  lexicographically weakly decreasing on every T step inside Omega_H.
  No automaticity assumption on U is required. [numerals: finite canonical binary]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T19:40:00Z
updated: 2026-10-24T19:52:16Z
---

# theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction/_proof|_proof]]: Triangular carry loops, exact digit-residue steering and increasing guarded endpoint values.

***

The [proof](_proof.md) constructs simultaneous carry loops whose
long zero blocks affect only a chosen endpoint and later endpoints.
Finite loops at carry zero independently set all zero-count residues.
Their spanning property follows from an elementary valuation proof of
linear independence of odd-multiple binary digit sums modulo every prime.

## Standing and scope

Author-recorded, tier 0. The proof is independent of L1205 and L1207
and of the conditional distribution estimates used in the upper-minimum
route. A finite-range upper value must strictly drop across each segment
on which the lower value increases. An arbitrarily long such chain is
therefore impossible for a weak lexicographic pair.

The family contains the six-state value that is 1 when the zero count
is even and Z_int when it is odd, and the nine-state value
1+1_[z=1 modulo 3] Z_int. Their bounded surviving components and killed
heavy middle components are described in
[[research/models_computation/guarded_mod8_termination/accepted_support|the support examples]].
The theorem does not classify arbitrary cyclic local support groups,
noncommutative support monoids, unbounded upper values, or surviving
components with unbounded products.

## How to verify

Read the carry reset, the digit-sum independence proof, the residue
steering, and the bounds at every chain point. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The evidence reconstructs six-state and nine-state chains for L=1,2,3,4,
checks their complete guarded orbits, and compares natural matrix values
for L<=3. It also checks exact residue spans through L=20. These are
finite tests; the written proof establishes all L and H.

## Roadmap

The stated mask family is excluded at author standing. The
[[research/models_computation/guarded_mod8_termination/chain_pumping|general chain construction]]
has compatible earlier-value bounds but an open eventual-support premise.
This obstruction does not prove or refute Conjecture 4.13.

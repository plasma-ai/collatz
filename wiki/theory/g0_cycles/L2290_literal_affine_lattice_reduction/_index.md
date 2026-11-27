---
name: theory/g0_cycles/L2290_literal_affine_lattice_reduction
desc: "An exact partial integer map encodes a conditional rational counterexample to every zero-sum two-prime certificate."
tags: []
sources: []
id: L2290
statement: "Let delta>=2, M=2^delta-1, gcd(d,6M)=1 and 1<d<=strip23(M). Define a partial map on positive integers z by retaining G(z)=(3z+d*S_r)/2^(delta*r+1) exactly when integral for some integer r>=0, where S_r=(2^(delta*r)-1)/M. The retained r is unique. The substitution n=2Mz-d conjugates G to the literal odd map n -> (3n+d)/2^v2(3n+d) restricted to n=-d modulo M. The r=0 branch is precisely even z and equals 3z/2; each retained r>=1 branch has odd z and G(z)<z. A positive cycle with gcd(z,d)=1 gives a nonintegral positive rational 3x+1 cycle x=n/d with min x>1 on which every nonzero zero-sum integer combination has two-prime norm at least strip23(M)/d>=1."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T22:19:00Z
---

# theory/g0_cycles/L2290_literal_affine_lattice_reduction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2290_literal_affine_lattice_reduction/_proof|_proof]]: An exact partial integer map encodes a conditional rational counterexample to every zero-sum two-prime certificate.

***

This is a conditional reduction proved by elementary arithmetic in
[_proof.md](_proof.md), at author-recorded tier 0. No cycle satisfying
its antecedent has been produced, and no all-period obstruction has
been proved. The strict odd-branch decrease alone does not control
intervening even runs, which multiply by 3/2.

[[theory/g0_cycles/L2289_global_lowbit_selector/_index|The rational selector]]
is already refuted by sparse cycles; the consequence here would refute
even its enlargement to all zero-sum integer coefficient vectors.
It would not refute the positive integer Collatz conjecture. The reason
is explicit: the constructed ordinary integer map has offset d>1, and
the corresponding 3x+1 orbit has reduced denominator d.

## How to verify

Read the proof, which supplies the uniform reduction. The bounded first
test described in [[research/g0_cycles/dyadic_hole_lifting/affine_lattice|the arithmetic continuation]]
checks delta=3,5,7, all admissible d<=31 and starting numerators n<=200000.
It found no cycle in those 20 parameter cases. This finite test proves no
uniform absence. Run it as part of
`uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/evidence/main.py`
from the repository root. Every branch is a literal integer branch; a
failed exponent class exits. No independent verification is claimed.

## Roadmap

The conjugacy and conditional consequence are complete. The open
arithmetic task is to produce a retained positive cycle with gcd(z,d)=1,
or prove a denominator obstruction that excludes all the stated parameters.
Every rational cycle with d>1 on which all zero-sum two-prime
certificates fail, at any coefficient height, lies in the slightly
larger family described by the gcd criterion on
[[research/g0_cycles/dyadic_hole_lifting/affine_lattice|the affine-lattice page]].

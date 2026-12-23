---
name: theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence
desc: |
  Check the inverse and counting constants, six lifted cuts
  per suffix, a stopped class at eleven extra trits and the
  two period examples at order four.
tags: []
sources: []
created: 2026-12-22T23:19:08Z
updated: 2026-12-22T23:22:16Z
---

# theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence

[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|..]]

[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use integers and exact fractions. No data files are needed.

For the [[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_proof|inverse estimates and arrival counts]],
check the contraction factor, the split after $5D$, the bounds
in (7), the sum in (9) and its cost after stopping. Check the
slope gap for $s=192k$, the fourth power bound on $\theta$ by
squaring $4\sqrt3<7$, the two losses at $k=20$ and the ratio
for the late targets. The sum of the two bounds at 20 is below
$71/10^6$.

For each nonempty suffix of length at most five, use the affine
word numerator to fix the binary class including the odd endpoint.
Combine it with $n\equiv1\pmod{3^{32}}$ and take the first
representative in $[N,2N)$. Check its parities, distinctness,
second visitor and the size and reduced denominator in (4).

For each such start, follow six paths given by (8) at $t=32$.
Use $j=1,3,5,7,9$ with $(A,\delta)=(1,0)$ and $j=91$ with
$(A,\delta)=(5,2)$. In the latter case the extra gaps total 55,
so the lifted site is $2^{57}(n-1)/3^{32}+91$. Compare the
actual gaps with those from $j$, check the site at the cut in
(7) and follow the remaining $R$ odd returns to $y$, checking
the duration $k+\delta$.

From the cut for 91, consecutive odd inversions first drop the
coefficient to at most $4/3$ at length 11. Test the divisions
for all $3^{11}$ residues of $z=(n-1)/3^{32}$. Each odd
inversion multiplies the shifted coordinate $x+1$ by $2/3$,
so the expected condition is
$2^{57}z+92\equiv0\pmod{3^{11}}$.

For (2) check the phase restriction on the two blocks. At
$q=4$ use the cyclic word $0000100110101111$. Verify that the
16 cyclic four-bit words are distinct, the two counts of ones
agree, the repeated block gives period 20 and the other word
has 221 distinct factors of length 100.

Quick mode uses the six suffixes of lengths one and two instead
of all 62 and omits the enumeration of ternary residues. Neither
run tests the exclusion of every other visitor, the lower bound
on the number of starts or the asymptotic period costs.

---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/image_localization
desc: Odd localization of the saturated coefficient image repairs failed raw minima, while the first source-disagreement bit must still be charged.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:12:32Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/image_localization

***

At a normal cut choose a saturated integral basis $u,v$ of the
two-dimensional polynomial kernel. Let $I=(\pi u,\pi v)$.
Divide all four image entries by their maximal common power $2^s$,
obtaining $I'$. Assume one slope is odd and put that column first:
$z_1=(a_1,b_1)$. Write $k=v_2(\det I')$ and
$\rho_I=-b_1/a_1\bmod2^k$.
For $\mathbb Z_{(2)}$, the rationals with odd denominator,

$$I'\mathbb Z_{(2)}^2\cap\mathbb Z^2
=\{(a,b)\in\mathbb Z^2:a\rho_I+b\equiv0\pmod{2^k}\}.$$

For the forward inclusion use determinants with $z_1$.
Conversely the source congruence makes $\det(z_1,z)$ divisible
by $2^k$. The identity
$a_1\det(z,z_2)=a\det(z_1,z_2)-a_2\det(z_1,z)$
gives the same divisibility for the other Cramer numerator.
Dividing by $\det I'$ therefore leaves odd denominators.

For primitive $z$ in this class the coefficient lift is
$(\alpha u+\beta v)/2^s$, where $\alpha,\beta$ have odd denominators.
Its least clearing denominator $L$ has two-part at most $2^s$,
but its odd part may be large. The full image is $Lz$ and its gcd
is exactly $L$. Its paid cost is $h_n(z)$, by
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|the unique-lift norm identity]].

The image residue need not be the actual source residue through $k$
bits. Coefficients through $N$ certify the source through
$J=N+E_N+1$ bits. Compare the residues only to certified precision.
If their first disagreement is at bit $b<k$, then every odd-slope
pair in the image class has exact actual-source valuation $b$.
This follows by writing
$a\rho+b'=(a\rho_I+b')+a(\rho-\rho_I)$.
The first summand is divisible by $2^k$ and the second has valuation
$b$. Nominal determinant precision cannot replace this comparison.

The finite tests use exact weighted-l1 first and independent second
minima. Raw polynomial lattices are separately saturated by a Bezout
functional and checked by the gcd of all rank-two minors.
The raw guaranteed second-minimum gain floors at $N=200,400$ for
the binary-digit ramp are7 and-47; at burst $N=200$ the floor is-286.
Those negative samples do not bound all primitive directions.

After odd-image localization the binary-digit independent paired
gain floors are55/54 at $N=200$ and100/100 at $N=400$.
At the latter cut $s=1$, intrinsic precision is422, but the first
source disagreement gives exact usable precision419.
Burst $N=200$ gives independent gain floors119/119 and negative
roots, with 731-bit lift contents.
At actual seed63728127, order152, the first pair is the exact
integer root and the independent replacement has gain floor22.

These are complete minima in the stated localized image class.
They are not minima over all possible two-primary content or source
valuation classes. The [joint source comparison](_index.md) instead
uses the entire certified source-frontier class. Its finite gains
still do not prove the required cofinal H1 inequality.

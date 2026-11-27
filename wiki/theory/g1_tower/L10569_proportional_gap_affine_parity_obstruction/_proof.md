---
name: theory/g1_tower/L10569_proportional_gap_affine_parity_obstruction/_proof
desc: Exact binary row certificates exclude the odd class in one actual polynomial kernel; retained grouped tuples provide paid finite repairs.
tags: []
sources: []
created: 2026-10-29T11:25:45Z
updated: 2026-10-29T11:25:45Z
---

# theory/g1_tower/L10569_proportional_gap_affine_parity_obstruction/_proof

## The actual coefficient matrix

Use the safe sources, projection and character of L10567 at $h=12$,
$m=43$, $D=2$. In the direct deformation of L10563, write the normalized
source as $P_\delta(u)$. Rephase a multiplier by
$U_\delta(u)=t^{e_\delta}W_\delta(u)$, with integral power-basis
coefficients for $W$. The five polynomial identities are

$$\sum_{\delta=-2}^{3}\Gamma(t^{e_\delta}W_\delta P_\delta)=0.$$

There are $120(d+1)$ coefficient variables at degree $d$. For each
nonzero rational equation row, divide by its least dyadic valuation.
The entries then lie in $\mathbb Z_{(2)}$, with at least one unit, and
reduction modulo two is a necessary equation for every integer solution.
An entry contributes one precisely when it attains the row's least
valuation. This constructs the binary system directly from the source
coefficients; it does not infer parity from an unnormalized rational row.

The parity functional is the sum of the outer-window coefficients in
coordinates $0,1,4,7$, over all powers of $u$, since evaluation is at
$u=1$. The file `u_obstructions.json` in the owning evidence assets
retains each certificate as a list of triples: equation number,
polynomial exponent, and the row's least dyadic valuation. The checker
rebuilds the exact source polynomials, reconstructs those normalized
rows, and checks their XOR against the entire parity functional.

## Degree 39 obstruction

For each of $a=3,5$ and $d=39$ there are exactly 4800 variables and
4640 nonzero rational equation rows. Thus the rational kernel has
dimension at least 160. Its integral kernel has the same rank, since
every rational solution can be cleared to an integer solution.

For each multiplier, the 119 retained normalized rows sum modulo two
to the prescribed odd character. Every integer kernel vector therefore
has even character. This is a counterexample in the actual source
family to the inference that a large homogeneous kernel supplies the
specified nonzero-value class. It does not refute a construction at
higher degree or other orders.

The binary matrix ranks at $d=39$ are 727 for $a=3$ and 729 for $a=5$.
At $d=40$ they are 732 and 734, and the character is no longer in the
binary row span. This last assertion is only necessary modular
feasibility. It supplies no integral solution of the full rational
coefficient equations.

## Degree four in the grouped coordinate

Let $x_0=2^{13}/a^{10}$ and use L10562's grouped source polynomials.
The rephased coefficient matrix at $h=12,a=3,d=4$ has 465 independent
rows and 600 columns. A nonzero rank-465 minor modulo $1000000007$
certifies that rational rank. The retained integer basis $B$ has 135
rows, all annihilated by the exact matrix.

Four retained selections of 135 columns give maximal minors of $B$
whose absolute determinants have gcd one. Therefore the row lattice
of $B$ is primitive in $\mathbb Z^{600}$. This follows from the Smith
invariant interpretation of the gcd of maximal minors, or equivalently
from the exterior-power index formula. Its rank and rational span
identify it as the complete integer kernel. This certificate avoids
replaying the rational solve or trusting a claimed saturation flag.

The retained rephased tuple $W$ has coefficient bit length 176 and
satisfies all five polynomial equations. Its integral original input is

$$v_{\delta,j}=
\sum_{s=0}^{4} W_{\delta,j,s}
a^{E_{\max}-E_\delta+10(4-s)}2^{13s}.$$

Its outer character is odd. Its original weighted input has 343 bits;
the raw bank value has valuation 2563. The full output content has
dyadic valuation three. After dividing by that entire integer content,
the scalar pair has valuation 2560 and coefficient 1-norm bit length
2746, hence margin $-186$. The pair is constructed and checked without
requiring equality to an already useful scalar output.

For the unit model $P^1_\delta(y)=P^x_\delta(x_0y)$, a second retained
integral tuple $V$ has degree four and coefficient bit length 231.
Its original input is

$$v_\delta=a^{E_{\max}-E_\delta}V_\delta(1).$$

The checker verifies the five formal identities by undoing this exact
variable change, checks the odd character, and evaluates the original
safe-source scalar pair. The weighted input has 335 bits, the raw
valuation is 2563, and the full content has dyadic valuation one.
The primitive value and height are 2562 and 2746, giving margin $-184$.

Bit length here means $\lfloor\log_2 |n|\rfloor+1$ for a nonzero integer.
Scalar height uses $|c_1|+|c_0|$. Both finite costs are negative. No
optimality statement, cofinal coefficient estimate or tape exclusion
follows from these two witnesses.

## Controls and verification

This is an author-recorded exact finite result. The checker retains the
degree-39 obstruction for both odd multipliers and computes the signed
bank values using the correct reset. Negating the offset negates $C$
and the compatible bank, preserving the character, content and height.
The known bounded-depth control roots remain outside this growing-depth
word. L10570 retains the useful affine supplier as an open hypothesis.

---
name: theory/g0_cycles/L10595_rotation_minimum_return/_proof
desc: "Minima of shifted source-rotation heights give literal rational returns with automatic strict maximum descent, plus an exact membership test."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10595_rotation_minimum_return/_proof

***

Let (Lr)_i=2^e_i r_(i+1)-m r_i. The scalar return formula
for a forcing vector f is

    r_0=(b/D) sum_i m^(K-1-i)2^S(i) f_i,    Lr=b f.

The analogous formula at every phase has strictly positive summands
times b/D. Applying it to the positive source and f=1 shows b/D>0.
Thus the matrix b L^(-1) has strictly positive entries, also when both
b and D are negative. All inverses here exist because an odd m^K
cannot equal 2^A.

Each H^j is cyclic and satisfies e_i+H^j_(i+1)-H^j_i=e_(i+j).
Consequently R^j_i=2^(H^j_i+c_j)x_(i+j) satisfies
LR^j=b*2^(H^j+c_j), with the cyclic seam included. Each shifted
height profile obeys p_(i+1)>=p_i+1-e_i. Taking minima preserves
this inequality, so v_i>=1. Its sum is A. Put

    R^h=b L^(-1)2^h,       y_i=2^(-h_i)R^h_i.

Strict positivity gives R^h>0. Dividing its literal row by 2^h_i
gives 2^v_i y_(i+1)=m y_i+b, including the seam.
For every selected profile p, 2^h<=2^p, hence R^h<=R^p.
If h differs from p, strict positivity makes this inequality strict
in every coordinate. At each i choose a profile p attaining h_i.
Then y_i<x_(i+j)<=max x unless h equals one selected profile.
In that exceptional case the entire solution is its source rotation.

The prefix sums of v are S(i)+h_i-h_0. Hence C(v)=2^(-h_0)C_h
and y_0=b C_h/(D 2^h_0). After a common shift makes h>=0,
the odd denominator D divides bQ C_h exactly when Qy_0 is an
integer. Its rational cycle has odd numerators and odd denominators;
the rows propagate this property and integrality of Qy to every phase.
This is the full determinant test, including all prime powers. It is
not implied by the minimum operation.

For membership, every shifted column H^j+c_j dominating h has
c_j>=c_j*. Therefore the minimum over all minimally dominating
columns is the least possible such upper envelope. It equals h
exactly when some subfamily realizes h. If equality holds, using all
columns realizes it; if not, every subfamily stays too high somewhere.
This tests every integer shift and every support, not a bounded box.

For the fold, let T_i=S(i+t)-S(i). The extension of S gives

    H^(lt)_(i+t)=H^((l+1)t)_i+a-T_i,

where the rotation index is read modulo d. Taking the minimum over l
yields h_(i+t)-h_i=a-T_i. Thus every consecutive t target exponents
sum to a, so subtracting adjacent sums gives v_(i+t)=v_i. The unique
literal cycle has period dividing t. Its smaller determinant can
still retain a denominator, as the ordinary offset59 counterexample
in the research controls shows.

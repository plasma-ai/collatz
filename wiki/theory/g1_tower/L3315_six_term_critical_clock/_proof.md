---
name: theory/g1_tower/L3315_six_term_critical_clock/_proof
desc: |
  Six exact cancellations, a cofinal discrete-clock choice and complete
  two-place price accounting exclude the specified boundary source.
created: 2026-10-28T00:06:00Z
updated: 2026-10-28T00:06:00Z
---

# theory/g1_tower/L3315_six_term_critical_clock/_proof

Write xi=2/3, alpha=log_2(3/2), lambda=1+alpha=log_2(3).
All real evaluations and dyadic evaluations below are separate.

## Clock and selection

The clock satisfies

$$
 \alpha(j+7)-4<g_j<\alpha(j+7)-2.
$$

Since alpha>4/7, all g_j are positive. Their successive
differences lie in {-1,0,1,2}: the second difference of
alpha p_j is alpha, and the floor errors change it by less
than two. Also g_j=alpha j+O(1). If eventually g_j>g_(j-1),
integrality would give g_j>=j+O(1), contradicting alpha<1.
Thus the set J in the statement is infinite.

The literal identity 1+sum_(i<j)c_i=2^G_j telescopes. For the
real weighted terms t_j=c_j xi^p_j one has

$$
 0<t_j<\frac{2187}{1024}\left(\frac3{16}\right)^j,
 \qquad \Phi_R(\xi)\leq\frac{2187}{832},
 \qquad f_R(\xi)\leq\frac3{13}.                    \tag{1}
$$

The coefficient root test again gives radius exactly xi, since
log_2(c_j)=alpha p_j+O(j). For formal H1 use d_j=j+6,
S_j=j(j+11)/2 and tau_j=S_j+G_j. The start scores
3d_j-2tau_j decrease to minus infinity; even-block times are
dominated by the next odd start. An odd present-dominated time
with remaining depth r satisfies 5r>=3d_(j+1)-2g_j, which tends
to infinity. This proves formal H1 without an integer realizer.

## The six cancellations

Fix j>=12 and abbreviate P=p_j, s=j+6 and
(a,b,c,d)=(c_(j-2),c_(j-1),c_j,c_(j+1)). Define

$$
 \widetilde B=b^2-acZ-bcZ^s+adZ^{s+2}
                    +c^2Z^{2s}-bdZ^{2s+1}.                    \tag{2}
$$

The six coefficients of tilde B Phi at the successive degrees
P,P+1,P+2,P+s,P+s+1,P+s+2 are respectively

$$
 b^2c-bcb,\quad -acc+c^2a,\quad adb-bda,\quad
 -bcc+c^2b,\quad b^2d-bdb,\quad -acd+adc,
$$

and all vanish. These are every possible supported degree between
D=P-s+4 and N=P+2s. The largest preceding degree is
p_(j-3)+2s+1=D. At degree N only c^2 c remains; it is nonzero.
Thus the exact contact is N and the numerator degree is D.
The denominator degree 2s+1 is at most D for j>=12.

The minimum coefficient valuation in (2) is

$$
 q=\min(2G_{j-1},G_{j-2}+G_j)\geq2G_{j-1}-2.       \tag{3}
$$

Every other coefficient valuation is at least one of these two
because G_i increases. Division by 2^q therefore gives an
integer polynomial B; its truncated product A also has integer
coefficients and the same formal contact. This is coefficient
normalization, not a division of an evaluated form at an
unchanged dyadic precision.

## A cofinal positive image

Let r=t_j/t_(j-1), r'=t_(j+1)/t_j and
kappa=t_(j-2)t_j/t_(j-1)^2. For j>=12 all gap exponents involved
are at least five. Hence

$$
 0<r,r'<\frac{3/8}{1-2^{-5}}<\frac25,\qquad
 0<\kappa<\frac83\left(\frac{32}{31}\right)^2<3.     \tag{4}
$$

For j in J the factor 8/3 in the last estimate can be replaced
by 2/3, giving kappa<3/4. Indeed the exact expression is

$$
 \kappa=\frac23\,2^{g_j-g_{j-1}}
 \frac{(1-2^{-g_{j-2}})(1-2^{-g_j})}
 {(1-2^{-g_{j-1}})^2}.
$$

Specializing (2) and dividing by b^2 gives

$$
 F=1-\kappa-r+\kappa r'+r^2-rr'.                  \tag{5}
$$

This expression decreases as kappa increases, because r'<1.
For j in J it is therefore at least
1/4-r+r^2+(3/4-r)r', which exceeds 1/100 for r<2/5.
Also the sum of the absolute weighted coefficients of (2),
divided by b^2, is less than
1+3+2/5+6/5+4/25+4/25<6. Consequently

$$
 B(\xi)>\frac{b^2}{100\,2^q},\qquad
 \|B\|_\xi<6\frac{b^2}{2^q}<600B(\xi).            \tag{6}
$$

The contact N and denominator degree 2s+1 give a direct tail
bound, obtained by summing the finite B-coefficient convolution:

$$
 |(B\Phi-A)_R(\xi)|
 \leq\|B\|_\xi\sum_{i\geq j}t_i.
$$

Here N-(2s+1)=P-1 and the first source support beyond that
threshold is P. By (1), the tail is at most
(2187/832)(3/16)^j. For j>=12 its product with 600 is less
than one. Since Phi_R(xi)>=c_0=1, (6) proves A(xi)>0.
The original integer coordinates
u=3^(D+6)B(xi) and v=2^6 3^D A(xi) are therefore positive.

## Full price and all remaining tails

Equations (3), (4) and (6) give
||B||_xi<24*2^(2g_(j-1)). With the full source shift and (1),

$$
 C=3^{D+6}(\|B\|_\xi+\xi^6\|A\|_\xi)
 <3^{D+6}2^{2g_{j-1}+6}
 <3^{D+6}2^{2\alpha s+2}.                         \tag{7}
$$

The last inequality uses g_(j-1)<alpha s-2.
For a nonzero coefficient B_e of B, assign m=0 to e=0,1,
m=1 to e=s,s+2, and m=2 to e=2s,2s+1. The two source
positions in its product coefficient sum to 2p_(j-1)+e,
and their indices sum to 2j-2+m. The floor errors in G_i
lie in (-1,0]. Together with (3), this gives the uniform bound

$$
 v_2(B_e)>\alpha e-3m-2.                           \tag{8}
$$

For clarity, q is at most
2alpha p_(j-1)-6(j-1), so subtracting q from the two coefficient
valuations proves (8) directly. The first uncanceled source
index for these six shifts is respectively
j+2,j+2,j+1,j+1,j,j. In each case i+m=j+2 and e+p_i>=N.
Thus every one of the first six tail terms has order greater than
lambda N-3j-9. Every later term in the same shifted series has
larger order, since both p_i and G_i increase.

If f_2(xi)=-Y, the full integer uY+v is therefore divisible
by 2^V for an integer V with V>lambda N-3j-3, including
the shift six. Combining this with (7) yields

$$
 V-\log_2 C>
 \lambda(3s-10)-2\alpha s-3j-5
 =\alpha j+3-4\alpha>j/2.                         \tag{9}
$$

At the cofinal indices J, uY+v is a positive integer for one
fixed positive integer Y. Its upper bound YC is eventually
less than 2^V, while divisibility gives the opposite inequality.
This proves the claimed exclusion. The cofinal selection, all
coefficient normalization, full prefix, and nonzero value are
part of the same argument.

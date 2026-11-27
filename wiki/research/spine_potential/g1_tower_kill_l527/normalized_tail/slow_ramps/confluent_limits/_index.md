---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits
desc: |
  Full-prefix pullback, centered mixed-grid bounds and a literal defect
  test delimit what the confluent content divisor currently supplies.
tags: []
sources: []
created: 2026-10-27T16:45:00Z
updated: 2026-10-27T16:48:19Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/evidence/_index|evidence/]]: Exact defect determinants and a rational certificate that the stated
centered cubic lower estimate remains negative at four phases.

***

These are author-derived bounds and exact finite counterexamples.
They do not establish a threshold for all determinant constructions,
an upper bound on actual content, or a supplier for arbitrary H1.

## Paying the complete prefix

Use q=3/2, p_j=dj+phi_h(j) and the mixed grid
Z_(n,a)=det(w_(a+i+hj)(q,-3^d M)) of
[[theory/g1_tower/L3291_mixed_grid_taylor_smith/_index|L3291]].
At an anchor s divisible by h, let
2^(T_s) M_s=3^(S_s) M_0+E_s be the complete literal bank map.
The recurrence gives, with d_s=d+s/h,

    w_k^(d_s)(q,-3^d_s M_s)=2^(-s)w_(s+k)^d(q,-3^d M_0).

Consequently pulling the future determinant back to the original
bank yields 2^(-ns) Z_(n,s). Their primitive polynomials agree up
to sign. Ternary content visible after imposing the past residue
is already included in this primitive pullback. It is not an
additional free gain. This identity concerns this specified family;
it does not exclude a different construction using both sides.

## Centering the formal polynomial sequence

Extend phi_h(hu+r)=hu(u+1)/2+r(u+1) to integral u, 0<=r<h,
and extend the recurrence backwards. This is a formal polynomial
extension, not a negative-time positive orbit. For -n<=a<=n and
h dividing a+n, the exact compatible-bank order is

    R(n,a)=n(a+1)+(h+2)n(n-1)/2+n(n^2-1)/6
                     +n p_(a+n)-sum_(i<n)p_(a+i).

For ordered positive levels r_1<...<r_n, the column Vandermonde
has a unique least term. Convexity gives
sum_i p_(a+i+r_pi(i))>=n p_(a+n). Levels 1,...,n and reverse
pairing attain it. The strict kink at h|(a+n) makes the pairing
unique; increasing any level strictly increases the remaining
weighted sum sum_(j=1..n)(n-j+1)r_j. Thus all other level sets
have higher order. This does not assume monotonicity of the
individual convolution differences at negative indices.

The bilateral real series sum_(l in Z)2^l q^(-p_l) converges,
giving the coefficient bound

    ||Z_(n,a)||_1<=n! K^n q^(sum_(i<n)p_(a+(h+1)i)).

Backward denominators contribute only quadratic logarithmic terms
for -n<=a<=n. The multiplier-prime filters and the local confluent
argument apply to this Laurent sequence after clearing monomials.
The statement of L3303 itself is restricted to nonnegative shifts.

Put sigma=a/n, u=1+sigma, and let C_h be L3303's cyclotomic
constant. The resulting sufficient cubic lower expression is

    F_h(sigma)=R_h(sigma)-(log2(3)-1)E_h(sigma)
                                +log2(3)(beta_h(sigma)+C_h),
    R_h(sigma)=(h+2)/(6h)+sigma/(2h),
    E_h(sigma)=(h+1)^2/(6h)+(h+1)sigma/(2h)+sigma^2/(2h),
    beta_h(sigma)=(u^2+u(h-1)+(h-1)^2/3-u^3/6)/(2h(h+1)).

For h=4, the [exact certificate](evidence/_index.md) proves

    sup_(-1<=sigma<=1) F_4(sigma)<-9/10000.

It uses rational bounds for pi and log2(3), 200 terms of C_4 with
a summable tail bound, and uniform concavity. This is the negative
value of a sufficient lower estimate. It bounds neither the actual
primitive margin nor the full specialized content from above.
Additional content or another source could still give a positive margin.

## A literal internal defect destroys periodic content

Take h=3,n=6,d=1,a=0. Increase only the recurrence exponent at
j=5 by one. At q=-1,X=0, set w_0=-1 and

    w_j=(-1)^(1+ceil(j/3)+1_(j=5))w_(j-1)-2^j.

Then the exact determinant is

    det(w_(i+3j))_(0<=i,j<6)=2609293295616.

The regular grid has the factor Phi_2(q)^2 from L3303; this
defected polynomial does not even have Phi_2(q). The evidence
reconstructs every matrix entry, also checking the regular zero and
the varied defect positions. A later window can avoid a finite
defect. This refutes literal divisor transfer across this window,
not adaptive sampling or an irregular-word replacement theorem.

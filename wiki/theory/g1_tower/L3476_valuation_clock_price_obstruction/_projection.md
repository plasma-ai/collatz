---
name: theory/g1_tower/L3476_valuation_clock_price_obstruction/_projection
desc: Strictly convex valuation clocks determine local coordinate ideals, whose support bounds leave simultaneous unit constraints unpaid.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/g1_tower/L3476_valuation_clock_price_obstruction/_projection

***

The following elementary lemma applies to the
[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_index|binary source]]
and the [[theory/g1_tower/L3475_complete_plateau_contacts/_index|complete plateau source]].
Write A_(r,j)=2^c_j 3^b0_j h_(m+r-j), with h_k having exact valuations a(k)
and -b(k), and suppose a,b are strictly convex. For a sorted n-subset J,

    v2(det A_J)=sum_(r=0)^(n-1) [c_(j_r)+a(m+r-j_r)],
    v3(det A_J)=sum_(r=0)^(n-1) [b0_(j_(n-1-r))-b(m+r-j_(n-1-r))].

Each equality has a unique minimizing permutation: increasing columns at two,
decreasing columns at three. Thus every n-column minor is nonzero. For the
binary source, a(k)=18k^2+k+3D_k and
b(k)=29 binom(k,2)+32k+2D_(k+1)+2; their second differences are positive for
every binary tape. This assertion uses the exact three-price of the actual
symbol, not the price of the artificial pure source.

Fix a support S with |S|>n. Let v_p(S) be the smallest valuation of an n-minor
inside S. In the saturated kernel on S, the coordinate j has projection ideal

    p^(m_(p,j)) Z_p,
    m_(p,j)=v_p(S\{j})-v_p(S).                   (6)

One proof takes primitive complementary minors of the kernel. Their common
content is removed by subtracting v_p(S); the gcd of those including j is the
gcd of the j-th coordinate of an integer kernel basis. Equivalently, choose
a basis over Z_p, use a row operation to make that column a single gcd entry,
and use saturation to extend it to a unit minor after dividing that gcd.

Every integer vector with this exact support therefore satisfies

    N(u)>=max_(j in S) 2^(c_j+m_(2,j)) 3^(b0_j+m_(3,j)).             (7)

For the bad class replace the last column weight by 2^15 times itself before
computing (6). This represents that sublattice exactly, including vectors with
last coordinate zero. Exhaustion of supports is only an evaluation of the
lower bound (7), not an enumeration of actual short vectors.

Normal forms and exact determinants cross-check (6) through 2433 exact checks
in the executable evidence. These are author checks, not an independent
review. The support minimum is computed at n=2,4,6,8
for the zero, one and popcount binary tapes and for complete blocks. At n=8
the certified lower powers for the actual binary bad class are 23633,23695,
23657. They fall below the respective targets log2(M_n)-26n, approximately
24508.667,24588.242,24655.001. The method has not proved the needed bound.
In particular (7) prices the separate projection ideals, but does not impose
the simultaneous unit congruences of the actual matrix.

The weakest supports omit several initial and final coordinates. Retaining
only full support raises the n=8 certified lower powers to 24578,24679,24628.
That restricted improvement does not exclude the omitted-support vectors.
Their coordinate-subspace volumes likewise cannot bound their
individual minima. This is the exact failed implication of this repair.


This uses the unique minimizing determinant permutation, not a claim that
local valuations determine a lattice vector. The
[[theory/g1_tower/L3476_valuation_clock_price_obstruction/_proof|same-clock Gaussian countermodel]]
shows that even an all-order cofinal version of (S) needs information
beyond these clocks and projection ideals.

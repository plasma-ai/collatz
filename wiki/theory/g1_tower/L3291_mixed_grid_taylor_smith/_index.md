---
name: theory/g1_tower/L3291_mixed_grid_taylor_smith
desc: |
  Exact Taylor orders prove cofinal rank and determine every 2-primary
  Smith exponent of the aligned mixed-grid ramp lattice.
tags: []
sources: []
id: L3291
statement: |
  Fix integers h,d,n>=1, an odd c>=3 and eta in {1,-1}. For j=hb+s,
  0<=s<h, put phi_h(j)=hb(b+1)/2+s(b+1), p_j=dj+phi_h(j), q=c/2,
  w_j(q,X)=q^p_j X-eta sum_(l=0)^j 2^l q^(p_j-p_l), and
  Z_(n,a)(M)=det(w_(a+i+hj)(q,-c^d M))_(0<=i,j<n), a>=0.
  Let rho=-eta c^(-d) sum_(l>=0)2^l q^(-p_l) in Z_2.
  For m>=0 define R(m,a)=m(a+1)+(h+2)m(m-1)/2+m(m^2-1)/6
  +m p_(a+m)-sum_(i<m)p_(a+i), R(0,a)=0, E_a=sum_(i<n)p_(a+(h+1)i),
  and J(a,k)=R(n-k,a)-sum_(i=n-k)^(n-1)p_(a+(h+1)i).
  For 0<=k<=n, v2(Hasse_k Z_(n,a)(rho))>=J(a,k), with equality if
  h divides a+n-k or k=n. For b>=0 and h dividing b+n, the n+1
  polynomials at shifts b,...,b+n are independent and their coefficient
  determinant has 2-order sum_(a=0)^n J(b+a,a).
  Let P_a=2^E_a Z_(n,a)/C_a be primitive, where C_a is the odd full
  coefficient gcd, V=E_n+R(n,n), and S_a=2^(V-E_a-R(n,a))P_a,
  0<=a<=n. If h divides n, the lattice Lambda_n=sum_a Z S_a has
  exact 2-primary Smith exponents s_k=V-R(n,k)+J(k,k), in the order
  0=s_n<s_(n-1)<...<s_0=V. Every Q in Lambda_n satisfies
  v2(Hasse_k Q(rho))>=max(0,V-Gamma_k), where
  Gamma_k=R(n,n)-R(n-k,n)+sum_(i=n-k)^(n-1)p_(n+(h+1)i).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:21:56Z
---

# theory/g1_tower/L3291_mixed_grid_taylor_smith

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3291_mixed_grid_taylor_smith/_proof|_proof]]: Tail moments and convex assignment give exact diagonal Taylor orders;
strict Monge inequalities then give rank and local Smith pivots.

[[theory/g1_tower/L3291_mixed_grid_taylor_smith/evidence/_index|evidence/]]: Fresh rational pencils test every Taylor bound, kink equality,
coefficient rank and strict Monge identity in a varied finite domain.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives a
unique least-term argument at the actual dyadic bank, followed by exact
pivoting over Z_2. The [evidence](evidence/_index.md) reconstructs the
polynomials and checks the formulas on varied phases, depths, signs,
multipliers and starting shifts. No independent review is recorded.

The coefficient determinant is unchanged by Taylor translation, although
rho is not assumed rational. This closes cofinal rank for the displayed
mixed grid. It does not settle the rank of the original L3000 family.
The exact first-jet loss is

    ell=n+1+(h+2)(n-1)+n(n-1)/2+n e_(2n)+p_((h+2)n-(h+1)),
    e_j=d+ceil(j/h).

At h=5,d=1,5|n it is (29n^2+53n)/5-11. These are pointwise
divisibilities; they do not say that differentiation preserves Lambda_n.

**Controls and integrality.** The rank, local invariants and jet bounds
hold at multiplier five and for both signs. They apply to a dyadic bank
without assuming it is an ordinary integer. A future contradiction must
use an escaping polynomial at the same fixed positive integer and pay
its coefficient height. Scalar content normalization preserves all roots,
including the seed-seven control when its own tape is used.

## Roadmap

[[theory/g1_tower/L3292_five_phase_aligned_volume/_index|L3292]]
combines this rank theorem with a real coefficient-volume bound for h=5.
[[theory/g1_tower/L3293_mixed_grid_padded_supply/_index|L3293]]
uses the exact local invariants to compute the padded index at every
fixed h. Neither implication supplies arithmetic escape; the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|slow-ramp argument]]
keeps that remaining link and the irregular transfer problem explicit.

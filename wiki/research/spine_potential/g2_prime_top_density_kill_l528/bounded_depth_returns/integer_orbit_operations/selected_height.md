---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/selected_height
title: "Selected modular relations and their complete height"
desc: "Exact modular nonvanishing, full pullback, and the gap between short homogeneous vectors and affordable selected representatives."
tags: []
sources: []
created: 2026-10-26T14:49:48Z
updated: 2026-10-26T15:33:03Z
---

# Selected modular relations and their complete height

The modular selection premise is
[[theory/g2_divergence/L4351_paired_modular_nonvanishing_selection/_index|L4351's exact rank-to-nonvanishing statement]].
The bounds and failures below do not supply a cofinal selected-height theorem.


In the paired 32/23 grammar write x_t=36v_t-5 and

    qv_(t+1)=pv_t-9+epsilon_t,
    p=243, q=128, R=115, r=p/q,

with epsilon=0 for 32 and epsilon=1 for 23. Each integral positive transition
replays seven literal shortcut steps. An infinite chain is increasing,
divergent and H2, but this is only a subset of P5 and H2.

At window length m, support 0,...,n, let

    sum_i gamma_i epsilon_(i+s)=t       (0<=s<m).

Put S=sum gamma_i, f=t-9S and N_s=115 sum gamma_i v_(i+s)+f.
Direct substitution gives q N_(s+1)=p N_s through those m columns; hence
q^m divides N_0. Since v_i<=r^i v_0,

    |N_0| <= (v_0+1)W,
    W=115 sum_i |gamma_i|r^i+|f|.                         (3.1)

If f is nonzero modulo 5 or 23, N_0 cannot vanish at any integer endpoints.
This criterion preserves the congruence y=106 mod115 lost by an unrestricted
y=115v-9 substitution.

Here is a direct lift. Let E have rows (epsilon_s,...,epsilon_(n+s),-1).
Suppose the leading order-(m+1) Hankel matrix is nonsingular mod ell,
ell in {5,23}, and n>=m+1. E has row rank m mod ell. Moreover the functional
f=(-9,...,-9,1) is not in its row space. Otherwise weights w would obey
sum w_s epsilon_(i+s)=-9 and -sum w_s=1. Subtracting adjacent equations
makes the nonzero polynomial (X-1)sum w_s X^s a null vector of the n-row,
m+1-column Hankel matrix, a contradiction. The row-rank assertion follows
by the same argument for a putative row dependence.

Choose m pivot columns with determinant D prime to ell. For a nonpivot
column j, Cramer's rule gives an integer kernel vector: D at j and signed
replacement determinants at the pivot coordinates. Their reductions span
ker(E mod ell), so at least one has f nonzero mod ell. This proves exact
existence with an explicit coefficient bound, without an unpriced saturation.

The normal orders are cofinal on every non-eventually-periodic binary tape
over each finite field. The elementary first-defect Hankel identity proves
that finitely many nonzero leading determinants would force a tail recurrence;
a finite alphabet and that recurrence give eventual periodicity. A positive
integer paired chain cannot be eventually periodic: its unique q-adic
periodic seed is its real fixed point in [8/115,9/115]. Thus the selector
is available on the hypothetical integer chain. Height remains the issue.

Full-prefix accounting: write q^i v_i=p^i v_0+D_i. Then

    q^n N_0=A v_0+B,
    A=115 sum gamma_i p^i q^(n-i),
    B=115 sum gamma_i D_i q^(n-i)+f q^n.

The deposit bound |D_i|/q^i<=9(r^i-1)/115 gives
|A|+|B|<=(124/115)q^n W. If gcd(A,B)=2^e h with h odd, primitive division
subtracts e from precision 7(m+n), and its surplus is at least
7m-log_2 W-log_2(124/115)+log_2 h. Complete content cannot spoil this bound.
A preceding initial prefix still needs its complete pullback.
If subtraction makes the declared precision negative, it is truncated at
zero; this only improves the stated lower bound.

## Direct determinant height

Every pivot/replacement determinant is an m-by-m binary determinant after
changing the sign of a possible constant column. The bordered sign-matrix
Hadamard argument gives

    |det| <= M_m=(m+1)^((m+1)/2)/2^m.

To derive it, border a binary A by a top row and first column of ones, put
1-2A in the lower right, and subtract the top row from all other rows.
Its determinant is (-2)^m det A; the sign matrix has row norms sqrt(m+1).
The constructed relation has at most m+1 nonzero coordinates, so

    W <= 125(m+1)r^n M_m.

Its sufficient margin is

    8m-n log_2 r-(m+1)log_2(m+1)/2-log_2(125(m+1)).    (4.1)

Even at n=m+1 this tends to minus infinity. The proved bound is positive at
m=1024 and 8192, but -13951.37 bits at m=32768. These are values of a lower
bound, not observed negative optimal heights. They do not refute a better
selected relation, and a positive finite range does not exclude an arbitrary
fixed seed or force a normal order into that range.

Exact first tests cover 1,804 admitted normal-order/prime instances: all
binary words for m<=4 at n=ceil(3m/2), plus fixed random constructors at
m=8,16,32,48. Each checks the determinant bound by integer squaring, realizes
a positive finite prefix, replays literal shortcut steps, checks modular
nonvanishing, pulls back to the original seed, divides the full gcd and
subtracts the even content. This is finite validation, not a cofinal bound.

## Height repairs and their exact failures

A high-dimensional pigeonhole argument gives a much shorter homogeneous
relation. For N=n+1 map u in {0,...,H}^N to the m-1 differences

    sum_i u_i(epsilon_(i+s)-epsilon_i), 1<=s<m.

There are at most (2NH+1)^(m-1) images. If
H^(N-m+1)>(3N)^(m-1), two distinct u collide, giving nonzero gamma with
|gamma_i|<=H and constant columns. At n=ceil(3m/2), H=(4N)^2 suffices.
Hence W<=125NHr^n and the formal height margin grows linearly in m.

The collision can have f=0 mod115, can annihilate the source, or can evaluate
to zero at the actual integer. It supplies no selected modular escape.
Coloring by f modulo ell does not fix this: a large fiber may occupy one
color. An arbitrary index-ell zero sublattice can contain every short vector;
for Lambda=Z(1,0)+Z(0,M) and chi(a,Mb)=b mod ell, a short vector has norm one
while any escape costs at least M. This is an abstract obstruction to the
inference, not a legal Hankel counterexample. L4292 separately confirms that
symbolic source survival alone does not repair actual nonvanishing.

Odd saturation proves existence, not the height of the lift. Averaging
minors by Cauchy-Binet still leaves the general m log m term. A second repair
groups k macros hoping 7km precision dominates it. Cleared block deposits
have size up to p^k, so the generic determinant estimate pays km log_2 p
before the width and Hadamard costs, against km log_2 q available precision.
Because p>q, this bound fails already at that leading comparison. Dividing
the entries by p^k merely moves the odd denominators into final height.
This defeats the generic estimate, not all blockwise arithmetic content.

Exact remaining input: cofinal leading normal orders must have a sufficiently
short vector outside the selected zero class, using legal Hankel structure.
The weighted completion construction has a unit-defect selector. It also permits ell=2: if the first unconstrained defect
Delta_m=sum gamma_i epsilon_(i+m)-t has v_2(Delta_m)<7, the recurrence at
m gives v_2(N_0)=7m+v_2(Delta_m), hence nonzero evaluation. Full row rank of
the next constraint matrix mod2 supplies an odd defect, with its height
still open. This is a conditional exact valuation, not an affordable lift.

The arbitrary-profile alignment also makes the exact full-tape interface more explicit.
At n=ceil(3m/2), cofinal odd leading Hankel orders supply the odd-next
class. L4350 retains all prefixes and the integral initial value. Its
reference-clock form is precisely L1011's existing a_t=3^(-O(t)) interface,
with Pi=(3X-1)Gamma+2mu(2X-1) and Gamma_i divisible by 3^O(i); the odd
denominators cannot be dropped from height. L4353's formal H2 construction
has logarithmic longest repeats and linear alignment lag on cofinal normal
orders. It refutes a geometry-only sublinear-lag repair, not a restriction
using one ordinary integer. The unit-defect lift in L4352 already implies
a length-(m-1) repetition under its tested hypotheses and does not settle
the nonrepeating branch. The next arithmetic repair is controlled integral
row saturation followed by selection in the odd-next class. Finite matrices
remove indices 3^24, 3^30 and 3^68, but neither a uniformly affordable
saturated basis nor an affordable selected representative is proved.

These repairs do not close the paired case or general H2. Integer orbit
operations form a separate route, with different coverage obligations.

## Moving three-return lattices

[[theory/g2_divergence/L4306_three_return_phase_elimination/_index|L4306 removes the multiplier phase from three actual returns]].
For t<s<u, align the return rows as

    X=2^u(P_s-P_t,R_s-R_t), Y=2^u(P_u-P_t,R_u-R_t).

If the endpoints agree modulo odd q, their coordinatewise division by q
enlarges the lattice by index q*gcd(q,a), where a=gcd(X_A,Y_A).
If u>s+v with v=v_2(z_s-z_t), its determinant has exact valuation u+v.
These are exact algebraic gains from one ordinary integer source.

They do not identify a short vector with nonzero evaluation. The lattice
determinant splits as 2^u*e*m, where 2^u*e generates its evaluation ideal
at z_0 and m(1,-z_0) generates its zero direction. With the first pair
fixed, complete odd saturation eventually makes every shortest vector
vanish at z_0. A small determinant can shorten that zero direction alone.

The remaining supplier must select moving triples with small height off
this kernel, retaining the full endpoint precision and numerical content.
[[theory/g2_divergence/L4307_shallow_pd_lattice_anisotropy/_index|Actual globally shallow convergent orbits]]
rule out a depth-only bound on the shape of these lattices. They leave
divergence-dependent selection on a fixed source open, and their full
content still yields the primitive form z+4. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/integer_operations|balanced-relation alternative]]
instead tests the complete height at the first failed future shift of an
integer relation. Its finite counterexample defeats automatic propagation;
no useful first-failure bound is yet proved.

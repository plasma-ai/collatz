---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/source_index
desc: A local multiplicity theorem gives a subquadratic source-ideal index and a useful complete image-index upper bound; ordinary escape remains open.
tags: []
sources: []
created: 2026-10-27T21:50:00Z
updated: 2026-10-27T21:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/source_index

***

## Complete index certificate

Use the source, projection and canonical denominator from
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|the actual-image construction]].
Write $A_j,C_j$ for $U=v^j$, $j=0,1,2$, and set

$$\alpha_0=h(2h+1),\quad e_h=\alpha_0+28h+60,\quad
s_A=2^d/a^{\alpha_0},\quad A'_j=s_AA_j\in O=\mathbb Z[t].$$

Let $k_h=[O:\sum A'_jO]$, $W_{jk}=A_jC_k-A_kC_j$, and
$N_h=\gcd_{j<k,\,0\le f<20}Ds_A\pi(t^fW_{jk})$.
[[theory/g1_tower/L3678_proportional_gap_index_certificate/_index|L3678 constructs actual integral source outputs with leading coordinate a^e k_h and pure constant N_h]].
Consequently, for the complete image index $J_h=\det I_h$,

$$J_h\mid a^{e_h}k_hN_h,\qquad
K_h\le v_2(J_h)\le K_h+23.$$

This bounds the entire image, including primes absent from the known
local lower divisors. The unique least source and Wronskian terms
prove the dyadic assertion. With $\alpha=\log_2a$, ordinary norms give

$$\log_2J_h\le(299/20+13\alpha/2)h^2+\log_2k_h+O_a(h).$$

## Full local multiplicity, not just residue support

At an unramified odd place not dividing $a$, put $q=a/t^{26}$,
$L=\operatorname{ord}(\bar q)$, $t_0=v(q^L-1)$ and
$s_s=v(z_s^L-(-1)^{L+1})$. The first three moments generate the
same ideal as all moments by the exact order-three source recurrence.
[[theory/g1_tower/L3679_mixed_grid_local_multiplicity/_index|L3679 bounds its full local valuation using a weighted norm and the last Taylor degree attaining that norm]]:

$$v(\mathfrak a_h)\le
2\lceil h/L\rceil\bigl(\min(t_0/2,s_0)+\min(t_0/2,s_1)\bigr)
+v((2h)!).$$

For $L>2h$ the ideal is a unit. The proof accounts for cancellation
between the two strings: the near-identity quadratic transform and
the root-of-unity Fourier transform preserve both the weighted norm
and its last minimum, and divided differences only pay that last degree.

Put $D_c(L)=\gcd(a^{cL}-1,2^{cL}-1)$ and

$$G_n=\prod_{L=1}^n[D_9(L)D_{15}(L)]^{\lfloor n/L\rfloor},\quad n=2h.$$

The identities $z_0=t^9q^{-11}$ and $z_1=t^{15}q^{-10}$ bound
the two source resonances by $D_9,D_{15}$. The local estimate,
including the exceptional prime five, gives at $a=3$

$$k_h\mid 2^{\delta_h}5^{B_5(n)}(n!)^{20}G_n^{40},\quad
\delta_h<20,\quad B_5(n)=20(\lfloor n/4\rfloor+v_5(\lfloor n/4\rfloor!)).$$

[[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|L3680 applies the fixed-base power-gcd theorem with all hypotheses satisfied]]
to $(a^9,2^9)$ and $(a^{15},2^{15})$. Weighted summation yields
$\log k_h=o(h^2)$. The published gcd theorem has an ineffective
threshold; no effective asymptotic threshold is asserted here.
Its local source application and the reconstruction relative to the
Subspace Theorem have author standing, not independent verification.

## Which link this closes

The useful complete-index estimate is

$$\boxed{\log_2J_h\le(299/20+13\log_2a/2)h^2+o(h^2).}\tag{INDEX*}$$

At $a=3$ it lies below $2K_h$ by
$(299/20-13\log_2(3)/2)h^2+o(h^2)$, whose coefficient is
$4.647743745\ldots>0$. The sharper Q-INDEX remains open, but is
unnecessary for a positive budget.

For the original bad lattice $B_h$ of index $3^{e_h}$ in $I_h$,
Q-SHAPE would give

$$\log_2\lambda_1(B_h)\ge\tfrac12\log_2J_h
+\tfrac12\log_2(3)h^2+o(h^2).$$

Minkowski's radius $\sqrt{2J_h}$ is eventually below that minimum.
The resulting output has no integer root and its fully primitive margin
is at least

$$\left(\frac{299}{40}-\frac{13}{4}\log_2 3\right)h^2+o(h^2)
=2.323871872\ldots h^2+o(h^2).$$

**Open:** Q-SHAPE on the same cofinal orders. No cofinal ordinary
escape estimate follows from INDEX*. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image|odd-saturated independent-pair alternative]]
has a different precise open condition and does not need the odd index.
Neither route proves the fixed tape exclusion yet.

## Counterexample to a narrower shortcut

It is false that every Wronskian norm has prime support inside the
full-source collision determinant and $2a$. At $h=1,a=3$, removing
all powers of every prime shared with that determinant from the odd
numerator of $\operatorname{Norm}(W_{01})$ leaves an exact
$1113$-bit integer greater than one and coprime to the determinant.
The analogous remaining sizes are $2015$ and $4595$ bits at $h=2,4$.
The evidence computes the integers and gcds directly, without factoring.
This refutes that product identity, not an upper bound on the common
supplier $N_h$ or a source-sensitive value estimate.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|exact evidence]]
rebuilds index certificates through $h=64$, checks the least terms,
and runs $6000$ local multiplicity and $1440$ transform cases.
Finite cases supplement the all-order proof. The sign control has
the same ideals. At $a=5$ the qualitative index estimate holds, but
the displayed numerical quadratic budget is negative. The correct
constant-depth cycles are outside this growing tape.

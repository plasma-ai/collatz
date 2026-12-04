---
name: research/moving_height_block_potential/source_carry_phase/reference_tails
desc: |
  A loose-reference tail obstruction, exact killed-reference failures and the signed repair with all original guards.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T05:45:00Z
---

# research/moving_height_block_potential/source_carry_phase/reference_tails

***

The two-block reference in
[[theory/models_computation/moving_height_blocks/L11478_residue_reference_bound/_index|L11478]]
has a proved exponentially decreasing upper bound. Extending it literally
to later blocks does not supply the native
[[research/moving_height_block_potential/source_carry_phase/absolute_completion|absolute completion]]. The following
constructions retain the original threshold and distinguish three missing
payments. All standing is author-recorded, tier 0.

## Two specified references

For 1<=k<=h put P=3^k and N_k=binom(h-1,k-1). Each integer
z in [P,2P) has raw tail e=z mod2, m=3z+1 if odd and m=z otherwise,
v=v2(m), y_1=m/2^v, and x_ref=2^h*z/P. Continue with actual
moving-height blocks y_(i+1)=B(y_i), absorbing at 1. Define T_j=k+e
plus subsequent odd counts, A_j=h+v plus subsequent valuations, and
g_j=sqrt(3^T_j/2^A_j). Absorption freezes endpoints and counts.

R_loose_j sums (N_k/P)*g_j over this inventory with only the first guard
y_1>=x_ref. R_kill_j uses all guards y_i>=x_ref for 1<=i<=j.
The rational x_ref is unchanged at later boundaries. Neither inventory is
a native conditional distribution. R_loose_2 is L11478's reference.

## Two exact failed bounds

[[theory/models_computation/moving_height_blocks/L12158_loose_reference_tail_bound/_index|L12158]] is refuted by a single loose-reference
atom exceeding W_0*((7/3)*(29/30)^h)^32 at every h>=8192. Set
k=ceil((h+5)/log2(3)), P=3^k, a=2*floor(log4(P)),
y=(2^a-1)/3, and choose the first v with 2^v*y>=P. Then 2<=v<=4
and z=2^v*y lies in the reference inventory and passes its first guard.
Its next block reaches 1. The loose reference keeps the frozen positive
weight at every later depth; the killed reference removes it at depth 2.
The proof supplies exact entropy and exponent bounds. This atom need not
be the native representative of a first word; it is not a D16 or AW
counterexample.

[[theory/models_computation/moving_height_blocks/L12159_killed_reference_unit_domination/_index|L12159]] refutes Q_proxy_j<=R_kill_j
at all heights. Here Q_proxy_j uses the actual first-word residue multiset
and all proxy guards. At (h,j)=(4,5), two native proxy survivors give a
ratio greater than 3.9298019312; at (12,2), 117 survivors give a ratio
greater than 1.1822902962. Integer radical enclosures certify both signs.
These examples are below 71 and do not refute a theorem restricted to
h>=71, the original HIGH/OH bounds, or a paid positive discrepancy.

## Exact signed repair

Let mu_(h,k)(r) be the actual first-word residue multiplicity, with total
mass N_k, and let F_(h,k,j)(r) be the killed integrand at z=P+r. Then

    Q_proxy_j = R_kill_j + Delta_j,
    Delta_j = sum_(k,r) (mu_(h,k)(r)-N_k/P)*F_(h,k,j)(r).

For an actual first word, x_ref=x+C/3^k>x. Thus the proxy survivors
form a subset of E_j, and S_j=Q_native_j-Q_proxy_j>=0. Exactly,

    Q_native_j = R_kill_j + Delta_j + S_j.

**[GAP.]** Pay the killed reference, the signed discrepancy Delta_j and
the strip S_j at each required depth. L9778 compares Q_native_j with W_j
on its existing high-height scope, but does not remove the original
full-carry guards. L11478 supplies no independent later words, iterated
reference bound or automatically paid frequency bank for these new
integrands. Its two-block result and L9782's sharper constants remain
unchanged. The
[[research/moving_height_block_potential/source_carry_phase/terminal_guards|exact terminal transfer]] preserves native
membership and offers a representation for the signed task; it is not
the missing weighted estimate.

The [[theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor/_index|first-survivor prefactor theorem]]
also proves N_1/W_0<12*2^(-I*h)/sqrt(h), where
I=1-H_b(1/log2(3)). It rules out a positive constant asymptotic prefactor
for 2^(I*h)*N_1/W_0. It is only an upper bound and supplies no later
conditional law. Finite constant-factor model forecasts cannot replace
these arithmetic population obligations.

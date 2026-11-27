---
name: theory/g1_tower/L3754_independent_head_barrier
desc: Independent shifted heads force logarithmic mass growth despite unrestricted corrections; private divisors certify the fixed nine-head witness and arbitrary finite-word realizers.
tags: []
sources: []
id: L3754
statement: |
  Let B>=1, positive lengths L_b, and joint characters w,c_0,...,c_(B-1)
  have product Haar law. For Z=sum_b c_b D_(L_b)(w), D_L=sum_(j<L)w^j,
  and R=(1-w)Z, integral |R|^2=2B and integral |R|^4=8B^2-2B+8E,
  where E counts unordered equal-length pairs; this is at most 12B^2-6B.
  With I(x)=((x+1)/x)^2 log(x+1)-3/2-1/x,
  integral log(1+|R|^2)>=I(2B)/3. Every full multiplier h with
  integrable log modulus and integral log|h|>=0 satisfies
  ||h||^2+||h Z||^2>=exp(-1/2)(2B+1)^(1/3)/4.
  The first nine complete heads of the globally present-dominated source
  of L3751 have this joint independence for w=s chi(3/2) and
  c_b=s^(tau_b)chi(x_(tau_b)+1). Their distinct lengths 9,13,...,41
  give exact moments 18 and 630 for R. More generally every finite word
  1^(d_0)0 ... 1^(d_(B-1))0, d_i>=0, has a positive integer ternary
  realizer whose shifted heads have distinct private primes outside {2,3},
  hence this independence. These realizers may vary with the word and do
  not provide an infinite H1 source or refute a source-dependent bound.
status: proved
tier: 0
depends_on: [L3715, L3751, L3752]
created: 2026-10-28T19:54:03Z
updated: 2026-10-28T19:54:03Z
---

# theory/g1_tower/L3754_independent_head_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3754_independent_head_barrier/_proof|_proof]]: Fourth moments give a full-correction lower bound; private divisors and finite-word affine resultants establish the exact independence witnesses.

[[theory/g1_tower/L3754_independent_head_barrier/evidence/_index|evidence/]]: Exact private-divisor, finite-word, complete-energy, lattice-order and periodic-control checks; sampled Haar exploration is separate.

***

**Standing.** Author-recorded, tier zero. The [proof](_proof.md) gives
the infinite statements and the scope of the finite witnesses.
The [exact evidence](evidence/_index.md) checks the retained private
divisors, integer prefixes and complete polynomial norms. Neither finite
replay nor this standing supplies an H1 upper estimate.

**Dependency roles.**
[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|L3715 supplies the layer-cake moment bound]],
applied to the nonnegative variable |R|^2;
[[theory/g1_tower/L3751_deep_return_positive_cost/_index|L3751 supplies the fixed source and its global present-dominated certification]];
[[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies the exact shifted blocks and residual mass comparison]].

The independence assumption concerns all integer multiplicative relations,
not just pairwise distinctness or a fourth-moment coincidence test. The
lower bound applies even to growing unrestricted full-character corrections
with the stated logarithmic normalization.

## Roadmap

The declared independent class is settled at author standing. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|actual-source construction]]
must use later dependent heads with their full signed costs. A finite
independent stretch allows an arbitrarily large source-dependent initial
constant; no global obstruction to that construction follows here.

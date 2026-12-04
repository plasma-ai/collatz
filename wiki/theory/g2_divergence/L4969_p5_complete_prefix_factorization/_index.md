---
name: theory/g2_divergence/L4969_p5_complete_prefix_factorization
title: "Canonical complete-prefix factorization of selected P5 pairs"
desc: |
  L4969: Terminal-twin removal gives unique ordinary past ownership;
  complete past prefixes have an exact four-state selected-pair formula.
tags: []
sources: []
id: L4969
statement: |
  For b>=12 let F_b,P_b be the complete ordinary future and positive
  past sets defined below, K_b=min{k:3^k>2^(b+1)}, and
  e_b(4*3^ell)=#{(a,p) in F_b x P_b:16*3^ell divides a-p}.
  Each p in P_b has one canonical past word, obtained by preferring
  inverse depth three whenever available; the only raw duplicates
  are terminal depth-two/depth-three twins. If ell>=K_b-3, then
  e_b(4*3^ell)=|F_b intersect P_b|. Otherwise let pi be the prefix
  of each canonical word through its first odd cost K>=ell,
  writing 3^K v=2^J p-C.
  For d=2,3 put c_2=23,c_3=14 and
  rho_(pi,d)=(C+c_d*3^K)*2^(-J) mod 3^(ell+3).
  If W_(pi,r,d) counts all complete canonical pasts with this prefix,
  original current residue r mod16 and next depth d, and
  A_b(r,u;s)=#{a in F_b:a=r mod16, a=u mod3^s}, then for h=0,1,2,3
  e_b(4*3^(ell+h))=sum_(pi,r,d) W_(pi,r,d)
    A_b(r,rho_(pi,d) mod3^(ell+h);ell+h).
  The r=4 terms vanish, leaving r=8,12. The two depth phases agree
  through h=2, and through h=3 whenever K>ell. All weights count
  literal integers once in the original band, with all guards retained.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:53:23Z
updated: 2026-10-27T19:56:15Z
---

# Canonical complete-prefix factorization of selected P5 pairs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_proof|_proof]]: Ordinary first-crossing pasts have only terminal twins; their exact
prefix phases factor the selected count without resetting intervals.

***

**Standing.** Author-recorded, tier 0. This is an exact factorization,
not an estimate on its coefficients or a P5 exclusion theorem.

## Conventions and scope

Use ordinary integers z=x+1, D={z>=4:v2(z) in {2,3}} and
I_b=[2^b,2^(b+1)). The block maps are

```text
f_d(z)=(3^d z+2^d)/2^(d+1),     g_d(z)=2^d(2z-1)/3^d.
```

F_b consists of a in I_b whose deterministic future has every depth
in {2,3} until the first shortcut cost L=sum(d+1)>=b+1, with its
terminal anchor also in D. P_b consists of p in I_b intersect D
admitting inverse depths in {2,3} up to the first odd cost
K=sum d>=K_b, with positive oldest anchor at least four. Every point
is an ordinary integer, and set membership ignores word multiplicity.
These are exactly the sets used by
[[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|the selected-band consumer]].

The empty prefix is used when ell=0. The sum in the statement includes
every realized canonical first-crossing prefix and both possible next
depths, with absent classes having weight zero. Inverse powers are taken
modulo the displayed odd modulus. The state r always belongs to the
original p, not its transported predecessor.

The [proof](_proof.md) also gives an exact transformed-interval expression
for W. Neither bounded memory for all carries nor a finite-state exact
transducer is asserted. Prefix lengths, affine deposits, weights, real
intervals and future coefficients remain unbounded data.

**How to verify.** Read the elementary proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/evidence/_index|finite evidence rebuilds complete cylinders, checks unique ownership and independently reconstructs transported tail weights]].

**Consumer.** The phase agreement localizes the determinant correction in
[[theory/g2_divergence/L4970_p5_shared_past_variance/_index|the shared past-variance and weighted-path inequality]].
The missing uniform arithmetic estimate is stated in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/_index|complete-prefix research sketch]].

## Roadmap

The factorization is complete at author standing; nothing is open on it.

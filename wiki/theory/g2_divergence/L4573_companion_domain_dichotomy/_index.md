---
name: theory/g2_divergence/L4573_companion_domain_dichotomy
title: Interior and boundary alternatives for rational binary companions
desc: "Bounded integral carries identify both real and 2-adic seed values. Interior accepted tapes give orbit shifts; the remaining domain is a null finite-state boundary, which need not miss an ordinary integer tape."
tags: []
sources: []
id: L4573
statement: |
  Let P be odd and Q=2^v<P with v>=1; put D=P-Q, rho=Q/P,
  and F(Qk+s)=Pk+s for s in {0,1}. Write [u] for the tapes
  beginning with u and r_u=(1-rho) sum_(i<|u|) u_i rho^i.
  For positive integers a,b and an integer c in [-b,a], let A(c)
  be the binary input tapes admitting an infinite integral carry run
  in [-b,a] with Q c_(n+1)=P c_n-D(a s_n-b t_n), t_n in {0,1}.
  Every such run gives c=a U_2(s)-b U_2(t)=a U_inf(s)-b U_inf(t),
  where U(s)=(1-rho) sum s_i rho^i in the indicated completion.
  If an accepted tape is interior to A(c), there are finite words
  u,w, with u a prefix of that input, n=|u| and j=|w|,
  for which the companion map on [u]
  is r_u+rho^n z -> r_w+rho^j z; in particular a/b=rho^(j-n).
  For an accepted input and its output with ordinary integer seeds
  y,y'>=2 and infinite F-futures, interior membership is equivalent to the pair lying
  on the same F-orbit up to a finite shift. A smaller such output is
  a genuine predecessor. The boundary A(c) minus its interior is
  closed, nowhere dense and Bernoulli null, with binary prefix counts
  of exponential rate strictly less than one, proved using the full
  deterministic subset automaton. No coverage or exclusion of a
  least ordinary integer source by these boundary domains is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:44:31Z
updated: 2026-12-04T02:12:50Z
---

# Interior and boundary alternatives for rational binary companions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4573_companion_domain_dichotomy/_proof|_proof]]: The simultaneous real and 2-adic carry identity classifies whole-cylinder maps; a killing-word argument on all reachable subsets controls the remaining boundary.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) keeps
all carry choices and uses the subset automaton, including full
nonsingleton subsets. It gives no ordinary-source coverage theorem.
No independent review is recorded.

[[theory/g2_divergence/L4572_binary_padic_affine_rigidity/_index|L4572 removes the real identity from the whole-domain classification when Q is at least four]].
That stronger statement is not needed in this proof, which also covers Q=2.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py --source-maps-only`.
The checks retain the full subset {0,115} for the forward shift
243/128, for which no singleton is full, and explicit late failures
despite complete source guards.

## Roadmap

The stated domain alternatives are proved at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/rigidity_limits|Coverage of one least original source remains a separate open input]].

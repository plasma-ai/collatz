---
name: theory/g0_cycles/L10824_joint_integer_near_return_window
desc: "An exact congruence and open interval decide a literal positive near return on an integer source ray."
tags: []
sources: []
id: L10824
statement: |
  Let c>0 be odd, f=(f_0,...,f_(k-1)) a nonempty positive integer
  exponent word, a=sum(f), D=2^a-3^k>0 and M=2^(a+1). Let rho_j
  be the unit affine numerator of the length-j prefix, a_j its total,
  rho_0=a_0=0, and rho=rho_k. Put
  r=(2^a-rho)*3^(-k) modulo M, 0<=r<M. For odd alpha and positive
  even beta, define g=gcd(beta,M). The integers t for which
  z=alpha+beta*t follows precisely f under S_c, every initial,
  intermediate and terminal odd state exceeds c, and
  |S_c^k(z)-z|<2c, form the following exact set. If
  g does not divide c*r-alpha, the set is empty. Otherwise put L=M/g
  and tau=((c*r-alpha)/g)*(beta/g)^(-1) modulo L (tau=0 if L=1).
  The set consists of t=tau+L*n with lo<t<hi, where
  lo is the maximum of (c*rho-D*alpha-c*M)/(D*beta) and
  (c*2^a_j-3^j*alpha-c*rho_j)/(3^j*beta), for 0<=j<=k,
  and hi=(c*rho-D*alpha+c*M)/(D*beta).
  Its exact cardinality is max(0,ceil((hi-tau)/L)-floor((lo-tau)/L)-1).
  At c=1 every such path closes exactly and gives a positive integer
  cycle wholly above one. This criterion does not assert that the set
  is nonempty or that an ordinary source supplies alpha,beta,f.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T11:15:22Z
---

# theory/g0_cycles/L10824_joint_integer_near_return_window

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10824_joint_integer_near_return_window/_proof|_proof]]: Exact prefix cylinders, positivity half-lines and terminal lattice spacing.

***

**Standing.** Author-recorded proof, tier 0; no independent review or
formal verification.

The [_proof.md](_proof.md) derives exact prefix admission, all-state
positivity and the terminal margin from one integer parameter. The
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/_index|whole-cycle sketch]]
uses the c=1 conclusion as a conditional rank consumer. It separately
marks the unproved source and word selection.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/affine_obstructions|failed selection invariants]]
include a path outside its first-row margin but inside its final margin,
and a complete affine-family failure. Thus this decision procedure does
not justify pruning every prefix whose current closing margin fails.

**How to verify.** Read the proof and run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/main.py
```

## Roadmap

The exact set description is complete. Producing a member with lower
primitive rank from every least ordinary source remains open.

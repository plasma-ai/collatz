---
name: theory/models_computation/L11901_binary_modular_kernel_obstructions
desc: "Maximal binary registers and their dilations refute universal joint absorption, even when a nonnegative-kernel alternative is allowed."
tags: []
sources: []
id: L11901
statement: |
  Let e be any phase of the binary output of a degree-d linear shift register cycling through all 2^d-1 nonzero states, let p=2^d-1, delta_t=e_(t+1)-e_t, and Q_(i,j)=delta_(i+j) for 0<=i<m, 0<=j<n. If h>=1 is an integer and D_h=sum_(j=1)^min(3h,d) binomial(d,j)<=m<n<p, every nonzero c in ker_Z(Q) has c(E)delta_t divisible by8^h for every t, nonzero for some t, and boundary mass ||(x-1)c||_1/2>=8^h. Consequently every nonzero sublattice admits a binary continuation from zero forcing to a nonzero vector divisible coordinatewise by8^h. Moreover, for every fixed 1<A<=2 there are arbitrarily large m with n=floor(A m) whose binary Q has no nonzero nonnegative real kernel vector and for which every nonzero integer sublattice has such a restart modulo8. One explicit family repeats each digit L times in the degree-12 register phase specified in register_certificate.json, with m=298L. These statements do not assert a counterexample from one positive ordinary native source.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T04:59:36Z
updated: 2026-10-30T05:31:31Z
---

# theory/models_computation/L11901_binary_modular_kernel_obstructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11901_binary_modular_kernel_obstructions/_proof|_proof]]: Weighted Boolean closure, cyclic autocorrelation and a strict-dual dilation certificate for joint binary restart obstructions.

***

**Standing.** Author-recorded proof, tier 0. The result concerns symbolic
binary kernels. It proves neither an infinite positive native source nor
its exclusion.

The statement and the exact definition of a joint restart are proved in
[_proof.md](_proof.md). In particular, the obstruction is lattice-wide;
it is not a conclusion about an LLL basis minimum. A fixed number of
post-restart integrality tests also cannot suffice uniformly: the
modulo-8^h statement permits at least h integral updates after the first
restart.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/_index|The research owner retains the same-source repairs and the unpaid native coverage and boundedness inputs]].

## How to verify

Read the proof and, from the repository root, run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence/main.py
```

The exact dual and signed filter are retained inputs. The checker uses no
linear-programming verdict or scratch file as evidence.

## Roadmap

The stated obstruction is complete at author standing. Universal
source-qualified coverage remains open; nonnegative-or-complete families,
selected scales on one fixed infinite word, and aspect ratios greater
than two are not refuted by the hybrid counterexample.

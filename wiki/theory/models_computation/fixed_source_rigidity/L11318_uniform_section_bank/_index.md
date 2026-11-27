---
name: theory/models_computation/fixed_source_rigidity/L11318_uniform_section_bank
title: "L11318: Uniform analytic compression of the section bank"
desc: "The tail section bank has a uniform analytic bound, while direct integer reconstruction retains the full monomial price."
tags: []
sources: []
id: "L11318"
statement: "For an infinite positive ordinary binary path with coprime q<p<2q and source s, let F=sum_j z^y_j and F(z)=sum_(r<M) z^r F_(M,r)(z^M), M=q^L>=s. If b is the least positive integer with (p/q)^b>=2, then for 0<t<1, t<=sum_r(F_(M,r)(t)-F_(M,r)(0))<=b t/(1-t). Terms of section degree at least K have total value at most b t^K/(1-t), and those of degrees 1,...,K-1 contain at most b ceil(log_2 K) monomials for integer K>=2. These bounds do not remove the residue labels or the growing terminal cost on reconstruction."
status: "proved"
tier: 0
depends_on: ["L11314"]
created: "2026-10-30T00:45:26Z"
updated: 2026-10-30T00:52:49Z
---

# L11318: Uniform analytic compression of the section bank

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11318_uniform_section_bank/_proof|_proof]]: Complete author argument for uniform analytic compression of the section bank.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed.

For an infinite positive ordinary binary path with coprime q<p<2q and source s, let F=sum_j z^y_j and F(z)=sum_(r<M) z^r F_(M,r)(z^M), M=q^L>=s. If b is the least positive integer with (p/q)^b>=2, then for 0<t<1, t<=sum_r(F_(M,r)(t)-F_(M,r)(0))<=b t/(1-t). Terms of section degree at least K have total value at most b t^K/(1-t), and those of degrees 1,...,K-1 contain at most b ceil(log_2 K) monomials for integer K>=2. These bounds do not remove the residue labels or the growing terminal cost on reconstruction.

Read [_proof.md](_proof.md) for the complete argument and its hypotheses.
[[theory/models_computation/fixed_source_rigidity/L11314_fixed_source_branch_flow/_index|L11314 supplies the stated construction used in the proof.]]

## Roadmap

The stated result is complete at author-recorded scope. The
[[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/_index|fixed-source functional sketch]]
distinguishes it from the unresolved useful-height and native-intersection
problems. No source-uniform shift, time or term-count height bound follows.

The [[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/_index|finite evidence]]
checks the listed identities and controls; it does not replace the all-orders
proof. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/main.py

---
name: theory/models_computation/L11861_quadratic_positive_filter_delay
desc: "A binary family with no adjacent zeros has exact quadratic delay for positive filters at one length, while shorter certificates remain affordable."
tags: []
sources: []
id: L11861
statement: |
  Let a>=3 be odd, b=a+2, t=(a-1)/2, m=2a+1, D=tb, r=9/8.
  Define a binary word by e_j=1 for even j<a and e_j=0 for odd j<a,
  and e_(n+a)=e_n+1 when n=ell*b-1 for 1<=ell<=t, otherwise e_(n+a)=e_n.
  The word has no 00 and is eventually all ones. Among nonzero
  c in Z_{>=0}[x] for which sum_j c_j e_(i+j) is constant at 0<=i<=m,
  the minimum c(r) is exactly r^D. Thus no universal exponential-in-m
  bound for this minimum holds. Nevertheless for ell=a+1 the filter
  1+x+...+x^(a-1) has constant output at 0<=i<=ell and gives the
  price 8^ell/(r^a-1)-1, tending to infinity with a.
status: proved
tier: 0
depends_on: [L11859]
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11861_quadratic_positive_filter_delay

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11861_quadratic_positive_filter_delay/_proof|_proof]]: A binary family with no adjacent zeros has exact quadratic delay for positive filters at one length, while shorter certificates remain affordable; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

The exact optimum refutes a supplier required to be cheap at each length.
It leaves the selection of favorable lengths on one prescribed integer open.

The argument is in [_proof.md](_proof.md). Its finite witnesses and checks
belong to the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/_index|integer-source evidence owner]].
The analytic proof, rather than a finite sample, supports any infinite or
almost-sure conclusion.

## How to verify

Read the statement and proof, then from the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py
```

The evidence page identifies the exact finite coverage and limitations.

## Roadmap

The stated result has an author-recorded proof. Independent review remains
outstanding. Its use in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters|positive-filter route]]
does not discharge original-integer coverage or the full boundedness consumer.

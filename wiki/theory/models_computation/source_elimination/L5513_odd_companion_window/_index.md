---
name: theory/models_computation/source_elimination/L5513_odd_companion_window
desc: "Every smaller-rank odd companion in a short terminal window has a pure-exponent head; even normalization has an explicit exception."
tags: []
sources: []
id: L5513
statement: "Use shortcut T and rho(x)=(u+1)(2/3)^v3(u+1), where u is the odd part of x. Let N=181549864782+188286357654*j, j>=0, A=2N/3+2, K=(2^(N+6)+17)/3^23, n=2^30*K-5, R=n+1 and x_t=T^t(3^A-10). If an odd positive m has rho(m)<R, T^q(m)=x_t and t+q<=N/35, then m=2^g*3^k-1 with g=q-t>=1,k>=0. Writing d=k+g-A gives -t<=d<=t and rho(m)=2^(A+d); after g initial odd letters, the remaining t-letter word matches the source's affine coefficient and constant. Every odd x_t with t<=N/35 has rho(x_t)>R. Consequently any unexcluded source rank decrease before W=floor(N/35) is in an even run whose next odd point is after W. For a general companion m=2^h*m_odd, either q>=h and the odd theorem applies with clock q-h, or q<h and rho(x_t)=rho(m)<R. No pure-exponent normal form is asserted for arbitrary even m."
status: proved
tier: 0
depends_on: [L5511]
created: 2026-10-28T00:05:00Z
updated: 2026-10-28T00:13:15Z
---

# theory/models_computation/source_elimination/L5513_odd_companion_window

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5513_odd_companion_window/_proof|_proof]]: Exact short-window rank separation, odd normalization and the long-even-run exception.

[[theory/models_computation/source_elimination/L5513_odd_companion_window/evidence/_index|evidence/]]: Exact native words, original modular guards, short-window constants and four complete control cycles.

***

The statement above uses the original rank throughout. Its
[proof](_proof.md) supplies the exact constants and the normalization
exception. Standing is author-recorded, with no independent review.
[Executable evidence](evidence/_index.md) checks the rational inequalities
and the native witnesses used by the terminal construction.

The [[research/models_computation/recursive_source_guards/_coverage_compiler|coverage sketch]]
uses this local completeness theorem. It does not imply that a fixed
source eventually enters a paying guard.

---
name: theory/models_computation/L9264_source_flatness_content_transport
title: "Source flatness and exact content transport"
desc: "Primitive dual source vectors, exact row and column content laws, and their limits for binary height control."
tags: []
sources: []
id: "L9264"
statement: "For every coprime p>q>=2 and ordinary integer affine digit source, the constant-column kernel has source-image generator divisible by q^m; its nonzero normalized source projection is a primitive dual vector satisfying the stated transference bound, and its image under row addition and coordinate extension obeys the exact gcd laws stated below, including the normalized mixed-minor factorization."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T23:25:01Z
updated: 2026-10-28T23:25:01Z
---

# Source flatness and exact content transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9264_source_flatness_content_transport/_proof|_proof]]: Complete integer-source derivations, zero-image cases and exact counterexamples to index-only shortcuts.

***

For coprime integers p>q>=2, an integer digit tape eps and an ordinary
integer chain q b_(i+1)=p b_i+(p-q)eps_i, set w_i=b_i+eps_i.
Let M_(m,d) have rows (eps_(i+j)-eps_i)_(0<=i<=d), 1<=j<m,
and Lambda=ker_Z M_(m,d), m>=2,d>=0. Assume all endpoints used exist.
Let pi project onto span_R Lambda and psi(f)=f.w, with image aZ, a>=0.

Then q^m divides a. If a>0, ell=pi(w)/a is primitive in Lambda*,
||ell||_2<=||w||_2/q^m and lambda_rank(Lambda)(Lambda)>=1/||ell||_2.
If a=0, pi(w)=0 and no such normalization is asserted.

For a Z-basis f_i of Lambda put u_i=psi(f_i),
delta_i=sum_j f_(i,j)(eps_(j+m)-eps_j), gamma=gcd delta_i and
D=gcd_(i<j)(u_i delta_j-u_j delta_i). Adding the next row gives
source-image generator a_next=a when gamma=0, and D/gamma otherwise.
Adding a coordinate gives a_extended=gcd(a,z.w_extended), where z is
any kernel lift of the positive generator of the last-coordinate image;
if that image is zero take z=0. All-zero gcds are zero.

Moreover U_i=u_i/q^m and V_i=(p^m U_i+delta_i)/q are integers,
and D=q^(m+1) gcd_(i<j)(U_i V_j-U_j V_i). These laws include vanishing
images. They do not give a uniform short-relation supplier.

**Standing.** Proved, author-recorded, tier 0. The
[proof](_proof.md) includes the full-rank failure of automatic factor-q
growth, the Cauchy-Binet identity, and a binary Fibonacci lift showing
that unit coordinate index alone does not imply polynomial lift height.

The [[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/_index|source-flatness argument]]
states the quantitative gap and finite controls. Run its
[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/evidence/_index|exact evidence]]
from the repository root with
`uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/evidence/main.py`.

## Roadmap

The stated identities are closed at author standing. Binary-specific
height and nonzero-source selection remain open in the linked research.

---
name: theory/models_computation/L9260_trapped_source_recovery
title: "Exact source recovery from a trapped relation"
desc: "Let p>q>=2 be coprime, R=p-q, rho=p/q, m>=2, d>=1, and let integers eps_0..eps_(d+m-1) and w_0..w_d satisfy q w_(i+1)-p w_i=q(eps_(i+1)-eps_i) for 0<=i<d. Let K be the rational kernel of M[j,i]=eps_(i+j)-eps_i (1<=j<m, 0<=i<=d), let g_i=p^i q^(d-i), and let S be a subset of K annihilating w that contains some gamma* with sum gamma*_i rho^i nonzero. Write (Dz)_i=q z_(i+1)-p z_i. Then the vectors z orthogonal to S for which Dz lies in the rational span of the D r_j, r_j the rows of M, and of Delta eps form exactly row(M)+Qw; if w is outside row(M), each such z outside row(M) determines a unique mu!=0 and row part r with q(z-r)/mu=w; the integer solutions of the difference equation are w+Zg, and w=w~-(gamma*.w~/gamma*.g)g for every rational solution w~. Replacing eps by c0-eps, for an integer c0, recovers -w. If S^perp=row(M)+Qw, a base p'/q' different from p/q recovers a vector outside row(M) only if eps satisfies a nonzero recurrence e(X)=(qX-p)a(X)-q(X-1) of degree at most m+1 with e(rho)=-R on positions 0..d-2. A kernel vector (qX-p)beta with beta in Z[X] and A||beta||_1<(rho^m-1)/R, A the alphabet width, annihilates every solution."
tags: []
sources: []
id: "L9260"
statement: "Let p>q>=2 be coprime, R=p-q, rho=p/q, m>=2, d>=1, and let integers eps_0..eps_(d+m-1) and w_0..w_d satisfy q w_(i+1)-p w_i=q(eps_(i+1)-eps_i) for 0<=i<d. Let K be the rational kernel of M[j,i]=eps_(i+j)-eps_i (1<=j<m, 0<=i<=d), let g_i=p^i q^(d-i), and let S be a subset of K annihilating w that contains some gamma* with sum gamma*_i rho^i nonzero. Write (Dz)_i=q z_(i+1)-p z_i. Then the vectors z orthogonal to S for which Dz lies in the rational span of the D r_j, r_j the rows of M, and of Delta eps form exactly row(M)+Qw; if w is outside row(M), each such z outside row(M) determines a unique mu!=0 and row part r with q(z-r)/mu=w; the integer solutions of the difference equation are w+Zg, and w=w~-(gamma*.w~/gamma*.g)g for every rational solution w~. Replacing eps by c0-eps, for an integer c0, recovers -w. If S^perp=row(M)+Qw, a base p'/q' different from p/q recovers a vector outside row(M) only if eps satisfies a nonzero recurrence e(X)=(qX-p)a(X)-q(X-1) of degree at most m+1 with e(rho)=-R on positions 0..d-2. A kernel vector (qX-p)beta with beta in Z[X] and A||beta||_1<(rho^m-1)/R, A the alphabet width, annihilates every solution."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:31:21Z
---

# Exact source recovery from a trapped relation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9260_trapped_source_recovery/_proof|_proof]]: A trapped relation selects the source inside the prescribed affine solution family.

***

Let p>q>=2 be coprime, R=p-q, rho=p/q, m>=2, d>=1, and let integers eps_0..eps_(d+m-1) and w_0..w_d satisfy q w_(i+1)-p w_i=q(eps_(i+1)-eps_i) for 0<=i<d. Let K be the rational kernel of M[j,i]=eps_(i+j)-eps_i (1<=j<m, 0<=i<=d), let g_i=p^i q^(d-i), and let S be a subset of K annihilating w that contains some gamma* with sum gamma*_i rho^i nonzero. Write (Dz)_i=q z_(i+1)-p z_i. Then the vectors z orthogonal to S for which Dz lies in the rational span of the D r_j, r_j the rows of M, and of Delta eps form exactly row(M)+Qw; if w is outside row(M), each such z outside row(M) determines a unique mu!=0 and row part r with q(z-r)/mu=w; the integer solutions of the difference equation are w+Zg, and w=w~-(gamma*.w~/gamma*.g)g for every rational solution w~. Replacing eps by c0-eps, for an integer c0, recovers -w. If S^perp=row(M)+Qw, a base p'/q' different from p/q recovers a vector outside row(M) only if eps satisfies a nonzero recurrence e(X)=(qX-p)a(X)-q(X-1) of degree at most m+1 with e(rho)=-R on positions 0..d-2. A kernel vector (qX-p)beta with beta in Z[X] and A||beta||_1<(rho^m-1)/R, A the alphabet width, annihilates every solution.

**Standing.** Author-recorded proved claim, tier 0. No independent review or
formal verification is asserted.

For GE_bin take p=243, q=128 and w_j=115v_j-9+eps_j, as in
[[theory/models_computation/L9258_ordinary_discrepancy_content/_index|L9258]].
The hypothesis that S annihilates w is supplied for short kernel vectors by
the trap of the
[[research/cofactor_approximation/kernel_selection/width_repair/_index|width and separation argument]],
which uses the integrality of the source. The theorem identifies the intersection with the affine defect condition
that the finite recovery checks imposed, and gives its unique source
normalization and integral compatibility. It does not derive that condition
for every vector of S^perp. No codimension hypothesis is needed
for the true base. The codimension hypothesis enters the wrong-base
necessary condition; finite checks separately excluded the other tested bases.

The identity holds for every integer solution class. That includes the
complementary labeling (for GE_bin, b'=-b-1 and v'=17/115-v, not ordinary)
and native 3x-1 cycles, so it excludes no source. Given the finite tape and the affine recurrence, a useful trapped vector
selects one member of the integer solution family w+Zg. The full infinite
2-adic address already determines its source uniquely.
Uniform useful selection, GE_bin and original-preserving capture remain open.

## Roadmap

The stated claim is settled at author scope. Independent scrutiny of the
recorded argument remains outstanding.

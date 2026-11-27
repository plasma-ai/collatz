---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/boundary_scope
title: Persistent first boundaries and the guarded digit window
desc: A positive P5 chain has one eventual greedy boundary; the exact small-start residue lemma does not prohibit nonlinear instruments or arithmetic cancellation.
tags: []
sources: []
created: 2026-10-28T11:53:37Z
updated: 2026-10-28T11:53:37Z
---

# Persistent first boundaries and the guarded digit window

***

All arguments here are author-recorded. They clarify the
consumer of the [polynomial selection route](_index.md)
and the limits of
[[theory/g2_divergence/L4782_fixed_family_boundary_sparsity/_index|fixed-family boundary sparsity]].

## One eventual first boundary

Let D={z>=4:v_2(z) in {2,3}} and let z_0,z_1,... be
a literal positive P5 chain, with
f_d(z)=(3^d z+2^d)/2^(d+1) and
g_d(z)=2^d(2z-1)/3^d. Each forward anchor z_j,
j>=1, is 2 modulo 3.

Every actual edge starting at j>=1 is the greedy inverse edge.
If v_2(z_j)=3, its depth-three predecessor is admissible and
is the greedy choice. If v_2(z_j)=2, then

    2z_(j+1)-1=9z_j/4

has three-valuation exactly two. The depth-three inverse is
not integral, so the depth-two actual predecessor is greedy.

Extend z_1 backwards to its good root using
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100]].
Its forward chain contains z_1 and every later anchor. The
past surplus increases by d-kappa>=1 along each edge, so
its first nonnegative point beta is unique. In an infinite
chain the crossing exists by
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's cofinal full hits]]
and L4100's boundary descent. Every sufficiently late full
hit descends to this same beta.

This is a conditional singleton theorem, not a constructed
infinite Collatz orbit. The statement that one infinite P5
orbit produces infinitely many distinct first boundaries
would therefore itself imply that no such orbit exists.
It is an unsupplied scoped exclusion premise, not a new
weaker supplier of the count theorem.

The boundary inherits any infinite future. If, separately,
a positive-density set of distinct parameters in one fixed
periodic family all had infinite futures, L4782 would
contradict that density. A single orbit does not provide
those parameters; even an infinite sparse parameter set
need not contradict L4782.

The multiplicity partition remains

    sum_(b<=B) N_b = sum_beta m_B(beta).

One hypothetical infinite boundary future contributes
m_B(beta)>=B-O(1). Sparse roots do not control this weight.
Appending a fixed word w to a family (A3^(on)+B)/Q gives

    (A3^(on+O_w)+B3^O_w+Q E_w)/(Q2^S_w).

A residue-fibre estimate pays the additional factor 2^S_w,
the number of words, and each fibre's additive constant.
This identity supplies no bound for a persistent individual
parameter.

The exact power fixtures N=122420,5334230,1215047510,121428230
have accepted futures 3232,2232232,2223322223222,233323.
Every tested cut keeps the same first boundary Z_N. Its
past remains 3^a 2, a=(N-2)/3, with primitive representation
n=1, o=N, t=4a+3 and C=(7(3^N-2^t)+9)/22.
The existing first-boundary warrant is
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]].
The seven periodic fixtures keep their empty or short actual
futures and all literal guards; neither a formal period nor
a larger modulus supplies extra actual time.

## The correct small-start residue

For a word w of time S, odd count O and deposit E, with
terminal depth e in {2,3}, the start residue is

    z=(2^(S+e)-E)3^(-O) modulo 2^(S+e+1).            (C)

The extra factor two in the corresponding congruence for
3^N comes from substituting 22z=7(3^N-1); it does not
belong to (C). For w=2,e=2, starts 60 and 124 give
endpoints 68 and 140, both of exact depth two. They agree
modulo 64 but not modulo 128.

If 0<z<2^S follows w, it is the unique positive representative
of (C) in that interval, when such a representative exists.
Put D(w)=E/(3^O 2^S). For one block D=1/(2*3^d)<=1/18.
Appending d gives

    D(wd)=D(w)/2^(d+1)+1/(2*3^(O+d)).

With O>=2 this proves D(w)<=1/18 by induction. Therefore
the odd terminal part y' satisfies

    0<y'/3^O=(z/2^S+D(w))/2^e<19/72<1.

It is consequently the least positive residue of
2^(-(S+e))E modulo 3^O. On an exact-power source the
remaining integer identity is 22z+7=7*3^N.

That every cut is determined by the start and word does
not prove that no nonlinear relation or arithmetic bound
can help. Linear and Aitken eliminations already have
their own exact failure statements; this observation
does not enlarge them to all joint instruments.

## Thin sets and the scope of a Fourier estimate

Guarded future words first crossing time b have time
in [b+1,b+4] and at most one start per class in
[2^b,2^(b+1)). Their number is O(theta^b), where
theta^4=theta+1. Inverse words first crossing odd count
K_b have count in [K_b,K_b+2], giving at most one
ternary representative per residue class in the same
band and O(phi^K_b) words, where phi^3=phi+1.

A product of these counts divided by the band length
is a random-independence heuristic, not a proved main
term. Under a chosen Fourier expansion, termwise
square-root estimates followed by the triangle
inequality give an error of order the square root of
the product of the two set sizes, with the interval's
Fourier norm. That growing bound does not prove
emptiness or a sublinear band total.

Further cancellation across frequencies, arithmetic
sign information, or exact evaluation is outside this
estimate. There is no general prohibition on Fourier,
large-sieve or characteristic-function methods here.
An analogy with digit restrictions on powers is not
an equivalence to another open conjecture. Both the
signed and quinary controls remain native systems;
the counting heuristic alone excludes neither.

---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/fixed_words
title: Full-stack lifts and bounded-run occurrence
desc: |
  Fixed-word all-scalar price laws, a scalar-nine prototype and a complete finite-template occurrence certificate for three delayed zeros on eventual EC/EEC tapes.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Full-stack lifts and bounded-run occurrence

***

These are author-recorded arguments and finite exact checks, without independent review or a change to any claim tier. The shared [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/_index|model and open target]] fixes the source, coefficient price and nonzero first-failure requirements.

## Full-stack price lemma

For n>=1 and a fixed word W of length S+n put

    M_W = ((a_(j+i),E_(j+i)))_(i=0,...,n; j=0,...,S),
    Lambda_W = M_W Z^(S+1).

The pairs are separate rows: M_W has 2(n+1) rows. Suppose it has full
row rank. Write Lambda=H Z^(2n+2), and choose an integral lift matrix R
with M_W R=H. Both inclusions can be checked by H^(-1)M_W integral
and M_W R=H. Let e=2^s e_o be an annihilator of Z^(2n+2)/Lambda,
with e_o odd and s>=1. Full rank with n>=1 forces s>=1, since all leading rows agree modulo two. These are constants of W, independent of the source.

At a source y, the earlier evaluated zero rows have polynomial pairs
(r_i,-y*r_i), i<n. Membership in the dyadic closure of Lambda depends
only on the coordinates modulo 2^s. Thus its projected output closure,
with these earlier zeros, depends only on y modulo 2^s. This statement
uses the saturated integer kernel: extension to Z_2 commutes with its
kernel and image, as follows directly by integer diagonal reduction.
It is not a transfer of an exact zero row between different sources.

Assume this output closure is open, namely

    Z_2(1,-y) + Z_2(0,2^r),

and it contains an odd-leading output. For every primitive local target
f=(u,v), u odd, yu+v divisible by 2^r, select earlier root residues r_i
modulo 2^s witnessing membership. They are all odd, since every prefix
leading coefficient is odd. Choose representatives |r_i|<=2^(s-1).
The vector

    x=(r_0,-y*r_0,...,r_(n-1),-y*r_(n-1),u,v)

belongs to the dyadic closure. H^(-1)x has only odd denominators,
dividing e_o, so c=R H^(-1)(e_o x) is integral. It gives the exact
target e_o f and all earlier zeros, with original UNWEIGHTED price

    B(c) <= C_W*(y+|u|+|v|+1).                         (P1.1)

Its local full content is e_o. Every preimage of ANY admissible odd
multiple lambda*f has B>=c_W*y: the initial constant coefficient has
absolute value y*|r_0|>=y and each available prefix constant is bounded
in terms of W. Also B>=c'_W*norm1(f), since |lambda|>=1 and the final
prefix column norms are fixed. Consequently the minimum over ALL
scalars and preimages is comparable_W to y+norm1(f). These comparisons
are over the given fixed word, not uniformly over moving words.

This is a genuine price statement. Full formal rank removes source-size
factors from a sufficient odd scalar, while the scalar and its full
numerical content are still paid and checked separately.

## The C-run-one prototype

At S=9,n=3 take W=EECECECEECEC. Its ordinary sources are precisely
y=4012 modulo 4096. In particular y=61356 is included. The stack has
rank8. In pair coordinates (F0A,F0B,F1A,F1B,F2A,F2B,F3A,F3B), H is

    [6 0    0   0  0 0   4 1]
    [0 4    0   0  0 0   0 0]
    [0 0 1296 810  0 0 822 3]
    [0 0    0   8  0 0   4 0]
    [0 0    0   0 18 0   0 9]
    [0 0    0   0  0 4   0 0]
    [0 0    0   0  0 0  36 9]
    [0 0    0   0  0 0   0 4].

Its quotient exponent is 62208=256*243. The retained lift matrix verifies
both lattice inclusions, independently of simply accepting an HNF label.
For x=(r0,-y*r0,r1,-y*r1,r2,-y*r2,u,v), the coordinates H^(-1)x are

    r0/6-u/54,
    -r0*y/4,
    5*r1*y/64+r1/1296-139*u/15552+5*v/256,
    -r1*y/8-u/72+v/32,
    r2/18-v/8,
    -r2*y/4,
    u/36-v/16,
    v/4.                                                  (P2.1)

For genuine rows, reducing the third coordinate condition modulo 256
forces yu+v=0 modulo 256; here y=172 modulo 256 and r1,u are odd.
Conversely every odd u with yu+v=0 modulo 256 has an explicit scalar 9
lift. Apply (P2.1) with final pair (9u,9v), with r0 the odd centered
representative of u modulo 6, r1 that of 3u modulo 162, and r2=9.
All eight coordinates are integral. Thus |r0|<=3, |r1|<=81, r2=9,
the output closure is open with r=8, and the full-stack lemma has a uniform scalar 9
upper construction throughout this whole cylinder. It is not asserted
that scalar 9 or the displayed coefficient lift is cheapest.

The earlier root-conductor drop 276101 ->1 at source 61356 is therefore
more than a census artifact: at this slightly longer support its entire
primitive output class has a fixed scalar and a linear source/target
price bound. The primitive target is still chosen separately. For example,
u=560007,v=-51124 gives full output9*(u,v), full content 9, precision 35,
Q=34359738368/611131, and an explicit original price 697143598131.
All three earlier zero evaluations are checked. This coarse lift is not
a minimum-price estimate and its Q is below the ordinary ceiling61356.

## Original-source ceiling-fraction price

Fix one ordinary positive z, 0<epsilon<=1/4, and an actual anchor T
carrying a fixed full-rank open word as in the full-stack lemma. Put

    y=z_T, C_T=E_T/a_T, a_T*z+E_T=2^T*y.

The least original unweighted price of a genuine n-zero first failure
with Q>=(1-epsilon)z is

    M_epsilon(T) comparable_(W,z,epsilon) y+1+C_T.       (P3.1)

The lower bound includes every target, full scalar and original
preimage. To prove it, orient the primitive evaluation positively.
The consumer Q<=z/d, where d is its positive odd part, forces d=1.
The primitive evaluation is 2^m, m>=T+r. The leading coefficient is
positive, since a nonpositive leading coefficient would give Q<=1.
For a local raw output (u,v), full ORIGINAL content g odd, put
h=yu+v=g*2^(m-T). The original primitive leading coefficient is
a_T*u/g and is at least 2^m/(3z). Hence

    u >= (2^T/a_T)*h/(3z),
    v=h-yu <= (2-C_T/z)*h/3.

If C_T>=4z, |v|>=C_T*h/(6z)>=C_T/(6z). A fixed local prefix
constant bound therefore gives B>=c_(W,z) C_T. The initial genuine
zero already gives B>=c_W y. If C_T<4z, y>=2 absorbs C_T instead.
This proves the lower side of (P3.1), with no least-scalar shortcut.

For the upper bound choose the least m>=T+r for which

    a=2^m/(a_T*z) >= 2(z+1)/epsilon,

and let u be a nearest positive odd integer to a. Set
v=2^(m-T)-yu. This local target is primitive and is in the open closure.
The original target before the odd lift is

    f=(a_T*u,2^m-z*a_T*u),

also primitive, since its leading coefficient is odd and its evaluation
is a power of two. Its Q is z*a/(u+z*|a-u|)>=(1-epsilon)z.
The full-stack lift has full ORIGINAL content exactly e_o, not an assumed
image-index content. Moreover

    a <= max(2^r*(z+C_T)/(y*z),4(z+1)/epsilon),
    |v| <= (a_T/2^T)*(z+C_T*u) <= y+y*u.

These inequalities and y>=2 give
y+u+|v|<=C_(W,z,epsilon)(y+1+C_T), so (P1.1) completes the upper
bound. The prototype can use its sharper scalar 9 lift instead.

This extends the complete first-return price comparison to three earlier
zeros on bounded-C multiple returns. It remains a FIXED fraction of z,
with constants depending on epsilon. It supplies no Q tending to infinity.

## Cofinal three-zero banks on EC/EEC tapes

There are exactly 49 length 12 words avoiding CC and EEE. Of them,20
start E and have rank8 for the four-pair stack. The code records a
nonzero 8x8 minor, an HNF with both inclusion witnesses, its quotient
annihilator, and a complete output-image certificate for each of these 20.
Every one is open. Their output precision floors r range from5 to10;
the dyadic annihilator exponents are at most11, so the length 12 source
cylinder fixes all needed dyadic data. The full-stack price lemma therefore applies on every
ordinary lift of each word, not merely to its least finite realizer.

Delete just these 20 words as edges of the length 11 overlap graph of
all 49 allowed words; C-start words remain in the graph. The only recurrent
components of the remaining graph are the simple cycles

    EC repeated, and EEC repeated.

The certificate supplies all edges, both cycles and an integer component
potential strictly decreasing along every edge between components.
Thus any infinite CC/EEE-free word with only finitely many occurrences
of the 20 templates is eventually EC-periodic or EEC-periodic. This is
an exhaustive finite graph implication, not a statistical experiment.

An ordinary integer orbit with an eventually periodic word is periodic
on a tail. For a period of length p with e E steps and deposit b, put
delta=2^p-3^e. Iteration gives

    3^(ke)*(delta*z_T-b)
        =2^(kp)*(delta*z_(T+kp)-b).

Integrality for every k forces delta*z_T-b=0. This is where one ordinary
integer orbit, rather than a changing family of finite realizers, enters.
Consequently DIV with an eventual CC/EEE-free tape has cofinally many
of the 20 template anchors. They start E and have depth 1 or2. Every such
anchor is pd: from depth 2 the depth ceiling is immediate; from depth 1
the next state has depth 0 and any later depth 2 is at distance at least 2.

Taking maxima of the finitely many constants in the original-source price law proves that, on this
bounded-run DIV subcase, there are cofinally many pd anchors with genuine
three-zero first failures satisfying Q>=(1-epsilon)z and the complete
minimum original price comparable_(z,epsilon) to y+1+C_T.

**Exact scope.** This closes occurrence and the all-preimage price law for
this finite three-zero family on the named bounded-run subcase. It does
not force this subcase from H2, and does not give contradictory quality
even there. The positive-depth bounds and arbitrary excursions of L528
are not replaced by the global prohibition of CC and EEE.

The selected single prototype word is not itself a universal occurrence
pattern. For example, Thue--Morse concatenation of the two macros
(EEC)^3 EC and (EEC)^4 avoids its consecutive EC blocks. Both macros
have real multiplier greater than 1 and the resulting depth bound is2.
The finite-family graph is the repair; no infinite ordinary source for
that formal control is asserted.

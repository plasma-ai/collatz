---
name: theory/g2_divergence/L4000_complete_seed_pullback/_proof
title: Complete original-seed content and explicit ancestry loss — proof
desc: |
  Complete author-recorded proof of L4000, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Complete original-seed content and explicit ancestry loss — proof

***

**Verification record.** Author-recorded proof; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

For the shifted shortcut map z=x+1, write

    2^t z_t = 3^O_t z_0 + E_t,
    pi_t=(3^O_t,E_t), P_t=3^O_t/2^t,
    Y_t=(3^O_t+E_t)/2^t=F_[0,t)(1).

Every formal prefix maps [1,infinity) into itself. At a fixed integer z_0>=1,

    Y_t <= z_t <= z_0 Y_t.

Thus Y_t tends to infinity on a divergent realization. This is not a claim
of positive exponential growth in shortcut time.

## Affine composition and tape scope

The shallow pd return construction retains arbitrary interior depths and
arbitrary gaps. Its deposit law is

    E(vw)=3^O_w E(v)+2^len(v) E(w).

No global depth ceiling, P5 reduction, complementary return, or repetition
follows from H2 alone.

## The fixed seed

The parity
cylinder bijection identifies the tape's seed with the same original integer
when a positive integer realizes it. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Changing a lift or a parameter changes
the integer and supplies no infinite occurrence theorem.

## Complete content

For a factor w=[t,s), put L=s-t, O=O_s-O_t,

    A=3^O-2^L, E=E_w, g=gcd(A,E),
    (A0,B0)=(A*3^O_t, A*E_t+2^t E).

Then

    (A0,B0)=pi_s-2^L pi_t,
    A0 z_0+B0=2^s(z_s-z_t).                         (2.1)

When O>=1, A and g are coprime to six. On this domain g is the largest
modulus prime to six on which F_w is the identity affine map. At an actual
integer realization,

    g=gcd(A,z_s-z_t).

For O=0, the modular statement as phrased in the unrestricted formulation is false: w=00 has
A=-3,E=3,g=3. The affine identity and endpoint gcd identity still hold, but
g need not be prime to three. Every P5 block word has O>=1.

For O>=1 put A'=A/g, E'=E/g, and set v3(0)=infinity. The complete content is

    gcd(A0,B0)=g*3^c,
    c=min(O_t,v3(A'E_t+2^t E')).                    (2.2)

Indeed gcd(A',A'E_t+2^t E')=1, since A' is odd, prime to three,
and coprime to E'. Thus no prime except three can be added by the prefix.
At an actual nonzero endpoint difference, equivalently

    c=min(O_t,v3(z_s-z_t)).

The primitive pair is (a,b)=(A0,B0)/(g3^c), its height is
h=|a|+|b|, and its exact precision is

    M=s+v2(z_s-z_t).                               (2.3)

For a formal tape the same precision is the first mismatch with the
eventually periodic continuation, by [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019's exact first-mismatch valuation]], after the integral translation z=x+1. A first mismatch is also an
explicit nonvanishing witness.

## Height for A>0

Assume A>0. Then A0,B0 are nonnegative and A0>0, so

    h=2^t(A Y_t+E)/(g3^c),
    S1=s-log2 h=log2(g3^c)-log2(Y_s-Y_t),
    S=M-log2 h=S1+v2(z_s-z_t).                     (2.4)

This preserves the full prefix. For A<0 use the absolute-value height
directly; (2.4) is not a general-H2 formula. Nor is Y_s-Y_t uniformly
comparable to Y_s for arbitrary A>0: the multiplier can approach one.
For complete P5 factors the multiplier is at least 9/8, so the comparison
does hold there, with (Y_s-Y_t)/Y_s>=1/9.

## Exact symbolic ancestry

The three family members in the table have actual depth prefixes 23w.
Their occurrence and exact valuation are checked by modular residues; the
enormous full evaluations are specified symbolically.
If (alpha,beta) is the primitive pair at Z_a, the full ancestry is

    H_a=3^a 2, t0=4a+3, O0=3a+2,
    R_a=(28*16^a-8)/11,
    Z_a=7(9*27^a-1)/22,
    E_H=(72*27^a-28*16^a)/11.

All three parameters satisfy a>=6 and a=1 modulo five. The modular
occurrence check gives Z_a of depth two, so
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023's actual-ancestry clause]]
applies: the displayed depth word is the actual positive history from
R_a to Z_a. Only that clause is used; no density or maximal-past conclusion
is needed. Concretely its intermediate anchors are
(28*27^i*16^(a-i)-8)/11 for 0<=i<=a: each has depth three for
i<a and the last has depth two. Their positivity and integrality justify
every preceding return, rather than only a formal endpoint identity.

All displayed quantities are integers at these parameters. Put

    C=88 beta-28 alpha,
    e=min(3a+2+v3(alpha),v3(C)).

For these three pairs C>0. The **complete** primitive root pair is

    A_R=9 alpha 27^a/3^e,
    B_R=(72 alpha 27^a+C16^a)/(11*3^e),
    h_R=(171 alpha 27^a+C16^a)/(11*3^e).             (4.1)

Proof of full gcd: any prime other than three dividing alpha also fails to
divide alpha E_H+2^t0 beta, since alpha,beta are coprime. At three the first
term 72 alpha 27^a has valuation 3a+2+v3(alpha), while 16 and 11 are units;
the gcd with A_raw therefore has exponent exactly the displayed minimum,
including equal-valuation cases where B_raw may have more cancellation.
There is no remaining odd factor.

The nonzero evaluation and its exact valuation are specified without
materializing huge integers:

    A_R R_a+B_R=2^t0(alpha Z_a+beta)/3^e >0,
    M_R=t0+M_Z.                                    (4.2)

The evaluation is zero modulo 2^M_Z and nonzero modulo 2^(M_Z+1),
so M_Z is exact. This
is an exact symbolic certificate and valuation proof, not a full decimal
evaluation run. It retains the same parameter and every ancestral return.

| word | a | (alpha,beta) | e | M_Z | strict upper bound on S_R |
| --- | ---: | --- | ---: | ---: | ---: |
| 2323332223 | 27494725446316 | (7068946705,10234588132) | 4 | 47 | -20621044084687 |
| 23223233 | 322381802156 | (8674795,13498764) | 0 | 39 | -241786351575 |
| 32332222322 | 305227296673196 | (21517907067,29344696268) | 0 | 46 | -228920472504848 |

These integer bounds require no floating-point large-power evaluation:
171 alpha/(11*3^e)>=1, C>0, and 27^4>2^19 give

    h_R>=27^a,
    S_R < M_Z+3-3a/4.

The author check verifies the modular occurrence and valuation,
and tests (4.1)-(4.2) by full integer arithmetic at manageable parameters.
The mathematical proof above supplies the large-parameter identities.

## Two words directly after Z_a

The following formulas are conditional on occurrence of the indicated word. For H_a before a local word, put

    Y_a=(171*(27/16)^a-28)/88.

The exact one-period loss is

    Lambda=log2((A Y_a+E)/(A+E))-c log2 3.

For 23223233, (A,E,g)=(3218348945,5182797284,371) and c=2.
For 32332222322, (A,E,g)=(2404426874857,2994024338200,3017)
and c=4: a terminal depth-two block matches and the remaining mismatch
contributes another factor nine. Both losses grow as
(3log2 3-4)a+O(1). This is not an actual occurrence at an unrelated a.
The 23w fixtures in the table provide the nonvacuous occurrences and
their different full-prefix accounting.

**Scope:** complete within the specified finite and symbolic domains. The tested occurrences do not provide a supplier and do
not refute one on a fixed hypothetical infinite orbit.

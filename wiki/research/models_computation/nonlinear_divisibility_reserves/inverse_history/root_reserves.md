---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/root_reserves
title: "Root compensation and three guarded floors"
desc: "Invariant root credit gives a total natural candidate; strict payment retains three separate exact ordinary-integer floor problems."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Root compensation and three guarded floors

***

For the first block map let R_*(t)=H(t^100)-200B(t)+105r(t), with the
actual inverse root s(t). The root is invariant on every edge, so any
integer function g(s) may be added without changing raw payment. Choose

```text
X(t)=R_*(t)+100H(s(t))^2,               S_quad(t)=[X(t)]_+.
```

This is total and natural before payment is proved. Since X drops by at
least 2, S_quad pays on an edge exactly when X(source)>=1. A sufficient
stronger condition is X>=0 at every positive vertex, including terminals;
under that condition each edge retains a payment at least 2. A negative
X at a terminal vertex alone need not refute strict payment.

The exact expansion from the actual root gives

```text
R_*(t)=100 log_2 s-(200-100alpha)B+105r+e,
100 log_2(106/115)<=e<=1,              alpha=log_2(243/128).
```

Thus a root-credit floor needs control of the weighted length
(200-100alpha)B-105r by a proved function of that same root. An invariant
quadratic credit, with free constants, is equivalent to a stopping bound
quadratic in log(source). One direction uses the natural initial rank;
the other uses raw debit at most 200 per edge. No strict logical
separation from a logarithmic bound is claimed, and no necessity of a
quadratic estimate for bare termination is established.

Arbitrary componentwise finite credits exist exactly if the block map
terminates on every positive integer. Defining such a credit by the future
minimum of R_* assumes the missing finiteness and is not a construction
independent of that premise.

## The bounded period guard

[[theory/models_computation/L9908_periodic_prefix_valuation/_index|L9908 defines a total F_K and a bounded check]]
of whether a future prefix remains periodic with some period at most K.
Run it at the actual root with K=H(s)^2. If it reaches an exit after L
blocks, set S_guard=100H(s)^2+L-B. Otherwise set S_guard=[X]_+.
[[theory/models_computation/L9910_guarded_root_reserve/_index|L9910 proves totality, naturalness, branch invariance and all exit-branch payment]].
The remaining exact condition is
[[theory/models_computation/L9913_guarded_ge_clock_floor/_index|nonterminal X>=1 on components whose root check fails]].

The failure branch has already generated an actual prefix of least period
greater than H(s)^2, within floor((8H(s)^2+H(s)-1)/7)+1 steps.
Large least period alone is not a proved factor-complexity or arithmetic
bound. Global payment still implies a quadratic stopping bound because
the initial rank is O(H(s)^2). The guarded formula is a concrete live
candidate, not a proof of that bound.

For s_j=88+31104*2^j, j>=7, the root has one outgoing edge and then exits.
The value S_guard(s_j)=100H(s_j)^2+1 is genuinely quadratic. By comparison,
a fixed rational sum of finite-machine transition weights on an O(H)-length
canonical word, bounded terminal outputs, and finitely many finite-valued
valuations at fixed rational centres has O(H) growth. Each nonzero centre
valuation is bounded by H+O(1), with any fixed exceptional inputs handled
separately. This explicit growth comparison explains the escape from that
additive output class; it contributes no unpaid inequality.

## The 9/8 language is a separate obligation

For source x>1, block 110 has x=3 modulo 8 and image (9x+5)/8;
block 101 has x=1 modulo 8 and image (9x+7)/8. With u=x+6>=8,

```text
8u'=9u+c,        c=-1 at u=1 mod 8, c=1 at u=7 mod 8.
```

The halted x=1, u=7 is isolated. The formal affine 101 calculation at
u=7 would give 7->8 and is not an edge of the halted map. It cannot be
used in an inverse root or a literal witness.

On u>=8 the allowed predecessor is unique and decreasing. The clock
R_9=H(u^100)-100B pays at least 80 by the exact power inequality
8^100<2^20*7^100. Its root-compensated positive part is total, and its
period-guard exit branch is fully paid. The remaining positivity is
[[theory/models_computation/L9914_guarded_nine_eighths_floor/_index|the separate 9/8 floor]].
The formal fixed points u=1,-1 correspond to x=-5,-7 and lie outside
the domain. This excludes neither the positive signed control cycle nor
all infinite ordinary paths by itself.

## The 2187/2048 language is another separate obligation

Blocks 11110111000 and 11110110100 have source residues 2031 and 1647
modulo 2048, with affine constants 2363 and 2491. With u=x+17>=18,

```text
2048u'=2187u+128e,        e=0 at u=0 mod 2048,
                        e=1 at u=1664 mod 2048.
```

Its predecessor is again unique and decreasing. The clock
R_11=H(u^100)-100B pays at least 90, using
19747^100<2^10*18432^100. The guard has its own proved exit branch and
[[theory/models_computation/L9915_guarded_eleven_step_floor/_index|its own open failure-branch floor]].
The formal fixed point u=0, x=-17 is outside the positive domain.

Each of the three native languages grows geometrically along an infinite
positive path, so a whole termination proof would exclude it. No converse
to a Z-number-to-path implication is used.
There is no proved implication between the three floors, and proving all
three would still leave the full-unit adjacent/Q2 construction open.

## Published questions and the direction of the implications

Write DM(p,q,S) for termination of v -> ceil(pv/q) on every positive
integer, stopping when v mod q leaves S. This is the problem posed in
Section 1, equation (1.1), pp. 1837-1838 of
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas and Mossinghoff, Lower bounds for Z-numbers, Math. Comp. 78 (2009), 1837-1851]].
The definition alone gives the following exact specializations of the
three bare block exclusions; it supplies no quadratic stopping bound.

| Block map coordinate | Ceiling coordinate | Parameters (p,q,S) |
| --- | --- | --- |
| 128t'=243t-d | v=t-1 | (243,128,{18,87}) |
| 8u'=9u+c, u>=8 | v=u-1 | (9,8,{0,6}) |
| 2048u'=2187u+128e, u>=18 | v=u | (2187,2048,{0,1664}) |

[[theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_equivalence|The first equivalence includes the original source's entry into the boundary lattice]].
For the second row, substitution gives 8v'=9v+c+1. Its allowed
residues are 0 and 6, with respective rounding remainders 0 and 2,
so it is exactly the ceiling map. The native domain is v>=7. Among
the omitted positive starts, only v=6 is permitted, and it maps to
7, which exits; hence omitting them changes no infinite survivor.
For the third row, 2187*1664 is -128 modulo 2048, so the rounding
remainders are 0 and 128. No positive v<18 lies in the allowed residues.
All three correspondences preserve one actual integer and its quotient.
Consequently the general approximate-multiplication conjecture implies
these three bare exclusions. No converse to that general conjecture,
and no implication from these particular residue cases to Mahler's
Z-number problem, is established here. Proposition 3.1 of that source
is not a premise.

The Periodicity Conjecture in
[[../library/bernstein_lagarias_1996_conjugacy_map/_index|Bernstein and Lagarias, The 3x+1 conjugacy map, Canad. J. Math. 48 (1996), 1154-1169]]
also implies all three bare exclusions. Its statement on page 3 of the
author-hosted retypeset copy is Phi(Q intersect Z_2)=Q intersect Z_2,
where Phi inverse records the orbit's parity digits. The implication
can be derived directly: the conjecture makes the parity sequence of
each integer eventually periodic, since rational 2-adic integers have
eventually periodic binary digits. For a repeated parity block of length
ell with o odd letters, write Q=2^ell, A=3^o and
Q*n'=A*n+D. The integer E=(A-Q)n+D then satisfies Q*E'=A*E.
An infinite repetition forces Q^j to divide E for every j, since A
is odd, and hence E=0. Thus the boundary repeats and the integer orbit
is eventually periodic. Each of the three growing native block paths
would contradict that consequence.

Neither this conditional implication nor the published termination
question gives the quantitative floors L9913-L9915. No reverse implication
to the Periodicity Conjecture is established, and eventual periodicity
alone does not exclude other positive cycles. These open conjectures
are context, not premises of the reserve construction.

## Controls and evidence scope

The literal signed shortcut cycles are (5,7,10) and
(17,25,37,55,82,41,61,91,136,68,34) for 3x-1, and
(13,33,83,208,104,52,26) and (17,43,108,54,27,68,34) for 5x+1.
Every state function has telescoping drop zero around them. The increasing
partial maps and decreasing positive inverse histories used here are not
hypotheses that hold on those entire control cycles. Positivity of an
isolated centre is not offered as a separator.

The finite root-compensation tests cover words through length 10 for the
first two maps and 8 for the third, with every native parity/halt guard.
They check 18434,18434,3586 edges respectively, with minimum natural
payments 2,82,90. Their minimum shifted values 2817,1825,13080 are sample
statistics, not common lower bounds. The period-guard fixtures exercise
both outcomes at small caps. At the specified quadratic cap their tested
components exit; this validates the implementation and the proved branch,
not any failure-branch floor.

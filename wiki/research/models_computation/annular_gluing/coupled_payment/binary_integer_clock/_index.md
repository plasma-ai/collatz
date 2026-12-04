---
name: research/models_computation/annular_gluing/coupled_payment/binary_integer_clock
title: "The binary integer clock"
desc: "Exact native source minima, local digit-bank obstructions and a conditional stopped bank; uniform source-height separation remains open."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-12-04T03:10:46Z
---

# The binary integer clock

[[research/models_computation/annular_gluing/coupled_payment/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/_index|comparison_tests/]]: Exact construction searches for short native dividends, repeated-window redundancy, delayed-overlap rank-one examples and a bounded recurrence screen.

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/_index|evidence/]]: Complete finite source minima, three exact rational dual certificates and same-original stopped-bank construction tests.

***

## The unpaid link

Keep one positive odd original m and write x=2^A/3^s, E=C/3^s,
S=xn=m+E and W=x(n-1). The
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|coupled lift]] consumes an integer
H>=S+x whose decrement pays 1+8 Delta j, where j(n)=floor(log2 n).
An exchange has matching gross income and liability; it creates no net income.
For H_s=K(m)-s-8j(n_s), an unrestricted finite K is still an open,
Collatz-equivalent requirement. The
[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|continuation sketch]] retains the other
unpaid domains, including arbitrary renewals and censored climbs.

The native blocks M0=1101110 and M1=1110110 have odd valuation lists
12112 and 11212 and maps 128n'=243n+287 and 128n'=243n+251.
[[theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/_index|Their normalized carry and positive W variation are bounded]],
but h blocks cost 5h odd steps. Thus the
[[theory/models_computation/L9568_binary_macro_exclusion/_index|positive-integer exclusion GE_bin]] is an
additional obligation of any whole-orbit bank. No strict logical weakening
of Collatz is claimed for this restricted language.

The proposed supplier here is
[[theory/models_computation/annular_gluing/L9313_binary_source_height/_index|GH, the uniform source-height bound k>=64^t]].
Its first test is exhaustive through 41 signed steps, but GH is open.
Three fixed local digit constructions are refuted. A finite bank is proved
conditional on GH for a stopped binary path and one continuation.

## Exact signed dictionary

Put P=243, Q=128 and R=P-Q=115. After the first native block,

\[
 n=36v-5,\qquad y=115v-9=\frac{115n+251}{36}>0,
 \qquad y\equiv106\pmod R.
\]

The binary step is Qy'=Py+R delta, with delta=0 when y=0 mod Q
and delta=1 when y=-1 mod Q. Here delta=1 denotes M0. For two
successive legal sources, set y_i=Qk_i-delta_i. Then

\[
 Qk_{i+1}-Pk_i=d_i=\delta_{i+1}-\delta_i.
\]

The complete signed transitions are:

| Phase | k modulo 128 | Next phase | d |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 69 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 59 | 0 | -1 |

The native coset additionally requires k=17 mod 115 in phase 0 and
k=79 mod 115 in phase 1. Indeed 13k-delta=106 mod 115 and
13 inverse=62 mod 115. Conversely these conditions give a positive odd
n=(36y-251)/115 with the literal block valuations. Nonzero d alternate.
The unlabelled three-residue set alone is not the dynamics.

Pulling back t signed steps gives

\[
 Q^t k_t-P^t k_0=\sum_{i<t}d_i Q^i P^{t-1-i},\qquad
 k_0\equiv-\sum_{i<t}d_i Q^iP^{-i-1}\pmod{Q^t}.
\]

There are two continuations per phase-labelled cylinder. The native
condition is an additional congruence, not a consequence of coset invariance.
For example y=128 has a legal step but lies in coset 13 rather than106.

## Real and 2-adic limits

On a hypothetical infinite integral path define

\[
 \xi=y_0+\frac RP\sum_{i\ge0}\delta_i(Q/P)^i,\qquad
 T_t=\frac RP\sum_{j\ge0}\delta_{t+j}(Q/P)^j.
\]

Then y_t=xi(P/Q)^t-T_t and 0<=T_t<=1. Phase0 gives T_t<=Q/P;
phase 1 gives T_t>=R/P. Therefore eta=xi/Q satisfies

\[
 \eta(P/Q)^t-k_t=\frac{T_t-\delta_t}{Q}\in[-1/P,1/P].
\]

Neither phase can be eventually constant on a positive integer path:
a zero tail would require Q^h dividing y_t for every h, and a one tail
would require Q^h dividing y_t+1. The inequalities are consequently
strict, with both signs occurring infinitely often. The torus arc has
width 2/243, not 1/243. This reduction is also recorded in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|rational-base source comparison]];
it is a necessary condition, not an exclusion theorem.

In the 2-adic metric,

\[
 y_0=-\frac RP\sum_{i\ge0}\delta_i(Q/P)^i.
\]

An eventually periodic digit word makes this a rational identity whose
real right side lies in [-1,0]; it cannot equal positive y_0. This excludes
eventually periodic words only. It supplies no irrationality theorem for
every nonperiodic word.

For the elementary polynomial method, any integer polynomial
F(X)=(QX-P)G(X) with G(0) nonzero has coefficient absolute sum at least
P+Q=371: its constant and leading coefficients already contribute P and Q.
The integer-output argument based only on an error radius r can force
zero through this norm estimate only for r<1/371. Our radius 1/243 fails
that test. This is a limitation of that estimate, not of every
rational-base exclusion method.

## The source-height test and its failure point

GH says every positive native source k surviving t signed steps satisfies
k>=64^t. It would imply GE_bin by applying the same bound for every t to
one fixed source. GE_bin does not supply the quantitative rate here.
Any proved lower bound tending to infinity would suffice for qualitative
exclusion; no logarithmic restriction on the eventual whole-orbit bank is
imposed.

For N=t+1 legal y steps, put M=Q^N and y=106+Rz. Exact integrality gives

\[
 z\equiv-106R^{-1}-\sum_{i<N}\delta_i Q^iP^{-i-1}\pmod M. \tag{H}
\]

The complete half-sum minimization in
[[theory/models_computation/annular_gluing/L9314_finite_binary_source_height/_index|L9314]] proves GH only for
0<=t<=41. It enumerates two halves of the 2^N words and uses a cyclic
successor query to minimize the resulting residue. At N=42 each half has
at most 2^21 entries. A separate phase-cylinder recursion checks all minima
through t=16, and direct scans check the first two. All witnesses retain
their one positive integer source throughout the replay.

| Signed steps t | Least k | Least y |
| --- | --- | --- |
| 0 | 17 | 2176 |
| 1 | 2432 | 311296 |
| 2 | 232379 | 29744511 |
| 12 | 533136609745333306320837 | 68241486047402663209067136 |
| 16 | 4501506831203920784881020102597 | 576192874394101860464770573132416 |

Two simpler repairs are false. Without the native coset, phase 1 k=59
maps to phase 0 k=112, and 59<64. A prohibition of two consecutive zero
lift digits fails on the native source

\[
 k=20377265366375274246235853441979,
 \qquad \delta_0\cdots\delta_{17}=101101010100001000.
\]

This k has 15 base 128 digits and survives 17 signed steps; its residues
modulo Q^15, Q^16 and Q^17 are equal. The N=42 minimum has 251 binary
digits, hence 36 base 128 digits, and survives 41 signed steps. Bounds on
zero lifts must therefore retain the source height.

The open input is a uniform separation of the native constant in (H)
from the correlated binary half sums, sufficient to force the least
positive source to infinity. Finite CRT compatibility, cylinder counts
and termination of tested integers do not provide it. This exact
source-sensitive optimization is a first-tested surviving mechanism;
merely increasing the finite depth is not a solution of its open link.

## Local-bank failures and a conditional consumer

[[theory/models_computation/annular_gluing/L9315_local_binary_digit_bank/_index|L9315 refutes three fixed local reserves]]:
nonnegative base 128 digit counts, and padded ordered binary windows of
width 4 or8. Their exact positive duals have 245, 18 and 258 native atoms.
The latter refutations also cover globally lower-bounded signed window
weights, by reweighting the corresponding de Bruijn graph. They do not
exclude all widths, position-dependent scores or coefficients chosen for
the actual original. Summing transitions from different integers refutes
a universal coefficient inequality; it does not construct an orbit.

The failure of local digit payment leaves (H) open. It indicates that
the missing resource must retain original height, digit positions or
longer arithmetic relations; increasing a fixed local window has no
established uniform justification.

[[theory/models_computation/annular_gluing/L9316_conditional_binary_payment/_index|L9316 constructs the conditional bank]]
with J=floor(log2 m), Ncap=2+floor(log_64(m+3)) and

\[
 K_{\rm bin}=3(m+3)+45(Ncap+1)+8J+12,\qquad
 H_s=K_{\rm bin}-s-8j(n_s).
\]

Assuming GH on the actual binary prefixes, it pays the first incompatible
edge, the maximal following valuation-at-least 2 tail and one rise. All
2,126 retained construction tests pass, including the 30 return fixtures
and the 18-block original 14038596381612258492094717403681371. This bank
is chosen once; arbitrary continuation after its paid rise is not funded.

The native 3n-1 cycles through 5,17 and native 5n+1 cycles through 13,17
retain unbounded unit-time costs. Their one-lap D values 4,2224,-36,-48
create no credit. Extending this finite bank around those cycles fails
after 86,30,66,70 laps respectively. No native-five skip-free assumption
is used.

## Standing

The dictionary and conditional implications are author-recorded. GH,
GE_bin and the all-prefix original-bank requirement remain open. The
finite theorem, exact local refutations and conditional stopped consumer
are tier0, with no independent review or Lean warrant. The
[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/_index|evidence specification]]
states exactly which finite claims are recomputed.

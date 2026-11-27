---
name: research/models_computation/native_seam_return/renewal_repairs
title: "Renewal repairs and their exceptional domains"
desc: "Boundary valuations, changed total exponent and the precise remaining decoder obligation."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# Renewal repairs and their exceptional domains

***

These are author-recorded repairs of the domain failure in
[[theory/models_computation/L8001_matched_family_renewal_obstruction/_index|L8001]].
They preserve original integer closure, actual valuations and the full charge
of [[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000]].
No changed-type cycle is assumed to exist unless explicitly stated.

## Equality beta=E

For a canonical source translate with beta=E, s_*=(3^n-1)/D has
v2(s_*)=v2(3^n-1)<=n. A same-type uniform width match still gives
p=2^d s_* even, so Dp+1 is odd. Repeating the target word does not repair
its width for n>=3: since a'_n<=E-n+1 and a_n+v>=3,
v2(p)<=d+n<=E-2, whereas a second presentation costs E bits.
The stable-family rephasing proof of L8001 used beta>E and is not claimed
to decide every rephasing at beta=E.

Allowing a larger target width at this boundary gives d=-j<0; an integral
parameter requires 2^j|s_*. But then

\[
Dp+1=(3^n-1)/2^j+1<3^n<2^E.
\]

It cannot meet the same-phase overlong congruence. Moreover beta=E can be
canonical only if D|3^n-1, hence D<3^n and E is the least integer with
2^E>3^n. This is not an adjustable equality in every higher-lift family.
Boundary rephasing and cycle decoding remain unproved here.

## Decreasing the total exponent while preserving the endpoint width

Keep n, replace E by E'=E-r, and require the target cycle's family width
to equal Q_*=2^{E-a_n-v}. This forces

\[
a'_n=a_n+v-r,\qquad D'=2^{E-r}-3^n.
\]

The complete possible range is 1<=r<=min(E-n,a_n+v-1), with D'>0.
The mod-three calculation also requires r odd for a successful coefficient-three
decoder. For an ordinary source, D'x_* is an odd integer. Apply the
unique decoder to it with n,E'; success, width and full height must each be
checked. If successful, this integer cycle is nonterminal since E'<E<2n.

For beta>=E+E', the actual parameter from the first branch satisfies

\[
D's_*+1=2^{E'}\bigl(3^n2^{\beta-E-E'}-(2^r-1)s_*\bigr).
\]

Thus it lies in the new branch's congruence domain. Conditional on a decoded
cycle at x_* and its local eligibility, one further actual branch has parameter
s_2=(3^n s_*-1)/2^{E'}. Its full intermediate charge is the same prefix
envelope applied to that cycle; no endpoint-only estimate is used.

For beta>E+E', s_* is odd and the bracket is odd, so the available depth
is exactly E'. Then

\[
D's_2+1=3^n\bigl(3^n2^{\beta-E-E'}-(2^r-1)s_*\bigr)
\]

is odd and s_2 is even. No next odd-denominator source accepts that same
parameter in an overlong branch. Thus this decreasing-E, same-width scheme
does not give sustained renewal on the stable higher-lift family.

At the tuned equality beta=E+E', extra cancellation is possible and
s_2=(3^{2n}-2^r)/D is odd. This equality is explicitly excluded from the
preceding parity argument. However D'>0 implies D>3^n. If b<=E were
the order of two modulo D, a divisor of both 2^E-3^n and 2^b-1 would
also divide 2^{E-b}-3^n, a nonzero integer of absolute value less than D;
this is impossible. Thus b>E. Since E+E'<2E, beta=kb=E+E' requires
k=1 and b=E+E'. Increasing k cannot arrange the exception. No further
renewal or decoder is supplied at that exceptional order.

This repair does spend original integrality. If the reduced odd denominator
of x_* is B, then B|D, and integral D'x_* also requires B|D'. Hence
B|2^r-1; in particular r=1 forces B=1. Rational fixed-type witnesses
therefore cannot refute this integer-only decoder. Nor does integral D'x_*
prove it has an admissible word representation.

The complete finite r ranges at every eligible named seam and the two
matched rational witnesses give 103 candidates, none both decoded and
width-matched. Forty have the wrong denominator sign. All 45 coefficient-three
positive-D' instances satisfy the conditional depth-reset identities.
This is an exact word/parameter test with a proved finite range, not a search
for arbitrary translated trajectories.

The separate tuned-order first test uses 2<=n<=32, n<=E<=2n and D>0:
234 source types and 983 positive lower-exponent pairs. None satisfies
D|2^E-1 or D|2^{E+E'}-1 respectively. This does not prove general
nonexistence of either equality. A Diophantine order-classification theorem
would be a different input, and would still not provide the integer decoder.

## What remains

[[theory/models_computation/L8002_terminal_block_completion/_index|Terminal-block completion]]
supplies the complementary repair: full cycle-height descent before integer
recovery. Its denominator test is finite and unforced by source closure;
longer native blocks are not freely available either. Repeated terminal
source words have rho_*=1-2^{2n-3}/(4^n-3^n), so their stable actual
terminal-block length is n-2, verified for n=2,...,7. The rational exception
rho_*=1 does not extend to ordinary sources with D>1.

The native branch and source-closed decoder are useful precise tools, but no
mechanism here forces an admissible smaller integer cycle or a native merge
into it. Terminal recovery remains separate. Reopening the route requires
such a supplier, not an assumption of convergence, bounded return or a
divisibility condition renamed as an existence theorem.

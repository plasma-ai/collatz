---
name: research/spine_potential/reachable_pair_potential/source_banks/cofactor_interface
desc: "Published two-logarithm bounds control a resonant recharge only with its variable rational coefficient height."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:32:56Z
---

# research/spine_potential/reachable_pair_potential/source_banks/cofactor_interface

***

Let w and v be nonempty odd-map words. Give w affine coefficients
(a,b,q)=(3^ell,b,2^A), d=a-q, and give v coefficients d'=a'-q', b'.
Put M_w(x)=dx+b and Delta=d'b-db'. On an actual w^r run, r>=1,
ending at z,

    M_w(z)=3^(ell*r)M_w(x)/2^(Ar),
    d*M_v(z)=d'*M_w(z)-Delta.

For a nonzero numerator, the complete odd endpoint guard gives
F=v2(M_w(x))>=rA+1. Write M_w(x)=2^F*u, with u odd, and e=F-rA.
If Delta=0, the odd coefficients d,d' give v2(M_v(z))=e, so there is
no recharge and no logarithm bound is needed. For the remaining formulas
assume Delta!=0. If e differs from s=v2(Delta), the new fuel is min(e,s), with no positive
recharge. At resonance e=s and delta=Delta/2^s,

    v2(M_v(z))=s+v2(d'*3^(ell*r)*u-delta).

Set alpha=delta/(d'u), D=ell*r and, using natural logarithms,
H=max(log max(|num alpha|,den alpha),log2). When alpha is not a signed
integer power of 3, the numbers 3 and alpha are multiplicatively independent.
The [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|published Bugeaud-Laurent Theorem 3 bounds this two-logarithm form with its rational coefficient height]]:

    v2(3^D-alpha) <= (48*log3/(log2)^4)*H
       *max{log(D/H+1/log3)+log log2+0.4,10log2,10}^2.

The specialization is p=2, field degree and residue degree one, g=1,
b_1=D,b_2=1, log A_1=log3 and log A_2=H. This is a published,
claims-checked input; its proof is not independently verified here. The
held transcription's Section 2 was read, and the source's theorem page
identifies the primary statement on page 4 and its setting on pages 2-4.
No new visual inspection or full proof reconstruction is claimed.

For alpha=epsilon*3^j, use the exact dependent formulas. With t=|D-j|>0,
v2(3^t-1)=1 for odd t and 2+v2(t) for even t; v2(3^t+1)=2 for odd t
and 1 for even t. At t=0, epsilon=1 is zero and must be excluded from a
nonzero-fuel argument; epsilon=-1 has valuation one. Genuine periodic
points are not silently removed by applying a logarithm bound to zero.

## Height and accumulated charge

In the U-to-V family of
[[theory/models_computation/pair_trace/L9190_cofactor_payment_obstructions/_index|L9190's determinant-funding counterexample]],

    u=(2^(h-1)+1)/9, alpha=1/u,
    v2(9u-1)=h-1.

The coefficient height grows linearly in h. Treating alpha as fixed
would erase exactly the input financing the recharge. At the next
V^r-to-(3) switch, however, alpha=13/5 is fixed and the fuel is
1+v2(13-5*9^r), bounded by the displayed O((log r)^2) estimate. Exact
modular lifts of 5*9^r=13 modulo 2^j through j=200 demonstrate unbounded
recharge with growing exponents; they do not simulate enormous physical
sources. A bound on one switch is not a cumulative payment.

The [[theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_index|single-valuation specialization forces resonance at every change]].
Thus occurrence is not an additional exceptional condition after fixing
the adjacent guards. The open input is a source-conditioned cumulative
height payment, including stored powers of 3 and their conversion into
other cofactor size. The
[[theory/models_computation/pair_trace/L9192_centered_cofactor_balance/_index|bounded real correction does not pay that creation term]].

## Periodic completion test

For a periodic word with data (a,b,q), real convergence of the parity
series requires q<a and gives sum b/(a-q). Its 2-adic sum is the same
rational number, since q/a has positive 2-adic valuation. The required
2-adic source is -b/(a-q)<0, excluding a positive integer with this
expanding periodic tail. A finite preperiod leaves a positive tail state
and gives the same exclusion. This uses the same mechanism as
[[theory/models_computation/pair_trace/L7848_maximal_run_arithmetic_limits/_index|L7848's fixed W-word divisibility bound]],
not a restriction on all aperiodic words. The tests include negative
fixed sources -1,-5,-7 for words (1),(1,2),(2,1). The positive fixed
word (2) has q>a and a divergent real series. No irrationality assertion
for a general two-completion parity series is used.

## Finite diagnostics

The shared evidence checks 902 exact resonances under a stated greedy
decomposition on 16 specified positive sources. It separately checks the
dependent formulas, modular lifts and variable-height families. Floating
evaluations of the published bound are interface diagnostics, not a
verification of its proof. A finite affine-law diagnostic through depth
13 subtracts precisely the original sources 1,3,...,63, not residue
classes. Its reported numerical total and remainder are not enclosed
against roundoff and imply no infinite-time estimate. The exact
time-zero remainder counterexample is proved by L9191 independently of
those floating diagnostics.

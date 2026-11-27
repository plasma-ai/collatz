---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/phase_product
title: Exact pair products and their phase limits
desc: A factorization retains opposite dyadic and ternary influences; annular sums and two-place decoding locate the missing power-sensitive mismatch.
tags: []
sources: []
created: 2026-10-27T11:39:02Z
updated: 2026-10-27T11:39:02Z
---

# Exact pair products and their phase limits

***

**Standing.** The identities and decoding statements below are author
derivations. Automatic destructive cancellation is false. Uniform
power-sensitive separation after coupling all templates remains open.
The [evidence](evidence/_index.md) checks complete coefficients and exact
integer annular sums, rather than numerical Fourier approximations.

## The product with every coefficient charged

For a word on depths 2,3 put T=sum(d+1), O=sum(d), E_empty=0 and
E_wd=3^d E_w+2^(T_w+d). Pair disjoint adjacent letters. A template
has pair types 22, 33, or mixed; each mixed pair has orientations 32
and 23. Freeze any unpaired last letter. All orientations of this one
template have the same T,O. Use 32 in the baseline mixed pairs.

The local deposits are E_32=136 and E_23=172. A swap after prefix
time T_p and before suffix odd count O_s changes the total carry by

```text
Delta E_i=36*2^T_p(i)*3^O_s(i).
```

These changes add because the pair times and odd counts do not change.
For N=2^T put r_0=-E_base*3^(-O) modulo N and

```text
delta_i=-Delta E_i*3^(-O) modulo N,
F(X)=X^r_0 product_i(1+X^delta_i) in Z[X]/(X^N-1).       (1)
```

The coefficient of F at a root residue is its number of template
orientations. It is always zero or one: at the first differing pair,
the difference has valuation T_p+2, strictly below that of every later
increment. Thus the 2^m orientations, for m mixed pairs, are distinct.

A terminal D guard is imposed by appending a fixed depth e=2 or3,
requiring integrality through that block, and counting only the earlier
accepted time. Freeze this appended letter. The two guard choices are
disjoint and (1) still holds at the increased precision. Every evaluation
uses the same original root, not a newly selected residue at each cut.

The matching ternary endpoint residue s_0=E_base*2^(-T) modulo 3^O
has increments

```text
eta_i=Delta E_i*2^(-T) modulo 3^O,
v_2(delta_i)=T_p(i)+2,   v_3(eta_i)=O_s(i)+2.            (2)
```

The two primes therefore expose the choices in opposite orders.
At frequency h, (1) becomes

```text
exp(2 pi i h r_0/N) product_i(1+exp(2 pi i h delta_i/N)).
```

The factor for i vanishes when v_2(h)=T-T_p(i)-3. All other
phases, including the target phase exp(-2 pi i h Z_a/N), remain.
With m mixed pairs the expanded arity is 2^m and the shifts can need
T bits. At even block length L there are 3^(L/2) templates, whose
orientation counts sum to 2^L. The values T,O vary between templates.
Neither fixed rank nor a common slope is available without further work.

## Exact dyadic annuli

Let S be the support of (1) and C_j(R)=#{r in S:r=R modulo 2^j}.
Subtracting the complete character sums at moduli 2^j and 2^(j-1)
shows that the normalized inverse Fourier contribution of the characters
of exact order 2^j is

```text
A_j(R)=[2^j C_j(R)-2^(j-1)C_(j-1)(R)]/N.               (3)
```

The zero-frequency term is 2^m/N. At a choice bit j=T_p(i)+3,
exactly half of the previously matching orientations survive, so A_j=0.
At any other bit, all previously matching orientations survive or none
does: earlier choices are already determined, and later increments are
zero at this precision.

If R belongs to S, every nonzero annulus is positive. Otherwise the
first inconsistent nonchoice bit contributes a negative annulus and
every later annulus is zero; that one negative term cancels all preceding
terms exactly. This is an exact coefficient extraction, not a sequence
of progressively forced cancellations.

The inference that ordered valuations force destructive cancellation at
an exact power is false. The actual powers a=40806, with word 3232,
and a=1778076, with word 2232232, have coefficient one and nonnegative
annuli at their actual cuts. Their accepted times 14 and 23 are far
below 4a, so these are not counterexamples to the boundary target.

## Two-place repair

Solve the simultaneous congruences

```text
r_0+sum epsilon_i delta_i=R modulo 2^j,
s_0+sum epsilon_i eta_i=S' modulo 3^ell.                (4)
```

Decode the first in increasing T_p(i)+2 and the second in increasing
O_s(i)+2. At each exposed valuation the two choices are distinct.
At prime three a third residue can reject both choices. Subtract each
determined increment and check all remaining digits, including those
at nonchoice positions. If I_2,I_3 are the exposed index sets, the count is

```text
0, if a decoder fails or the assignments disagree on I_2 intersect I_3;
2^(m-|I_2 union I_3|), otherwise.                       (5)
```

This follows because the unexposed increments vanish in both congruences.
No statistical independence is asserted. Full enumeration of the 4,096
orientations of the 105-time word 2322232332232332322232222323232
agrees with (5) on 21,600 joint queries. The power, periodic and nonpower
fixtures are checked in the same way.

At full precision the decoders select the same actual word and agree.
Its endpoint also satisfies

```text
Z*3^O/2^T <= y < (Z+4)*3^O/2^T,
22*2^T*y-(22E-7*3^O)=7*3^(k+O) for Z=Z_a, k=3a+2.     (6)
```

The extra k ternary digits in (6) remain attached to the fixed original
power. They are not new independent orientation choices. After selecting
the word, their separation from the actual interval is precisely the
open bank estimate. Each named actual fixture satisfies (6).

## Controls and the remaining link

Both retained nonpowers keep their long futures and their exact prefix
coefficients. For multiplier q and offset c, the local swap difference is
4c q^2(q-2), equal to -36 for 3x-1 and 300 for 5x+1.
The signed cycle and literal quinary prefix pass the same algebra.
Real convergence alone likewise holds for the quinary paired family.

The two-place construction is complete, but its uniform separation
conclusion is open. A successful estimate must either force a power target
to fail a nonchoice digit before the consuming horizon or bound the signed
sum after coupling the actual past measure, all templates and the real
window. Summing separate absolute values loses that phase information;
checking every full coefficient is the original count. These exact limits
do not refute the phase-sensitive estimates J or JG.

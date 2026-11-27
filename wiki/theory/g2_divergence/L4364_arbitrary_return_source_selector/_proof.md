---
name: theory/g2_divergence/L4364_arbitrary_return_source_selector/_proof
title: "Proof: Source survival and cofinal odd values on arbitrary returns"
desc: "Dyadic denominator separation preserves a source on any cofinal return set; sparse minor circuits and parity aperiodicity give later odd shifted values, without a height bound."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# Proof: Source survival and cofinal odd values on arbitrary returns

***

## Dyadic separation and finite support

If alpha were a rational combination of the f_j, the dyadic
valuation of every nonzero value of that combination would be at
least the minimum valuation of its finitely many coefficients.
But v_2(alpha_t)=-t is unbounded below. This proves separation on
S and every unbounded tail. If the row rank of the f_j is r'<=r,
adjoin alpha and choose r'+1 columns witnessing rank r'+1. Their
constraint kernel contains a rational vector on which alpha is
nonzero. Clearing denominators gives the asserted integer relation.

This applies to any finite list of coupled residue constraints:
fix a maximum clock over the whole allowed set at each of the
finitely many shifts, then select the columns. Such maxima exist
because length-s counts lie in {0,...,s}. The value, aligned value,
constant and residue-correction rows have only odd denominators.
Adding the residue row to force a zero constant does not change
the argument. This part needs no divergence or pd hypothesis.

## A bounded minor circuit on sparse starts

L4361 supplies a late tail with alignment spread at most two.
Choose m+2 allowed cuts there, separated by at least D_m; cofinality
permits this without an upper bound on the gaps. Use the m+1 rows
consisting of the initial u values and the first m aligned defects.
The first row has absolute entries below U=3z_0, and every other
row has entries at most 27. These m+1 rows on m+2 columns have a
nonzero cofactor circuit on at most m+2 columns. For a circuit of
rank r<=m+1, Hadamard gives each coefficient at most
`max(U,27)*27^(r-1)*r^(r/2)<=B_m`.
The bound also covers a selected row minor omitting the u row.
Divide by the coefficient gcd. All constraints still vanish, so
the transport and N_0=0 give N_s=0 through s=m.

Remove unsupported cuts and let T be the last remaining time. Its
complete source is

```text
A_0=sum_i gamma_i 3^O'(t_i) 2^(T-t_i).
```

The last term has valuation v_2(gamma_T)<D_m, whereas every
earlier term has valuation at least D_m. It is the unique smallest
valuation, proving A_0!=0 and the asserted exact valuation.
Since the initial u values are positive and N_0=0, at least two
coefficients are nonzero. Thus T>=D_m. The complete initial
polynomial is the nonzero `A_0(Z-z_0)`.

## Cofinal odd values without consecutive starts

All alignment factors are odd. If the shifted values of a primitive
(gamma,mu) were eventually even, reduction modulo two would give

```text
sum_i (gamma_i mod 2)(u_(s+t_i) mod 2)+(mu mod 2)=0
```

on a tail. At least one coefficient is odd. If only mu is odd this
is impossible. Otherwise the largest start with odd gamma expresses
its future parity as an affine function of a finite preceding block.
The resulting deterministic map on finitely many binary states is
eventually periodic. If the largest start is zero, the equation
directly forces a constant tail. Both alternatives contradict parity
aperiodicity. Therefore odd shifted values occur cofinally.

L4358 supplies this aperiodicity under positive divergence, without
the finite-deposit assumption. For the sparse circuit, at an odd
N_j the complete pair has

```text
A_j=3^Omega'_j A_0,
B_j=-z_0 A_j+2^(T+j)N_j.
```

Its gcd has dyadic valuation v_2(A_0), because T+j is larger.
Dividing the full gcd therefore leaves exact evaluation precision
`T+j-v_2(A_0)`. Odd content remains part of the height and is
not a second precision credit.

## Scope

Taking the allowed set to be the original shallow pd times supplies
qualitative extraction on arbitrary H2 returns. The depth bound has
not entered an estimate; only cofinality was used. The coefficients
have O(m log m) bits by this construction, not o(m). Neither cheap
unshifted odd-next selection nor growing primitive surplus follows.
Bounded signed or terminal Collatz cycles can have persistent zero
relations despite nonzero source; they fail the parity premise.

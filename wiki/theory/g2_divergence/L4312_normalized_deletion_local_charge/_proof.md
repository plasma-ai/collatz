---
name: theory/g2_divergence/L4312_normalized_deletion_local_charge/_proof
title: Symbolic lifts preserving the residual deletion index
desc: |
  A fixed finite word, preserved minor gcds and an explicit convergent continuation prove the uniform local-charge counterfamily.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# Symbolic lifts preserving the residual deletion index

This is the author proof of
[[theory/g2_divergence/L4312_normalized_deletion_local_charge/_index|L4312]].
Write $z=x+1$, with bit one for $3z/2$ and bit zero for $(z+1)/2$.
The first arrival of $z_0=28$ at two is after $L=70$ steps, with
$O=41$ one-branches and word

```text
1101111101011011101111010011101101111110011110001010100010011100001000
```

The exact recurrence $A_{j+1}=3A_j,E_{j+1}=3E_j$ at a one and
$A_{j+1}=A_j,E_{j+1}=E_j+2^j$ at a zero starts at $(A_0,E_0)=(1,0)$.
It reconstructs every value by $2^jz_j=28A_j+E_j$.
On the cuts $B=(11,14,36,42,59)$ it gives depths $(2,3,3,3,3)$.
Directly checking $3v_2(z_{t+h})-2h\le3v_2(z_t)$ through the
first arrival at two, and then the $2,3$ cycle, proves these cuts
globally pd. The same finite check shows
$v_2(z_j)<L-j$ for all $j<L$.

Let $g$ denote the gcd of value differences. At terminal scale $N=59$,
form the integer columns $(1,A_t2^{N-t},E_t2^{N-t})$ and take the gcd
$\Delta$ of their three-column minors. The exact finite calculation
gives, before and after deleting cut 11,

$$
g=4,\quad \Delta/2^N=4\cdot3^8,\qquad
g_{\rm del}=16,\quad \Delta_{\rm del}/2^N=16\cdot3^{11}\cdot83.
\tag{1}
$$

These inputs and computations are retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/_index|the evidence entry point]].
L4308 gives $d=6561$, $d_{\rm del}=14703201$, $q=8964$ and
$I=2241$. The intervening prefix has $O_{14}-O_{11}=2$, so
$\kappa=I/3^2=249$.

## An infinite family of ordinary sources

Set $K_h=82\cdot3^{51}h$, $h\ge1$. The elementary identity

$$
v_3(2^{2m}-1)=1+v_3(m)
$$

follows by factoring $X^3-1$ at $X\equiv1\pmod3$ and then removing
factors prime to three. Together with $2^{82}\equiv1\pmod{83}$ it
gives

$$
2^{K_h}\equiv1\pmod{3^{52}\cdot83}.
$$

Consequently

$$
z_0(h)=28+2^{70}\frac{2^{K_h}-1}{3^{41}}
$$

is an ordinary positive integer congruent to 28 modulo $2^{70}$ and
modulo $3^{11}\cdot83$. It follows the same first 70 bits and reaches
$2^{K_h}+1$. It then takes $K_h$ zero steps to two and enters the
$2,3$ cycle. For $j<70$ the value difference from the base history is
divisible by $2^{70-j}$, so the displayed strict depth bound shows
that every depth in the prefix is unchanged. All later depths are at
most one. Thus each specified cut remains globally pd.

## The deletion invariants are constant

The full prefix columns, and therefore
$D=\Delta/2^N=4\cdot3^8$ and
$D_{\rm del}=\Delta_{\rm del}/2^N=16\cdot3^{11}\cdot83$, depend
only on the fixed word. For any lifted source the corresponding
value-difference gcd divides $D$ or $D_{\rm del}$ by L4308's formula.
The source congruence modulo $3^{11}\cdot83$ preserves every selected
value modulo that odd modulus, since each denominator is a power of
two. Thus its gcd has no new odd prime factor among the divisors of
$D$ or $D_{\rm del}$. The first splits, which occur inside the fixed
prefix, preserve exact two-valuations two and four, respectively.
Hence $g=4$ and $g_{\rm del}=16$ for every $h$. Equation (1) then
keeps $d,d_{\rm del},q,I$ and $\kappa=249$ unchanged.

## Failure of the uniform local charge

For every $j<70$,

$$
z_j(h)=z_j(28)+3^{O_j}2^{70-j}
       \frac{2^{K_h}-1}{3^{41}}
       >\frac{2^{K_h-1}}{3^{41}}.
$$

Therefore even the whole fixed prefix satisfies

$$
\sum_{0\le j<70}\frac1{z_j(h)}
<70\cdot3^{41}2^{1-K_h}\longrightarrow0.
$$

Its subinterval sums are smaller. The positive constant $\log249$
cannot be bounded by a source-independent finite multiple of these
sums. The sources vary and converge; the argument does not refute
any estimate whose missing input is fixed-source divergence or a
source-dependent nonlocal allowance.

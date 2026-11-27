---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/guarded_boundary
title: Guarded power cylinders and the moving target denominator
desc: Exact terminal-depth congruences retain all intermediate anchors, while the last switch has the unique least three-adic valuation.
tags: []
sources: []
created: 2026-10-28T10:26:06Z
updated: 2026-10-28T10:26:06Z
---

# Guarded power cylinders and the moving target denominator

***

Let D={z>=4:v_2(z) in {2,3}} and
f_d(z)=(3^d z+2^d)/2^(d+1). For a word w, set
S=sum(d+1), O=sum d, E(empty)=0 and
E(wd)=3^d E(w)+2^(S(w)+d). The affine identity is
2^S y=3^O z+E.

For Z_N=7(3^N-1)/22 take N>=20, N=20 modulo 30 and
v_2(N) in {1,2}. The original N is fixed through every cut.

## Exact future guard

For e in {2,3}, define the odd-denominator rational

```text
g_(w,e)=1+22*(2^(S+e)-E)/(7*3^O).
```

The word is literal from Z_N with all anchors in D and terminal
depth e if and only if

```text
3^N=g_(w,e) modulo 2^(S+e+2).                    (G)
```

Multiplying the difference by 7*3^O and using v_2(22)=1
shows that (G) is equivalent to

```text
3^O Z_N+E=2^(S+e) modulo 2^(S+e+1).
```

This gives an integral terminal y of exact depth e. Every prefix
is integral: reducing the full numerator modulo its prefix time
discards later deposits and leaves an odd multiple of the prefix
numerator. At each adjacent pair of integral prefix values,

```text
3^d z_previous=2^d*(2z_next-1),
```

so the departure depth is exactly d. All prefix values are
positive by the affine formula; the depths imply they are at
least four. This proves the converse as well as necessity.

Put L=floor(log_2 Z_N)+1. The first word crossing L can have
time S in [L,L+3]. The exact exclusion target is:

**D_*(N).** No word w and e in {2,3} with
S(before its last block)<L<=S satisfies (G).

This is equivalent to fut_D(Z_N)<L, not a proof of that bound.
It keeps both the overshoot and terminal guard. A word of exact
time L need not exist at the crossing. For example z=5212 has
accepted word 2332 with cut times 3,7,11,14 and L=13. This
overshoot example is an ordinary integer, not an asserted Z_N.

The weaker congruence with target 1-22E/(7*3^O) modulo
2^(S+1) does not guarantee the endpoint. Exact power examples
passing it but failing (G) are:

| N | Accepted future | Rejected extension | S | Rejected endpoint depth |
| ---: | --- | --- | ---: | ---: |
| 20 | empty | 3 | 4 | 4 |
| 122420 | 3232 | 32323 | 18 | 0 |
| 5334230 | 2232232 | 22322323 | 27 | 1 |
| 1215047510 | 2223322223222 | 22233222232222 | 45 | 1 |

These refute only the weakened formulation. The deposit also
belongs to z=x+1: it is
E/3^O=sum_blocks 2^(S_previous+d)/3^(O_previous+d).
For one depth-two block it is 4/9, whereas the ordinary x
odd-step deposit is 5/9.

## Periodic original past

For a fixed literal past u^n, write its one-period data as
(t_p,o_p,E_p), Q_p=3^o_p-2^t_p, and keep the same C through
every future cut. The boundary endpoint is
z_0=(C*3^(no_p)-E_p)/Q_p. Its future guard is exactly

```text
C*3^(no_p+O)+Q_p E-E_p*3^O
    =Q_p*2^(S+e) modulo 2^(S+e+1).              (PG)
```

Here Q_p is odd; C need not be a unit and is not inverted.
Past positivity, the good greedy root and the first-boundary
conditions remain separate literal hypotheses.
[[theory/g2_divergence/L4758_canonical_boundary_coefficient/_index|The canonical coefficient theorem]]
supplies a representation, including n=1, but not a bound
uniform in growing primitive u,Q_p,C.

For a future common-slope alphabet put K_p=Q_p E_v-Q E_p and
G=3^(no_p+o). Then, with I=A_0q+Mp,

```text
Q_p I=Q C G q+J_p,      J_p=3^o K_p q+Q_p Mp.
```

Thus G|J_p iff G|I. When 2^delta|A_0, let Abar=A_0/2^delta,
Mbar=M/2^delta and h_p=min(v_3(Abar),v_3(Mbar),no_p+o).
Combining the actual dyadic residue at precision s with G|I
gives lattice index 2^s*3^(no_p+o-h_p). The common factor is
charged exactly. Unlike Z_N, K_p may be negative: for future
23/32 and past 23,223,233 its values are -4140,-111852,-38052.
The positive-J argument cannot be imported across that sign.

## Switch height does not disappear on reduction

For a common-slope prefix w of m macros, followed by a periodic
tail of type c, the frozen target is

```text
alpha=1-(22/7)*(E(w)/3^(om)+(2^t/3^o)^m E(c)/Q).
```

At a new switch at index m, the difference from the old frozen
target is plus or minus (22 Delta/(7Q))*(2^t/3^o)^m.
Its valuations are

```text
v_2(difference)=tm+1+delta,
v_3(difference)=h-om.
```

Switch indices strictly increase. For the three listed pairs
the first switch has lower three-valuation than either initial
target. The last switch consequently has unique minimum
valuation, and the reduced denominator of alpha has exactly
om-h powers of three. Appending a run of the same macro does
not change alpha; the charge occurs at a new switch.

This is the macro counterpart of
[[theory/g2_divergence/L4050_signed_terminal_bank_denominator/_index|L4050's signed terminal-bank denominator]].
The fully reduced target in
[[theory/g2_divergence/L4779_repeated_word_original_power/_index|L4779's repeated-word estimate]]
therefore still has height proportional to preceding time.
It cannot be assigned constant height or charged only to the
latest piece. The resulting recurrence is multiplicative in
earlier time. Taking target differences removes the original
power and records just the switch. This refutes the proposed
free additive repair, not every moving-target estimate.

The imported Bugeaud-Laurent statement retains its published,
claims-checked scope; its proof is not reconstructed here.
The fixed-dimensional Subspace premise remains conditional.
No assertion about all possible abc repairs is needed.

## Evidence and scope

The [exact evidence](evidence/_index.md) checks 30,600 guarded
cases, 3,066 switch targets and the displayed power examples.
It reconstructs the seven periodic fixtures (u,n,C):
(23,58,68),(23,59,76),(223,151,268),(223,149,352),
(223,213,940),(233,33,2512),(233,37,2044). Their futures are
empty, empty, 33, 23, 3, empty, empty; no rejected macro is
filled in. The two retained nonpowers keep their stored sources,
with bit lengths 4788 and 194032 and v_3 equal to zero and one.
They do not satisfy the exact-power premise. The native signed
cycle and literal quinary prefix are also replayed.

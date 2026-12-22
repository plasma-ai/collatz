---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/lift
title: "Keeping unused binary positions in an integer lift"
desc: |
  An auxiliary label and an integer representative allow every row
  to act without changing the low bits used by later rows.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Keeping unused binary positions in an integer lift

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [sweep](variance.md) from the initial five doublings.
Write $M=3^{n-1}$ and let $Z$ be the free coordinate after the five.
Choose an integer end time $T$ measured from this point. Logs are
binary. Let $W_0$ be independent uniform on $[2^T]$ (all indexed
intervals start at zero), and give the sweep the label
$$
                  O=2^T Z-W_0\pmod M,
$$
taking its least representative. We have $Z$ determined by the pair.
Let $D_O=\log M-H(O)$, and $\delta=\log M-H(Z)$. In particular
$$
                   T-H(W_0\mid O)=\delta-D_O .
$$

## Lifting all rows

At elapsed time $a$ and cumulative odd count $r$, put $A=3^r$.
Use integers $W$ with $A\mid O+W$ to represent current free coordinates
$X$ via
$$
            (W+O)/A=2^{T-a}X\bmod (M/A).
$$
The reference mass of each such integer is $A/2^T$. Start at $a=r=0$
with $W=W_0$. For a word of duration $d'\le T-a$, with $q$ odd
inversions and translation $t$ in
[the row formula (2)](sweep.md),
put
$$
              W'=W+2^{T-a-d'}A t .
$$
The congruence implies $A3^q\mid W'+O$ and the same representation
at the new time and count. We assume the current group always has
at least $q$ free trits, as in the original sweep. Any idle doublings
can be represented by the same formula with $q=0$ and deterministic
translation. **Every unused bit is exact**. After elapsed time $a$,
$W=W_0\bmod 2^{T-a}$ even after conditioning on the preceding
choices of rows.

Use the same [entropy minimization](sweep.md)
at each history, with input density $p$ relative to $A/2^T$ per
integer and output density $g_q$ relative to $a_q A3^q/2^T$ per integer.
All laws have finite support. Define $f$ as the minimum allowed
output density on the input support and zero elsewhere. With
$D(W)=T-\log A-H(W)$, the same argument gives
$$
    \mathbb E_p\log f=\sum_q\pi_q(D(W'\mid q)+\log(\pi_q/a_q)).
$$
Here $D$ on the right uses the updated $A3^q$. The quantity $D$
may be negative. The reference mass on the whole line is not
normalized, but the displayed identity only uses finite sums.

## A disjoint binary window

For $d'>h$ set $L=2^{T-a-d'}$, $B=2^{d'-h}$,
$J=2^{a+h}$ so $LBJ=2^T$. Partition the whole integer line as
$$
             W=z+Lj+LB\ell,\qquad z\in[L],\ j\in[B],\ \ell\in\mathbb Z.
$$
At fixed $z,j$ average $f(W)$ over all allowed integers with
weight $A/J$ per integer to form $f_z(j)$. Form $x_z(j)$ likewise
from $p$. For each $q$, subdivide by the slice $v$ of
$2^{d'}X\bmod3^q$, taking weight $A3^q/J$ on that slice. These
functions $f_{z,v}$ have uniform average $f_z$ over $v$. Let
$G_{q,z}(j')$ sum $g_q(W')$ at $W'=z+Lj'+LB\ell'$ with weight
$A3^q/J$. Then on each slice, every allowed move $t$ gives
$$
        f_{z,v}(j)\le G_{q,z}(j+A t\bmod B).
$$
Indeed this is an injection for each fixed translation and there is
no restriction on $\ell'$ beyond the necessary residue. The original
binary comparison applies since multiplication by $A$ is odd.
The [weighted maximum comparison](peak.md) also applies,
as multiplying by $A$ preserves distinctness and slice independence.
Consequently for any admissible power policy at exponent $\beta$, cap
$K$, and any nonnegative $u_z(j)$ of uniform mean at most one for
each $z$, bounded by $2^K$ if capped, we have
$$
 \mathbb E_{z,j}f_z(j)u_z(j)^\beta\le
    \sum_q a_q\mathbb E_{z,j'}G_{q,z}(j')=1.
$$
The expectation on the left is uniform. For uncapped policies
($K\ge d-h$) there is no explicit restriction on the maximum of $u$.
The original argument by superlevel integration works on these
nonnegative functions without normalization of the slice sums.

Log-sum on each fiber followed by Jensen thus gives exactly
$$
 \mathbb E_p\log(f/p)
 \ \le\ \mathbb E_{z,j}x_z(j)\log(f_z(j)/x_z(j))
 \ \le\ -\beta\,\mathbb E_p\log u_z(j).
$$
Every row gains its full test value without carry or smoothing error.
Since $z,j$ are read from the unchanged low bits of $W_0$, tests may
use the conditional starting distribution under any fixed label,
including one which does not condition on earlier rows.

The [joint density calculation](variance.md) uses these tests
on each fiber, with the same test across histories for a given
position. It bounds the capped loss once over the entire sweep.

## Endpoints

Assume for each history $W_{\rm end}$ lies in an interval of length
at most $2^T(1+\varepsilon)$, with its origin allowed to depend on
the history. For instance a row with variable translation range of
length $c2^{d'}$ contributes at most $c A2^{-a}$ to $\varepsilon$.
For constant header $h$ with $a\ge b-h+(h+1)j$ at row $j$ from
zero and $3^q<2^{35}$, $h\ge54$, one may take
$\varepsilon=c2^{h-b}/(1-2^{-20})$. Deterministic parts cancel,
and all earlier displacements retain their scale as integers.
If the final free coordinate is supported on failures of fraction
at most $2^{-X}$, there are at most $(M/A)2^{-X}$ allowed residues
and at most $2^T(1+\varepsilon)/M+1$ representatives of each.
Hence $D(W_{\rm end})\ge X-\log(1+\varepsilon+M/2^T)$.
This is the only error in the sweep.

Finally, writing $D_b$ for the mean conditional deficit of the
low $T-b$ bits given $O$,
$$
       D_b=\delta-P_b(Z)-D_O.
$$
Indeed $H(O\mid W_0\bmod2^{T-b})=H(2^b Z+U_{2^b})$ by invertible
scaling and reflection of the independent high bits. The low bits
are uniform unconditionally, proving the identity.

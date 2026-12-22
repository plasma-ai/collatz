---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/averaged
title: "One more low mark on most slices"
desc: |
  Choosing a binary move before averaging over the ternary slices
  allows a discount based on the number of missing headers.
tags: []
sources: []
created: 2026-12-20T04:37:24Z
updated: 2026-12-20T04:37:24Z
---

# One more low mark on most slices

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Keep the [variable-row proof](sweep.md),
including its actual reference weights $a_q$. A small fraction of the
low slices can prevent some moves with one extra mark. The averaging
that already occurs in the row inequality controls those exceptions.
We use the [maximum gap counts](evidence/assets/gaps.txt)
and do not need multiplicities of low moves for this argument.

Fix $q,h$ and the ordinary radius $r$. Let $k=r+1$, $j=q-k\ge1$,
and $m=d-h$. For the actual duration $h<d'\le d$, put $n=d'-h$ and
$B=2^n$. Suppose that among the $3^{k+1}$ lifts of each unit class
modulo $3^j$ to a class modulo $3^{q+1}$, at most $G$ are missing
from the $j$-mark headers of width $h$. Write
$$
 \delta=G/3^{k+1}.
$$
Include every realizable $k$-mark low move, using just one header
per slice and low move. These headers have at most 13 marks for the
entries of the [table](evidence/assets/gaps.txt), obeying the same carry
bound as in the [sweep with five doublings](opening.md).

## The availability of a fixed move

Fix the incoming unit digit $i$ and the outgoing digit $y_q$. Write
$v$ for the residue of $V=2^{d'}X$ modulo $3^q$. For the numerator
$C$ of a particular choice of $k$ low marks, the high numerator $L$
must solve
$$
    2^n L\equiv 2^{d'}i+3v-3^q y_q-3^j C\pmod{3^{q+1}}.
$$
As $v$ ranges over all $3^q$ residues, the required $L$ ranges
bijectively over all residues with one prescribed nonzero digit
modulo three. This set is a union of complete classes modulo $3^j$.
Thus the chosen move is available on at least $1-\delta$ of the slices.

Whenever it is available, the shift on the binary cube is
$$
    t\equiv 3^{-1}(2^{d'}i-3^q y_q-3^j C)\pmod B .
$$
This residue is **independent of $v$**. The same
independence holds for each move with fewer low marks, which is
always available. Define $T_0$ to be the list of shifts with at most
$r$ marks, and $T_1$ the list with at most $k$, including the formula
for every putative extra move even if it is unavailable on some slices.

## Averaging before the expansion estimate

Use the functions $f_{z,v}$, $f_z$ and $G_{q,z}$ in the variable row
inequality. In particular $f_z$ is the uniform average of $f_{z,v}$,
and every allowed shift $t$ on a slice gives
$f_{z,v}(a)\le G_{q,z}(a+t\bmod B)$. Put
$$
 b_i(a)=\min_{t\in T_i}G_{q,z}(a+t\bmod B),\qquad i=0,1.
$$
For every $a$ select a minimizing move for $b_1(a)$ before considering
$v$. Its shift is available on at least $1-\delta$ of the slices.
On all others use $b_0(a)$. As $b_1\le b_0$, this proves
$$
        f_z\le (1-\delta)b_1+\delta b_0.                   \tag{1}
$$
This pointwise estimate requires no independence of the input law
and its slice.

Let $F_l$ be the ordinary normalized binomial profile on width $m$
at radius $l$, and write
$\mathcal L_l(b)=\int_0^\infty F_l(\mu\{b>t\})\,dt$
for uniform $\mu$ on the actual binary cube. For $l=r,k$, the full
lists of shifts satisfy the translated cube theorem at the corresponding
radii, with lifting for shorter rows. Applying it to superlevel sets
in the definitions of $b_i$ gives
$$
     \mathcal L_r(b_0)\le\mathbb E G_{q,z},\qquad
     \mathcal L_k(b_1)\le\mathbb E G_{q,z}.
$$
Write $P_u=\sum_{i=0}^u\binom mi$. Then
$F_k\le C_* F_r$ with $C_*=P_{r+1}/P_r$. Indeed at every positive
node the ratio is $P_{s+1}/P_s$ for $s\ge r$, and these ratios
decrease. To see this, sum the inequalities
$\binom m{s+2}\binom mi\le\binom m{s+1}\binom m{i+1}$
over $0\le i\le s$ and use the extra term $\binom m0$.
Linear interpolation preserves the bound. By monotonicity and
convexity of $\mathcal L_k$, (1) yields
$$
   \frac{\mathcal L_k(f_z)}{1+\delta(C_*-1)}
                   \le\mathbb E G_{q,z}.                    \tag{2}
$$

Use $F_k/(1+\delta(C_*-1))$ as the profile for this $q$ in the
[policy inequality](sweep.md).
This is still concave. It takes a value at most 1 at the right
endpoint, so the policy inequality there still implies
$\sum_q a_q\ge1$. All steps involving reference measures, the cap,
history weights and the recursion use the original $a_q$. The factor
in (2) only changes the local profile comparison. Other terms can use the ordinary profile.
The variational argument with a [single cutoff charge](tangent.md)
uses the same comparison.

## Integer check

For each such term [policies.py](evidence/util/policies.py) replaces the
integer weight $A_q=2^{56}a_q$ by
$$
 \left\lfloor
    \frac{A_q P_r3^{k+1}}{P_r3^{k+1}+G(P_{r+1}-P_r)}
 \right\rfloor
$$
in the power comparison, rounding down. The remaining test is the
[binomial polygon test](headers.md).

The [gap table](evidence/assets/gaps.txt) gives $q,j,h,G$ in each row.
Its [replay](evidence/util/gaps.cpp) uses the [earlier recurrence](headers.md)
in classes $a$ modulo $3^5$. The bit index is $(L-a)/3^5$, so missing
indices of a fixed residue modulo $3^{j-5}$ count exactly the gaps in
a single class modulo $3^j$. Shifting all positions by $132-h$
permutes these classes, leaving the maximum unchanged. Multiplicities
of the original moves are immaterial for this check.

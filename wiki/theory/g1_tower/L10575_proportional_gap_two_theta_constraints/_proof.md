---
name: theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_proof
desc: Separate scalar descent of both theta terms imposes a simultaneous Pade system and yields finite low-degree exclusions.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_proof

***

## Necessary equations for the actual sources

Use the direct source definitions of
[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563]]:
$h\ge6$, $m=\lfloor18h/5\rfloor$, $D=\lfloor h/6\rfloor$,
$-D\le\delta\le D+1$, $m_0=m-\delta$, $m_1=m+\delta$.
Let $A=\sum U_\delta P_\delta$ satisfy the five scalar descent
identities, where the input polynomials have degree at most $d$.
Write $F_0=\pi A$ and
$\Phi_s(u)=\pi\Theta_{ur}(z_s)$ for $s=0,1$.

Each separate theta series has field support in
$\{0,3,8,11,15,16\}$. Indeed its $n$th field exponent reduces to
$3n(n+4)$ modulo $20$, with the same residue for either $s$.
Therefore the five descent equations imply separately
$\pi(A\Theta_{ur}(z_s))=F_0\Phi_s$.

Let $G_s$ be the projected sum of the correspondingly normalized,
separately truncated theta numerators. It is distinct from the combined
bank numerator. Put $z=D+1$ and

```text
J=binom(m+z,2)+(h-z)(h-z+1),
kappa=binom(m+h+1,2)-h(h+1)-z^2.
```

Then

```text
deg G_s <= J+d,
F0 Phi_s-G_s = 0 modulo u^kappa,  s=0,1.              (1)
```

The remainder order is the minimum of the normalized orders in L10563.
Integer polynomial inputs cannot lower it. For completeness, the
numerator degree bound can be checked before any field cancellation.
Select $i_0,i_1$ roots from the two strings and put $i=i_0+i_1$.
Their largest twisted exponent is

```text
k=i(m+h)-(i0^2+i1^2+i^2)/2.
```

The largest theta index is $j=m_s-i\ge0$. After expanding
$k+\binom j2$, the dependence on each count is
$(h+m-m_s)i_s-i_s(i_s-1)/2$.
For $m_s=m+x$, put $b=h-x$. Its unrestricted maximum at $i_s=b$
or $b+1$ gives
$\binom{m+x}{2}+b(b+1)$.
For $m_s=m-x$, the two count limits are $h-x,h+x$; maximizing at
the endpoints gives at most

```text
binom(m-x,2)+h^2+2hx-x^2+h <= binom(m,2)+h(h+1).
```

The inequality follows from $m>2h$ and $x\ge0$. The first displayed
maximum increases by $m-2h+3x>0$ when $x$ is increased by one, so
its maximum over all windows is $J$. This proves (1).

In particular, a scalar output of degree at most $\ell$ satisfies

```text
[u^k](F0 Phi_s)=0 for J+d<k<kappa, s=0,1.             (2)
```

The coefficient of $u^{\binom n2}$ in $\Phi_s$ is

```text
pi(t^[26 binom(n,2)+(295-20s)n])
 /a^[binom(n,2)+(11-s)n],
```

adding both $n=0$ and $n=1$ at degree zero. All denominators are
powers of $a$. Also
$J=(4673/600)h^2+O(h)$ and
$\kappa-J=(127/72)h^2+O(h)$.
The two necessary zero intervals are therefore long, but their row
count alone is not a rank theorem.

## Finite rational exclusions

Over $\mathbb F_p[u]$, $p=1000000007$, truncate the two series
modulo $u^\kappa$. The module of triples satisfying the two
congruences in (1) has row basis

```text
(1,Phi_0,Phi_1), (0,u^kappa,0), (0,0,u^kappa).
```

Write $B=J+d$ and use the shift $(B-\ell,0,0)$. Polynomial row
reduction is unimodular. When the three nonzero rows have distinct
leading positions, their shifted degrees $b_i$ are predictable: in a
polynomial combination the term of greatest shifted degree and greatest
leading position cannot cancel. Consequently the dimension of triples
with all shifted degrees at most $B$ is

```text
sum_i max(0,B-b_i+1).                                (3)
```

If $B<\kappa$, a triple with first coordinate zero in this degree
range is zero. Thus (3) is exactly the nullity of (2) over the finite
field. The evidence verifies every reduced row's two congruences,
strict leading-term decrease during reduction, and determinant a
nonzero constant times $u^{2\kappa}$. It also checks the dimension
independently by a dense coefficient matrix for $h=6$.

| $h$ | $a$ | $d$ | $\ell$ | Nullity modulo $p$ |
| ---: | --- | ---: | ---: | ---: |
| 6 | 3 | 20 | 61 | 6 |
| 6 | 3 | 40 | 61 | 26 |
| 12 | 3 | 120 | 216 or 244 | 8 |
| 12 | 3 | 180 | 216 | 79 |
| 18 | 3 and 5 | 180 | 550 | 0 |
| 24 | 3 and 5 | 240 | 979 | 0 |
| 30 | 3 and 5 | 300 | 1530 | 0 |
| 60 | 3 and 5 | 600 | 6120 | 0 |
| 120 | 3 and 5 | 1200 | 24480 | 0 |

Since $p\nmid a$, reduction is legitimate. A zero nullity certifies
full rational column rank as well. Thus for each of the last five
orders and either multiplier, no direct descent input of degree at most
$10h$ has a nonzero scalar output of degree at most
$\lfloor17h^2/10\rfloor$.

Positive nullity modulo $p$ does **not** prove rational feasibility,
let alone source membership. The finite zero results refute an
all-order supplier at these specified parameters. They do not refute
an unbounded subsequence, a different fixed coefficient of $h$ in the
input degree, or the uniform rank condition by another cutoff.
No cofinal normality theorem is asserted.

## Actual-source tests, repair and controls

The degree majorant is independently enumerated over the selected-root
counts at $h=6,12,18,24,30,60,120$. For the two actual integral flat
inputs in [[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_index|L10576]],
the reconstructed rational products $F_0\Phi_s$ modulo $u^{332}$
have degrees $275,287$, both at most $J+d=287$.
Thus these conditions do apply to genuine source inputs.

The finite obstruction motivates retaining the high-degree terms while
constraining a long initial coefficient block. L10576 proves the
corresponding conditional consumer. Its useful integral height supplier
remains open; rational feasibility is not that height bound.

Changing $\eta$ changes the combined bank numerator's sign but neither
matrix in (2). The two multipliers are both tested. These are auxiliary
polynomial constraints, not exclusions of the cyclic control roots
$8=9-1$ or $32=25+7$. The $5x+1$ chart still requires
$2^dM\equiv\eta\pmod3$. No target proof or verification promotion
is inferred from these finite calculations.

---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/prescribed_directions
title: Prescribing a root-free direction at full integer cost
desc: Exact low-degree prescriptions pass finite sign and paid-gain tests; the uniform H1 integer lifting estimate is open and a generic version is false.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T13:47:48Z
---

# Prescribing a root-free direction at full integer cost

***

The [[theory/g1_tower/L3509_critical_height_source_cost/_index|critical-height theorem]]
supplies inexpensive nonzero evaluated polynomials. The additional task is
to prescribe a direction that misses the original positive bank. The
following construction has exact finite successes, but no uniform height
bound on arbitrary H1 prefixes.

For $J>0$ require

$$P(x,z)=cz+\sum_{k=1}^D\sum_{j=J}^La_{kj}x^jz^k-B(x),\qquad c\ne0,$$

where $B$ is the truncation through $L$ after setting $z=f(x)$, and
the remaining contact equations vanish through $N>L$. All coefficients,
including $c$, are integers. The condition $c\ne0$ is an obligation
on a kernel vector; it is not implied by homogeneous dimension counting.

Put $q=2/3$, $F_L=\sum_{i\le L}f_iq^i$, and

$$E_b=\sum_{k,j\ge J}|a_{kj}|q^j
\left(b^k+\sum_{i\le L-j}[f^k]_iq^i\right).$$

The [[theory/g1_tower/L3511_prescribed_direction_guard/_index|finite sign theorem]]
says $E_b<|c|(1+F_L)$ forces $P(q,-Z)$ to have sign $-c$ throughout
$1\le Z\le b$. A source satisfying this and the full paid inequality
is an original-bank certificate. No real infinite series value enters
the argument.

## Exact finite witnesses

The inputs in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/_index|evidence package]]
are the complete literal source coefficients. Its direct arithmetic
reconstruction checks formal contact, full content, rational residual order,
literal cost, and the stated sign bound. Here a gain floor $h$ means
$2^h\le\mathcal G_b<2^{h+1}$, not an estimate from floating logs.

| Word | $L$ | $D$ | Formal contact | $J$ | $b$ | Exact $T$ | Correction ratio bound | Gain floor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Strict Thue-Morse | 60 | 3 | 181 | 15 | 16 | 197 | $<0.568$ | 77 |
| Strict Thue-Morse | 100 | 3 | 301 | 25 | 16 | 326 | $<0.189$ | 144 |
| Strict Thue-Morse | 160 | 3 | 481 | 40 | 16 | 511 | $<0.416$ | 233 |
| Complete Thue-Morse filler, graded | 120 | 2 | 169 | 24 | 16 | 229 | $<0.158$ | 15 |
| Digit bank seven | 60 | 3 | 181 | 15 | 16 | 181 | $<0.084$ | $-9$ |

The last row is genuinely sign guarded but fails the paid inequality.
Its actual dyadic bank is seven. Thus a real direction with a sign guard
does not resolve the integer height problem.

Two full-source witnesses give larger finite interval exclusions:
strict Thue-Morse has $L=120,D=2,T=351,b=2^{40}$ and gain floor
$74$; the complete filler has $L=80,D=2,T=283,b=1024$ and gain
floor $89$. Both image polynomials have coefficients of one sign.
The first excludes calibration banks $M\le2^{38}$ because
$x_0=4M-1$. These are finite exclusions, not cofinal coverage.
A graded filler source at $L=180,D=2$, formal contact $271$, has
$T=362$, a coefficient sign guard at $b=16$, and gain floor $48$.

The degree-twenty first tests use blocks $d_j=j+4$ and
$g_j=\lfloor\log_2(3^{d_j})\rfloor-d_j$, or one larger.
Both have critical growth because
$G-\log_2(3/2)S=O(\sqrt S)$. Starting with $L=8,N=16$, the retained
exact quotients have $(\ell,\text{contact},T)=(4,13,20)$ and
$(5,14,20)$, with gain floors $7$ and $6$ at $b=16$ and no roots
in that interval. Arbitrary common factors in these finite witnesses
are divided only after recomputing contact, degree and residual order.
These words are not claimed to have integer realizers. The analogous
degree-twenty digit-series witness retains its actual bank seven.

## How the direction is selected

The integer contact kernel is obtained with row Hermite reduction and
its integral transformation. Weighted integer lattice reduction proposes
a basis of complete literal sources. A real linear program in that basis
proposes $c=1$ while minimizing $E_b$. Its output and optimum have no
proof standing. A common power of two rounds its coordinates to an integer
combination of the exact kernel basis, preserving formal contact. Every
claimed result is then checked from the resulting integer coefficients.
The retained witnesses therefore suffice without replaying this discovery
search.

Basis rows with $c=0$ must be retained: they can change the correction
while keeping the prescribed constant. Omitting them restricts the search
without mathematical justification. A failed finite search, including an
ungraded filler search, is not a lower bound on the best possible lift.
Graded columns offer a tested repair, but their successful finite witnesses
do not establish a uniform estimate. A computation that produces no output
provides no failed inequality or root result.

## The exact missing input

A convenient sufficient theorem would construct, at cofinal $L$, a
source of this prescribed form with coefficient height at most
$2^{\varepsilon L}$, $J=\theta L+O(1)$, and

$$\varepsilon<\theta\log_2(3/2),\qquad
\liminf N/L>\log_2 3+\varepsilon.$$

The critical-growth bound then makes the correction tend to zero and
the paid gain tend to infinity, as L3511 proves conditionally. Ordinary
counting supplies a short vector that may have $c=0$. A small gcd of
the projection to $c$, a real cone with interior, or a product of
successive minima does not bound the height of an integer lift with
$c\ne0$. The
[[theory/g1_tower/L3504_volume_confinement_rank/_index|volume-confinement counterexample]]
rules out that particular cheap-direction inference.

The digit bank makes the missing condition quantitative. For fixed $D$
and $b\ge7$, any root-free contact source on that series has

$$H\ge\frac{2^{N+1}}{3^LC_{D,b}},\qquad
C_{D,b}=3\sum_{k=1}^D(b^k+3^k).$$

Thus a generic critical-growth prescribed-lift theorem is false when
$N/L>\log_2 3$. The candidate repair must use the actual tending
pd-depth structure. The next test is to estimate the cost of a nonzero
prescribed projection jointly with its high-degree correction on complete
pd prefixes, retaining all shallow fillers, and compare it with the
digit-control lower bound. The finite strict and graded-filler witnesses
show this construction can pass both requirements simultaneously. They
do not show that H1 forces it to pass.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/_index|evaluated-contact alternative]] retains the same numerator and sign guard while replacing high formal
coefficient contact by one certified dyadic prefix congruence. Its
prescribed-coordinate projection is surjective, and exact finite witnesses
pass both costs. The H1-specific bound on the size of that integer lift
remains open; neither projection surjectivity nor past-anchor congruences
supplies it.

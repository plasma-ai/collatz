---
name: research/g0_cycles/higher_support_literal_descent/paired_return_packets/failures
desc: "Exact failed reflected-coefficient and quadratic projections, corrected two-sided admission, and the source information that survives word coordinates."
tags: []
sources: []
created: 2026-10-29T07:07:11Z
updated: 2026-10-29T07:07:11Z
---

# research/g0_cycles/higher_support_literal_descent/paired_return_packets/failures

***

## A closure predicate does not remove the source selector

For an actual source factor $u$ of length $l$ and total $s$,

$$
2^s(x_{i+l}-x_i)=bC(u)-(2^s-3^l)x_i.
$$

Since $2^s-3^l$ is odd, endpoint divisibility is equivalent to
$2^s-3^l\mid bC(u)$. This word predicate is correct, but the inference
that it removes every source-conditioned supplier is unproved. The
source still determines WHICH words occur as actual factors. Full
ordinary source admission could force such an occurrence. This is the
open supplier, not a conclusion refuted by a coordinate change.

Native125 through899 has the actual factor $(1,1,3)$ at phase7, with
endpoints17371 and14731. Its determinant5 divides their difference
$-2640$, and its closed target is $(475,775,1225)$. Each target phase
has gcd25 with125, and its normalized unit conductor is5. This refutes
the extension requiring a target coprime to native forcing, not
[[theory/g0_cycles/literal_compensation/L10621_fold_or_actual_factor/_index|the stated open fold-or-factor coupling]].

## Both normalized quotients are necessary

For an even split $(K,A)=(2k,2a)$, let
$d_i=\sum_{j<k}e_{i+j}-a$, $z_i=2^{d_i}x_{i+k}$,
$\nu_i=(x_i+z_i)/b$, $\mu_i=(z_i-x_i)/b$,
$D_0=2^a-3^k$, $E=2^a+3^k$, and let $B_i$ denote the actual
half word beginning at $i$. Exact substitution gives

$$
D_0\nu_i=C(B_i)+2^{d_i}C(B_{i+k}),\qquad
E\mu_i=C(B_i)-2^{d_i}C(B_{i+k}),
$$

$$
2^{e_i}\nu_{i+1}=3\nu_i+1+2^{d_i},\qquad
2^{e_i}\mu_{i+1}=3\mu_i+2^{d_i}-1.
$$

At negative $d_i$ these are DYADIC coordinates. Ordinary admission
makes them elements of $\mathbb Z[1/2]$, or makes their multiples
by $2^{\max(0,-d_i)}$ integers; it does not make the unscaled values
integers. Native233 through647 has
$\nu_0=11051/1864$, $\mu_0=3/8$. Native59 through217 has
$\nu_0=15/2$, $\mu_0=17/118$. They exhibit opposite one-sided
admissions. If a native source has $\gcd(b,x_0)=1$ and both
quotients are dyadic at that phase, then
$(\nu_0-\mu_0)/2=x_0/b$ is dyadic. As $b$ is odd, this forces
$b=1$. Dropping either quotient changes the source domain.

## Integral reflected coefficients discard available native folds

For $r_i=(n_i+\lambda_i m_i)/2$ with $n_i=x_i+z_i$ and
$m_i=z_i-x_i$, the row forcing $b2^{h_i}$ requires

$$
2^{e_i}\mu_{i+1}\lambda_{i+1}
=2^{h_i+1}-1-2^{d_i}+3\lambda_i\mu_i,
\qquad \lambda_k=-\lambda_0. \tag{1}
$$

The exponent is $h_i+1$. The existence of a rational signed clock
does not imply integer, or even dyadic, $\lambda_i$.
For each native233 source through647,727,1015, all positive words of
reduced counts $(8,13)$ give exactly120 admitted marked rotations,
forming15 classes. A target word fixes its lifted heights up to a
common integer translation: accumulate $f_i-e_i$ over the full source
and subtract the minimum. None gives dyadic coefficients at that
normalized scale.

Allowing a global scale $r\mapsto2^t r$ leaves the odd target unchanged.
After clearing powers of two, its odd-denominator tests have the form
$a_i2^t\equiv c_i\pmod{q_i}$, with odd $q_i$. Thus all integer scales,
positive or negative, are covered by one period of 2 modulo
$\operatorname{lcm}_i q_i$. For these three sources the modulus is3495
and the period116. The sources through647 and727 fail at EVERY scale
and every target alignment. Through1015 exactly one marked target
succeeds; its first nonnegative scale is22 and all coefficients there
are integers:

```text
word   = (1,1,1,1,5,2,1,1)
target = (2935,4519,6895,10459,15805,1489,1175,1879)
h      = (0,0,0,0,0,2,3,3), before adding 22
lambda = (845341199,-650783113,-330983961,-251034173,
          -227608477,-214431523,-338424499,-541191179)
```

Every row of (1) and its seam hold. Original rank falls from
$(16,11005)$ to $(8,15805)$: the larger maximum does not prevent
period descent. Native295 through2093 has modulus6325 and period220;
every reduced target and alignment fails at every scale. Native59 has
no reduced target in the checked $(3,5)$ class. These are native
obstructions to the proposed coefficient restriction, not an
ordinary-only no-selector theorem. The packet construction avoids
requiring integer $\lambda$.

## Quadratic projection does not supply an ordinary seam

The balanced even-period, odd-total half-fold takes values in
$\mathbb Z[\sqrt2]$, as in L2385. For $p+q\sqrt2$ its inverse strands
are $p+2q$ and $p+q$. An odd quadratic exponent exchanges them.
An odd total exponent therefore restores the original ordinary period,
not a closed ordinary half-period.

On an odd quadratic edge the rational coordinate of the next phase is
$3q/2^t$. If integral, it is divisible by3. No integral $3x+b$ cycle
with $3\nmid b$ contains a phase divisible by3, since reduction of
the preceding edge modulo3 excludes it. Hence the trace projection
does not give the proposed literal cycle. A linear projection
$p+cq$ with unit forcing can follow an odd edge by exchanging
$c=1$ and $c=2$, but the odd number of exchanges leaves its half seam
unpaid.

The norm $N=p^2-2q^2$ obeys

$$
(-2)^f N_{i+1}=9N_i+6bp_i+b^2.
$$

For a positive quadratic embedding and $b>0$, all norms cannot be
positive: that would make all conjugate coordinates positive, whereas
an odd exponent gives a negative left coefficient and positive right
side in the conjugate row. Absolute norms evade this sign issue but
do not preserve literal edges. Native47 has source
$(85,151,125,211)$ and word $(1,2,1,3)$. Its quadratic coordinates
are $(45,40),(91,60)$, with exponents $(2,5)$ and absolute norms
1175,1081. The first two native iterates from1175 are893,1363;
neither is1081. A fixed norm on a different control may also be a
trivial cycle, which cannot pay nontrivial ordinary descent.

## A changed boundary is a tested repair

The A/B chart $T=(1313Y+1181)/108$ gives C a nonintegral carry
$85945/9$. Clearing that denominator by appending B still does not
make its forced carry a positive word: its final exponent would be
$-1$. This is a failure of that chart. A distinct A/C buffer closes
its class, and the mixed chart in
[[theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent/_index|L10623 closes B and CB at the same boundary]].
The complete singleton B/C obstruction in
[[theory/g0_cycles/literal_compensation/L10624_common_boundary_obstruction/_index|L10624 explains why that boundary change matters]].
Neither obstruction prohibits the successful compound-return
construction or supplies general source coverage.

A retained library of21 certified A/B buffers and four A/C buffers
cannot be joined solely by shifting counts. For a literal transition
$T_2\circ F=L_w\circ T_1$, slope comparison forces
$u_2/u_1=2^r3^s$ for integers $r,s$. The libraries have disjoint
slope cores after removing powers of2 and3. All25 fixed buffers and
this exact comparison are retained under `evidence/assets/buffer_libraries.json`
and replayed; no completeness of these libraries is asserted. The
mixed B/CB chart is a different, compatible construction.

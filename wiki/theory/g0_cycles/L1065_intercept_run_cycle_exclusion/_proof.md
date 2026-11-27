---
name: theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_proof
desc: "Admissibility, a three-term norm bound, an effective finite remainder, and the exact staircase rotation interface."
tags: []
sources: []
created: 2026-10-24T20:30:00Z
updated: 2026-10-24T20:30:00Z
---

# theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_proof

***

Write $\Delta=2^A-3^K$, $\alpha=2^{1/K}$ and
$R=\mathbb Z[1/2][\alpha]$. Negative powers of $\alpha$ require
this localization; the unnormalized word polynomial need not belong to
$\mathbb Z[\alpha]$.

## Consuming integrality and admissibility

Suppose that $\Delta\mid\rho(e)$. All rotated numerators are odd
and satisfy $2^{e_j}\rho_{j+1}=3\rho_j+\Delta$.
Consequently $x_j=\rho_j/\Delta$ are positive odd integers with
exactly the prescribed valuations. If any $x_j=1$, exact iteration
forces every letter to be 2; that contradicts $\gcd(A,K)=1$ for
$K\ge2$. Thus every $x_j\ge3$, and

$$
2^A=\prod_{j<K}(3+1/x_j)\le(10/3)^K<4^K.
$$

In particular $K<A<2K$. This bounds the mechanical **base** letters
by 1 and 2, not the changed letters. Put $m=A-K$ and
$p=K-s-L$, $q=K-s$, so $1\le p<q<K$.

In this range, the changed word is admissible if and only if
$q\le m$. Indeed an intercept $r=Aj\bmod K$ has mechanical
letter 1 for $r<K-m$ and letter 2 otherwise. A raised prefix can
make its outgoing letter smaller only when its successor leaves the
raised interval. If $s<K-m$, take the largest raised intercept
$r<K-m$. If the raised interval ends at or below $K-m$, its
successor $r+m$ is outside the interval by maximality. Otherwise
$r=K-m-1$ and $r+m=K-1$, also outside since $s+L\le K-1$.
This exit subtracts one from a letter 1 and gives zero. Conversely, if
$s\ge K-m$, every possible exit subtracts one from a letter 2,
and all other changes preserve positivity. The condition
$s\ge K-m$ is exactly $q\le m$.

## Compression and norm

By [[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053]],
with $\beta=\alpha^A-3$ and
$F=\sum_{j<K}\alpha^{KE_j-Aj}$, integer closure is equivalent to
$F\in\beta R$, and $R/(\beta)\cong\mathbb Z/\Delta\mathbb Z$.
The base exponents are the permutation $-(Aj\bmod K)$, so

$$
\alpha^{K-1}F
=S+\sum_{i=p}^{q-1}\alpha^i,
\qquad S=\sum_{i=0}^{K-1}\alpha^i,
\qquad (\alpha-1)S=1.
$$

Multiplication gives

$$
f=(\alpha-1)\alpha^{K-1}F=1-\alpha^p+\alpha^q.
$$

Both multipliers are units in $R$. The polynomial $X^K-2$ is
Eisenstein and $\deg f<K$, so $f\ne0$. Its constant coefficient
is odd, so its field norm is an odd integer. Thus closure implies
$\Delta\mid |N(f)|$; the divisor is the entire conductor.

Fourier orthogonality over the $K$ embeddings, followed by
arithmetic-geometric mean, gives

$$
|N(f)|\le
\left(1+4^{p/K}+4^{q/K}\right)^{K/2}
<\left(1+2\,4^{m/K}\right)^{K/2}<3^K.
$$

The last inequality uses $m<K$. Let $B=\operatorname{bitlength}(3^K)$.
If $A\ge B+1$, then $\Delta>3^K$ and divisibility is already
impossible. Only the first positive cell $A=B$ remains.

In that cell $m/K<\log_2 3-1+1/K$. For $K\ge9$,
$4^{1/K}<7/6$, since $7^9>4\cdot6^9$. Hence

$$
1+4^{p/K}+4^{q/K}
<1+\frac92\,4^{1/K}<\frac{25}{4},
\qquad |N(f)|<(5/2)^K.
$$

## Effective tail and complete remainder

The precise consumed version of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] is

$$
\left|\log_2 3-\frac{A}{K}\right|
>\frac{1}{360K^{143/10}}.
$$

It uses Rhin's published Proposition with the qualification on the
claim card. Put $\Lambda=A\log2-K\log3\in(0,\log2)$.
Then $\Lambda>\log2/(360K^{133/10})$. Since
$1-e^{-\Lambda}>\Lambda/2$ and $\log2>2/3$,

$$
\Delta=2^A(1-e^{-\Lambda})
>\frac{3^K}{1080K^{133/10}}.
$$

The exact integer comparisons

$$
6^{5000}>1080^{10}5^{5000}500^{133},\qquad
6^{10}500^{133}>5^{10}501^{133}
$$

prove $(6/5)^K>1080K^{133/10}$ for all $K\ge500$: the first
starts the induction and the ratio of successive quotients is increasing
in $K$, so the second propagates it. Therefore
$\Delta>(5/2)^K>|N(f)|$ for every $K\ge500$.

For $2\le K<500$, set $A=\operatorname{bitlength}(3^K)$ and retain
exactly the coprime cells. There are 305. Choose $u,v$ with
$uA-vK=1$ and evaluate at

$$
r=3^u2^{-v}\pmod\Delta.
$$

All inverses exist, $r^K=2$ and $r^A=3$ modulo $\Delta$, so this
is the L1053 quotient evaluation. The evidence enumerates every pair
$1\le p<q\le A-K$ in these cells: exactly 4,347,724 pairs.
None satisfies $1-r^p+r^q\equiv0\pmod\Delta$. Since the
normalizing multiplier is a unit, this excludes every remaining word.
The proof has a fully explicit tail and no uncomputed exceptional set.
Rotation preserves both integrality and conductor.

## The staircase interface

For a general coprime word, define the integer staircase by

$$
D\bigl(K-1-(Aj\bmod K)\bigr)
=E_j-\lfloor jA/K\rfloor.
$$

The coefficient of $\alpha^i$ in
$H=\alpha^{K-1}F$ is $2^{D(i)}$. The coefficient in
$f=(\alpha-1)H$ is

$$
2^{D(i-1)}-2^{D(i)},\qquad D(-1)=D(K-1)+1.
$$

In particular $D(K-1)=0$. A rotation multiplies $F$, and also $f$,
by $\alpha^{A-Ke_0}$. It permutes the power-basis positions and
multiplies their coefficients by powers of two. Thus the number $\tau$
of nonzero terms and the odd part of the norm are rotation invariant.
The displayed staircase amplitude itself is not asserted invariant.

For a positive rational orbit, put
$\ell_j=\log_2(1+1/(3x_j))$ and
$\Lambda'=\sum_j\ell_j=A-K\log_2 3$. The exact identity is

$$
E_p-\lfloor pA/K\rfloor
=\log_2(x_0/x_p)+\{pA/K\}+\eta_p,
\qquad
\eta_p=\sum_{j<p}\ell_j-\frac pK\Lambda',
\qquad |\eta_p|\le\Lambda'.
$$

Consequently the difference between the range of $D$ and
$\log_2(x_{\max}/x_{\min})$ has absolute value at most
$1+2\Lambda'$. This comparison does not give a uniform height bound.

For completeness, amplitude one and $\tau=3$ identify the one-run
family up to rotation. The levels are either $\{0,1\}$ or
$\{-1,0\}$, because $D(K-1)=0$. In the first case the coefficients
of $H$ are 1 or 2. If its first coefficient is 1, the constant
coefficient of $f$ is 1 and its two interior transitions give
$1-\alpha^p+\alpha^q$. If the first coefficient of $H$ is 2,
the constant term of $f$ is zero and three transitions give a monomial
multiple of the same form. In the second case the coefficients of $H$
are $1/2$ or 1. Three terms force its first coefficient to be 1 and
give $f=1+\alpha^p/2-\alpha^q/2$. Multiplication by
$2\alpha^{-p}$ gives $1-\alpha^{q-p}+\alpha^{K-p}$.

These monomial equivalences correspond to actual rotations, not just
to equivalent norms. If $F_w=\alpha^dF_v$, the distinct residue
positions $-Aj\bmod K$ identify every source term. The coefficient
at residue zero in $F_w$ is 1. Thus $d+c_j=0$ for its source term
$c_j=KE_j-Aj$, and the multiplier is exactly that of the $j$th
rotation. This proves the asserted interpretation. Similarly $\tau=1$
characterizes mechanical rotations: then $f$ is a monomial with dyadic
coefficient, and $H=fS$ together with its last coefficient 1 forces
that coefficient to be a power of two. Higher amplitudes or higher
term counts are not classified.

The algebra still has dimension and degree $K$, and its coefficient
heights grow with the staircase amplitude. This is not fixed
polynomial data for a uniform gcd theorem.

## Controls and scope

The $3x-1$ cycles through 5 and 17 and negative $3x+1$ cycles
through $-1,-5,-17$ have negative conductor, failing $\Delta>0$.
The $5x+1$ cycles through 13 and 17 fail the multiplier-three
hypothesis and its bound $A<2K$. In fact the latter cycle has word
$(1,3,3)$, a rotation of the present one-run word $(3,1,3)$ at
$(K,A)=(3,7)$. Its polynomial $1-\alpha+\alpha^2$ has norm 9,
whereas its $5x+1$ conductor is 3. The strict size inequality fails
on this genuine integer control.

This proof consumes one positive integer orbit to obtain both
full-conductor divisibility and the product bound. Positive rational
orbits alone supply neither contradiction. The interval length may grow
without limit, but the certificate always has three terms; arbitrary
word coverage and an estimate uniform in staircase complexity remain open.

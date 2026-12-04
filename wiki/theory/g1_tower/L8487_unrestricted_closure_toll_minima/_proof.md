---
name: theory/g1_tower/L8487_unrestricted_closure_toll_minima/_proof
desc: One or two free tolls at fixed exponents admit exact minimization over all positive integer banks.
tags: []
sources: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:08:38Z
---

# theory/g1_tower/L8487_unrestricted_closure_toll_minima/_proof

***

Composition gives
$$
\Delta m_0=s\sum_iw_iC_i.                            \tag{1}
$$
Every $w_i$ and $2q$ is coprime to $M=|\Delta|$. Thus the congruence
$\sum_iw_iC_i=0\pmod M$ is necessary. It is also sufficient: (1) gives
an integer $m_0$. Let $S_i$ denote the same weighted toll sum starting at
position $i$. Directly shifting its terms gives
$$
q^{D_i}S_i+\Delta C_i=2^{K_i}S_{i+1}.
$$
Since $\gcd(2^{K_i},M)=1$, divisibility of $S_i$ by $M$ implies
divisibility of $S_{i+1}$. Thus $m_i=S_i/M$ is integral at every position;
the displayed identity, using $\Delta=sM$, gives each signed edge equation.
Every bank is positive.
Every such sum has exactly one odd term and exactly one term prime to $q$,
so all banks have the required natural units. The return is automatic.

For one free toll, invert its weight in this congruence. The least positive
member prime to $2q$ exists because $M$ is itself prime to $2q$: stepping
by $M$ visits every residue modulo $2q$. Every other toll is fixed, so this
least toll minimizes the full product. When the last edge closes a word
$2^Bn=q^Am+sS$ with exponents $d,k$, the formula specializes to
$$
C=-q^dS\,(2^B)^{-1}\pmod {|2^{B+k}-q^{A+d}|}.
$$
Equivalently, the endpoint parametrization $m=r+2^Bz,n=u+q^Az$ makes
the closing toll an affine function of $z$ with positive slope $|\Delta|$.
The first feasible natural-unit shift is its global minimum.

For two free tolls, solve the same congruence for $y$ to obtain the stated
affine modular relation. Write $Q=2q$ and choose unit residues
$1\le u,v<Q$. Substitution gives
$$
b\equiv\alpha a+(\alpha u+\gamma-v)Q^{-1}\pmod M.
$$
If $a\ge M$, replacing $a$ by $a-M$ preserves positivity, units and
the congruence and strictly lowers $xy$. The same holds for $b\ge M$.
Hence the finite rectangle $0\le a,b<M$ contains a global minimizer.
The case $M=1$ has no congruence restriction and is immediate.

## Faster complete search

For each unit pair, choices $a=0$ and $b=0$ supply a feasible upper
bound $P$. On an interval $\ell\le a\le u_0$, an improving point must
satisfy
$$
b\le\left\lfloor\frac{\lfloor(P-1)/(Q\ell+u)\rfloor-v}{Q}\right\rfloor.
$$
The number of modular points in this rectangle is computed by differences
of floor sums. For residues $(\alpha a+\beta)\bmod M$ at most $Y$, the
count on a length-$n$ interval starting at $\ell$ is
$$
n-\sum_{j=0}^{n-1}\left\lfloor
\frac{\alpha j+\alpha\ell+\beta+M-1-Y}{M}\right\rfloor
+\sum_{j=0}^{n-1}\left\lfloor
\frac{\alpha j+\alpha\ell+\beta}{M}\right\rfloor.
$$
The cases $Y<0$ and $Y\ge M-1$ are immediate. Euclidean floor-sum
recursion evaluates the remaining counts exactly. Empty rectangles can be
discarded; a one-point rectangle is located by bisection; other intervals
are split. This retains every potential improvement. A capped computation
that stops early is incomplete; the finite reduction itself has no cap.

## Scope

All integer banks are eliminated exactly, and both signs and natural-five
use the same argument. The exponent list and all other tolls remain fixed.
Selecting such data across growing periods is a separate open question;
neither this optimizer nor its finite minima give a uniform loss bound.

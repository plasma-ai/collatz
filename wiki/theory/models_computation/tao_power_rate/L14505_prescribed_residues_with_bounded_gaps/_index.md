---
name: theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps
desc: |
  At time H=18n, inverse paths with n odd departures reach
  every unit class modulo 3^k with gaps at most 35 for k up
  to a fixed fraction of n. Any gap bound tending to infinity
  preserves the optimal rate at subexponential moduli.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients, Acta Arith. 31 (1976), p. 395, Theorem 4.1, (4.1), rational case"
  - "M. Cerdá Bennassar, Crecimiento del árbol inverso de Collatz y multiplicidad de las palabras de Grundy (2026), DOI 10.5281/zenodo.24904316, Hypothesis 3.8 and Problem 7.1 (questions)"
id: L14505
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2u)=u and T(2u+1)=3u+2. A unit is an odd positive
  integer prime to three. A strict arrival with exponent s
  from unit x to unit y has T^H x=y, n odd departures and
  T^i x>2^(s(H-i)) y for all 0<=i<H. Its n gaps are the
  numbers of steps between consecutive odd sites including y.
  Let M be an odd multiple of three. Take a mod M prime to
  three. All assertions below are uniform in the unit y and a.
  (1) Fix an integer h>=18, a compact subinterval J of
  (h-1,h+1) and A>0. For some c>0 and all large n, all M<=2^(cn)
  and all H/n in J, at least (1-O(n^(-A))) 3^(n-1)/M distinct
  x=a mod M give strict arrivals with exponent 1-2/(h-2) and
  every gap in [h-17,h+17]. Here c may depend on h,J,A but
  can be independent of A when M is a power of three.
  (2) Let f(p)=H_2(p)-p log_2 3 with H_2 binary entropy
  in bits and p_* the unique positive zero of f. Fix 0<=s<1
  and a compact interval in (0,min(p_*,(1-s)/log_2 3)).
  For p=n/H in the interval let N_B be the minimum over y,a
  of the number of strict arrivals of exponent s, time H,
  odd count n and gaps at most B from x=a mod M. For each
  epsilon>0 some B_0 and c>0 give, for all large H, B>=B_0
  and M<=2^(cH), 2^(H(f(p)-epsilon))<=M N_B<=
  (3/2) binom(H,n) 3^(-n). When log M=o(H) we have
  M N_B=2^(H f(p)+o(H)) iff B tends to infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L14148]
created: 2026-12-23T18:51:16Z
updated: 2026-12-23T18:51:16Z
---

# theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_proof|_proof]]: Split the Fourier factors by parity of the index. A repeated
residue modulo nine gives strict loss. Separate sparse
corrections and concatenate paths with a prescribed profile.

***

For the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$, a unit is
a positive odd integer prime to three. Fix units $x,y$ with
$T^H x=y$ and $n$ odd departures. Write the times of the odd
sites, including the endpoint, as
$$
               0=i_0<i_1<\cdots<i_n=H.
$$
The gaps are $i_j-i_{j-1}$. Read in reverse order they are the
exponents of the steps $z\mapsto (2^e z-1)/3$ from $y$ to $x$.
The arrival is strict with exponent $s$ if
$$
             T^ix>2^{s(H-i)}y \qquad(0\le i<H).
$$
Fix an odd multiple $M$ of three. We prescribe $x\equiv a\bmod M$
with $3\nmid a$. The proofs use the rational Subspace Theorem at
infinity, two and three.

## An absolute bound on each gap

Fix $h\ge18$ integral, a compact interval $J\subset(h-1,h+1)$
and $A>0$. For some $c=c(h,J,A)>0$, for all sufficiently
large $n$, $M\le2^{cn}$ and $H/n\in J$, every $y,a$ admit
at least
$$
                    (1-O(n^{-A}))\frac{3^{n-1}}M
$$
distinct starts of strict arrivals with these data, exponent
$1-2/(h-2)$ and every gap in $[h-17,h+17]$. For powers of
three the same $c$ works for all $A$. The threshold is ineffective.

Take $h=18$, $H=18n$ and $M=3^k$. We can choose $n=O(k)$
uniformly in the start class and the root. Every gap is
then at most $35$. The linear length bound is independent
of the size of $y$.

## When does the bound cost exponential growth?

Put $f(p)=H_2(p)-p\log_2 3$ with $H_2$ binary entropy in
bits. Let $p_*$ be the unique positive zero of $f$.
Fix $0\le s<1$ and let $p=n/H$ range in a compact subinterval of
$$
             (0,\min\{p_*,(1-s)/\log_2 3\}).
$$
For an integer $B\ge1$, let $N_B$ be the minimum over $y,a$
of the number of strict arrivals of exponent $s$, time $H$,
odd count $n$ and prescribed start class with all gaps at most $B$.
For every $\epsilon>0$ there are $B_0$ and $c>0$ such that
for all large $H$, $M\le2^{cH}$ and $B\ge B_0$,
$$
            2^{H(f(p)-\epsilon)}\le M N_B
                    \le\frac32\binom Hn3^{-n}.
$$
In particular, for $\log M=o(H)$ along any such sequence,
$$
 M N_B=2^{H f(p)+o(H)}\quad\Longleftrightarrow\quad B\to\infty .
$$
No lower bound on the speed of divergence is required.

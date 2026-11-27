---
name: theory/g0_cycles/L2356_doubled_threshold_fixed_core/_proof
desc: "A fixed normal core has a finite exact certificate covering all heights, arbitrary appended ones and doubled terminal valuations. Exact argument and scope."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2356_doubled_threshold_fixed_core/_proof

***

Let the backwards reference of the fixed core be the unreduced $p/q$,
$q=3^r$. Starting with $p=q=1$, a backwards letter $a$ replaces
$(p,q)$ by $(2^a p+q,3q)$. Thus $p$ is odd and $p\ge q$.
Let $\delta=E-r$, append $k\ge0$ ones and a terminal letter $\ell$,
and put $m=r+k+1$ and $P=m+\delta-1$. Write $c=2^H-1$.
For an actual seed excursion from $v$ to $-s$, $s>0$ odd,
composition of the affine steps gives

$$
cR=3^m v+2^{P+\ell}s,\qquad
R=3^m p/q-2^{m+\delta}.
\tag{1}
$$

One way to check the formula for $R$ is to note that an appended
one pulls $x$ backwards to $(2x+1)/3$, with fixed point one.
Equivalently, compare the coefficients of $v$ and the accumulated
constant in the composed normal recurrence. Rearranging (1) gives

$$
3^m(cp-qv)=q2^{m+\delta}(c+2^{\ell-1}s).
\tag{2}
$$

The last bracket is odd. Hence

$$
\nu_2(cp-qv)=m+\delta,\qquad
2^{m+\delta}\le cp-qv<2^H p,
$$

and therefore

$$
m+\delta<H+\log_2 p.
\tag{3}
$$

Since $s\ge1$, $\ell\ge2H+2$ and $c<2^H$, (1) also implies

$$
2^{H+1}<\frac pq\frac{3^m}{2^{m+\delta}}.
$$

Insert (3), putting $\lambda=\log_2 3$, to obtain

$$
(4/3)^H<\frac{p^\lambda}{2q3^\delta}.
\tag{4}
$$

All inequalities are strict where indicated. The seed condition ensures
positive $v$ and $s$; no finite-orbit hypothesis is used.

## The exact finite certificate

The inequality $3^5<2^8$ gives $\lambda<8/5$. Choose $H_0\ge1$ with

$$
32q^5 3^{5\delta}4^{5H_0}\ge p^8 3^{5H_0}.
\tag{5}
$$

Such an $H_0$ exists because $(4/3)^{5H}$ grows. Equation (4) then
rules out $H\ge H_0$. If $L_p$ is the bit length of $p$, (3) leaves
only

$$
1\le H<H_0,\qquad r+1\le m\le H_0+L_p-2-\delta.
$$

For each remaining pair, (1) gives the unique possible residue

$$
v=cR(3^m)^{-1}\pmod {2^{P+2H+2}}.
\tag{6}
$$

The modulus exceeds the crossing-seed interval. If its least nonnegative
representative lies in $0<3v<c$, replay every prescribed exact prefix
valuation and then the terminal numerator. This is a finite decision
procedure for the entire core family, including all terminal exponents.

The evidence runs this procedure for exactly 245 distinct cores: all
words of lengths zero through four over $\{1,2,3\}$, and
$(1^{J-1},2)$ for $1\le J\le128$, with duplicates removed. It checks
2,630,040 cylinders and finds none. The largest $H_0$ is 288 and the
largest safe $m$ cutoff is 488. These are derived cutoffs, not assumptions
about heights or orbit lengths. Every required calculation is rerun by
the entry point; no cached pass is read.

## Actual-denominator scaling and limitations

If $d\mid c$, multiplication of every state by the odd number $g=c/d$
preserves all valuations and takes a crossing seed for $3x-d$ to one
for $3x-c$. Thus the excluded families apply to every such $d$.
Working directly with $d=c/g$ in (2) sharpens (3)--(4) to

$$
m+\delta<H+\log_2 p-\log_2 g,
\qquad
(4/3)^H<\frac{p^\lambda}{2q3^\delta g^\lambda}.
\tag{7}
$$

A normal two-copy mean exchange requires the terminal threshold by
L2350. It is excluded if its crossing-seed prefix has one of these
cores followed by ones. Positive steps before the crossing are not
classified as part of that prefix. General mixed negative prefixes,
common reversals and unbounded single-two positions remain outside the
finite family. With forcing $f$, the inequality $c<2^H$ is replaced by
$f c<f2^H$; the forcing-one conclusion cannot silently drop $f$.

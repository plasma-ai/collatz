---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/near
title: "A restricted first summand"
desc: |
  Four translations cover most of an interval. One summand also
  accounts for the information in the five initial trits.
tags: []
sources: []
created: 2026-12-20T04:37:24Z
updated: 2026-12-20T04:37:24Z
---

# A restricted first summand

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

In the notation and under the hypotheses of the [direct preliminary
comparison](windows.md), put $d=\delta-X(n-5,C-31)$. Then
$$
 P_{26}(2^5X)\ \le\ \frac{4}{.97}\,d+.0016
 \ \le\ 4.124\,d+.0018.                                      \tag{1}
$$
Consequently the first charge in (1) of that comparison may be
replaced by $4.124\,d+.0018$. The two other windows are unchanged.

The key is to restrict one of the four summands to a short interval.
The entropy gain from this summand and the information needed to
restore the low ternary digits can then be charged to the **same**
31-step test. It suffices for the fourfold sum to cover most of a
suitable interval.

## The four sets of translations

All logs and entropies are binary except for $\ln$. Fix the input
unit digit $i$ and write $X=v+243Y$ with $v\in[243]$, where
$[m]=\{0,\ldots,m-1\}$. Conditional on $v$, put $V=2^{31}Y$ in
the cyclic group of order $3^{n-6}$. For each output digit
$y\in\{1,2\}$ let $T_y$ consist of all integer values
$$
 t=\frac{2^{31}(i+3v)-243y-N}{729},\qquad
 N=\sum_{j=1}^5 3^{5-j}2^{b_j},\qquad
 0\le b_1<\cdots<b_5<31.
$$
As in the [five-mark formula](five.md), the legal
free-coordinate output is $V+t$. We may choose the shift at random
depending on $v,V$. Put
$$
 A=\{t\in T_2:\max T_2-t\le276\},\qquad S=A+T_2+T_1+T_1,
 \qquad M=276168.
$$
The dependence of all these sets on $v$ is implicit. The sumset is
used only in an entropy comparison. Every physical test uses just
one of $A,T_2,T_1$, so its output digit is fixed across all slices.

The [integer check](evidence/util/near.cpp) proves two facts for every $i,v$.

* The least possible $N$ for either output digit is at most $17857$.
  In particular every choice from $A$ has $N\le17857+729\cdot276$.
* There is an interval $I$ of $552384$ consecutive integers with
  $|I\setminus S|\le18895$.

Indeed let $a$ be the residue of $2^{31}(i+3v)-2\cdot243$ modulo
729. It is a unit, and the required numerator residue for $y=1$ is
$a+243$ modulo 729. For each of the 486 unit residues enumerate all
numerators and record $\lfloor N/729\rfloor$ minus its minimum in
that residue. These sets are the reflections of the $T_y$ up to
translations. Keeping only the entries at most 276 on residue $a$
gives the corresponding reflection of $A$. Starting with $\{0\}$,
form the four successive sums by unions of bitset shifts and discard
positions at least $2^{23}$ after each addition. Every shifted
summand is nonnegative, so the retained bits are exact. The checker
maximizes the occupied count in windows of $8631$ consecutive
64-bit words. Translation and reflection preserve the two interval
lengths and the number of missing positions.

## From coverage to entropy gain

Choose $z$ so that $[z-M+1,z+M-1]$ lies in the certified interval,
using $2M-1=552335$. On $[M]$ put an edge $j\to k$ whenever
$z+k-j\in S$. Each row and column misses at most $18895<.07M$
positions. For a set of inputs of density $x>.07$, every output
is a neighbor. For $0<x\le.07$ the neighbors occupy at least
$.93\ge x^{.03}$ of the outputs. Here $.93^6>.646$ and
$.646^6>.07$, so $.07^{.03}<.93^{1.08}<.93$. Thus the relation
expands every input density $x$ to at least $x^{.03}$.

For a nonempty set $B$ of shifts write $\mathcal C_B(V)$ for the
largest $H(V')-H(V)$ over couplings with $V'-V\in B$, reducing
integer shifts in the cyclic group. This quantity is nonnegative
by the option of any fixed shift. Write $U_m$ for fresh independent
uniform noise on $[m]$. The expansion gives
$$
 .97\big(H(V+U_M)-H(V)\big)
 \le \mathcal C_S(V)
 \le \mathcal C_A(V)+\mathcal C_{T_2}(V)+2\mathcal C_{T_1}(V).
                                                               \tag{2}
$$
All terms here are on one fixed slice. For the first inequality
one can apply [exact_gain](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/BudgetSmooth.lean#L25)
with $\rho=.03$ and offset $z$. The second is capacity
subadditivity. Proofs of both facts are included below.

## Restoring the low digits with the restricted test

Let $c_B$ denote the average over $v$ of the slice capacities for
$B=A,T_2,T_1$. For each such choice take an entropy-maximizing
coupling on every slice and let $O_B$ be the resulting free output
after mixing. Set $r=\log 243-H(v)\ge0$. The drop of deficit is
$$
 \delta-\big((n-6)\log 3-H(O_B)\big)
   = c_B+r+I(v;O_B)\ \le\ d.                                  \tag{3}
$$
Indeed multiplication by $2^{31}$ preserves entropy on each slice,
and $H(X)=H(v)+H(Y\mid v)$. The last inequality holds because the
outputs are failures at the remaining clocks with a common fixed
unit digit. In particular $d\ge0$.

Put $O=O_A$ and $W=2^{31}X+U_{243M}$ on the original free group.
Choose the noise independently of $X$ and all choices of the
coupling. The physical equation gives
$$
 243O=2^{31}X+(2^{31}i-2\cdot243-N)/3.
$$
Given $O$, the possible $W$ lie in a translated interval of length
at most $243M+K$, with $K=5953+243\cdot276$. This follows from
the bound on $N$ for $A$ and $\lceil17857/3\rceil=5953$.
Even though $O$ may use random shifts, conditioning further on
$X$ shows $H(W\mid v,O)\ge\log(243M)$, since the independent
noise remains uniform and the group has order greater than $243M$.
Therefore
$$
 I(v;W)\le I(v;O)+I(v;W\mid O)
 \le I(v;O)+\log(1+K/(243M)).
$$
Decompose $U_{243M}$ in law as $243U_M+U_{243}$ with independent
summands. Conditional on $v$, the two components $V+U_M$ and
$U_{243}$ can be recovered from $W$ by undoing the known
translation $2^{31}v$ and separating the residue modulo 243.
Averaging (2) now gives
$$
\begin{aligned}
 H(W)-H(X)
 &= H(V+U_M\mid v)-H(V\mid v)+r+I(v;W)\\
 &\le \frac{c_A+c_{T_2}+2c_{T_1}}{.97}
            +r+I(v;O)+\log(1+K/(243M))\\
 &\le \frac{4d}{.97}+\log(1+K/(243M)).
\end{aligned}
$$
For the last line, group $c_A+.97(r+I(v;O))\le d$ by (3),
then bound the other three capacities separately by $d$.

Finally $2^{26}=243M+40$. Replacing $U_{243M}$ by $U_{2^{26}}$
adds at most $h_2(p)+p\log 40\le p(26+1/\ln 2)$ bits, where
$p=40/2^{26}$ and $h_2$ is binary entropy. To see this, reveal
whether the noise lies among the final 40 values, use the bound
$H(X)+\log40$ there and use $H(W)\ge H(X)$ on the other branch.
Since $\ln2>2\sum_{j=0}^{3}3^{-(2j+1)}/(2j+1)>.693$, the two
errors are bounded by
$$
 \frac{1000K}{693\cdot243M}<.00158,\qquad
 \frac{40}{2^{26}}\left(26+\frac{1000}{693}\right)<.00002.
$$
The same multiplication invariance gives $H(2^5X)=H(X)$, proving
(1).

## The two capacity inequalities

For the first part of (2), consider any input law $p$ on $[M]$.
A transport along the edges can attain output entropy at least
$\log M-\rho(\log M-H(p))$, where $\rho=.03$. To verify this,
maximize the output entropy and denote its density relative to
uniform measure $\mu$ by $f$. Set $s(j)=\min_{j\to k} f(k)$.
Every used edge ends at a minimizer, since redirecting a little
mass to a smaller density would increase entropy. Hence the output
deficit is $\mathbb E_p\log s$. The expansion of the sets
$\{s>u\}$ gives $\mu(s>u)^\rho\le\mu(f>u)$. The triangle
inequality for the $L^{1/\rho}(\mu)$ norm of the integral of
these indicators gives
$$
 \|s\|_{1/\rho}\le \int_0^\infty\mu(s>u)^\rho\,du
                  \le\int_0^\infty\mu(f>u)\,du=1.
$$
Relative entropy against the subprobability density $s^{1/\rho}$
then gives $\mathbb E_p\log s\le\rho(\log M-H(p))$.

Take $J$ uniform on $[M]$ independently of $V$ and put $R=V-J$.
Conditional on $R$ use that transport from $J$ to $J'$. Its joint
entropy gain is at least
$(1-\rho)(\log M-H(J\mid R))=(1-\rho)(H(V+U_M)-H(V))$,
since $R$ has the law of $V+U_M$ up to translation. The variable
$V'=R+J'+z$ differs from $V$ by an element of $S$ and satisfies
$H(V')\ge H(R,J')-\log M$, as $V',J'$ determine $R$.
Since $H(R,J)=H(V)+\log M$, the claimed bound follows.

For the second part of (2), here is a finite type class proof of
$\mathcal C_{B+C}(V)\le\mathcal C_B(V)+\mathcal C_C(V)$.
First take a rational joint law of $V,V'$ supported on
$V'-V\in B+C$. For any multiple $m$ of its denominator let $E$
be all length-$m$ sequences of exact empirical law $V$. The ratio
$|F+B^m|/|F|$ among nonempty $F\subseteq E$ is minimized at $E$.
Indeed the neighborhood size is submodular under unions and
intersections, so the union of any two minimizers is a minimizer.
Coordinate permutations preserve $B^m$ and act transitively on
$E$, hence the union of all permuted copies of a minimizer is $E$.

Write $\lambda=|E+B^m|/|E|$. Enumerate the elements $t$ of $C^m$
one by one, adjoining $E+t$ to the running union. Let $F\subseteq E$
consist of the points whose translates by $t$ already occurred.
In the corresponding union of $E+B^m+t$, the set $F+B^m+t$ is
already covered. The increase on that side is at most
$|E+B^m|-|F+B^m|\le\lambda(|E|-|F|)$. Summing gives
$$
 |E+B^m+C^m|\le |E+B^m|\,|E+C^m|/|E|.
$$
The left side contains every sequence of empirical law $V'$,
by permuting coordinates of a sequence with the specified joint
law. Every sequence in $E+B^m$ has empirical law obtainable from
$V$ by a $B$-transport, and likewise for $C$. There are polynomially
many types in $m$ for a fixed group, and each type of law $p$ has
log cardinality $mH(p)+O(\log m)$ by the multinomial formula.
Taking logs, dividing by $m$ and letting $m$ grow proves the bound
for this rational coupling. For a general maximizing coupling,
approximate its joint law by rational laws on the same allowed
edges. Capacities are upper semicontinuous in the input law, by
taking a convergent subsequence of maximizing transports and using
entropy continuity. This yields the same bound in the limit.

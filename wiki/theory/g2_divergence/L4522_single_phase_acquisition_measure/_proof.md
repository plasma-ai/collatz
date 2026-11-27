---
name: theory/g2_divergence/L4522_single_phase_acquisition_measure/_proof
title: "Counting inverse words with a final price cap"
desc: "One ternary congruence per word, one additional phase residue, and a summable exact word-count bound."
tags: []
sources: []
created: 2026-10-27T09:45:00Z
updated: 2026-10-27T09:45:00Z
---

# Counting inverse words with a final price cap

***

This proves
[[theory/g2_divergence/L4522_single_phase_acquisition_measure/_index|L4522]].
Words are read in inverse order, beginning at the original positive
integer $n$. Every nonempty word that ends at the odd phase
$189\pmod{206}$ must end in $O$.

## One class for each word

A word with $o$ occurrences of $O$ is literal on exactly one
class modulo $3^o$. Inductively, after $\ell$ inverse letters,
its current value on that class has the form

\[
z(a+3^o k)=z(a)+2^\ell k.
\]

An $E$ step preserves the class. A further $O$ requires
$z\equiv2\pmod3$, selecting exactly one value of $k\pmod3$
because $2^\ell$ is a ternary unit. Legal inverse steps from a
positive integer remain positive.

For a word ending in $O$, its endpoint is odd. Within its legal
class, the endpoint changes by $2^L$ when the original source
changes by $3^o$. Since $103$ is coprime to $2$, imposing
$x\equiv189\pmod{206}$ selects one further class modulo $103$.
Thus this word acquires on one source class modulo $103\cdot3^o$,
of density $1/(103\cdot3^o)$. The empty word acquires on the
class $n\equiv189\pmod{206}$, of density $1/206$.

For fixed $L,o\ge1$, the number of words ending in $O$ is
$\binom{L-1}{o-1}$. The final price restriction is
$L\le L_C(o)$. The hockey-stick identity gives

\[
\sum_{L=o}^{L_C(o)}\binom{L-1}{o-1}=\binom{L_C(o)}o.
\]

Finite subadditivity proves the claimed periodic-set density bound
for every finite dictionary. On
$(\mathbb Z/2\mathbb Z)\times\mathbb Z_3\times(\mathbb Z/103\mathbb Z)$,
each of these residue classes is a measurable cylinder with the
same mass. Countable subadditivity therefore gives the stated Haar
bound for the union of all words.

## A certified summable tail

For a word with $2^L/3^o\le C$ and $C\ge1$,

\[
3^{-o}\le C^{3/2}2^{-3L/2}3^{o/2}.
\]

Writing $t=2^{-3/2}$ and summing all lengths $L\ge o$,
including lengths outside the price cap for an upper bound, gives

\[
3^{-o}\binom{L_C(o)}o
\le C^{3/2}\left(\frac{\sqrt3}{2\sqrt2-1}\right)^o.
\]

Let $f=(1+\sqrt3)/(2\sqrt2)$. The inequalities

\[
\frac{\sqrt3}{2\sqrt2-1}<f<\frac{29}{30}<1
\]

follow from $f<1$ and $391^2>3\cdot225^2$. Consequently
the tail after odd count $N$ is less than

\[
30C^2(29/30)^{N+1}.
\tag{1}
\]

The evidence computes $L_C(o)$ using integer comparisons, sums
the rational terms through $N=1600$, and adds (1). For each
of $C=16$ and $C=206/9$, the tail is below $10^{-18}$.
The resulting exact rational coverage upper bounds are respectively
below $539/1000$ and $769/1000$.

## Exact finite original-source controls

Write $P_x(t)=3^{o_x(t)}/2^t$ and
$K_x(t)=(T^t(x)+1)/P_x(t)$. On the positive shortcut map,
$K$ is nondecreasing. If $T^L(x)=n$ with final inverse price
$\lambda=1/P_x(L)\le C$, then

\[
x+1\le K_x(L)=\lambda(n+1)\le C(n+1).
\]

Thus all direct ancestors under this final cap lie in a finite
ordinary source set, regardless of intermediate inverse prices.
A candidate forward walk can be excluded after entering the known
$1,2$ cycle without meeting $n$, or after its normalized height
exceeds $C(n+1)$. Such an enumeration is complete only if every
walk actually terminates by one of these tests.

The evidence completes this enumeration at $C=16$ for
$n=1+206\cdot3^k$, $2\le k\le8$, on the phase
$x\equiv189\pmod{206}$, $x\ge395$. The only acquired source
is $x=3745887$ at $n=450523$ ($k=7$), with forward word

~~~text
111110001100111111010010001010
~~~

Its final inverse price is $2^{30}/3^{17}$, but its peak inverse
price is $33554432/531441>16$. The phase operation gives the
integer $9(x+17)/206-17=163639$. This checks a single original
source construction, not its required entire future or any
unbounded family of source conditions.

For joins at a later input endpoint, the correct normalization is

\[
T^t(x)=T^s(n)\quad\Longrightarrow\quad
\frac{P_n(s)}{P_x(t)}=\frac{K_x(t)}{K_n(s)}.
\]

The denominator cannot be replaced by $n+1$. For example,
$n=7,x=52,s=4,t=2$ have common endpoint $13$,
$K_n(s)=224/27$ and $K_x(t)=56$. The true ratio is $27/4$,
whereas $K_x(t)/(n+1)=7$.

## What this does not imply

Natural upper density is not countably subadditive, so the
infinite union of ordinary source classes has not acquired an
upper-density bound here. Nor does the estimate place any
hypothetical divergent H2 integer outside that union. Every
particular original integer must satisfy the actual word guards;
varying its ternary lifts does not give an operation on that
integer. An algorithm supplied that integer can inspect it, so
this result is not an impossibility theorem for every selector
using finite information.

For $3x-1$, the analogous inverse odd guard also selects one
ternary residue, so the counting argument supplies no prohibition
on its positive cycles. For $5x+1$, the denominators in the
one-class count are powers of five and the ternary summability
estimate above no longer applies. The claim is about acquisition
by this fixed operation, not about convergence of either control.

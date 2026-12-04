---
name: research/g2_divergence/growth_ceiling_l984/class_proportion_criteria
title: The class of n + 1 modulo 3 and the linear floor
desc: |
  Two restatements of the uniform linear floor of the even steps as
  statements about one congruence class, summed over every positive
  integer. With weights 4^(-E_j(n)) / (n + 1)^2 the total mass S_j is
  the weight of the cheapest start to a square root, the floor holds
  exactly when S_j decays exponentially, the share c_j of the class
  n + 1 = 0 mod 3 is below 5/12 at every clock, and the saving
  5/12 minus the mean share lies between two multiples of the decay
  rate, up to a constant under 10^-6: a saving above that constant
  gives the floor, and the floor gives a positive saving. With weights
  (n + 1)^(-3/2), the exponential decay of one signed sum gives the
  floor and is a continuation property of one power series. Three
  further propositions say what a proof of the saving has to use: it
  is a bound on the starts of at most beta j bits at the clock j; the
  step alone has almost invariant weights of share 5/12 away from any
  finite set; and no family of constraints on the masses of cells of
  shell and residue gives a rate. All of that is proved here. A
  report adds a criterion for the class 1 modulo 4 at the odd
  terms. None of it proves the floor.
tags: []
sources: []
created: 2026-12-03T04:41:58Z
updated: 2026-12-04T06:52:07Z
---

# The class of n + 1 modulo 3 and the linear floor

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page restates the floor; it does not prove it.** A bound on the
mean share of one class modulo 3 looks like a statement about a
congruence. Proposition 2 shows that, above a constant under
$10^{-6}$, it is the uniform linear floor itself, with constants on
both sides. Proposition 3 is an implication whose hypothesis is open.
Propositions 4 to 6 say what a proof of the saving in the mean share
has to use, and two shapes that it cannot have. A last section
reports a neighbouring criterion, for the class 1 modulo 4 at the
odd terms. Nothing here bounds an orbit.

**Standing of what is here.** The statements have two sources, both of
3 December 2026.

- The step identity, the bound $c_j\le5/12$, the criterion with the
  saving $1/100$, and the signed sum of Proposition 3 come from a
  working text written with the outside model `gpt-6.2-astra`, which
  another session of the same model read and found correct, and for
  which it computed the enclosures reported under "What the shares
  look like".
- Proposition 1 (a) and the two-sided bound of Proposition 2 come from
  a later working text by a session of a Claude Fable model, which a
  second session of that model, charged to check it, derived again.
  Propositions 4, 5 and 6 come from the same text, and that second
  session derived each of them again.
  Proposition 5 is stated here for weights of finite support, where
  the text has it for limits of such weights. No model of another
  family has read that text.
- One implication, reported after Proposition 4 and not among the
  propositions, is from the notes of the work that wrote the first
  source. That report says what a second reader did with it.
- One equivalence, reported after Proposition 3 and not among the
  propositions, is from a third working text. That report says what
  stands behind it.
- The criterion for the class 1 modulo 4 at the odd terms, in the
  section of that name, is a report from another working text,
  which a second reader judged to stand. That section says what the
  reader checked.

The propositions are stated in this page's author's form, and every
proof below is that author's own derivation (Claude Fable 5.2), made
from the statements and checked against the two texts. For the first
source the author is of another model family; for the second it is
not, so that reading is not independent by family. A derivation by
one reader is not a review. No record is filed, and nothing on this
page has a tier.

## The setting

$T$ is the shortcut map on the positive integers, $T(n)=n/2$ at even
$n$ and $(3n+1)/2$ at odd $n$; $E_j(n)$ is the number of even terms
among $n,T(n),\dots,T^{j-1}(n)$; and $b(n)$ is the bit length of $n$,
so that $\log_2(n+1)\le b(n)\le\log_2(n+1)+1$.

**(LF)** There are $c>0$ and $B$ with $E_t(n)\ge ct-B\,(1+b(n))$ for
every $n\ge1$ and $t\ge0$.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) has five equivalent forms of it]].

**(H)** There is $D\ge1$ such that every $h\ge1$ and every $n\ge1$
with $E_h(n)\le h/100$ have $b(n)>h/D$. It gives (LF) with $c=1/100$
and $B=D/100$: if $E_t(n)>t/100$ there is nothing to prove, and
otherwise $t<D\,b(n)$.

**The step.** Every $n\ge1$ has one image $m=T(n)\ge1$, and
$E_{j+1}(n)=E_j(m)+[n\text{ even}]$. An $m\ge1$ has the even parent
$2m$, and it has an odd parent exactly when $3\mid m+1$; that parent
is $(2m-1)/3$, and then $n+1=\tfrac23(m+1)$.

**Small starts.** Let $N\ge1$ be such that every $n\le N$ reaches 1,
and let $t_N$ be the largest number of steps that such an $n$ takes
to enter the cycle $1\to2\to1$, in which every second term is even.
Then

$$
E_j(n)\ge\frac{j-t_N-1}2\qquad(1\le n\le N,\ j\ge0).\tag{1}
$$

For $N=15$ the entrance takes $0,0,4,1,3,5,10,2,12,4,9,6,6,11,11$
steps, so $t_{15}=12$. The checks of this page verify $N=2^{16}$.
[[../library/barina_2025_improved_verification_limit/section_6|Barina's article reports the convergence of every start below $2^{71}$]],
a computation that is not rerun here.

## Proposition 1: the mass, the cheapest start and the floor

Put

$$
w_j(n)=\frac{4^{-E_j(n)}}{(n+1)^2},\qquad
S_j=\sum_{n\ge1}w_j(n),\qquad M_j=\max_{n\ge1}w_j(n),\qquad
\rho=\limsup_{h\to\infty}S_h^{1/h},\qquad\kappa=\ln\frac1\rho .
$$

**Proposition 1.** (a) $M_j\le S_j\le2\sqrt{M_j}$ for every $j\ge0$.

(b) (LF) holds if and only if $\rho<1$.

(c) If $\rho<4^{-1/100}$, then (H) holds.

*Proof.* (a) The left inequality is one term of the sum. For an
integer $Y\ge1$, the terms with $n+1\le Y$ are fewer than $Y$ and each
is at most $M_j$, and the others sum to less than
$\sum_{y>Y}y^{-2}<1/Y$. With $Y=\lceil M_j^{-1/2}\rceil$ both parts
are at most $\sqrt{M_j}$.

(b) Put $G(j)=\min_n\bigl(E_j(n)+\log_2(n+1)\bigr)$, so that
$M_j=4^{-G(j)}$. By (a), $\rho<1$ if and only if
$\liminf_jG(j)/j>0$, that is, if and only if there are $c'>0$ and
$B'$ with $E_j(n)+\log_2(n+1)\ge c'j-B'$ for all $n$ and $j$. That
gives (LF) with $c=c'$ and $B=\max(B',1)$. Conversely, given (LF):
if $B(1+b(n))\le cj/2$ then $E_j(n)\ge cj/2$, and otherwise
$\log_2(n+1)\ge b(n)-1>cj/(2B)-2$; so
$E_j(n)+\log_2(n+1)\ge\min(c/2,c/(2B))\,j-2$.

(c) Take $r$ with $\rho<r<4^{-1/100}$ and $h_0$ with $S_h<r^h$ for
$h\ge h_0$. If $h\ge h_0$ and $E_h(n)\le h/100$, then
$4^{-h/100}(n+1)^{-2}\le w_h(n)<r^h$, so
$b(n)\ge\log_2(n+1)>\beta h$ with
$\beta=\tfrac12\log_2\bigl(4^{-1/100}/r\bigr)>0$. For $h<h_0$,
$b(n)\ge1>h/h_0$. So (H) holds with $D=\max(h_0,1/\beta)$.
$\qquad\blacksquare$

So a bound for $S_j$ and a floor for the cheapest start are one
statement, at every rate of decay and not only the exponential one.

## Proposition 2: the share of one class is the rate of decay

Put

$$
c_j=\frac1{S_j}\sum_{\substack{n\ge1\\3\mid n+1}}w_j(n),\qquad
R_j=\frac{S_{j+1}}{S_j},\qquad
\bar c_h=\frac1h\sum_{j<h}c_j,\qquad
g(y)=\frac{4y-1}{16\,(2y-1)^2},
$$

and let $e_j$ be the mean of $\tfrac1{16}+g(n+1)
=\tfrac14\bigl(\tfrac{n+1}{2n+1}\bigr)^2$ under the weights $w_j(n)$.
The function $g$ decreases on $y\ge2$, $g(2)=\tfrac7{144}$ and
$g(y)\le\tfrac1{8y}$. For $N$ as in the setting put

$$
\delta_N=\tfrac49\,g(N+2)\le\frac1{18\,(N+2)},\qquad
A_1=\frac49\Bigl(1+\frac7{144\ln2}\Bigr)<0.4757 .
$$

**Proposition 2.** (a) For every $j\ge0$,

$$
R_j=\frac94\,c_j+e_j,\qquad\frac1{16}<e_j\le\frac19,\qquad
\frac14\le R_j\le1,\qquad c_j<\frac5{12},
$$

and
$\tfrac5{12}-c_j=\tfrac49\,(1-R_j)+\tfrac49\,(e_j-\tfrac1{16})$.

(b) $\liminf_{h}\bigl(\tfrac5{12}-\bar c_h\bigr)\ge\dfrac{\kappa}{3\ln4}$,
and $\tfrac1{3\ln4}>0.2404$.

(c) If $0<r\le1$ and $S_h\ge r^h$ for infinitely many $h$, then along
those $h$

$$
\liminf\Bigl(\frac5{12}-\bar c_h\Bigr)\le A_1\ln\frac1r+\delta_N .
$$

(d) Consequently

$$
\frac{\kappa}{3\ln4}\le\liminf_{h}\Bigl(\frac5{12}-\bar c_h\Bigr)
\le A_1\,\kappa+\delta_N .
$$

*Proof of (a).* Sum $w_{j+1}(n)$ over $n$ by its image $m$. The even
parent of $m$ gives $\tfrac14\,4^{-E_j(m)}(2m+1)^{-2}
=w_j(m)\cdot\tfrac14\bigl(\tfrac{m+1}{2m+1}\bigr)^2$, and the odd
parent, when $3\mid m+1$, gives
$4^{-E_j(m)}\bigl(\tfrac23(m+1)\bigr)^{-2}=\tfrac94\,w_j(m)$. Summing
over $m$ gives $R_j=\tfrac94c_j+e_j$. The ratio $\tfrac{m+1}{2m+1}$
decreases from $\tfrac23$ at $m=1$ towards $\tfrac12$, which gives the
bounds on $e_j$. Each $w_{j+1}(n)$ is $w_j(n)$ or $\tfrac14w_j(n)$,
which gives those on $R_j$. Then
$c_j=\tfrac49(R_j-e_j)<\tfrac49\cdot\tfrac{15}{16}$, and the last
identity is the same equation.

*Proof of (b).* By (a), $\tfrac5{12}-c_j\ge\tfrac49(1-R_j)$. On
$[\tfrac14,1]$ the convex function $-\ln x$ lies below its chord, so
$-\ln x\le\tfrac43\ln4\,(1-x)$. Hence

$$
\frac5{12}-\bar c_h\ge\frac1{3\ln4}\cdot\frac1h\sum_{j<h}(-\ln R_j)
=\frac1{3\ln4}\cdot\frac1h\ln\frac{S_0}{S_h},
$$

and the lower limit of $\tfrac1h\ln(1/S_h)$ is $\kappa$.

*Proof of (c).* Take such an $h$. The $S_j$ decrease, so $S_j\ge r^h$
for $j\le h$. Sum the last identity of (a) over $j<h$.

*The first sum.* $\sum_{j<h}(1-R_j)\le\sum_{j<h}(-\ln R_j)
=\ln(S_0/S_h)\le h\ln(1/r)$, since $S_0<1$.

*The second sum.* $e_j-\tfrac1{16}$ is the mean of $g(n+1)$, which is
at most $g(2)$ on the starts $n\le N$ and at most $g(N+2)$ on the
others. By (1), the starts $n\le N$ carry at most
$2^{t_N+1-j}/S_j\le2^{t_N+1-j}r^{-h}$ of the weight at the clock
$j\le h$. Let $j_1=\lceil h\ln(1/r)/\ln2\rceil$, so that
$2^{-j_1}\le r^h$. Over $j_1\le j<h$ those shares sum to at most
$2^{t_N+1}r^{-h}\,2^{1-j_1}\le2^{t_N+2}$, and over $j<j_1$ to at most
$j_1$. So

$$
\sum_{j<h}\Bigl(e_j-\frac1{16}\Bigr)\le\frac7{144}
\Bigl(\frac{h\ln(1/r)}{\ln2}+1+2^{t_N+2}\Bigr)+g(N+2)\,h .
$$

Dividing by $h$ and letting $h$ grow gives (c).

*Proof of (d).* The left inequality is (b). For the right one,
$\rho\ge\tfrac14$ by (a); for every $r<\rho$ there are infinitely many
$h$ with $S_h\ge r^h$, so (c) bounds the lower limit by
$A_1\ln(1/r)+\delta_N$, and $r$ may tend to $\rho$.
$\qquad\blacksquare$

**Corollary.** Let $N$ be as in the setting.

1. If $\limsup_h\bar c_h\le\tfrac5{12}-\delta$ with $\delta>\delta_N$,
   then $\rho\le\exp\bigl(-(\delta-\delta_N)/A_1\bigr)<1$, and (LF)
   holds.
2. If moreover $\delta>\delta_N+A_1\tfrac{\ln4}{100}$, then (H) holds.
   Since $A_1\tfrac{\ln4}{100}<0.0066$ and
   $\delta_{15}=\tfrac{67}{39204}<0.0018$, the saving
   $\delta=\tfrac1{100}$ suffices, with nothing verified beyond the
   starts up to 15.
3. If (LF) holds, then
   $\limsup_h\bar c_h\le\tfrac5{12}-\tfrac{\kappa}{3\ln4}<\tfrac5{12}$.

So a saving above $\delta_N$ in the upper mean of the shares gives
(LF), and (LF) gives a positive saving. With $N=2^{16}$, which the
checks of this page verify, $\delta_N<10^{-6}$; with the range in
print, $\delta_N<2^{-75}$. A positive saving that is at most
$\delta_N$ decides nothing.

*Proof.* 1 and 3 are (d) with Proposition 1 (b); 2 is Proposition 1
(c), because $\exp(-(\delta-\delta_N)/A_1)<4^{-1/100}$ there.
$\qquad\blacksquare$

**What the gap $\delta_N$ is.** The upper bound of (d) loses
$\delta_N$ because a start beyond the verified range could carry
weight for ever. So the two directions meet only up to $\delta_N$:
this is an equivalence between (LF) and a saving in the mean share
for savings above $\delta_N$, and not below.

## Proposition 3: a signed sum

Put $\sigma=3/2$, and for $y\ge2$ let $\chi(y)=2$ if $3\mid y$ and
$\chi(y)=-1$ otherwise. For $j\ge0$ the polynomials

$$
S_j(u)=\sum_{n\ge1}\frac{u^{E_j(n)}}{(n+1)^{\sigma}},\qquad
D_j(u)=\sum_{n\ge1}\frac{\chi(n+1)\,u^{E_j(n)}}{(n+1)^{\sigma}}
$$

have degree at most $j$. For a polynomial $f$ let $\Lambda_tf$ be the
sum of its coefficients of $u^s$ over $0\le s\le t/100$. Put
$p(u)=\tfrac{49}{80}+\tfrac38u$ and, for $t\ge1$,

$$
X_t=\Lambda_tS_t(u),\qquad
d_t=\Lambda_t\sum_{j<t}p(u)^{\,t-1-j}D_j(u),\qquad
\mathcal D(z)=\sum_{t\ge1}\frac{d_t}{(t+1)^2}\,z^t .
$$

The constants are $S=\zeta(3/2)-1$, $a=\sqrt{3/8}$, $\rho_3=79/80$,
$\eta=\rho_3^{49/50}$, $L=\sum_{m=1}^{15}(2m+1)^{-3/2}$ and
$C=S+L\rho_3^{-14}/(1-\rho_3)$.

**Proposition 3.** (a) For every $t\ge1$,
$0\le X_t\le C\eta^t+a\,d_t$ and $|d_t|\le160\,S$.

(b) If there are $M\ge0$ and $\delta>0$ with $d_t\le Me^{-\delta t}$
for every large $t$, then (H) holds. In particular (H) holds if
$d_t\le0$ for every large $t$.

(c) $\mathcal D$ converges on the closed unit disk, and it has a
meromorphic continuation to a neighbourhood of $z=1$ if and only if
there are $M$ and $\delta>0$ with $|d_t|\le Me^{-\delta t}$ for every
$t\ge1$.

*Proof of (a).* Write $f\preceq g$ when every coefficient of $g-f$ is
non-negative. By the step, with the indicator of $3\mid m+1$ written
as $\tfrac13(1+\chi(m+1))$,

$$
S_{j+1}(u)=u\sum_{m\ge1}\frac{u^{E_j(m)}}{(2m+1)^{\sigma}}
+\Bigl(\frac32\Bigr)^{\sigma}\sum_{3\mid m+1}\frac{u^{E_j(m)}}{(m+1)^{\sigma}}
=u\sum_{m\ge1}\frac{u^{E_j(m)}}{(2m+1)^{\sigma}}+a\,(S_j+D_j).
$$

For $m\ge16$, $(2m+1)^{-\sigma}\le(17/33)^{\sigma}(m+1)^{-\sigma}
\le\tfrac38(m+1)^{-\sigma}$, because $(17/33)^3<(3/8)^2$. And
$a<\tfrac{49}{80}$, because $\tfrac38<(49/80)^2$. So

$$
S_{j+1}\preceq p\,S_j+a\,D_j+L_j,\qquad
L_j(u)=\sum_{m=1}^{15}\frac{u^{1+E_j(m)}}{(2m+1)^{\sigma}} .
$$

Only the term $aS_j$, whose coefficients are non-negative, is
enlarged; $aD_j$ keeps its coefficient. Since $p$ has non-negative
coefficients, the inequality can be iterated:

$$
S_t\preceq p^tS_0+\sum_{j<t}p^{\,t-1-j}\,(a\,D_j+L_j).
$$

Apply $\Lambda_t$, which keeps $\preceq$ and is at most the value at
$u=1$ on a polynomial with non-negative coefficients. The first term
gives at most $\rho_3^tS$. By (1) with $N=15$ every exponent of $L_j$
is at least $1+(j-13)/2$, so $\Lambda_t(p^{\,t-1-j}L_j)=0$ unless
$j<t/50+13$, and then it is at most
$\rho_3^{\,t-1-j}L\le\rho_3^{\,49t/50-14+i}L$ with
$i=\lceil t/50+13\rceil-1-j\ge0$. Summing the geometric series,

$$
0\le X_t\le S\rho_3^t+\frac{L\rho_3^{-14}}{1-\rho_3}\,\eta^t+a\,d_t
\le C\eta^t+a\,d_t .
$$

The sum of the absolute values of the coefficients of $D_j$ is at
most $2S$, so $|d_t|\le2S\sum_{i\ge0}\rho_3^i=160\,S$.

*Proof of (b).* An $n\ge1$ with $E_t(n)\le t/100$ contributes
$(n+1)^{-3/2}$ to $X_t$. So for large $t$,
$(n+1)^{-3/2}\le C\eta^t+aMe^{-\delta t}\le(C+aM)\,\vartheta^t$ with
$\vartheta=\max(\eta,e^{-\delta})<1$, and
$b(n)\ge\log_2(n+1)\ge\tfrac23\bigl(t\log_2(1/\vartheta)-\log_2(C+aM)\bigr)$.
The smaller $t$ are treated as in the proof of Proposition 1 (c).

*Proof of (c).* The series converges on the closed disk because
$|d_t|\le160\,S$. If $|d_t|\le Me^{-\delta t}$, its radius of
convergence exceeds 1. Conversely, let $\mathcal D$ have a meromorphic
continuation near 1. It is bounded on the disk, so the continuation
has no pole at 1 and is holomorphic there. Then so is

$$
H(z)=\sum_{t\ge1}\frac{C\eta^t+a\,d_t}{(t+1)^2}\,z^t ,
$$

whose coefficients are non-negative by (a) and whose radius of
convergence is at least 1. By the theorem of Vivanti and Pringsheim a
power series with non-negative coefficients has a singular point at
its radius of convergence; so the radius of $H$ exceeds 1, and
$C\eta^t+a\,d_t\le K\,(t+1)^2R^{-t}$ for some $R>1$ and $K$. With
$a\,d_t\ge-C\eta^t$, from (a), this gives the exponential bound for
$|d_t|$. $\qquad\blacksquare$

**The first working text's form.** That text obtains $D_j$ from the
power series $F_j(X,u)=\sum_{n\ge1}u^{E_j(n)}X^{n+1}$, which the step
turns into the recursion $F_0=X^2/(1-X)$,
$F_{j+1}(X,u)=uX^{-1}F_j(X^2,u)+(\mathcal C_3F_j)(X^2,u)$ with
$\mathcal C_3\sum a_hX^h=\sum a_{3h}X^h$, by an integral over the two
rays through the primitive cube roots of unity. That form is not used
above. The text also has a variant at $\sigma=7/4$ in which the
positive terms with $v_3(n+1)=1$ are paired with negative terms at
$\tfrac23(n+1)$, and a third sufficient condition, a sign condition on
what the pairing leaves. That variant was read in statement only and
is not derived here.

**The same sum in the variable of the even count (report, not derived
here).** Proposition 3 (c) is about a series in the clock. A third
working text takes the other variable. For a complex $u$ put
$Z_j(u)=\sum_{n\ge1}u^{E_j(n)}(n+1)^{-2}$, which is $S_j(u)$ with the
exponent 2 in the place of $\sigma$: a polynomial of degree at most
$j$ with non-negative coefficients and $Z_j(1)=\zeta(2)-1$. The text
states that the following are equivalent:

- there are $r>0$ and $j_0$ with $Z_j(u)\ne0$ for every complex $u$
  with $|u-1|<r$ and every $j\ge j_0$;
- there is $C$ such that every $n\ge1$ reaches 1 within
  $C\log(n+1)$ steps.

From the first to the second the text argues in full. Without zeros,
$\tfrac1j\log|Z_j|$ is harmonic on the disk and bounded above, so by
Harnack's inequality and Cauchy's estimates the second derivative of
$\tfrac1j\log Z_j$ is bounded near 1, uniformly in $j$. The term of
$n=1$ then gives a derivative of at least $\tfrac12-o(1)$ at $u=1$.
The single term of any $n$ then gives
$E_j(n)\ge(\tfrac12-\varepsilon)j$ once
$j\ge C_\varepsilon\log(n+2)$, and that forces every orbit into the
cycle $1\to2\to1$ in logarithmic time. The converse is in outline
only. A second reader, charged to refute the text, reports that it
followed both directions and names the converse as the part to read
again. No one else has read the text.

So a disk without zeros is no way to (LF) alone. It is the conjecture
with a logarithmic time, which gives (LF) and is not known to follow
from it. The second reader notes why: two starts of fixed weight
with different even densities, as two of the known cycles of $5n+1$
have, put zeros within a distance of order $1/j$ of 1.

## What a proof of the saving has to use

The three propositions of this section say what a proof of a saving
in the mean share cannot be, and where its content must lie.

### Proposition 4: the starts below $2^{\beta j}$

For a real $\beta>0$ let $S_j^\beta$ be the sum of $w_j(n)$ over the
$n$ with $n+1\le2^{\beta j}$, and $C_j^\beta$ its part on
$3\mid n+1$. Consider the statement

$$
(\ast)\qquad\text{there are }\beta>0,\ \delta>0\text{ and }j_0\text{ with }
C_j^\beta\le\Bigl(\frac5{12}-\delta\Bigr)S_j^\beta+2^{-\beta j}
\text{ for every }j\ge j_0 .
$$

**Proposition 4.** Let $N$ be as in the setting. (a) If $(\ast)$ holds
with some $\delta>\delta_N$, then (LF) holds. (b) If (LF) holds, then
$(\ast)$ holds with every $\delta\le\tfrac5{12}$.

*Proof.* (a) Suppose $(\ast)$ and $\rho=1$. Then there are
$h_1<h_2<\dots$ and $\epsilon_k\to0$ with
$S_{h_k}\ge e^{-\epsilon_kh_k}$ and $\epsilon_kh_k\to\infty$. The
starts with $n+1>2^{\beta j}$ carry less than $2^{-\beta j}$ at every
clock, and $S_j\ge e^{-\epsilon_kh_k}$ for $j\le h_k$. So for
$j_0\le j<h_k$,

$$
c_j\le\frac{C_j^\beta+2^{-\beta j}}{S_j}\le\frac5{12}-\delta
+2\cdot2^{-\beta j}e^{\epsilon_kh_k}.
$$

For $j\ge j_1=2\epsilon_kh_k/(\beta\ln2)$ the last term is at most
$2e^{-\epsilon_kh_k}$, which tends to 0. The clocks below
$\max(j_0,j_1)$ are a part $o(1)$ of the $h_k$ clocks, and
$c_j<\tfrac5{12}$ there. So
$\liminf_k(\tfrac5{12}-\bar c_{h_k})\ge\delta$. But for every
$r<1$, $S_{h_k}\ge r^{h_k}$ for large $k$, so by Proposition 2 (c)
that lower limit is at most $A_1\ln(1/r)+\delta_N$, for every $r<1$:
it is at most $\delta_N$. This contradicts $\delta>\delta_N$. So
$\rho<1$, and (LF) holds by Proposition 1 (b).

(b) Let (LF) hold with $c$ and $B$. For $n+1\le2^{\beta j}$,
$b(n)\le\beta j+1$, so $E_j(n)\ge cj-B\,(2+\beta j)$ and
$S_j^\beta\le4^{-(c-B\beta)j+2B}$. For $\beta<2c/(2B+1)$ and large
$j$ this is below $2^{-\beta j}$, and then
$C_j^\beta\le S_j^\beta\le2^{-\beta j}$. $\qquad\blacksquare$

So a proof of the saving is a bound for the share of one class among
the starts of at most $\beta j$ bits at the clock $j$, with an error
$2^{-\beta j}$: starts whose clock is far beyond their length. That
is where the weight is, by Proposition 1 (a), and nothing about
larger starts enters.

**A sufficient condition on single orbits (report).** The same
starts can be named one by one. For a clock $j$ put
$q_j=\lceil-\log_2S_j\rceil$, $m_j=8(q_j+1)$ and
$K_j=\lceil5m_j/32\rceil$, and consider

$$
(\ast\ast)\qquad E_{j+m_j}(n)-E_j(n)\ge\frac{m_j}{40}
\quad\text{for every }j\text{ with }j\ge5m_j,\ m_j\ge1680
\text{ and every }n\ge1\text{ with }b(n)+E_j(n)\le K_j .
$$

The statement: $(\ast\ast)$ implies $S_t\le C\,2^{-t/48}$ for some
$C$ and every $t\ge0$. Then $\rho\le2^{-1/48}<4^{-1/100}$, so (H)
holds by Proposition 1 (c), and every $n$ with $E_t(n)\le t/100$ has
$\log_2(n+1)\ge t/2400-\tfrac12\log_2C$, because
$4^{-t/100}(n+1)^{-2}\le w_t(n)\le S_t$.

*The argument*, in three steps.

1. *The starts that are not cheap carry little.* For an integer $K$,
   the $n$ with $b(n)+E_j(n)>K$ carry less than $2^{1-K}$ of the
   weight at the clock $j$. Those with $n<2^K$ are fewer than $2^K$,
   and each has $(n+1)\,2^{E_j(n)}>2^K$, so $w_j(n)<2^{-2K}$; the
   others sum to less than $\sum_{y>2^K}y^{-2}<2^{-K}$. Since
   $K_j=q_j+1+\lceil m_j/32\rceil$ and $2^{-q_j}\le S_j$, at $K=K_j$
   this is at most $2^{-m_j/32}S_j$.
2. *One block.* At a clock $j$ of $(\ast\ast)$, each $n$ with
   $b(n)+E_j(n)\le K_j$ has $w_{j+m_j}(n)\le4^{-m_j/40}w_j(n)$. With
   step 1,
   $S_{j+m_j}\le\bigl(2^{-m_j/20}+2^{-m_j/32}\bigr)S_j\le2^{-m_j/33}S_j$,
   because $3\cdot2^{-m/32}\le2^{-m/33}$ for $m\ge1680$.
3. *All clocks.* Put $F(t)=-\log_2S_t$. It is positive, it does not
   decrease, and it tends to infinity: no start has only odd terms
   from some time on, so every $w_t(n)$ tends to 0, and
   $w_t(n)\le(n+1)^{-2}$. So $m_j\ge1680$ from some clock $j_0$
   on. From $j_0$ go from a clock $j$ to $j+m_j$ if $j\ge5m_j$, and
   to $j+1$ otherwise, and let $c=\max(j_0,81)$. Every clock $j$ that
   is met has $j\le40F(j)+c$. In the second case
   $j+1\le5m_j\le40F(j)+80$. In the first case
   $j+m_j\le40F(j)+c+m_j\le40F(j+m_j)+c$, by step 2. A clock $t$
   between $j$ and $j+m_j$ has
   $t\le j+m_j\le40F(j)+c+8F(j)+16\le48F(t)+c+16$. So
   $t\le48F(t)+c+16$ for every $t$, which is the bound for $S_t$.

*Report, not derived here.* The implication is from the notes of the
work that wrote the first source of this page. A second session of
that model put it in this form, on single orbits, and computed one
figure: at the clock $j=33$, where $m_j=224$ and $K_j=35$, the least
value of $E_{j+m_j}(n)-E_j(n)$ over the 2,582,167 starts with
$b(n)+E_j(n)\le35$ is 81, at $n=10507503$, where $(\ast\ast)$ would
ask for $5.6$. That clock is not one of $(\ast\ast)$, whose clocks
are at least 8400, and the figure is not rerun here. No second
reader has judged the argument. The notes give step 3 in one
sentence; the three steps are written out here by this page's
author. What it does not give:
$(\ast\ast)$ implies (LF), which is not proved, so $(\ast\ast)$ is
not proved either. It asks every start that is cheap at the clock
$j$ to meet an even term in one step out of 40 for the next $m_j$
steps, where $m_j$ is about eight times the number of binary digits
of $1/S_j$.

### Proposition 5: the step alone has almost invariant weights of share 5/12

The step of the clock is a linear map on weights. For a function
$\nu\ge0$ on the positive integers with finite sum $\|\nu\|$, let

$$
(P\nu)(n)=4^{-[n\text{ even}]}\Bigl(\frac{T(n)+1}{n+1}\Bigr)^2\,\nu(T(n)) .
$$

So the weight at $m$ goes to the even parent $2m$ with the factor
$\tfrac14\bigl(\tfrac{m+1}{2m+1}\bigr)^2$ and, when $3\mid m+1$, to
the odd parent with the factor $\tfrac94$. Then $w_{j+1}=Pw_j$, and
as in Proposition 2 (a), for every such $\nu$,

$$
\|P\nu\|=\frac94\sum_{3\mid m+1}\nu(m)+\sum_m\Bigl(\frac1{16}+g(m+1)\Bigr)\nu(m).\tag{2}
$$

**Proposition 5.** For every integer $Y\ge1$ and every real
$\eta>0$ there is a function $\nu\ge0$ on the positive integers,
not zero and with finite support, such that

- $\nu(n)=0$ for every $n\le Y$;
- $\|P\nu-\nu\|\le\eta\,\|\nu\|$;
- the share $c(\nu)=\sum_{3\mid n+1}\nu(n)/\|\nu\|$ has
  $-\tfrac49\bigl(\eta+\tfrac1{8(Y+2)}\bigr)\le c(\nu)-\tfrac5{12}\le\tfrac49\,\eta$.

*Proof.* Let $\delta_z$ be the unit weight at $z$,
$W_d(z)=\|P^d\delta_z\|$ and $A_D(z)=\sum_{d\le D}W_d(z)$.

*Two bounds.* $P^d\delta_z$ is carried by the $n$ with $T^d(n)=z$,
where its value is $(z+1)^2w_d(n)$. So $W_d(z)\le(z+1)^2S_d<(z+1)^2$.
If $z+1=2\cdot3^Lu$, then $z$ and its next $L-1$ odd parents have
$m+1$ divisible by 3, so $W_d(z)\ge(9/4)^d$ for $d\le L$.

*The depth.* Fix $L\ge1$ and $0<\varepsilon<1$, and for $z$ as above
let $M(z)$ be the least integer with
$(1+\varepsilon)^M>(L+M+1)\,(z+1)^2\,(4/9)^L$. Some $D$ with
$L\le D<L+M(z)$ has $W_{D+1}(z)\le\varepsilon A_D(z)$. Otherwise
$A_{D+1}>(1+\varepsilon)A_D$ for each of them, and
$A_{L+M}>(1+\varepsilon)^M(9/4)^L>(L+M+1)(z+1)^2$, against the first
bound.

*The end point.* $M(z)$ does not decrease with $z$ and is at most a
multiple of $L+\log u$. For $U\ge1$ the numbers
$z_u=2\cdot3^Lu-1$, $u\le U$, are distinct, and the terms
$T^d(n_0)$ with $n_0\le Y$ and $d\le L+M(z_U)$ are at most
$Y\,(L+M(z_U)+1)$. For $U$ large that is less than $U$, so some $z_u$
is none of them. Take that $z=z_u$, the $D$ above, and
$\nu=\sum_{d\le D}P^d\delta_z$. No $n_0\le Y$ reaches $z$ in at most
$D$ steps, so $\nu(n)=0$ for $n\le Y$.

*The defect.* $P\nu-\nu=P^{D+1}\delta_z-\delta_z$, so
$\|P\nu-\nu\|\le W_{D+1}+1\le\varepsilon A_D+1$, and
$\|\nu\|=A_D\ge(9/4)^L$. So
$\|P\nu-\nu\|\le(\varepsilon+(4/9)^L)\,\|\nu\|$. Take
$\varepsilon=\eta/2$ and $L$ with $(4/9)^L\le\eta/2$.

*The share.* $\bigl|\|P\nu\|-\|\nu\|\bigr|\le\eta\|\nu\|$, and on the
support of $\nu$, $0<g(n+1)\le g(Y+2)\le\tfrac1{8(Y+2)}$. By (2),
$\tfrac94c(\nu)$ lies between
$1-\eta-\tfrac1{16}-\tfrac1{8(Y+2)}$ and $1+\eta-\tfrac1{16}$.
$\qquad\blacksquare$

**What it closes.** If (LF) fails, the weights $w_j$ are, on average
over the clocks, almost invariant under $P$, and their mean share is
within $\delta_N$ of $\tfrac5{12}$: that is Proposition 2. A proof of
the saving would therefore show that the $w_j$ are not of that kind.
Proposition 5 says that this cannot come from $P$ alone. Weights that
$P$ almost preserves exist, they avoid any finite set of starts, and
their share is as near to $\tfrac5{12}$ as wanted. So no argument
that uses only the equation $w_{j+1}=Pw_j$, positivity and the size
of $S_{j+1}/S_j$ gives the saving: not a gap in the spectrum of $P$,
and not the uniqueness of an invariant weight. What the weights of
Proposition 5 lack is the starting point of Proposition 4: they come
from one end point, and are not confined to starts that are short
against the clock.

### Proposition 6: constraints on the masses of cells do not give a rate

Read the same weights by where the orbits are at the clock $j$. For a
function $m\ge0$ on the positive integers with finite sum, let $Qm$
be the function that moves the weight at $x$ to $T(x)$, multiplied by
$\tfrac14$ when $x$ is even. With $w_0(n)=(n+1)^{-2}$,
$\|Q^jw_0\|=S_j$.

Let the positive integers be divided into **cells**. For an integer
$k\ge1$ and a real $\theta>0$, a **certificate** is a set
$\mathcal K$ of functions $m\ge0$ with finite sum such that

- (i) $w_0\in\mathcal K$;
- (ii) $m\in\mathcal K$ implies $Q^km\in\mathcal K$;
- (iii) if $m\in\mathcal K$, $m'\ge0$, and $m'$ and $m$ have the same
  sum over every cell, then $m'\in\mathcal K$;
- (iv) $\|Q^km\|\le\theta^k\|m\|$ for every $m\in\mathcal K$.

A certificate gives $S_{ik}\le\theta^{ik}S_0$ for every $i$, so
$\rho\le\theta$, and with $\theta<1$ it would prove (LF) by
Proposition 1 (b). Condition (iii) says that membership reads the
masses of the cells and nothing else. A finite system of linear
inequalities between the masses of cells that is kept by $Q^k$ and
that forces (iv) is one case; the inequalities may be signed.

**Proposition 6.** Let the cell of $n$ be given by its shell $h$, where
$2^h\le n<2^{h+1}$, and by the class of $n$ modulo $2^{b_h}q_h$, with
integers $b_h\ge0$ and odd $q_h\ge1$. Suppose that for some $h_0$

$$
b_{h'}+\lceil\log_2q_h\rceil+k\le h\qquad\text{for all }h\ge h_0
\text{ and }h\le h'\le h+k .\tag{3}
$$

Then every certificate has $\theta\ge1$.

Condition (3) lets the cells read all the binary digits of $n$ but
about $2k$ of them, and a class modulo an odd number as well.

*Proof.* By (3) at $h'=h$, $M_h=h-\lceil\log_2q_h\rceil\ge b_h+k$ for
$h\ge h_0$, and $2^{M_h}q_h\le2^h$. So every shell $h\ge h_0$ has, for
each class modulo $q_h$, an integer of that class that is
$-1$ modulo $2^{M_h}$.

Let $C_0$ be a cell of the shell $h_0$ whose class is $-1$ modulo
$2^{b_{h_0}}$; it is not empty, and $\tau=\sum_{C_0}w_0>0$. We show
that there are $m_0=w_0,m_1,m_2,\dots$ in $\mathcal K$ and integers
$x_1,x_2,\dots$ such that $\|m_i\|\le\theta^{ki}\|w_0\|$,
$m_i(x_i)\ge\tau$ for $i\ge1$, and $x_i\equiv-1$ modulo $2^{b_h}$ for
the shell $h\ge h_0$ of $x_i$. Then
$\tau\le\theta^{ki}\|w_0\|$ for every $i$, and $\theta\ge1$.

*One round.* Let $h$ be the shell of $x_i$; for $i=0$ let $h=h_0$.
Take $\tilde x$ in the shell $h$ with $\tilde x\equiv-1$ modulo
$2^{M_h}$ and $\tilde x\equiv x_i$ modulo $q_h$; for $i=0$, with
$\tilde x$ in the class of $C_0$ modulo $q_{h_0}$. As $M_h\ge b_h$,
$\tilde x$ is in the cell of $x_i$, or in $C_0$. Move the weight
$\tau$ from $x_i$ to $\tilde x$, or the whole weight of $C_0$ to
$\tilde x$ for $i=0$. By (iii) the new function $m'$ is in
$\mathcal K$, with $\|m'\|=\|m_i\|$.

$\tilde x+1$ is divisible by $2^{M_h}$ and $M_h\ge k$, so the next
$k$ steps from $\tilde x$ are odd, and $Q^k$ moves the weight $\tau$
without loss to $x'=(3/2)^k(\tilde x+1)-1$, with $x'\equiv-1$ modulo
$2^{M_h-k}$. As $1<(3/2)^k<2^k$, the shell $h'$ of $x'$ has
$h\le h'\le h+k$, and by (3) $b_{h'}\le M_h-k$. So
$x'\equiv-1$ modulo $2^{b_{h'}}$. Put $m_{i+1}=Q^km'$ and
$x_{i+1}=x'$: by (ii) and (iv), $m_{i+1}\in\mathcal K$ and
$\|m_{i+1}\|\le\theta^k\|m_i\|$. $\qquad\blacksquare$

The same proof gives the same conclusion for a sequence of sets
$\mathcal K_i$ with $Q^k\mathcal K_i\subseteq\mathcal K_{i+1}$ in
place of (ii): the constraints may change with the clock.

**What it closes.** A proof that $S_{j+k}\le\theta^kS_j$ with
$\theta<1$, made of constraints on how much weight the orbits have in
each shell and each residue class at the clock $j$, however the
constraints are combined. Such constraints cannot tell an integer
from another one of its cell, and within a cell there is always one
that begins with $k$ odd steps and lands in a cell of the same kind.
What an integer pays later for a long run of odd steps is paid by
that integer, and a constraint on masses does not follow it.
[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538 (c) (tier 0) is a statement of the same kind for counts: a bound that holds alike on every block of $2^h$ consecutive integers cannot pass the horizon]].

**What it leaves.** Constraints that are not functions of the masses
of cells: a bound for each start, weights that vary inside a cell,
and cells so fine that each holds one integer, where a certificate is
a rank along orbits.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has two further statements from the same working text, read and not derived: the conclusion of Proposition 6 for cells that also read the exact power of 2 dividing $n+1$, and a bound for the rate of a bound for each start that is read from ternary digits by nonnegative matrices]].
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|A third report there, from another working text, is about weights that vary inside a cell by a power of $n+1$: tests of that kind give a rate only on cells of at most six integers in infinitely many shells, and then only if some orbit never reaches 1]].
[[research/g2_divergence/growth_ceiling_l984/cell_tests_free_walks_and_forced_orbit|A page derives the one orbit that such a system forces, and has a partition of the kind left for $k=2$ on which every walk of odd steps and of moves to a smaller member of a cell ends; a second reader judged that both stand]].
[[research/g2_divergence/growth_ceiling_l984/transfer_factor_and_merge_shares|Another page has two reports that a second reader judged to stand: one weight that is a coefficient of the cell times a power of $n+1$ has the transfer inequality of $K$ steps only with a factor above $(3/2)^{K(\beta-\alpha)}$, on cells of $2^{\beta h}$ consecutive integers and a class modulo an odd number up to $2^{\alpha h}$; and the true masses at the two parents of a merge differ by factors $2^{d/3}$ in either direction at equal residues]].

## What the shares look like

*Report.* These are the outward enclosures of the first text's second
reader, over all positive integers; they are not recomputed here
beyond $j=12$.

| $j$ | $c_j$ | $\bar c_{j+1}$ |
|---:|---:|---:|
| 27 | [0.319365, 0.319368] | [0.222590, 0.222592] |
| 55 | [0.150002, 0.150175] | [0.227078, 0.227086] |
| 60 | [0.227196, 0.227358] | [0.224658, 0.224677] |
| 64 | [0.157259, 0.160145] | [0.221678, 0.221768] |
| 70 | [0.256453, 0.273165] | [0.218959, 0.219504] |
| 72 | [0.159074, 0.197634] | [0.2186370, 0.2200432] |

The largest $c_j$ up to $j=72$ is at $j=33$, in
$[0.368474, 0.368488]$. The largest single weights there are at the
starts 31 and 47, one in each class, and at $j=70$ at 703 and 1055.
At the clock 60 the same reader has $-\tfrac1h\log_2(S_h/S_0)$ in
$[0.84390, 0.84392]$, that is $0.585$ in natural units, and the saving
$\tfrac5{12}-\bar c_{61}$ is $0.192$: between $0.2404$ and $0.4757$
times that rate, as (d) has it in the limit. These are values at
clocks that small starts dominate; they say nothing of the limit.

## A neighbour: the class 1 modulo 4 at the odd terms

*Report.* This criterion has another sum, over the odd starts and
with a clock that counts odd steps, and another class. It is not one
of the propositions above; its standing is at the end of the
section.

For an odd $x\ge1$ put $Y_0(x)=x$ and $K_0(x)=0$, and for $j\ge0$,
with $y=Y_j(x)$ and $k=v_2(3y+1)-1$,

$$
Y_{j+1}(x)=\frac{3y+1}{2^{k+1}},\qquad K_{j+1}(x)=K_j(x)+k .
$$

So $Y_j(x)$ is the odd term of the orbit of $x$ after $j$ odd steps,
$K_j(x)$ is the number of even steps before it, and
$Y_j(x)=T^{\,j+K_j(x)}(x)$. Put

$$
u_j(x)=\Bigl(\frac{15}{16}\Bigr)^j\frac{16^{-K_j(x)}}{(Y_j(x)+1)^2},\qquad
U_j=\sum_{x\ \mathrm{odd}}u_j(x),\qquad
\phi_j=\frac1{U_j}\sum_{Y_j(x)\equiv1\ (\mathrm{mod}\ 4)}u_j(x).
$$

**Statement.** (a) $0<U_j<\infty$ and
$U_{j+1}\le\tfrac5{12}\bigl(1-\tfrac34\phi_j\bigr)U_j$ for every
$j\ge0$.

(b) (LF) holds if and only if $\limsup_jU_j^{1/j}<\tfrac5{12}$.

(c) If $\phi_j\ge\tfrac4{75}$ for every $j\ge0$, then
$U_j\le U_0\,(2/5)^j$ for every $j$, and (LF) holds.

*Argument.* (a) One transition takes $y$ to $y'=(3y+1)/2^{k+1}$, and
$2^{k+1}(y'+1)-3(y+1)=2^{k+1}-2\ge0$. So it multiplies the weight by
at most $\tfrac{15}{16}\cdot16^{-k}\cdot\tfrac{4^{k+1}}9
=\tfrac5{12}\,4^{-k}$. Here $k=0$ exactly when $y\equiv3$ modulo 4.
So the factor is at most $\tfrac5{12}$ on that class and at most
$\tfrac5{48}$ on the class $y\equiv1$, and the sum over $x$ gives the
inequality. Also $y'+1\le\tfrac32(y+1)$, so for every odd $x$

$$
\Bigl(\frac32\Bigr)^j\frac{x+1}{2^{K_j(x)}}\le Y_j(x)+1\le
\Bigl(\frac32\Bigr)^j(x+1),\qquad
\Bigl(\frac5{12}\Bigr)^j\frac{16^{-K_j(x)}}{(x+1)^2}\le u_j(x)\le
\Bigl(\frac5{12}\Bigr)^j\frac{4^{-K_j(x)}}{(x+1)^2}.\tag{N}
$$

The upper bound is summable over $x$, and the term of $x=1$ is
positive.

(b) Suppose that $U_j\le C\,(\tfrac5{12}\vartheta)^j$ for every $j$,
with $\vartheta<1$ and $C\ge1$; a limit superior below $\tfrac5{12}$
gives such numbers. One term of the sum and the lower bound of (N)
give, with $\lambda=\log_2(1/\vartheta)$,

$$
4K_j(x)+2\log_2(x+1)+\log_2C\ge\lambda j\qquad(x\ \text{odd},\ j\ge0).
$$

Take $n\ge1$ and $t\ge0$, and let $q=t-E_t(n)$ be the number of odd
terms among the first $t$. If $q=0$ then $E_t(n)=t$. Otherwise let
$x$ be the odd part of $n$. The $q$-th odd term of $n$ is
$Y_{q-1}(x)$, so $K_{q-1}(x)\le E_t(n)$, and $\log_2(x+1)\le b(n)$.
The display at $j=q-1$ gives

$$
(4+\lambda)\,E_t(n)\ge\lambda t-\lambda-2\,b(n)-\log_2C ,
$$

which is (LF). Conversely let (LF) hold with $c$ and $B$; its case
$n=t=1$ gives $B>0$. At the time $t=j+K_j(x)$ it gives
$K_j(x)\ge cj-B\,(1+b(x))$, so $K_j(x)\ge cj/2$ or
$b(x)>cj/(2B)-1$. The sum of $(x+1)^{-2}$ over the odd $x$ is below
1, and over the $x\ge X$ it is at most $1/X$. So by (N)

$$
U_j\le\Bigl(\frac5{12}\Bigr)^j\Bigl(4^{-cj/2}+2^{\,2-cj/(2B)}\Bigr),
$$

and the limit superior is at most
$\tfrac5{12}\max\bigl(2^{-c},2^{-c/(2B)}\bigr)$.

(c) $\tfrac5{12}\bigl(1-\tfrac34\cdot\tfrac4{75}\bigr)=\tfrac25$, so
(a) gives the bound, and (b) gives (LF).

**What it says.** The factor $\tfrac5{12}$ is the largest factor of
one transition, and a share of the class $1$ modulo 4 lowers it. By
(b) the decay of $U_j$ beyond that factor is the floor again, as the
decay of $S_j$ is in Proposition 1. A share of the class that is
bounded below by $\tfrac4{75}$ at every clock would give the floor,
by (c). The corpus has no proof of such a bound.

**What it does not give.**

- **(c) is one way.** Nothing here derives a lower bound for
  $\phi_j$ from (LF), at any clock, and nothing shows that there is
  none. The working text calls the condition "sufficient, not
  equivalent"; only "sufficient" is shown.
- **No strict gain at one transition.** The start $x=2^{h+1}-1$ has
  $K_j(x)=0$ for $j\le h$, and the factor is exactly $\tfrac5{12}$
  at each of those $h$ transitions.
- **Values at small clocks only.** $\phi_0=\tfrac34$ exactly, since
  $x\equiv1$ modulo 4 says that $(x+1)/2$ is odd. A second reader
  enclosed the sums over all odd $x$ and found
  $\phi_j\ge\tfrac4{75}$ for $0\le j\le33$, with
  $0.08241\le\phi_{23}\le0.08385$. These were computed by a program
  that is not in the repository and were not computed again here.
  They give no rate and no bound at every clock.

**Standing.** *Report.* The statement is from a working text, which
has the three parts with a shorter argument. A second reader, who
did not write it, judged that it stands. That reader made explicit
the passage in (b) from the odd starts at the clock of odd steps to
every start and every time, and the constants of the converse. It
checked the transitions and the bounds (N) on every odd
$x<2^{17}$ for 32 transitions, and the passage on every
$n\le4096$ for 150 steps. The argument above is this page's
author's derivation from the statement, as for the propositions;
the transitions were computed again for the odd $x<2^{12}$ and six
transitions. No record is filed.

## What this does and does not give

- **No floor.** Proposition 2 ties two open statements together and
  Proposition 3 is an implication with an open hypothesis.
  Propositions 4 to 6 say where the content of a proof lies and close
  two shapes of proof; they bound nothing.
- **The mean share is not a way round the floor.** By the Corollary, a
  bound $\limsup_h\bar c_h\le\tfrac5{12}-\delta$ with
  $\delta>\delta_N$ gives (LF), and (LF) gives such a bound with some
  $\delta>0$. By
  Proposition 1 (a) the mass sits on the starts that are cheapest for
  the floor, so the share is a statement about the classes modulo 3
  of those starts. A proof of the bound has to say which they are.
- **No converse for the signed sum.** Whether (LF) gives the decay of
  $d_t$ is not shown here.
- **No share for the class 1 modulo 4.** The report of the section
  before this one gives the floor from a share of at least
  $\tfrac4{75}$ at every clock, and no such share is shown.
- **Nothing for other maps.** The proof of Proposition 3 needs the
  cost $2^{-\sigma}(1+3^{\sigma-1})$ of the two parents of a large
  $m$ to be below 1, which it is at $\sigma=3/2$. With $5n+1$ in place
  of $3n+1$ the cost $2^{-\sigma}(1+5^{\sigma-1})$ is 1 at $\sigma=1$
  and increases with $\sigma$, so it exceeds 1 at every exponent for
  which the sums converge, as the first working text notes.

## Evidence

[[research/g2_divergence/growth_ceiling_l984/evidence/_index|The checks of this folder]],
item 6, verify with exact rationals: the step, term by term, for
$n\le1200$ and $j<12$; that every $n\le2^{16}$ reaches 1, with the
entrance times and (1); the constants of the proofs; and, for
$j\le12$, enclosures over all positive integers of $S_j$ and $c_j$,
which are below $5/12$ and agree with Proposition 1 (a) and
Proposition 2 (a). The starts up to $2^{16}$ enter the cycle after at
most 213 steps. To four decimals the shares $c_0,\dots,c_{12}$ are
0.2834, 0.1703, 0.2271, 0.1266, 0.2531, 0.1246, 0.2438, 0.1441,
0.2200, 0.1554, 0.2240, 0.1615 and 0.2822, each enclosed to better
than $10^{-3}$.

For Propositions 5 and 6 the same item builds, in exact fractions,
the weights of Proposition 5 at three end points, with 81, 114 and
1640 starts, the least of them 127, 2559 and 1819, and checks their
defect and their share against the bounds; and it runs 200 rounds of
the proof of Proposition 6 with exact integers for three choices of
$k$ and $q$.

---
name: theory/g0_cycles/L2965_mixed_context_phase_quotients/_proof
desc: >-
  Exact two-sided residue extension and cyclic phase-quotient equations retain the shifted exponent clock, with ordinary offset excursions limiting carry-only exclusion laws.
tags: []
sources: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:10:49Z
---

# theory/g0_cycles/L2965_mixed_context_phase_quotients/_proof

***

Throughout, $\mu\ge3$ is odd, $c$ is odd, and every exponent is
a positive integer. Contexts refer to literal affine rows
$\mu x_i+c=2^{e_i}x_{i+1}$. Native controls keep their own multiplier
and sign. For a word $w$ define $E(w)$ and $S_\mu(w)$ by
$S_\mu(\varnothing)=0$ and
$S_\mu(we)=\mu S_\mu(w)+2^{E(w)}$.

## Exact context and extension

Let $f$ future rows have weight $F$, and $p$ past rows have weight $E$.
The class of roots for which all these rows are ordinary odd integers is
given by

$$
r\equiv(2^F-cS_\mu(\text{future}))\mu^{-f}\pmod{2^{F+1}},
\qquad
r\equiv cS_\mu(\text{past})2^{-E}\pmod{\mu^p}.
$$

The first condition says the future endpoint is odd, and backward
substitution recovers each intermediate odd integer. The second makes
the oldest past endpoint integral; its oddness and all intermediate
oddness follow because $c$ is odd and every exponent is positive.
CRT gives a unique odd $r$ with $0<r<M=2^{F+1}\mu^p$.

Let $y,z$ be the future and past endpoint labels of this representative.
Changing the root to $r+Mu$ changes $y$ by $2\mu^{f+p}u$.
Appending a future exponent $e$ therefore requires

$$
\mu y+c+2\mu^{f+p+1}u\equiv2^e\pmod{2^{e+1}}.
$$

After division by two its coefficient is odd, so it has exactly one
solution $0\le u<2^e$. The new least representative is $r_F=r+Mu$,
with modulus $2^eM$.

Changing the root to $r+Mv$ changes $z$ by $2^{E+F+1}v$.
Prepending exponent $g$ therefore requires

$$
2^g z-c+2^{g+E+F+1}v\equiv0\pmod\mu.
$$

The coefficient is invertible modulo odd $\mu$, so exactly one
$0\le v<\mu$ works. The new representative is $r_P=r+Mv$ with
modulus $\mu M$. Extending in either order describes the identical
final CRT class. If $v_F,u_P$ are the second wraps, uniqueness gives

$$
r+Mu+2^eMv_F=r+Mv+\mu Mu_P,
\qquad u+2^e v_F=v+\mu u_P.
$$

Thus the raw wrap increments have zero circulation around the context
square. There is no strictly positive circulation in these increments
alone. For a positive ordinary closed source with $M>x_0$, its class
representative is already $x_0$ and actual further extensions freeze.

## Coupling every actual phase

Fix nonnegative $f,p$. For each phase $i$ of one closed word of length
$K$, take its actual $f$ future rows and $p$ past rows, with indices
interpreted periodically. Let their future weight be $F_i$, and let
$r_i,M_i=2^{F_i+1}\mu^p$ be as above. Put

$$
t_i=\frac{x_i-r_i}{M_i},\qquad
h_i=\frac{\mu r_i+c-2^{e_i}r_{i+1}}{M_i}.
$$

For $f\ge1$, the next label of $r_i$ and $r_{i+1}$ share the exact
future prefix of length $f-1$, of weight $F_i-e_i$. They are congruent
modulo $2^{F_i-e_i+1}$, so the numerator defining $h_i$ is divisible
by $2^{F_i+1}$. If $f=0$, it is even directly.
For $p\ge1$, let $E_*$ and $S_*$ describe the last $p-1$ past rows
at phase $i$. Then
$r_i\equiv cS_*2^{-E_*}\pmod{\mu^{p-1}}$, whereas the past class
at phase $i+1$ gives
$2^{e_i}r_{i+1}\equiv c(\mu S_*+2^{E_*})2^{-E_*}\pmod{\mu^p}$.
Subtracting proves divisibility by $\mu^p$; when $p=0$ there is no
condition. The two factors are coprime, so $h_i\in\mathbb Z$.

The moving future weights obey $F_{i+1}=F_i-e_i+e_{i+f}$, so

$$
2^{e_i}M_{i+1}=2^{e_{i+f}}M_i,\qquad
2^{e_{i+f}}t_{i+1}=\mu t_i+h_i.
$$

Both identities hold at the closing seam. Put
$B'_j=\sum_{a<j}e_{a+f}$ and $A=\sum_{i=0}^{K-1}e_i$.
Composing the $K$ quotient rows gives

$$
(2^A-\mu^K)t_0
=\sum_{j=0}^{K-1}\mu^{K-1-j}2^{B'_j}h_j.
$$

The clock is the $f$-rotated word, with $f$ reduced modulo $K$;
replacing it by the unshifted weights in this sum is generally false.

One positive ordinary source makes every $t_i$ a nonnegative integer:
$x_i$ lies in its own class and $r_i$ is the least positive
representative. If an independently justified upper bound for $x_0$
is below $M_0$, then $t_0=0$. These are the integrality inputs;
rational sources need not have integral or nonnegative quotients.

For $\mu=3,c=1$, $1\le r_i\le M_i-1$ gives
$-2^{e_{i+f}}<h_i<3$, and hence

$$
1-2^{e_{i+f}}\le h_i\le2.
$$

This bound is necessary. It is not a characterization of the carry
sequences produced by actual unit contexts.

## Exact first tests and counterexamples

The evidence checks both extension orders on every native control and
on the retained rational words, as well as the following comparisons.
For $1\le r,s\le6$, complete the word
$(1,2)^r(1,1,2)^s$ by the single exponent that makes its total weight
the least integer strictly exceeding $K\log_2 3$. All $36$ words
have the recorded closing-source thresholds; the first repeated
context has representative $2^{3r+1}-5$.

The literal $27$-to-$377$ prefix has exponents
$(1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1)$,
root $27$ and modulus $536870912$. Appending the actual exponent two
has $u=0$. Prepending $g=1$ or $2$ has $v=1$ or $2$, giving final
roots $2147483675$ and $4294967323$. The open forward path cannot
have an ordinary predecessor because $3\mid27$.
Adjacent transfers have opposite residue movements:
$(1,1,3)\to(1,2,2)$ gives $55\to43$, while
$(1,1,1,1,4)\to(1,1,1,2,3)$ gives $95\to175$.

For the first and second $306$-state inputs with $f=p=7$, respectively,
the counts of negative/positive/zero carries are $(92,115,99)$ and
$(95,116,95)$. Each has $45$ negative quotients. This detects their
nonordinary rational sources, not arbitrary ordinary unit cycles.

The proposed exclusion of every nonnegative quotient excursion from zero
is false. Native $3x-1$ through $5$, word $(1,2)$ and $(f,p)=(0,1)$,
has

$$
r=(5,1),\quad M=(6,6),\quad t=(0,1),\quad h=(2,-3).
$$

Positive $3x+19$ through $5$, word $(1,1,2,4,3)$ and $f=p=1$, has

$$
r=(5,5,11,31,7),\quad M=(12,12,24,96,48),
$$

$$
t=(0,1,1,0,0),\qquad h=(2,1,-3,0,0).
$$

Both have weighted sum zero. A stronger control literally clears the
first $306$-state rational source by its exact denominator $q$, so the
forcing is $c=q$ and its minimum is $qm>q$. With $f=0,p=306$, its
minimum quotient is zero, $304$ other quotients are positive, and
every carry lies in the unit range $1-2^{e_i}\le h_i\le2$ (the
actual extremes are $-56,2$). The full weighted sum is again zero.
The shared evidence reconstructs $q$ from the committed word and checks
every row and closing seam; no cached carry list is a premise.

This last control rules out a termination law using only positive
forcing, minimum greater than forcing, nonnegative integer quotients,
a zero minimum quotient and the unit carry range. It does not refute a
theorem using $c=1$ together with its full ordered residue constraints.
The needed unit-specific closed-source exclusion or strict ordinary
target remains open.

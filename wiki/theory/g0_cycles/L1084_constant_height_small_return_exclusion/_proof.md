---
name: theory/g0_cycles/L1084_constant_height_small_return_exclusion/_proof
desc: "A uniform gain bound from the two exceptional small-numerator prefixes, followed by strict decrease of an actual positive integer source value."
tags: []
sources: []
created: 2026-10-25T02:39:00Z
updated: 2026-10-25T02:39:00Z
---

# theory/g0_cycles/L1084_constant_height_small_return_exclusion/_proof

***

## The normal return estimate

Let $B=2^H$, $b=3^{\nu_3(B-1)}$, and $c=(B-1)/b$.
Suppose a sequence of normal transitions

$$
z_0=r,\qquad 2^{\alpha_i}z_{i+1}=3z_i-c,
\qquad \alpha_i=\nu_2(3z_i-c),\qquad z_n=-s
\tag{1}
$$

has positive odd integer endpoints satisfying $3r<c$, $3s<c$, and
last exponent $\ell=\alpha_{n-1}>H$. Put
$A=\sum_{i<n}\alpha_i$, $\mu=3^n/2^A$, and let $R$ be the
usual positive-forcing numerator of the word $\alpha$.
The conclusion of this section is

$$
\mu<1/2.
\tag{2}
$$

For $H=1,2$ there are no crossing seeds, since $c=1$.
Thus $H\ge3$. Also $n\ge2$: for one step the negative numerator
$3r-c$ has absolute value less than $c<2^H$, so its valuation
cannot exceed $H$. Unrolling (1) gives

$$
cR=3^nr+2^As.
\tag{3}
$$

If $R>3^n$, this implies $\mu(c-r)<s$, and hence
$\mu<s/(c-r)<1/2$.

There are exactly two possible exponent prefixes with $R<3^n$:
all $n-1$ prefix letters equal 1, or the first $n-2$ equal 1 and
the penultimate letter equals 2. Here the final letter is immaterial
to $R$. To verify this classification, let $R_j$ be the prefix numerator,
$E_j$ its exponent total, and put

$$
q_j=\frac{3^j-R_j}{2^{E_j}},\qquad
q_0=1,\qquad q_{j+1}=\frac{3q_j-1}{2^{\alpha_j}}.
\tag{4}
$$

Letters 1 keep $q=1$ until the first larger letter. A letter at least 2
then makes $q\le1/2$; one further letter makes $q\le1/4$; a second
further letter makes $q<0$, after which it stays negative.
A penultimate letter at least 3 also makes the final $q$ negative.
These observations give the stated two exceptions. Equality $R=3^n$
is impossible, since the last summand of $R$ is a power of two and
all other summands are divisible by three.

For the all-one prefix, $R=3^n-2^n$, so (3) becomes

$$
3^n(c-r)=c2^n+2^{n-1+\ell}s.
\tag{5}
$$

Both $c$ and $s$ are odd. Since $\ell>H\ge3$, the right side has
exact valuation $n$. Thus $n=\nu_2(c-r)<H$, using the ordinary
integer inequality $0<c-r<2^H$. Consequently

$$
\mu=\frac{3^n}{2^{n-1+\ell}}
 \le\frac{(3/2)^n}{2^H}
 <(3/4)^H\le27/64<1/2.
\tag{6}
$$

For the prefix ending in 2, $R=3^n-2^{n-1}$ and $A=n+\ell$.
Equation (3) instead gives

$$
3^n(c-r)=c2^{n-1}+2^{n+\ell}s.
\tag{7}
$$

Now $n-1=\nu_2(c-r)<H$, so $n\le H$. It follows that

$$
\mu=\frac{3^n}{2^{n+\ell}}
 \le\frac12(3/4)^H<1/2.
\tag{8}
$$

This proves (2) in every case.

## Retaining the ordinary source value

For the source word in the statement, retain its normalized sum
$S_i$ as well as $U_i$. Put $s_i=\operatorname{sign}(h_i)$,
$m_i=\min(h_i,0)$ and $\alpha_i=e_i+m_{i+1}-m_i$.
The exact half-coordinate identities give

$$
2^{\alpha_i}S_{i+1}=3S_i+B+1,
\qquad 2^{\alpha_i}U_{i+1}=3U_i-s_i(B-1),
\qquad S_{i+t}=S_i,\quad U_{i+t}=-U_i.
\tag{9}
$$

All $\alpha_i$ are positive. At a height-sign change the two
paired letters are $\alpha_i+H$ and $\alpha_i-H$, so
$\alpha_i>H$. Unrolling the second recurrence gives
$(B-1)\mid(2^a+3^t)U_i$. Since $3$ does not divide $2^a+3^t$,
the odd integer $b$ divides $U_i$. The source values are odd,
so every $U_i$, and therefore every $W_i=s_iU_i/b$, is odd.
The resulting transition is

$$
W_{i+1}=s_{i+1}s_i\frac{3W_i-c}{2^{\alpha_i}}.
\tag{10}
$$

Suppose, contrary to the claim, that every height-sign reversal has
output $W=r$ in the positive crossing-seed range $0<3r<c$.
There is at least one reversal, since $h_{i+t}=-h_i$.
Between two consecutive reversals, the next normal transition from
the initial seed is negative, and later normal transitions stay
negative until the last one. Negating its output at the next reversal
produces another seed $s$. Thus this segment has exactly the form (1).

At its start define

$$
Y=\frac{S-br}{2B}.
\tag{11}
$$

If the height is positive, $Y$ is the opposite-half source value;
if the height is negative, $Y$ is the current source value. This follows
from the inverse half-coordinate formulas. Hence $Y$ is an ordinary
positive integer, so $Y\ge1$. The same definition at the end gives
an ordinary source value $Y'=(S'-bs)/(2B)$.

Unrolling the sum recurrence in (9) over the same segment and using (3)
gives

$$
S'=\mu S+\frac{B+1}{c}(\mu r+s),\qquad
Y'=\mu Y+\frac{\mu r+s/B}{c}.
\tag{12}
$$

The second identity uses $bc=B-1$. By (2) and the seed inequalities,

$$
Y'<\frac{Y}{2}+\frac16+\frac1{3B}<Y,
\tag{13}
$$

where the last step uses $Y\ge1$ and $B\ge8$.
Thus consecutive reversals strictly decrease an actual source value.
Since both $S$ and $W$ are half-periodic, these finitely many values
return to their start around the half cycle. This contradicts (13).

The stated positive large output follows as well. A negative reversal output
stays negative under normal transitions, so the next reversal has positive
output. If every positive reversal output were a crossing seed, its first
normal successor would be negative. No reversal can occur at that seed,
because $|3r-c|<2^H$. Hence its next reversal again has positive output.
Following the cyclic sequence of reversals shows that all their outputs
would be positive crossing seeds, the case just excluded. Thus at least
one reversal has positive output $s$ with $3s\ge c$.

At such a reversal the preceding $W$ is negative. Write it as $-z$,
and let its exponent be $\ell>H$. Then

$$
3z+c=2^\ell s,\qquad
bz\ge\frac{(B-1)(2B-3)}9.
\tag{14}
$$

Indeed $s\ge c/3$ and $2^\ell\ge2B$ give the latter bound after
multiplying by $b$, using $bc=B-1$. This is a necessary large signed
excursion for a fully integral source, not an upper bound excluding it.

## First tests and exact scope

For $H=5$, $c=31$, the normal path $3\to-11\to-1$ has
exponents $(1,6)$. Its reversed output is 1 and (12) is
$Y'=(9Y+1)/128$. The integer local pair $(x,y)=(2275,71)$
has paired paths $(2275,3413,5)$ and $(71,107,161)$, with
exponents $(1,11)$ and $(1,1)$ respectively. Its height changes from
5 to $-5$ at the last step, and its smaller ordinary value drops
from 71 to 5. Every identity can be checked by direct substitution.

The height-31 return in
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|L1083]]
has $r=s=1$. It satisfies the return estimate, but its reconstructed
source value is less than one, so it does not contradict (13).
In particular repeating its difference loop cannot produce an integer
cycle by ignoring the sum equation.

For forcing $d$, the difference forcing is $dc$, rather than $c$,
and the seed range changes. The forcing-59 control at $H=2$ has
normal path $19\to-1\to-31\to-19$, exponents $(1,1,3)$,
and gain $27/32>1/2$. It fails both the literal forcing-one seed
condition and the bound $dc<2^H$ used in (5)--(8). Thus the estimate
does not wrongly exclude this integer control. The negative $3x+1$
and positive $3x-1$ controls fail the positive even-even constant
nonzero-height setup; multiplier 5 also changes (1) and (9).

A reversal with a large positive output is not covered.
There may then be additional positive normal transitions, or a reversal
from a positive state to a negative one. No decrease through those parts
has been proved. Changing the height magnitude also changes the forcing
and normalization, so (12) does not apply unchanged there. Those are
the remaining inputs for a uniform reconstruction, not consequences
of this conditional theorem.

Local integer lifts alone do not keep the output in the seed interval.
At $H=3$, $b=1$, $c=7$, take the positive odd pair $(x,y)=(213,35)$.
It has $U=x-8y=-67$. The literal next values are $(5,53)$, with
exponents 7 and 1; the height changes from 3 to $-3$, and the
normalized exponent is 4. Thus the graph transition is
$-67\to13$, a permitted reversal with $3\cdot13>7$.
This is a local pair of integer trajectories, not a closed cycle or
a counterexample to a global supplier. It locates the missing input:
global integer closure must constrain the large returns, beyond the
single-step inverse congruences.

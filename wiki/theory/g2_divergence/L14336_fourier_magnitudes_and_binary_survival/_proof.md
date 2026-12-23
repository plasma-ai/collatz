---
name: theory/g2_divergence/L14336_fourier_magnitudes_and_binary_survival/_proof
desc: |
  Translate the two congruences at each date. Prescribe a binary
  sequence that eliminates every competing start by differences,
  then realize it in blocks by adjusting the incoming steps. At
  the same dates another choice eliminates every integer.
tags: []
sources: []
created: 2026-12-23T00:42:15Z
updated: 2026-12-23T00:42:15Z
---

# theory/g2_divergence/L14336_fourier_magnitudes_and_binary_survival/_proof

[[theory/g2_divergence/L14336_fourier_magnitudes_and_binary_survival/_index|..]]

***

The proof of [L14336](_index.md) uses congruences on the full
integer lattice and order comparisons of forward orbits.

## 1. A common translation for all pairs of words

The least nonnegative residue $w_i$ satisfies
$$
 8X_{i+1}=9X_i-w_i+8b_i
$$
even for negative states. Write $x=X_t$. Iterating forward shows
that reading $v_0,\ldots,v_{m-1}$ requires
$$
 x\equiv\sum_{j=0}^{m-1}8^j9^{-j-1}(v_j-8b_{t+j})
       \pmod{8^m}.
$$
Here and below negative powers in congruences denote modular
inverses. For $m>0$ reduction modulo eight gives $x\bmod8=v_0$.
Substitution into the step gives the same condition on $X_{t+1}$
with the first digit removed and modulus $8^{m-1}$. Induction
proves sufficiency.

For a past $u_0,\ldots,u_{a-1}$ ending at $x$ the same iteration
gives
$$
 x\equiv-\sum_{j=0}^{a-1}9^{a-1-j}8^{j-a}(u_j-8b_{t-a+j})
       \pmod{9^a}.
$$
For $a>0$ reduction modulo nine forces $u_{a-1}$ uniquely among
the eight digits, if it exists. Indeed the preceding state must be
$$
 x'=(8x+u_{a-1}-8b_{t-1})/9.
$$
The congruence makes this an integer, and $x'\bmod8=u_{a-1}$.
Removing that step leaves the past condition modulo $9^{a-1}$ at
$x'$. Induction again proves sufficiency. Both inductions start
with no restriction at length zero.

The changes from $b=0$ are therefore
$$
 -\sum_{j=0}^{m-1}(8/9)^{j+1}b_{t+j}\pmod{8^m},
 \qquad
 \sum_{j=0}^{a-1}(9/8)^{a-1-j}b_{t-a+j}\pmod{9^a}.
$$
The Chinese remainder theorem combines them into one residue $r$
modulo $Q=8^m9^a$, independent of $u,v$. It translates the union
for any allowed set of pairs. Shortening the future at its end or
the past at its beginning simply reduces the translation modulo
the smaller period. For the Fourier transform with kernel
$\exp(-2\pi i kx/Q)$, translation multiplies the coefficient at
$k$ by $\exp(-2\pi i kr/Q)$, of modulus one.

## 2. Choosing digits before displacements

Take the intended start $X_0=8^{90}$. Prescribe 64 initial zeros.
For any other start let $d$ be its current state minus the intended
one. If the intended digit is $w$, the competing digit $w'$ and
the next difference are forced by
$$
 w'=(w+d)\bmod8,\qquad d'=(9d+w-w')/8.
$$
This rule uses no $b_i$. Each time map is strictly increasing
because the floor term is nondecreasing. Equivalently, the displayed
rule preserves the sign of any nonzero $d$ since $|w-w'|\le7$.

Enumerate the integers other than $X_0$. For the current competitor
compute its digits and differences from the prescribed prefix.
If all its digits so far are valid, append zeros while $8\mid d$.
Each sends $d$ to $9d/8$, decreasing $v_2(d)$ by three. This
takes finitely many steps. When $8\nmid d$, translation by $d$
modulo eight cannot preserve the pair $\{0,1\}$. Append a digit
$w\in\{0,1\}$ making $w'$ invalid. After dealing with each
competitor, including any that had already failed, append an extra
zero. The resulting infinite binary sequence eliminates every
other start whenever it is realized from $X_0$.

## 3. Realizing the sequence on a sparse set of dates

Put
$$
 n_0=64,\qquad l_j=\lfloor n_j/64\rfloor,\qquad
 n_{j+1}=n_j+l_j.
$$
Allow displacements only at $i=n_j-1$. Since $l_j\ge n_j/128$,
there are $O(\log(2+N))$ such dates below $N$. The first 64 digits
are zero by divisibility of $X_0$ by $8^{64}$. The displacement
on the step into date 64 leaves digit 63 unchanged.

For each $j$, the next $l_j$ digits prescribe one residue for
$X_{n_j}$ modulo $8^{l_j}$ by Section 1. All steps inside the
block have zero displacement except possibly its last, whose
displacement has coefficient zero modulo $8^{l_j}$ in the future
congruence. Thus we may treat it as zero when choosing the residue.
At the incoming step, $b_{n_j-1}$ can be any integer in
$[1-8^{l_j},0]$. This gives each residue once without affecting
any earlier digit. Iteration realizes the full sequence with a
single choice of displacements common to all starts.

Write $\lambda=9/8$. Along the intended orbit the scaled values
$X_i/\lambda^i$ are nonincreasing. Their total loss is at most
$$
 \sum_{i\ge0}\frac{1}{8\lambda^{i+1}}
 +\sum_{j\ge0}\frac{8^{l_j}}{\lambda^{n_j}}
 \le 1+\sum_{n\ge1}2^{-5n/64}<21.
$$
Indeed $\lambda^8>2$, $8^{l_j}\le2^{3n_j/64}$ and
$(21/20)^{64}<2^5$. Hence the scaled values converge to a positive
limit, and $X_{i+1}/X_i\le\lambda$ tends to $\lambda$. Already
$\lambda(X_0-21)>X_0$ gives strict increase at every step.

## 4. The last visit determines the maximum

For large $m$, the intended orbit begins below $H=8^{m-1}$.
Its first crossing of $H$ lands below $\lambda H$ since the
preceding value was below $H$ and the ratio is at most $\lambda$.
There is a last visit at some date $a$ to $[H,\lambda H)$.
This date qualifies since the orbit survives forever.

There are only finitely many integers in $[2,X_0)$. Each has a
first invalid digit, so for all sufficiently large $m$ none reads
even $m$ valid digits. Every start above $X_0$ remains strictly
above the intended orbit at the same date. At every date after
$a$ that orbit is at least $\lambda H$. Thus $a=A_m$.

As $m$ tends to infinity so does $a$. After 16 more steps the
state is below $\lambda^{17}H<8H$. Since $\lambda^{18}>8$ and
$\lambda^{19}>9$, convergence of the ratios puts the state above
$8H$ after 18 steps and above $9H$ after 19 steps, for large $m$.
The next interval $[8H,9H)$ must be entered by the same crossing
argument. Its last visit is at $a+17$ or $a+18$.

## 5. Eliminating every start

Use the same $n_j$ and enumerate all integers, one per $j$. At
date $n_j-1$ the state from the assigned start is already known.
Choose the unique $b_{n_j-1}\in[-7,0]$ making its next state
congruent to two modulo eight. Use zero at all other dates.
Every assigned start has an invalid digit at a finite date,
regardless of later choices. Section 1 applies to both sequences
of displacements and proves the claimed equality of magnitudes.

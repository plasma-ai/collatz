---
name: theory/g1_tower/L3465_full_content_residue_minimum/_proof
desc: An additive congruence guard has a four-candidate shortest vector, and odd primitive normalization reduces full content to finitely many powers of three.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# theory/g1_tower/L3465_full_content_residue_minimum/_proof

Set $v_3(0)=+\infty$. For an eligible row the nonzero constant
$p(v)$ has strictly smaller 3-adic valuation than its nonzero slope
$cB$. After division by the full positive content $g(v)$, the constant
is a unit modulo 3 and the slope vanishes modulo 3. The primitive
polynomial therefore has no integer root, of either sign. Multiplying
the whole bank polynomial by a nonzero rational scalar preserves this
valuation difference and the guard. L3463's transports consequently
preserve the guard whenever their rows are integral.

## Four candidates for a congruence complement

More generally let $\Lambda\subset\mathbb Z^2$ have rank two,
let $\chi$ be any nonzero additive homomorphism from $\Lambda$
to a finite abelian group, and require both $\chi(w)\ne0$ and
$B(w)\ne0$. These conditions define a nonempty set. Let $u,v$
be any Gauss-reduced basis for a positive definite metric. Put

$$
 a_1=\|u\|^2,\quad \mu=\langle u,v\rangle/a_1,
 \quad h=\|v\|^2-a_1\mu^2.
$$

Reduction gives $|\mu|\le1/2$ and $h\ge3a_1/4$.
If $u$ is eligible, it is a shortest nonzero lattice vector and
therefore an eligible minimum. Otherwise every multiple of $u$ is
ineligible. If $v$ is eligible, it has squared norm at most
$h+a_1/4$. If neither is eligible, they must fail different conditions:
either $B(u)=0$, $\chi(u)\ne0$, $\chi(v)=0$, $B(v)\ne0$,
or the interchanged case. Both $v+u$ and $v-u$ are then eligible;
one has squared norm at most $h+a_1$. These cases also prove
nonemptiness.

Every row $mu+nv$ has squared norm
$a_1(m+n\mu)^2+n^2h$. If $|n|\ge2$, this is at least
$4h>h+a_1$. Negation reduces $n=-1$ to $n=1$.
For $n=1$, all $|m|\ge2$ have $|m+\mu|\ge3/2$, so
their squared norm exceeds $h+a_1$. Therefore the minimum occurs
among $u,v,v+u,v-u$, after filtering. If $u$ is ineligible the
selected norm is at most $\sqrt2\|v\|$.

This lemma uses a congruence complement and the single excluded line
$B=0$. It is not a rule for every positive-root-free subset of a
lattice. It imposes no condition that $\det\Lambda$ be prime
to the modulus.

## The unnormalized escape minimum

A shortest row of $E_3$ cannot have $3\mid A,B$, because division
by 3 preserves the integer congruence modulo $2^e$ and the guard,
and strictly decreases norm. If $B$ is a 3-unit, the guard for this
row is exactly $p(v)\not\equiv0\pmod c$. If $3\mid B$,
then $A$ is a 3-unit and so is $p(v)$, since $3\mid b_0$.
Thus a shortest row in $E_3$ lies in the simpler finite family.
Conversely, every row in that family satisfies the guard.

The homomorphism $p:\Gamma_e\to\mathbb Z/c\mathbb Z$ is
onto: the row $(2^e,0)$ maps to the unit $a2^e$ modulo $c$.
Apply the four-candidate lemma. This proves equality and attainment of
the unnormalized minima. For example, in $\Gamma_2(-3)$, the basis
$u=(4,0),v=(-3,1)$ is orthogonal for

$$
 H=\frac1{16}\begin{pmatrix}1&3\\3&73\end{pmatrix},
 \qquad \|u\|^2=1,\quad\|v\|^2=4.
$$

For the guard $B\ne0$, $A\not\equiv0\pmod3$, both basis
rows fail. Both neighbors are eligible and have squared norm 5.
The two neighbors cannot generally be omitted.

## All odd content reduces to finitely many layers

An explicit basis of $\Lambda_h$ is

$$
 (3^h2^e,0),\quad(f+k_h2^e,1),\qquad
 k_h\equiv-(af+b_0)(a2^e)^{-1}\pmod{3^h}.
$$

This follows by writing an arbitrary row of $\Gamma_e$ as
$(2^eu+fB,B)$ and solving its single congruence modulo $3^h$.
On the first basis row $p/3^h=a2^e$ is a 3-unit. Therefore
$\chi_h=p/3^h\pmod3$ is onto on $\Lambda_h$, and its
eligible minimum $\sigma_h$ is given by the four-candidate lemma.
The determinant of $\Lambda_h$ is $3^h2^e$; no prime-to-three
determinant assumption has been used.

For any row of $E_3$, divide $(A,B)$ by the odd part of
$\gcd(A,B)$. This keeps the row integral in $\Gamma_e$ and
preserves the guard. The Euclidean norm and odd bank content divide
by the same positive integer, so their ratio stays fixed. The resulting
row has no common odd factor. Since $a$ is a power of two and $c$
is a power of three, any odd prime other than 3 dividing both bank
coefficients would divide both $A$ and $B$, a contradiction. Its
odd bank content is therefore $3^h$, where $h=v_3(p(v))$.
If $B$ is a 3-unit the guard gives $h<m$. If $3\mid B$, then
$A$ is a 3-unit and $h=0$. Hence in all cases $0\le h<m$,
and the squared normalized cost is at least $\sigma_h/3^{2h}$.

Conversely a row attaining $\sigma_h$ cannot have a common odd
prime factor other than 3 in $A,B$: division by such a prime
preserves membership, the nonzero residue $p/3^h\pmod3$ and
$B\ne0$, while strictly shortening the row. It follows that its
odd bank content has no prime other than 3. Since
$v_3(p)=h<m\le v_3(cB)$, that content is exactly $3^h$,
even if both coordinates contain a factor of 3. Thus every layer
minimum attains the displayed normalized ratio. The lower bound and
these witnesses prove

$$
 \rho_e^2=\min_{0\le h<m}\frac{\sigma_h}{3^{2h}},
$$

including attainment over the whole infinite family $E_3$.

## What this supplies to the integer consumer

For an actual source cut, take the full least-lift metric of L3461,
$b_0=3^dE$, $c=3^{S+d}$ and $a=2^T$. All rows in
$\Gamma_e$ use the same independently warranted actual source
residue. The least Euclidean lift has coefficient one-norm at most
$\sqrt{2D+2}\sqrt{v^tHv}$. L3461's content cancellation and
the root guard give

$$
 M\ge\frac{2^{e+T}\operatorname{odd}(g(v))}{C_D(v)}
 \ge\frac{2^{e+T}}{\sqrt{2D+2}\,\rho_e}
$$

for a row attaining the finite minimum. The first inequality comes
from the nonzero primitive integer value at the same $M$; it does
not hold merely because a finite word has a positive realizer. An
unbounded right side along selected actual H1 cuts would contradict
that fixed integer. No such cofinal bound is proved here.

The minimum fixes $e$. A different row can have extra dyadic precision
or a better coefficient one-norm and hence larger actual gain. The
layer theorem claims neither of those optima. The same lattice argument
works with an odd prime in place of 3 and the corresponding hypotheses;
it cannot by itself distinguish the multiplier-five control.

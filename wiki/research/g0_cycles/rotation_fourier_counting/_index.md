---
name: research/g0_cycles/rotation_fourier_counting
desc: >-
  Rotation raises the zero-count exclusion threshold to the period.
  Exact moments refute the aggregate Fourier bound and its blockwise
  union with centered collisions; the single-necklace bound is
  equivalent to integer nonclosure.
tags: []
sources: []
created: 2026-10-24T14:25:16Z
updated: 2026-10-24T14:40:38Z
---

# research/g0_cycles/rotation_fourier_counting

[[research/g0_cycles/_index|..]]

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]], the
absence of nontrivial positive shortcut cycles. This author-recorded
argument tests whether the rotation multiplicity of an integral word can
make a Fourier count sufficient uniformly in the number of odd/even blocks.
The target remains open. The elementary counting criterion is valid, but
its proposed aggregate bound and a specific collision-based repair are
false. The precise simultaneous counterexample is
[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_index|L1132]].
[[theory/g0_cycles/L1107_rotation_magnitude_certificate/_index|L1107 supplies
the elementary rotation-multiplicity criterion]] and its scope correction.
The tests here concern aggregate bounds, subtraction of diagonal
collisions, and the union of those certificates for each block count.

## The cycle dictionary retains full integrality

For a binary word $w=(b_0,\ldots,b_{N-1})$ with $K$ ones at positions
$d_j$, put

$$
D=2^N-3^K,\qquad
\rho(w)=\sum_{j=0}^{K-1}3^{K-1-j}2^{d_j}.
$$

Branch composition gives $T_w(x)=(3^Kx+\rho(w))/2^N$. When $D>0$ and
$K>0$, its fixed point $x=\rho(w)/D$ is positive and has odd denominator.
Its literal rational parity is $b_0$, because $\rho(w)$ is odd exactly
when $b_0=1$. For the left rotation $\sigma$, direct expansion gives

$$
2\rho(\sigma w)=3^{b_0}\rho(w)+b_0D. \tag{1}
$$

Consequently the fixed points of successive rotations follow the stated
branches. They are integers if and only if $D\mid\rho(w)$, and this
divisibility propagates through every phase. If $w$ is primitive, its
cycle has least period $N$: any shorter period of its point would repeat
the parity word. Conversely, a least-period cycle has a primitive parity
word. Positive cycles have both parities, since repeated division by two
cannot close positively and the all-odd affine fixed point is negative.
The primitive words with $(N,K)=(2,1)$ describe the known cycle and are
exempt from the intended exclusion.

For a rotation-invariant family $F$ of primitive words at a fixed positive
cell, write

$$
h(r)=\#\{w\in F:\rho(w)\equiv r\pmod D\},\quad
M=|F|,\quad N_0=h(0).
$$

Equation (1) and primitivity imply $N\mid N_0$. Proving $N_0<N$
therefore excludes integral cycles represented by $F$. Covering all
nontrivial positive cells by such exclusions would prove L526, without
first bounding the block count. Integrality enters at the exact zero
residue modulo the full conductor $D$, not through a relaxed spacing or
positivity condition.

## A valid magnitude criterion and its proposed supplier

Define

$$
S(t)=\sum_{r\bmod D}h(r)e^{2\pi itr/D},\qquad
U(F)=\frac1D\sum_{t\bmod D}|S(t)|.
$$

Orthogonality gives $N_0=D^{-1}\sum_t S(t)\le U(F)$. Thus

$$
U(F)<N \tag{2}
$$

is sufficient for exclusion. The general lower bound $U(F)\ge1$ for
a nonempty family does not prohibit (2).

Translating an arbitrary multiset of residues preserves its Fourier
magnitudes but need not preserve the word constraint. Replacing every
residue along a necklace by $r_i+c$ changes (1) modulo $D$ by
$(2-3^{b_i})c$. An even step forces $c=0\pmod D$. A nonzero
translation therefore cannot refute an estimate that also uses rotation.
This corrects the scope of that generic phase objection; it supplies no
uniform estimate itself.

**[GAP 1: false supplier.]** On the full primitive family of each cell,
the proposed bound (2) is false. Splitting by the block count does not
make it true even for every two-block family. These failures are exact,
not extrapolations from a finite scan.

For integer certification, put

$$
E_2=\sum_r h(r)^2,\qquad
E_4=\sum_s\left(\sum_r h(r)h(s-r)\right)^2,
$$

and $Q_2=DE_2-M^2$, $Q_4=DE_4-M^4$. The
[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_proof|moment proof]]
gives

$$
\frac{M+\sqrt{Q_2^3/Q_4}}D\le U(F)
\le\frac{M+\sqrt{(D-1)Q_2}}D,
\qquad Q_4>0. \tag{3}
$$

Every strict comparison below is certified using integers in the
[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence/_index|retained complete checker]].

| Cell $(N,K)$ and complete primitive family | $M$ | $E_2$ | $E_4$ | Fourier consequence |
| --- | ---: | ---: | ---: | --- |
| $(5,3)$, all words | 10 | 28 | 2116 | $U<5$ |
| $(8,5)$, all words | 56 | 286 | 760574 | $U>8$ |
| $(8,5)$, exactly two blocks | 32 | 100 | 81416 | $U<8$ |
| $(23,14)$, exactly two blocks | 1196 | 1196 | 3748364 | $U>23$ |
| $(16,10)$, exactly three blocks | 1920 | 2496 | 2109190712 | $U>16$ |

For $(5,3)$, $D=5$, $Q_2=40$, and
$(D-1)Q_2=160<(5D-M)^2=225$. This is a concrete successful magnitude
certificate using rotation. For the full $(8,5)$ family, $D=13$ and

$$
h=(0,3,4,7,4,3,7,5,3,4,4,6,6),\quad Q_2=582,\quad Q_4=52966.
$$

The exact inequality $582^3>48^2\cdot52966$ gives $U>8$.

For the two-block family at $(23,14)$, $D=3605639$ and
$M=23(14-1)(9-1)/2=1196$. Every member is primitive, since its
length is prime and it is mixed. Here

$$
Q_2=4310913828,\qquad Q_4=11469157491540,
$$

and $Q_2^3>(23D-1196)^2Q_4$ gives $U>23$. This refutes the proposed
uniform two-block magnitude supplier, without refuting the known two-block
cycle exclusion.

## Collision repair and the failure of its blockwise union

Since $N_0>0$ forces $N_0\ge N$,

$$
E_2-M<N(N-1) \tag{4}
$$

is another sufficient exclusion. It subtracts the diagonal collisions and
can succeed when (2) fails: at $(23,14)$ with two blocks, $E_2=M$.
At $(8,5)$ with two blocks, however, $E_2-M=68\ge56$ and only the
Fourier certificate succeeds. These complementary two-block failures do
not refute the union of (2) and (4) on that class, nor prove its coverage.

**[GAP 2: false supplier.]** The stronger proposal that every complete
family of a fixed block count satisfies at least one of (2) and (4)
fails for a single family at $(N,K,m)=(16,10,3)$.
L1132 gives

$$
D=6487,\quad M=1920,\quad E_2=2496,\quad E_4=2109190712,
$$

$$
Q_2=12505152,\quad Q_4=92775188744,
$$

with $Q_2^3>(16D-1920)^2Q_4$, so $U>16$, while
$E_2-M=576>240$. Both certificates therefore fail on the same family.
Even choosing the certificate separately for each block count does not
give the proposed uniform proof. A finer partition is outside this
counterexample's scope, as is the union restricted to two blocks.

## Single necklaces recover exactly the original question

Take $F$ to be the $N$ rotations of one primitive mixed word. Now $M=N$,
and $E_2=N^2$ holds if and only if all residues are equal. At an even
step of (1), a common residue must be zero. Thus

$$
E_2=N^2\quad\Longleftrightarrow\quad D\mid\rho(w). \tag{5}
$$

If the residues are not all equal, then
$E_2\le(N-1)^2+1<N^2$. Parseval and Cauchy--Schwarz give
$U(F)\le\sqrt{E_2}<N$. Conversely, in the integral case all residues
are zero, so $S(t)=N$ for every $t$ and $U(F)=N$. Consequently

$$
U(F)<N\quad\Longleftrightarrow\quad E_2<N^2
\quad\Longleftrightarrow\quad D\nmid\rho(w). \tag{6}
$$

Criterion (4) becomes the same condition $E_2<N^2$.

**[GAP 3: unknown, target-equivalent.]** Proving these strict bounds
for every nontrivial necklace is precisely L526. The named tool is an
exact Fourier or modular collision-moment estimate, but the displayed
identities do not supply its uniform strictness. A finite calculation of
(6) retests divisibility. No strictly weaker keystone has been obtained.

## Controls, calibration and the remaining gap

For the odd branch $(ax+d)/2$, replace $3$ by $a$, use the numerator
$d\rho$, and take modulus $|2^N-a^K|$. The same rotation argument and
single-necklace equivalence apply. The literal positive controls have
zero residues in every phase:

| Map and starting point | $N$ | $K$ | $2^N-a^K$ |
| --- | ---: | ---: | ---: |
| $3x+1$, $1$ | 2 | 1 | 1 |
| $3x-1$, $5$ | 3 | 2 | -1 |
| $3x-1$, $17$ | 11 | 7 | -139 |
| $5x+1$, $13$ | 7 | 3 | 3 |
| $5x+1$, $17$ | 7 | 3 | 3 |

They have $U=N$ and $E_2=N^2$, so neither strict necklace certificate
excludes them. Reflection of the negative $3x+1$ controls gives the same
$3x-1$ test. The positive rational cycles
$(19,31,49,76,38)/5$ and $(23,37,58,29,46)/5$ instead have literal
parities and nonzero residues modulo the full conductor. Their necklaces
satisfy the strict bounds, correctly excluding integer closure.

**[GAP 4: unproved calibration.]** The successful finite fixtures do
not reprove the uniform one- and two-block exclusions by this mechanism.
The uniform magnitude supplier already fails on two blocks. Coverage by
the union with (4) on two blocks remains unproved here. Its direct
extension to arbitrary block counts fails at three blocks.

The post-mortem is therefore specific. Rotation supplies a real factor
$N$ in the counting threshold. The global magnitude bound fails; splitting
by block count still fails; subtracting diagonal collisions supplies a
different certificate; and their blockwise union fails simultaneously at
$(16,10,3)$. Passing all the way to single necklaces makes the proposed
bound equivalent to the target.

A repair needs an explicit finer partition or a different estimate, with a
proof of strictness that does not assume each necklace is nonintegral.
No such uniform construction is supplied. There is no new reduction to a
per-block Diophantine computation, and no general prohibition on Fourier
methods or on estimates that retain phase information. The distinct
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|integer-exponent polynomial dictionary]]
and [[research/g0_cycles/integer_cycle_divisibility/_index|integer-residual
construction problem]] retain other exact forms of the unresolved target;
the counting calculations do not supply their missing arithmetic input.

**Standing.** All displayed identities and finite evidence are
author-recorded. The infinite equivalences follow from their proofs above,
not from a census. The aggregate counterexample has a complete retained
finite proof at tier 0. L526 remains open, with no independent examination
or proof of a whole-pillar exclusion claimed.

---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/source_kernels
title: Complete-word source kernels and the arithmetic escape gap
desc: An exact source series retains every raw letter; weighted short kernels have a proved price, but escaping the integer-root sublattice remains open.
created: 2026-10-28T18:09:00Z
updated: 2026-10-28T23:07:10Z
---

# Complete-word source kernels and the arithmetic escape gap

This is a replacement route for the missing original-source price in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|full L527 sketch]].
The conditional price theorem is proved at author standing. A cofinal
arithmetic escape supplier, and its extension to all actual H1 words,
remain open. The finite examples below do not resolve either gap.

## The one source and every raw letter

For shortcut $T$, put $y=x+1$. At odd letters $y'=3y/2$; at even
letters $y'=(y+1)/2$. Start just after the original selected odd run,
where $y_0=3^{d_0}M$. At any subsequent even letter let $O$ and $E$
count its preceding odd and even letters since that exit. Define

$$
F(z)=\sum_{\text{even letters}}2^Ez^O=\sum_{k\geq0}c_kz^k.
                                                               \tag{F}
$$

There are finitely many terms at each degree when there are infinitely
many odd letters, as a hypothetical H1 word has. A complete zero block
of length $r$, starting at counts $(O,E)$, contributes exactly
$c_O=2^E(2^r-1)$. The binary weights are disjoint, consecutive, and
used in their original order. They are not arbitrary odd tolls.

Unrolling a finite prefix of length $t$, with $O_t$ odd letters, gives

$$
\frac{2^t}{3^{O_t}}y_t
=3^{d_0}M+\sum_{\substack{\text{even letters}\\\text{before }t}}
                       2^E(2/3)^O.
$$

If this is one infinite ordinary-integer orbit, the left side tends to
zero in $\mathbb Q_2$. Therefore

$$
F(2/3)=-3^{d_0}M\quad\hbox{in }\mathbb Q_2.        \tag{S}
$$

This is the exact integrality interface. Separate positive finite realizers
and a compatible two-adic source do not supply that unchanged integer $M$.
Real and dyadic evaluations of the same series need not agree.

Merging raw resets only regroups the terms of (F). At a fixed finite source
cut, with preceding counts $(O_*,E_*)$,

$$
F(z)=F_{\rm before}(z)+2^{E_*}z^{O_*}F_{\rm after}(z).
$$

A cut inside a zero block splits that boundary coefficient explicitly.
All raw carries, including internal selected runs and every shallow letter,
remain present. The normalized interpretation still uses
[[theory/g1_tower/L10441_complete_block_ancestry/_index|the full ancestry identities]]
and [[theory/g1_tower/L10443_actual_ancestry_loss_consumer/_index|bounded original-source absorption]].
No divided-out ternary factor has been treated as absent from the raw word.

## The revised sketch, with its two open links

Choose $m=\lfloor\rho n\rfloor<n$, and construct integer $Q$ of degree
at most $n$ with $[z^k]QF=0$ for $n<k\leq n+m$. Put
$P=[QF]_{\leq n}$ and

$$
a=3^nP(2/3),\quad b=3^{n+d_0}Q(2/3),\quad
(A,B)=(a,b)/\gcd(a,b).
$$

Every gcd is complete, not only its powers of two or three. If
$v_2(A+BM)\geq V$, $|A|+|B|<2^H$ and $A+BM\ne0$, then the ordinary
integer $M\geq1$ must exceed $2^{V-H}$. Thus growing surplus and
nonvanishing are separate requirements.

Equivalently put $C=3^{d_0}M$ and use $B=3^nQ(2/3)$ with
$A=a$. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series|integral orbit-series identities]]
use this latter convention and identify $A+CB$ with a filtered integer
coefficient. They also prove the paid-image closure without requiring real
convergence. The source convention in either form contains no extra leading
constant in $F$.

| Link | Exact standing |
| --- | --- |
| Source identity | (S) holds for the full word of one integer. |
| Coefficient price | Under $W_\beta$ below, L10446 supplies short weighted kernel vectors and a positive linear unprimitive surplus. Proved. |
| Nonzero evaluated pair | L10450 removes every evaluation-point factor at subexponential cost; a short nonzero image exists at every sufficiently large profile order. Proved at author standing. |
| Unrestricted escaping direction | H1 implies nonrationality; L10449 gives rank two at cofinally many orders, without a height bound. Proved at author standing. |
| Exact ternary head on its supplied class | L10451 gives a source-independent integer-root exclusion at cofinal orders when the primitive reduction is nonrational, with a fixed denominator degree defect. Its height is unbounded by that theorem. |
| **[GAP E1] Affordable arithmetic escape** | At cofinally many orders choose a sufficiently short vector outside the fixed nonzero integer-root line. Open even for arbitrary tending unit tapes. |
| Conditional closure | A nonzero form of growing surplus contradicts the one fixed $M$. Proved in L10446. |
| **[GAP W] Whole-word extension** | Supply sufficient cofinal prices for actual H1 words without a fixed profile. Open; L10448 blocks only a uniform diagonal-scaling shortcut. |

For a fixed $\beta\geq0$, the profile is

$$
v_2(c_k)=\beta k+o(k),\qquad
\log_2c_k=\beta k+o(k)
\quad\text{on the nonzero support}.               \tag{W}
$$

[[theory/g1_tower/L10446_weighted_source_kernel_price/_index|L10446]]
uses the integer column substitution $q_j=2^{\lfloor\beta j\rfloor}r_j$.
After whole row gcd division, the matrix entries have height $o(n)$,
and pigeonhole counting gives $\log\|r\|_\infty=o(n)$. Its margin is

$$
\eta_\beta n-o(n),\qquad
\eta_\beta=(1+\beta)(1+\rho)-\max(\log_2 3,1+\beta)>0
$$

for $\rho>\log_2 3-1$. A fixed finite cut preserves $W_\beta$:
the order error changes by the constant $-E_*+\beta O_*$. No real
convergence hypothesis is needed for this theorem.

A particularly simple sufficient escape condition is
$[z^n]P\not\equiv0\pmod3$. Then $a$ is a ternary unit and
$3^{d_0}\mid b$, so the primitive denominator is divisible by three
and the linear form has no integer root. The more general criterion is
$v_3(a)<v_3(b)$. Alternatively two pairs with nonzero determinant and
large surplus cannot both vanish at the same integer. Full kernel rank
or evaluated image rank alone gives no bound on the cost of such vectors.

The [[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_index|cofinal rank theorem]]
and [[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_index|paid factor-removal theorem]]
separate unrestricted rank from cheap nonzero image. Their
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/arithmetic_escape|arithmetic consequence]]
is a precise exponential transverse-price obstruction under a hypothetical
fixed integer source, not a contradiction. It requires no exceptional
residue case for coefficients with increasing ternary content.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|graded literal construction]]
retains the even count as a formal parameter and the entire cumulative
monomial staircase. It seeks the exact head coset at the paid height;
dimension counting supplies only a cheap homogeneous vector. Its formal
and scalar first tests do not prove that quantitative supplier.

There is no need to force a nonzero constant coefficient of $Q$.
Factoring a common initial $z^r$ from $P,Q$ leaves the primitive pair
unchanged. A retained degree-64 unit-tape vector has initial order six,
passes the ternary test, and has margin twenty.

## Exact profiles and first tests

For any unit-stretch tape with $d_i\to\infty$, set
$S_i=\sum_{j=1}^id_j$. Then $c_{S_i}=2^i$ and $i=o(S_i)$, so
$W_0$ holds. This includes the automatic tape
$d_i=4+i+t_i$, $t_i=\operatorname{popcount}(i)\bmod2$.

Two complete nonunit families use those same selected depths:

- **Even half:** the exit stretch is $0^{\lfloor d_{i+1}/2\rfloor}$.
  At its beginning, $O_i=S_i$ and $E_i=S_i/2+O(i)$; the block length
  is $O(i)$ and $S_i$ is quadratic. Thus both parts of $W_{1/2}$ hold
  with error $O(\sqrt k)$.
- **Shallow automatic word:** the full stretch is zero, then the
  $d_{i+1}-2$ bits $t_{17i+j}$, then zero. An interval of Thue--Morse
  bits has half zeros and half ones up to $O(1)$, by pairing
  $t_{2j},t_{2j+1}$. Each stretch and following selected run therefore
  change $E-O/3$ by $O(1)$. Inside a stretch the error is $O(d_{i+1})$,
  and maximal zero blocks are bounded. This proves $W_{1/3}$, also
  with error $O(\sqrt k)$.

These are formal families with finite actual realizers, not asserted
infinite integer orbits. Both keep $2G_i<3d_{i+1}$.
With $\rho=4/5$, all coefficients of $Q$ available, and no head gap,
exact retained weighted vectors give:

| Word | $n$ | Maximum divided-row entry bits | $r$ coefficient bits | $V$ | $H$ | $V-H$ |
| --- | --- | --- | --- | --- | --- | --- |
| Even half | 64 | 8 | 25--26 | 172 | 126 | 46 |
| Even half | 128 | 11 | 36--42 | 346 | 237 | 109 |
| Shallow automatic | 64 | 14 | 26--27 | 166 | 115 | 51 |
| Shallow automatic | 128 | 18 | 33--37 | 327 | 226 | 101 |

These are best values **within the retained samples**, not global lattice
optima. At degree 128 the leading-coefficient ternary test passes for
19 of 27 even-half vectors and 13 of 27 shallow vectors. Every retained
native pair passes the general ternary test. Best independent-pair margins
are 107 and 101. All equations, full row gcds and evaluated contents are
reconstructed by the evidence entry point; discovery by lattice reduction
is not treated as a proof of kernel completeness.

For the automatic unit tape, a degree-384 construction with
$q_1=\cdots=q_{37}=0$ gives 41 retained vectors, maximum coefficient
height 28 bits, best $(V,H)=(729,625)$, and an independent-pair margin
103. This does not prove the corresponding subexponential nonzero-head
or escaping-vector assertion at all orders.

The retained degree-128 nonunit pairs are also evaluated at explicit
positive original banks of 2046 and 2041 bits. Direct iteration realizes
32 complete resets, including all shallow letters, from each unchanged
bank. Normalized prefixes retain 32-reset ternary debt sums 25 and 14.
Those particular prefixes have no forced merges or absorption; the
separate evidence for L10441--L10443 exercises those operations. The
complete integer inputs and seven selected auxiliary/source records are
in the [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|evidence collection]].

## Countercontrols and the exact failed repairs

Shortness alone is insufficient. The recursion
$r_0=-81$, $c_i=r_i\bmod2$, $r_{i+1}=3(r_i-c_i)/2$ gives a series
with bounded nonnegative coefficients and dyadic value $-81$. Its formal
source is the known integer one. In a degree-192 kernel sample, 21 cheap
rows have the exact root one and the best nonzero margin is $-1$.
Exact zeros are not reported as valuations at a precision cutoff.

The stronger [[theory/g1_tower/L10447_sparse_source_head_obstruction/_index|same-support control]]
has exactly the automatic unit support and binary orders, and still
subexponential coefficient height. With $J=\lfloor n/10\rfloor$ and
$m=\lfloor4n/5\rfloor$, every kernel with a nonzero head eventually
costs more than $(3/2)^J/6$. In finite retained samples at degrees
64,128,192, the minimum nonzero-head heights are 85,127,167 bits,
with best margins $-56,-66,-85$. These are sample minima only.
The theorem, rather than these finite values, rules out a generic head
lemma. Literal consecutive binary weights are missing from that control;
they are the additional structure the next escape attempt must use.

The [[theory/g1_tower/L10448_dyadic_matrix_curvature/_index|curvature construction]]
shows that formally admissible tending tapes need not have any fixed
$W_\beta$, and arbitrary dyadic row and column scalings cannot make all
their kernel matrices uniformly small. It does not obstruct general row
combinations, short vectors despite some large entries, or sufficiently
many other good orders. Its 72-reset finite realizer has one 3573-bit bank.

[[theory/g1_tower/L10452_formal_h1_oscillating_profile/_index|An explicit full positional-H1 word]]
also has no fixed profile, despite real convergence and multiplier growth.
[[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_index|A second word on the zero profile]]
has polynomial primitive reduction modulo three after every exit cut.
These are formal coverage counterexamples, not ordinary integer orbits.

The ordinary positive cycle $1,2$ has literal weights and $W_1$, but
every nonzero evaluated kernel has the admissible root one. Thus even
literal weights need a further hypothesis such as tending depths for
any escape theorem. For negative three, the source sign changes and
the cycle $5,7,10$ likewise retains its integer root. The native
seed-seven polynomial remains $9(s-7)/4096$, with its root untouched.

For multiplier five the conditional weighted coefficient is
$(1+\beta)(1+\rho)-\max(\log_2 5,1+\beta)$.
It is negative at $\beta=0$, but can be positive at the nonunit weights
above. Re-evaluating the degree-64 tilted samples at $2/5$ gives best
margins zero in both families, compared with 46 and 51 at $2/3$.
This is a finite control, not an all-order five failure. The eventual
escape input must respect native five behavior independently.

## The automatic source as a separate exact reduction

For the unit automatic tape, pairing $t_{2j}+t_{2j+1}=1$ gives
$\sum_{j=1}^{2k}t_j=k+t_k$. Summing the depths therefore gives
$S_{2k}=2k^2+10k+t_k$ and $S_{2k+1}=2k^2+12k+6$.
At $q=2/3$ define

$$
G_1=\sum_{k\geq0}4^kq^{2k^2+10k},\quad
G_2=\sum_{k\geq0}4^kq^{2k^2+12k},\quad
\Theta=\sum_{k\geq0}(-1)^{t_k}4^kq^{2k^2+10k}.
$$

Splitting even and odd indices, and using
$q^{t_k}=(1+q)/2+(1-q)(-1)^{t_k}/2$, gives
$F(q)=(5/6)G_1+(1/6)\Theta+2q^6G_2$. Therefore an integer source
at depth four would obey

$$
118098M+1215G_1+256G_2+243\Theta=0.
$$

Proving $\Theta\notin\mathbb Q+\mathbb QG_1+\mathbb QG_2$ is a
stronger sufficient statement, not an equivalent reformulation. Exact
rank-four lattice and Gram--Schmidt certificates exclude congruence
relations with all coefficients at most $2^c$ in absolute value for
$(B,c)=(128,30),(256,62),(512,125),(1024,254),(2048,510)$, modulo
$2^B$. These finite exclusions prove no infinite independence assertion.

For $\Theta(y;Q)=\sum_{k\geq0}(-1)^{t_k}y^kQ^{k^2}$, the identity
$\Theta(y;Q)=\Theta(y^2;Q^4)-yQ\Theta(y^2Q^4;Q^4)$ follows by
splitting indices. At $y=4q^{10}$, $Q=q^2$, each finite initial
Thue--Morse block polynomial has constant term one and all other terms
even, so is a dyadic unit. Its cancellation at $(1,1)$ supplies no small
quantity here without an additional construction.

## Next open input

The concrete next attempt is the cost of satisfying
$[z^n]P\not\equiv0\pmod3$ within the short weighted integer kernel,
first for $c_{S_i}=2^i$, then for the two proved nonunit profiles. The
first finite tests survive. A theorem must exploit the complete ordered
binary weights and control a vector outside the fixed-root sublattice;
support, price, dimension, and an isolated successful vector are inadequate.
General H1 still needs [GAP W] or a different original-source supplier.

The original (CC), its unbounded-block debt price, and L527 remain open.
No strict weakening to a keystone has been established. Recognized
external open-problem implications: none known.

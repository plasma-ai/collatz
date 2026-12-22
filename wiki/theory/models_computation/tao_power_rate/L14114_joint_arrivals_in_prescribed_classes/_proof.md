---
name: theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_proof
desc: |
  Sum the variation on a progression. For the converse
  exclude earlier visits by reading part of the prescribed
  word or by counting first crossings.
tags: []
sources: []
created: 2026-12-19T07:40:41Z
updated: 2026-12-19T07:40:41Z
---

# theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_proof

[[theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_index|..]]

***

Use the notation of the statement. Constants may depend
on the fixed ternary precision.

## 1. Removing multiples of three

For an arbitrary target set $A$, put $D=A\cap3\mathbb N$.
The two conclusions hold together for $A$ exactly when they
hold for $A\setminus D$ and
$$
                 \sum_{z\in D}\frac{\sqrt{1+\log z}}z<\infty .
$$
Indeed any start visiting $z\in D$ has the form $2^h z$,
since an odd step gives a unit and units remain units.
Each such target has zero limiting mass. Its time-zero term
in (2) forces the series condition.

Under this condition the affected starts have finite sum
of $\sqrt{1+\log x}/x$, by summing over $h$. In particular
they have density zero. Changing the set adds or deletes
at most two first-visit records per affected start. In either
record $x\le2^b\le C_0 x$ by
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807 (1) in the proof]].
Thus their total scaled cost for $b\ge B$ tends to zero.
The limiting laws agree whenever either exists, with zero
mass on the additional targets. This proves the equivalence.

In octaves requiring a multiple of three the fraction of
available sites after the quota is at most $r_a+2^{-a}$.
This gives sufficiency for these octaves. If their part
of (1) diverges, discard $r_a<a^{-2}$ at summable cost.
On the rest $2^{d_a}\le a^2$. Counting periods gives
$\gg 2^a r_a$ available sites for large $a$. Cap $r_a$
at $(1+a)^{-1/2}$ and choose successive finite blocks
of the capped weighted sum between one and two, starting
block $i$ beyond $4^i$. The weighted sum still diverges
since every term reduced by the cap then has weight one. The selected
unweighted sum is finite. Take counts comparable to
$2^a$ times these selected values within the quotas,
zero elsewhere. Rounding costs a summable error.
The reciprocal sum of this set is finite, so all starts
visiting it form a set of density zero. Its time-zero
terms give infinite error at every cutoff.

## 2. The upper bound on the remaining octaves

The occupation estimate in
[[theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_proof|L14113 §1]]
applies to every binary class, since the period count
there does not use oddness. It gives the ordinary law when
$\sum s_a<\infty$ on these octaves. Indeed the label of the
first target can change only at a target.

For (2) use
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof §§1 and 2]].
In its estimate (3) the truncated variation has period
$P=3^{O(a^{1/8})}$, a power of three, and upper tail
$O(u^{-2})$ above one on a period. If $d_a\le a/2$,
the binary progression covers many periods. The count
of selected sites above $u\ge1$, divided by $2^a$, is
$O(\min(r_a,t_a/u^2))$. Below one use $r_a$. Integration
costs $O(\sqrt{t_a r_a})$. If $d_a>a/2$, one extra period
and the bounded mean give $O(2^{-a/2}+2^{-a}P)$.
Immediate hits cost at most $r_a+2^{-a}$ in fraction.
Thus (1) gives the same finite absolute moment of the
source as in that proof. Its convolution and normalization
give (2) unchanged.

## 3. Candidates on divergence

Suppose the remaining part of (1) diverges. Discard
$s_a<a^{-2}$ and thin as in §1, now capping $s_a$.
Obtain values $v_a$ equal to zero off the chosen blocks
and satisfying
$$
 a^{-2}\le v_a\le s_a\le t_a\quad\text{when used},\qquad
 \sum_a v_a<\infty,\qquad \sum_a u_a=\infty,\quad
 u_a=\sqrt{1+a}\,v_a .
$$
Retain just one divergent residue of the indices $a$ modulo
a sufficiently large fixed integer $M$, setting the other
$v_a,u_a$ to zero. Its required size will be independent of
the residue. At each retained index put
$$
 R=2t_a/v_a,\qquad w_a=v_a^2/t_a .
$$
Then $2\le R\le2a^2$, $d_a\le 2\log a$ and
$a^{-4}\le w_a\le m_a/2^a$.

For each required unit class use a fixed final word of length
$\ell$ as in [[theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_proof|L14113 §2]],
choosing its slope $\lambda$ in $(1,1.01)$.
Indeed take $e$ inverse odd gaps preserving units and
prepend bits to the resulting forward word, using
irrationality of $\log 3$ to approximate zero from above
by $J\log 3-\ell$ with $J,\ell-J$ arbitrarily large.
The final $e$ odd departures fix the ternary residue.
Without a ternary condition use the empty word, $\lambda=1$.
For the input $y$ of this word the word and the required
binary output specify one class modulo $2^{d_a+\ell}$,
since lifting by $2^\ell$ shifts the output by an odd number.

No nonempty suffix of any final word has slope one.
Fix $0<\epsilon<1/10$ so small that for each such slope
$S$ we have $1+2\epsilon<\max(S,1/S)$. At large $a$ no
earlier site of the final word can lie together with its
endpoint in
$$
                 [\lambda 2^a,\lambda(1+2\epsilon)2^a).
$$
The finitely many additive offsets are bounded.

Use the rise words $W$ of
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/divergence|L13807, divergence §2]].
Their law $Q$ uses independent bits with probability $3/4$
of one. Stop at the first prefix slope at least $R$ by
$H=\lceil C\log R\rceil$, require all slopes at least one
and append one more one. For a sufficiently large fixed $C$
these prefix-free words have total $Q$-mass at least $3/32$.
Write $h$ for their length including that one, and
$L=3^{J_h}2^{-h}$ for their slope. Then
$3R/2\le L<9R/4$ and all earlier slopes are at most $2L/3$.

Take starts $x$ in $[2^a/L,(1+\epsilon)2^a/L)$ whose rise
ends at $y$ in the prescribed class for the final word.
The count for $W$ is
$$
             (1+o(1))\epsilon 2^a t_a 2^{-\ell} Q(W)/L^2 .
$$
Indeed this is one class modulo $2^{h+d_a+\ell}$ and
$Q(W)=L2^{-h}$. The relative error tends uniformly to zero
since all these factors are polynomially bounded in $a$.
The rise ends at the first crossing of $2^a$. Its endpoint
$y$ lies between $2^a$ and $(1+\epsilon)2^a+O(RH)$ by
the prefix bounds. Thus the final target $z=T^\ell y$
lies in the short interval above, inside $I_a$.

## 4. How many witnesses can earlier visits erase?

All sites from $y$ to $z$ lie between fixed positive
multiples of $2^a$. For large fixed $M$ they meet no other
used octave. The short interval excludes earlier targets
on this part of the path.

For an earlier used $l$ put $g=a-l$. If $d_l\ge g/2$,
discard the whole rise word if any counted start could
visit the prescribed class in $I_l$ before the crossing.
This costs $O((3/4)^{\lfloor g/2\rfloor})$ in $Q$-mass.
Indeed a visit at $i<h$ requires $h-i\ge g$ since
$T(v)\le2v$. For prefix slope $L_i$ the actual site is
$L_i(x+D_i)$ with $0\le D_i\le h/2$, as in the crossing
construction. Thus $\log L_i$ lies in an interval of fixed
width about $\log R-g$. In the unrestricted $Q$ stream
the expected number of visits to any such interval is bounded
uniformly. Restart at its first entry. The probability of
membership $j$ steps later is $O(\alpha^j)$ by Markov's
inequality with $\alpha=\mathbb E_Q L_1^{-1/2}<1$.

At each such $i$, the next $\lfloor g/2\rfloor$ bits must be
a particular word by parity coding. Given the first $i$ bits
their probability is at most $(3/4)^{\lfloor g/2\rfloor}$.
Sum in the unrestricted stream before imposing the crossing
test. These bits lie within the rise, so prefix-freeness
gives the asserted charge. Summing over $g\ge M$ costs less
than half the mass lower bound for sufficiently large $M$.

The number of remaining starts is comparable with
$2^at_a/R^2$ and at most $2^aw_a$ by the count in §3. At $y$ use the multiplicity test of
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/divergence|L13807, divergence §3]].
Multiplicity above $k\ge1$ forces its record sum above
$Rk$. The period $3^{H+1}$ is polynomially bounded, so
on the progression for $y$ the number of such sites is
$O(2^a t_a/(Rk)^2)$. Integration of the tail discards
$O(2^at_a/(R^2 k))$ starts above multiplicity $k$.
Choose a large fixed $k$. The last word is injective, so
the distinct candidates $z$ number $\asymp 2^a w_a$.

Proceed in increasing $a$. For each earlier retained site
in $I_l$ with $d_l<g/2$, delete at most one candidate.
Use the first crossing of $2^a$ from this site followed
by the fixed final word, if possible. This deletes every
remaining conflict, including a visit at time zero.
Write $n_a$ for the retained count,
$q_a=n_a/(2^a w_a)$ at used levels and zero elsewhere,
and take unused counts to be zero. We have
$$
           2^a w_a\ll n_a+\sum_{l<a,\ d_l<(a-l)/2}n_l .
$$
Multiply by $(1+a)t_a2^{-a}$ and take square roots.
On the indicated terms $t_a/t_l\le2^{(a-l)/2}$. Hence
$$
       u_a\ll\sum_{l\le a}2^{-(a-l)/4}\sqrt{1+a-l}\,
                              u_l\sqrt{q_l}.
$$
Sum to any finite cutoff. The kernel is summable, so
Cauchy-Schwarz gives $\sum u_a\ll\sum u_aq_a$ through
that cutoff. In particular the latter sum diverges.

## 5. The two laws

The smaller quota fractions $w_a$ give ordinary convergence
by §2 since $\sqrt{t_aw_a}=v_a$ is summable. For every
retained target choose one surviving witness. Its pair has
$b=a-\log R+O(1)$ tending uniformly to infinity. Its start
is comparable with $2^a/R$. Thus the scaled first-visit
terms from $I_a$ sum to at least a constant times
$$
                 n_a\sqrt{1+a}\,R\,2^{-a}=2u_a q_a .
$$
The Gaussian terms have bounded sum since the limiting
masses sum to at most one. The sum in (2) is therefore
infinite at every positive cutoff.

---
name: theory/g2_divergence/L9386_formal_bounded_level_depth_separation/_proof
title: "Formal bounded-level depth separation — construction"
desc: "Aligned growing runs, short common insertions, and the distinction between paid finite lifts and an ordinary infinite source."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T04:07:32Z
---

# Formal bounded-level depth separation — construction

***

Here $T(x)=(3x+1)/2$ at odd positive integers and $T(x)=x/2$ at even
positive integers. Start both tapes with 12000 copies of $110$. For each integer $i\ge40$
append the aligned blocks

$$
e:\quad 1^{6i}0\,1^{10i}0^{9(i+1)},\qquad
\delta:\quad 1^{16i}0^{9(i+1)+1}.                 \tag{1}
$$

Both have length $25i+10$ and $16i$ ones. Their cumulative odd-count
difference rises from zero to one at the first input zero and returns to
zero when the output's long run ends. It stays in $\{0,1\}$.

In the common final zero interval, after $\lfloor9(i+1)/2\rfloor$
zeros, insert the same word $b_iw_i0$ in both tapes. Here $w_i$ is the
binary expansion of $i-38$ with its leading one removed. Thus
$w_{40}=0,w_{41}=1$, and the $w_i$ enumerate every nonempty binary word.
The bit $b_i$ will be chosen below. Set $\ell_i=|w_i|+2$. Then
$\ell_i=O(\log i)$ and $\ell_i\le i/8$: on the band $|w_i|=j$ the
last inequality follows from $8j+16\le2^j+38$, which holds for every
$j\ge1$ (check $1\le j\le3$ and then induct). The insertions retain
the bounded level and make both tapes word-complete.

## Source envelopes

Let $a_i$ be the clock just after the second input run in stage $i$.
Its depth is zero. The next first run, of depth $6(i+1)$, starts at
distance $9(i+1)+\ell_i$ from $a_i$, so its score is $-2\ell_i$.
The next second run, of depth $10(i+1)$, starts another $6(i+1)+1$
steps later and has score $-2-2\ell_i$.

For a later stage $j$, its first and second runs start at distances at
least $9j$ and $15j+1$, respectively: these bounds hold for $j=i+1$
and each intervening stage length exceeds their increments. Their scores
are nonpositive. A run inside the current insertion has length at most
$\ell_i$ and starts at distance at least $\lfloor9(i+1)/2\rfloor$;
later insertions are farther away and have the same bound
$\ell_j\le j/8$. Their scores are negative too. Inside any odd run
the score decreases by one per step, so its first point gives its largest
score. It follows that

$$
D_e(a_i)=d_e(a_i)=0.                              \tag{2}
$$

The initial depth-two point is pd as well: the prelude has envelope six,
and every later run is far enough away to have smaller score there.

## Output envelopes

At distance $s$ into the output run of length $16i$, the current and
next long runs have scores

$$
48i-3s,\qquad -2i+28-2\ell_i+2s.
$$

Their maximum is at least $18i-2\ell_i$. After the current run ends,
the next-run score is at least $30i+28-2\ell_i$ and increases until
that run starts. Therefore throughout stage $i$,

$$
D_\delta(t)\ge18i-2\ell_i\longrightarrow\infty.    \tag{3}
$$

Every envelope in either tape is finite and its maximum is attained.
Indeed future depths are $O(j)$, whereas elapsed time through stage $j$
is quadratic in $j$; all sufficiently distant scores are negative.
Thus (2) and (3) are full-future statements, not finite-prefix diagnoses.

## Growth and finite completion

Put $c=16\log_2 3-25>0$, using $3^{16}>2^{25}$. Stage $i$ changes
$\log_2 P_e$ by $ci-10+O(\log i)$ and has length
$25i+10+O(\log i)$. Within a stage the fluctuation is $O(i)$,
negligible beside the accumulated quadratic clock. Consequently

$$
\lim_{t\to\infty}\frac{\log_2 P_e(t)}t=c/25>0,
\qquad P_\delta(t)/P_e(t)\in\{1,3\}.
$$

Both reciprocal-multiplier series converge. In particular the usual
bounded branch deposits divided by these multipliers have finite sums.
Starting with a positive real value and applying the prescribed real
branches gives positive real paths; this does not make their prescribed
bits literal integer parities.

## Paid finite lifts with a forward odd-part minimum

At each stage start, $P_e\ge2^{8i}$. Here is an elementary uniform
bound with reserve. The prelude supplies more than 2000 binary bits of
multiplier since $(9/8)^6>2$. Also $c>1/4$, equivalently
$3^{64}>2^{101}$. Even if every inserted bit were zero, a stage changes
$\log_2 P_e$ by more than $i/8-10$. Stages 40 through 79 therefore
lose less than 200 bits in total, stages 80 through 143 lose none, and
each stage from 144 onward gains at least eight bits. This proves the
stage-start bound, first using the initial reserve and then by induction.

In the first input run the depth is at most $6i$, while the multiplier
starts at least $2^{8i}$ and increases. At the second run the multiplier
has gained $(3/2)^{6i}/2$, enough for depth $10i$; for example
$(3/2)^6>4$. In the final zero interval, even charging all remaining
zeros and insertion bits as halvings leaves more than $8i+i/8-10$
binary bits of multiplier. This exceeds $\ell_i-2$, the largest depth
requirement of the insertion. The prelude satisfies the same bound
directly. Hence at every clock

$$
P_e(t)\ge2^{d_e(t)-2}.                            \tag{4}
$$

For a finite prefix ending at a stage boundary, choose its unique parity
residues $r_e,r_\delta\pmod {2^L}$. Such residues exist uniquely:
at each new bit, adding $2^t$ to the previous residue changes its
time-$t$ endpoint by the odd integer $3^{q(t)}$, so exactly one choice
of the next binary digit gives the required parity. Take

$$
m=r_\delta+2^L,\qquad n=r_e+3\cdot2^L.
$$

If desired, add at most two more multiples of $2^L$ to $n$ to make it
divisible by three. Always $0<m<n$, and both initial depths are two.
Thus $u(m)=(m+1)/4<(n+1)/4=u(n)$.

In shifted coordinates $X=x+1$, an odd step is $X'=3X/2$ and an
even step is $X'=X/2+1/2$. The deposits are nonnegative, so
$X_t\ge P_e(t)X_0$. Every odd run in this stage-ending prefix has
its terminating zero included; its displayed depth is therefore the
literal depth of the lift. Equation (4) gives

$$
u(T^t(n))=X_t/2^{d_e(t)}\ge X_0/4=u(n)
$$

throughout the prefix, excluding its endpoint. These are actual ordinary
pairs for arbitrarily long horizons. Their starts may change with $L$.

## Failure of ordinary infinite completion

At the insertion clock $s$, let $r_s$ be the least representative of
the input prefix already specified, and let $z_s=T^s(r_s)$. Choose
$b_i=1-(z_s\bmod2)$. The parity-lifting argument above then forces the
binary digit of the infinite input source at position $s$ to be one.
There are infinitely many such unbounded positions, so the 2-adic input
is not a nonnegative ordinary integer.

The output tape is designed independently apart from the common
insertions. No rationality theorem for its initial difference from the
input is proved. Accordingly this construction refutes only the stated
formal implication. It cannot be used as an ordinary counterexample to
L528 or to an ordinary rational-coefficient transport claim.

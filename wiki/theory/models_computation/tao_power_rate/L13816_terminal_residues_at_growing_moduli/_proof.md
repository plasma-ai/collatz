---
name: theory/models_computation/tao_power_rate/L13816_terminal_residues_at_growing_moduli/_proof
desc: |
  Nearby visits to a fixed finite set of residues force the
  exact ordinary steps. A cyclic sum averages the stopping
  threshold at the original observation date. The remaining
  lengths count the actual visits.
tags: []
sources: []
created: 2026-12-13T01:23:10Z
updated: 2026-12-13T01:23:10Z
---

# theory/models_computation/tao_power_rate/L13816_terminal_residues_at_growing_moduli/_proof

[[theory/models_computation/tao_power_rate/L13816_terminal_residues_at_growing_moduli/_index|..]]

***

Use the notation of the statement. Write $q=q_b$,
$\gamma=1-\theta/2$, $\sigma=\theta/(2\gamma)$,
and $\varphi$ for the standard normal density. A component
$A$ consists of the positive starts that eventually meet
a given orbit, allowing unequal times. Its natural density
$d_A$ is positive. Indeed
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
identifies the density of every invariant set with its
mass in a probability on the positive integers, so these
densities sum to one. Every component contains an odd
site prime to three after an odd return. By
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
a positive fraction of starts visit this site.

## 1. A short return forces the intervening word

Fix a finite set of positive integers, and take $q$ larger
than all of them. Suppose a path visits the residue of $a$
and then that of $a'$ in the set, $h$ steps apart. The
word between them with $m$ odd departures at zero-based
positions $u_1<\cdots<u_m$ gives
$$
          3^m a+\sum_{i=1}^m3^{m-i}2^{u_i}-2^h a'
                         \equiv0\pmod q .
$$
The sum is at most $3^h-2^h$ by inserting the missing
ones. Thus for $1\le h\le H(q)$ with $H(q)\to\infty$
sufficiently slowly, the displayed integer is zero.
The word is the actual word from $a$. A first incorrect
parity would introduce a reduced dyadic denominator two
which doubles on every subsequent step, contrary to
the integral endpoint.

Moreover every intermediate site has the corresponding
ordinary residue. At step $i$, the difference between
the actual and ordinary sites is killed modulo $q$
by $2^i$ using the prefix, and by a power of three
using the suffix. These multipliers are coprime.

For a fixed nonperiodic $a$ this forbids two visits
to its residue within $H$ steps. For a union of finitely
many cycles, successive visits within $H$ steps belong
to a single uninterrupted run following one cycle.
In any $J$ consecutive observations there are at most
$1+J/H$ such runs, taking maximal consecutive strings
in the union. Within a run of length $l$ on $C$ the
count at each of its sites differs from $l/\ell_C$
by at most one. At least $(1-p_C)l-O(\ell_C)$ departures
are even. This allows an arbitrary last departure, since
the next observation can be outside the union.

## 2. Separating the observation by height

Use Sections 1–3 of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790]].
For independent fair bits with partial count $K_i$ put
$V_i=b-i+\theta K_i$. Choose a real threshold $R$ uniformly
on $[L,2L]$ independently, with $L$ a large fixed integer.
Put $\tau=\min\{i:V_i\le R\}$, $d=\lceil N^{1/5}\rceil$,
$k=N-d$. At stage $k$ use a restart $x$ conditionally
uniform through $2^{V_{\tau\wedge k}}$ given the threshold
and exposed bits. Apply $T$ from there for the remaining
$N-\min(\tau,k)$ steps.

The endpoint law differs from the original in total
variation by $O(L^{-2})$, with no conditioning on success.
Indeed each local comparison before stage $k$ needs at
most $1+(b+(\theta-1)N)^{1/8}<d$ steps eventually. The
errors sum by the bounded expected occupation of unit
intervals above $R$ in the proof cited. At fixed $L$,
$(\tau-N)/(\sigma\sqrt N)$ tends to the standard normal.
This also holds for the random threshold by comparison
with both endpoints. Thus the stopped part $\tau\le k$
has mass tending to $1/2$.

On $\tau>k$ discard $V_k\le3d$ at cost $O_L(d/\sqrt N)$
by the binomial peak. For $w=V_k>3d$ the last $d$ parities
of the restart are fair up to total variation $O(2^{d-w})$.
Indeed each word selects a single class modulo $2^d$.
Adding $2^i$ preserves the earlier parities and flips
parity $i$, by the affine word identity. Conditional on
a word with $m$ ones the outputs form a uniform progression
of step $3^m$ and length at least $2^{w-d}-1$.

Every fixed residue has probability $o(1)$ here. Write
$q=3^a u$ with $3\nmid u$. For any word the probability
is at most $1/u+O(2^{d-w})$ by the progression modulo $u$.
If $a\to\infty$, take any fixed $h\le a$. Except for a
vanishing probability, the word has at least $h$ ones.
Reading fair bits from the right, the first $h$ ones are
at positions $H_1,\ldots,H_h$ numbered from one, partial
sums of independent gaps of masses $2^{-g}$ for $g\ge1$.
Extend the fair word independently beyond $d$ to define
these sums without conditioning. The residue modulo $3^h$
when $H_h\le d$ is
$U_h=\sum_{i=1}^h3^{i-1}2^{-H_i}$. Its unconditional
maximum mass modulo $3^h$ is at most $(2/3)^h$.
Indeed $U_h=2^{-g}(1+3U'_{h-1})$ with the independent
remaining gaps. The target requires one parity of $g$
and then one class of $U'_{h-1}$ modulo $3^{h-1}$.
Induct and let $h$ grow. These two bounds suffice for
every $q\to\infty$ by subsequences.

## 3. Averaging the stop at the original date

We show how to average the remaining number of steps
for the residue tests of Section 1. Let
$$
 w_j=\frac1{\sigma\sqrt N}\varphi\left(\frac{j}{\sigma\sqrt N}\right)
             \quad(j\ge0).
$$
These weights sum to $1/2+o(1)$. For a cycle $C$ put
$$
 B_C(x)=\sum_{j\ge0}w_j[T^j x\bmod q\in C].
$$
For each component $A$ choose a fixed $x_A\in A$. We claim
that for $a\in C$,
$$
              \ell_C P_b(a)=\sum_A d_A B_C(x_A)+o(1).         \tag{4}
$$
Off cycles $P_b(a)=o(1)$. The weights in (4) count
ordinary visits to the residues, allowing values greater
than the modulus.

To prove this, for $d\le j\le K\sqrt N$ with fixed $K$
put $i=N-j$, $V_i=v=b-i+\theta l$ when $K_i=l$.
Conditional on this count the thresholds giving $\tau=i$
form the interval $[v,\min_{s<i}V_s)$ if nonempty, intersected
with $[L,2L]$. Before intersection its expected length
is $(b-v)/i$ for $v<b$. Indeed reverse the first $i$
increments of $b-V$ and repeat them periodically. Their
total is $B=b-v>0$. For cumulative sums $s_t$ on this
extension let $m_t=\min_{r\ge t}s_r$. At rotation $t$ the
positive part of the least nonempty partial sum through
one period is $m_{t+1}-m_t$, since the future minimum is
attained within that period. Summing over the $i$ rotations
gives $B$. The conditional law is invariant under rotation.

Every such interval has length at most one. For
$L\le v\le2L-1$ there is no clipping. The two remaining
boundary strips have at most a bounded number of $l$
per date. Their total contribution is $O_K(1/L)$ by
the binomial peak and the threshold density $1/L$.
For the interior the probability of this stop and count
is
$$
 \frac1L 2^{-i}\binom il\frac{b-v}{i}
                  =\frac{\theta}{L}w_j+o_{L,K}(N^{-1/2}).
$$
This follows by the local binomial estimate since
$\theta(l-i/2)=v-b+\gamma i=-\gamma j+O_L(1)$ and
$2\gamma=\theta/\sigma$. Sum the error at fixed $L,K$.
Ages above $K\sqrt N$ cost at most the normal tail in
the limit. We may extend the main sum to $j\ge0$ with
a vanishing lower tail and $O(\int_{K-1}^\infty
\varphi(t/\sigma)\,dt)$ upper tail, since the sum over
$v$ has $O(L)$ terms per date and each restart law
has mass one.

For each fixed $x\le2^{2L}$ the main sum thus weights
age $j$ by $w_j F_x(b-N+j)$, with the periodic function
$$
 F_x(t)=\frac\theta L
   \sum_{\substack{v\in t+\theta\mathbb Z\\L\le v\le 2L-1}}
       \frac{[x\le 2^v]}{\lfloor2^v\rfloor}.
$$
Its mean over one period is
$\bar F_x=L^{-1}\int_L^{2L-1}[x\le2^v]/\lfloor2^v\rfloor\,dv$.
The function $F_x$ is bounded and Riemann integrable at fixed $L$.
Along the ages of any one phase of a run on $C$, the
rotation has step $\ell_C$ modulo $\theta$, irrational
in units of the period. Hence on a run of length $l$,
the sum of $F_x$ at visits to $a\in C$ differs from
$l\bar F_x/\ell_C$ by at most $\epsilon l+O_{L,\epsilon,C}(1)$,
uniformly in initial phase. This follows from uniform
distribution for an irrational rotation, by upper and
lower continuous approximation of the step function.

Add over runs in a prefix of length $J$. By Section 1 the
error divided by $J$ tends to zero as $J,q\to\infty$
jointly, sending $\epsilon$ to zero. The same argument
for a single nonperiodic residue gives mean zero in the
limit by spacing. These prefix estimates pass to the
decreasing weights $w_j$ by partial summation. Indeed the
coefficients of prefix averages are $J(w_{J-1}-w_J)$,
of bounded total mass and vanishing mass at bounded $J$.

We have therefore obtained $\sum_x\bar F_x B_C(x)$ for
$\ell_C P_b(a)$ to within the errors above. For $x\in A$,
$B_C(x)-B_C(x_A)=o(1)$ since the paths agree after fixed
time offsets and $w_0=O(N^{-1/2})$ bounds the cost per
shift. There are only finitely many $x$ at fixed $L$.
The weights $\sum_{x\in A}\bar F_x$ tend to $d_A$ in
summed absolute error as $L\to\infty$, by natural density
on each component and total mass $(L-1)/L\to1=\sum_A d_A$.
Take $b$ to infinity first, then $L$, then $K$. This proves
(4) and the assertion off cycles.

## 4. Charging even departures once

For the component entering $C$, $B_C(x_A)=1/2+o(1)$.
For each fixed component entering another cycle the limit
is zero. Indeed all sites on the fixed cycles eventually
lie below $q$. Sum by domination using $\sum_A d_A=1$.
This gives (1).

For fixed $x_A$ on escape, if $J'$ of the first $J$ sites
are odd, then
$$
 \log_2(T^J x_A/x_A)=\theta J'-J+
   \sum_{i<J,\ T^i x_A\ {\rm odd}}
                 \log_2(1+1/(3T^i x_A)).
$$
The correction is $o(J)$ because the path leaves every
finite set. Thus $\liminf J'/J\ge1/\theta$. By Section 1
for any fixed finite collection of cycles the time in
their residues, multiplied for each cycle by $1-p_C$,
costs at most $J-J'+O(1+J/H)$ in total. Use partial
summation again and the total mass of $w_j$ to get
$$
         \limsup_b\sum_C(1-p_C) B_C(x_A)\le(1-1/\theta)/2.
$$
Sum over escaping components in (4), first taking any
finite list, then bounding the tail by its total density.
This proves (2). Substitution of $\ell_C=2$, $p_C=1/2$
and $d_C=1-c-e$ gives (3). A positive exception would
give $c+e>0$ by positivity of component densities.

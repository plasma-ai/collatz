---
name: theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_proof
desc: |
  Reduce the centered product to the first entry into a band.
  Average over the entry height by Plancherel, then bound the
  possible count differences on a finite grid.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_proof

***

We prove the [uniform product law](_index.md) using the estimates
for completed labels in
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
This gives `prop_label_shift_law` on the required interval.

## 1. Completed labels

Let $F$ be the union of the finite sets where the marks change
under $T$. Write $L(x)$ for the first site of $F$ visited from
$x$, counting time zero. If there is no visit, use the component
of $x$ as a separate label. Two starts are in the same component
when their forward orbits meet, possibly at different times.
Use a separate symbol for nonpositive inputs.

By `tracks_label` and `tracks_labels_and_marks` in
`paper/parts/p02_two_starts/several_tracks.tex`, $L(Tx)=L(x)$
off $F$ and $\mathbf f=G\circ L$ for a fixed function $G$.
Indeed each mark keeps its value up to the first visit, and
on two paths missing $F$ it takes the same value if they meet.
The countable label has a probability limit $\nu$ in total
variation by `tracks_label_densities`. One can apply
`landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
directly to $L$ since its defects lie in $F$. Thus $\mu=G_*\nu$.

## 2. The estimates at first entry

For two fixed sets $A_i$ of labels of positive integers put
$g_i(y)=1_{\{L(y)\in A_i\}}-\nu(A_i)$ for $i=1,2$.
With $z$ uniform in the real interval $[1,2]$, define
$$
 \Xi(w,d,u)=\mathbb E_z\,
 g_1(\lfloor2^wz\rfloor)
 g_2(\lfloor2^w3^d(z+u)\rfloor),
 \qquad d\in\mathbb Z,\quad a\le u\le b .
$$
These are exactly the tests of `shifts_and_residues_real`
with $I_0=[1,2]$ and $b_0=b$. The estimates below are from
`paper/parts/p02_two_starts/shifts_and_residues.tex`.

Start with $N=\log_2 X$ and gap zero. For fixed sufficiently
large integer $W$, `lem_band_reduction` gives
$$
 \Xi(N,0,u)=\mathbb E[1_E\Xi(W+s,d,u)]+R,
 \qquad
 \lim_{W\to\infty}\limsup_{N\to\infty}\sup_u |R|=0 .
$$
On $E$ we have $-1<s\le0$ and $|d|\le2(W+s)^{0.6}$.
Start a walk at $N$ with increments $-1+(\log_2 3)\xi$ for
independent fair bits $\xi$. Let $H$ be its first height at
most $W$. The measure $\Pr(E,s\in\cdot)$ is dominated by
the law of $H-W$. By `lem_phase_first_entry` its upper limit
on each interval $J\subseteq[-1,0]$ is at most $C|J|$.
This bound uses the unnormalized measure on $E$.

The reduction uses `prop_real_interval_restart`. Its estimate
`prop_low_frequency_mass` uses `lem_occupied_cells`, where the
Subspace Theorem enters through `eng_separation` (a),(b) in
`paper/parts/p07_machinery/separation_lemmas.tex`. In the
normalization `rem_subspace_theorem_form`, fix $k\ge2$ and
a basis of rational linear forms at each of $\infty,2,3$.
For each $\eta>0$, `eng_subspace_theorem` puts all nonzero
$v\in\mathbb Z^k$ with product of the local absolute values
of these forms at most $\|v\|_\infty^{-\eta}$ in finitely
many proper rational subspaces. Here the forms are coordinates
except at infinity, where their sum replaces the last one
and preserves independence. The dimension is fixed on a
subsequence and the separated orders at two exclude any
recurring rational relation. Dimension one uses the elementary
product bound.

## 3. Averaging the translation

We first show, uniformly in all $d$ and $u$, that
$$
                  \int_{-1}^0|\Xi(W+s,d,u)|\,ds=o(1)
                  \qquad(W\to\infty).
$$
Set $r=2^s$, $v=rz$. The integral in $z$ becomes
$$
 r^{-1}\int_{r}^{2r} g_1(\lfloor2^Wv\rfloor)
                g_2(\lfloor2^W3^d(v+ru)\rfloor)\,dv .
$$
Both $1/r$ and $ds/dr$ are bounded on $[1/2,1]$. Divide this
range into fixed pieces of mesh at most $\epsilon$. Freezing
the integration interval at the left end of each piece costs
$O(\epsilon)$ since the integrand is bounded by one.
Let $P(v)=g_1(\lfloor2^Wv\rfloor)$ on this fixed interval and
$Q(v)=g_2(\lfloor2^W3^dv\rfloor)$ on $[1/2,2+b]$, both zero
elsewhere. The latter interval contains every $v+ru$ used.

For the Fourier transform with kernel $e^{-2\pi i v\xi}$,
Plancherel's theorem on $\mathbb R$ gives
$$
 \int_{\mathbb R}\left|\int_{\mathbb R}P(v)Q(v+t)\,dv\right|^2dt
 \le \|\widehat P\|_\infty^2\|Q\|_2^2=o(1).
$$
Indeed the correlation is the convolution of $P(-\,\cdot)$
with $Q$, both bounded and compactly supported. The first
factor tends to zero by `lem_dilated_fourier_decay` at scale
$2^W$ on a fixed compact positive interval. The second is
bounded independently of $d$. In $t=ru$ the inverse derivative
is at most $1/a$. Cauchy–Schwarz on each piece gives the
assertion on letting $W$ grow and then $\epsilon$ decrease.

## 4. The joint choice of phase and gap

For $|d|>B\sqrt W$ on $E$, apply `lem_separated_scales`
at $w=W+s$. Its hypotheses hold since
$B\sqrt w<|d|\le2w^{0.6}$ and $0\le u\le b$.
The upper bound tends to zero as $W\to\infty$ followed by
$B\to\infty$.

For the other gaps use an integer grid of spacing
$\lceil\epsilon\sqrt W\rceil$ with $O(1+B/\epsilon)$ points.
Replacing $d$ by the nearest point $d'$ costs
$O(\epsilon+W^{-1/2})$ by `lem_one_path_comparisons` (b).
Indeed $z+u$ is uniform on an allowed translate and both
heights $W+s+(\log_2 3)e$, $e=d,d'$, exceed $W/2$ for large
$W$ at fixed $B,\epsilon$.

Bound the selected absolute value by the sum over all grid
points. At fixed $W$ the sum is continuous in $(s,u)$ by
bounded convergence, since the floor boundaries have zero
length in $z$. On any sequence of shifts pass to a subsequence
where $u$ converges. The sums then converge uniformly in $s$.
Upper sums and the interval bound in Section 2 give an upper limit
for the retained expectation of at most $C$ times the Lebesgue
integral of this sum. By Section 3 it vanishes as $W\to\infty$ at
fixed $B,\epsilon$. No independence between $s$ and $d$ is
needed. Sending $\epsilon$ to zero and $B$ to infinity proves
$\sup_{a\le u\le b}|\Xi(N,0,u)|\to0$.

## 5. Returning to integers

Take $u=h/X$. Integrality of $h$ makes the second floor the
first plus $h$. Rounding the real interval to the uniform
integer sample costs $O(1/X)$ in total variation at the ends.
Both marginal label laws tend uniformly to $\nu$ by subtracting
prefix counts. The endpoints lie between $X$ and $(2+b)X$,
so the prefix errors are uniformly $o(X)$.

Expanding the centered product gives the product limit for
each fixed pair of label sets. Sum the errors over singletons
in a finite square carrying marginal mass at least $1-\epsilon$
on each axis. The mass outside the square is at most
$2\epsilon+o(1)$ by the marginal bounds. Let $\epsilon$
decrease. This gives uniform total variation convergence to
$\nu\otimes\nu$, and applying $G$ to both labels contracts
the distance and gives $\mu\otimes\mu$.

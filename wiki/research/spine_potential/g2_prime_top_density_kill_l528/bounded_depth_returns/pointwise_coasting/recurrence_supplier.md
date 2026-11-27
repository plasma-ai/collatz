---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/recurrence_supplier
title: A fixed paid row and the missing ordinary recurrence
desc: "A pre-merger noncanonical ordinary hit, the single-row supplier normal form, shared source-bit carries, and complete finite tests of two repairs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# A fixed paid row and the missing ordinary recurrence

***

The [complete descent sketch](_index.md) needs actual recurrence between
fixed positive integers. Its sparse consumer
[[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336]] pays
$M(n)=\{\lfloor n/2^j\rfloor:1\le j<\operatorname{bitlength}(n)\}$
in the lexicographic order $(u,d)$, where $d=v_2(n+1)$ and
$u=(n+1)/2^d$. It consumes cofinal finite-palette incidences with a uniform
bound on the complete future envelope
$D(z)=\sup_{h\ge0}(3d(T^h z)-2h)$.
The ordinary supplier remains open. Everything here is author-recorded;
finite witnesses establish neither divergence nor an infinite supplier.

## Single-row normal form

Finite pigeonhole reduces any successful sparse supplier to one fixed
$m\in M(n)$ and one fixed row

$$
T^{s_i}(m)=aT^{t_i}(n)+b,\qquad a>0,\qquad
D(T^{s_i}(m))\le W,
$$

with $t_i\to\infty$. On a divergent input the output values tend to
infinity, so a subsequence has strictly increasing output clocks too.
Allowing finitely many real rows does not enlarge this supplier: two hits
with distinct integer input values force
$a=(y_2-y_1)/(x_2-x_1)$ and $b=y_1-ax_1$ to be rational.

Put $P_x(t)=3^{O_t}/2^t$, $P_y(s)=3^{Q_s}/2^s$ and
$\sigma_i=aP_x(t_i)/P_y(s_i)$. Either one label $\alpha$ occurs
cofinally, or a subsequence has pairwise distinct labels.

In the first case unique factorization fixes both $s_i-t_i$ and
$O_{t_i}-Q_{s_i}$. Consecutive selected return blocks have equal lengths
and odd counts. Their endpoint identity then forces equality of the
affine constants as well: the return edges are exact. Under the finite
positive completion premise, dividing the shifted endpoint identity by
$P_y(s_i)$ also gives $K_m=\alpha K_n$. This label need not be the
original prefix price $2^{-j}$. No bound on intermediate rows or ordinary
recurrence follows.

In the second case the connecting edges are nonexact. The endpoint slope
ratio is one, so
[[theory/g2_divergence/L9340_future_floor_clock/_index|L9340's changing-label estimate]]
applies under its stated census and divergent-source premises:

$$
1+r_i+k_i\ge
c\frac{F_i^{1/2660}}{(1+\log F_i)^{10/133}}.
$$

Here $r_i,k_i$ are the entire input and output advances, and $F_i$ is
their joint future minimum. The selected row has lost full input coverage;
both advances can be large. This estimate supplies neither a contradiction
nor the missing future-floor bound.

## A literal noncanonical hit before the common trunk

Fix $n=270271$, $j=5$, $m=8445$. Their original orders are respectively
$(4223,6)$ and $(4223,1)$; their bit lengths are 19 and 14. The exact hit is

$$
t=146,\quad s=65,\quad x=57834163,\quad y=75248,
\qquad y=\frac{x-43699}{768}.
$$

The complete envelopes are $D(x)=6,D(y)=7$, computed through L9336's
proved cutoff $13\operatorname{bitlength}(z+1)$. The input keeps its
original order through time 169 and first loses it at time 170. The
first common endpoint of the two complete orbits is 20, at clocks
250 and 104. Thus this post-bit hit precedes their common trunk.

The odd counts are $O_{146}=97,Q_{65}=43$. The canonical slope attached
to label $1/32$ would be $a_c=2^{76}/3^{54}$, whereas the actual slope is
$a=1/768$. Therefore

$$
\frac{a}{a_c}=\frac{3^{53}}{2^{84}},\qquad
\sigma=\frac{3^{53}}{2^{89}}.
$$

This refutes the finite-history assertion that all useful late hits are
already on a common trunk. It supplies one actual hit, not its recurrence.
The [evidence](evidence/_index.md) reconstructs both complete literal words
and original carries from these fixed integers and checks

$$
[2^t3^Q-a2^{s+j}3^O]n
=2^t3^Q r_j-2^{t+j}C_y+a2^{s+j}C_x+b2^{s+j+t}.
$$

At these same sources and clocks the signed-three endpoints are 82 and 1;
the positive-five endpoints are 3208289077508 and 133245151. Neither
satisfies this row. On both maps the native carry equation remains
equivalent to the incidence equation; it is not an exclusion theorem.

## Two finite repairs and their exact scope

First hold both words fixed by replacing
$n$ by $n_k=270271+2^{146}k$ and $m$ by
$m_k=8445+2^{141}k$. At the same clocks the row error is

$$
\left(2^{76}3^{43}-\frac{3^{97}}{768}\right)k,
$$

which vanishes only at $k=0$. Restoring the canonical label $1/32$ at
$t=146$ while retaining slope $1/768$ would require $s=149,Q_s=96$.
But the frozen first 141 output letters contain 77 ones, so eight
additional letters can bring the count only to 85. That repair is
impossible throughout this cylinder.

An earlier-history test uses $n_k=270271+2^{19}k$, $m_k=n_k\mathbin{>>}5$,
$0\le k<512$. Of these, 467 have post-bit input cuts before their first
order loss, giving 9647 cuts. The selected row has only its seed hit with
$D(x)\le6,D(y)\le7$. In particular $k=1$, source 794559, has no raw
row hit anywhere in the full output future before input order loss 38.
This rules out persistence of this row under every early change, not a
supplier for hypothetical divergent global minima.

Next release both later words and clocks for $n_k=270271+2^{146}k$,
$0\le k<256$, while keeping the row and each source fixed. Every source
has a post-bit minimum window; there are 11238 eligible input cuts.
All input and output futures are followed to actual repetition, including
the periodic tail for later clock queries. The only raw hit of the selected
row is again $k=0,t=146,s=65$. No nonzero lift even restores the canonical
coefficient $1/768$ before order loss. For example $k=1$ has bit length
147, order loss 237, 89 eligible cuts, and input/output repetition times
984/754. This is a complete finite first test, not an infinite-source
exclusion. Each different $k$ denotes a different ordinary pair.

## Enlarging the palette exposes a paused output

The fixed finite test palette uses

$$
a=2^i3^k,\quad -24\le i\le24,\quad -12\le k\le12,
\qquad b\in\operatorname{den}(a)^{-1}\mathbb Z,\quad |b|\le64.
$$

Its 1225 slopes are tested on the ten sources
703, 270271, 794559, 8088063, 63728127, 217740015, 1827397567,
$8^{11}-5$, $8^{21}-5$, and 24243964936191. Both clocks must be
strictly past the corresponding bit lengths, the input must retain its
original order, $ax\ge2^{16}$, and $D(y)\le7$. Complete eventual
output orbits are used; their small periodic states cannot meet the
size condition.

Only source 270271 has 160 noncanonical events, on cuts 130 through 169
with four paid sources and the single output value 75248. Source
24243964936191 has eleven events at cut 164 with eleven paid sources
and the single value 95498. Every event has
$\sigma/2^{-j}=3^{53}/2^{84}$. For each fixed paid source the label and
output clock are constant; all 156 adjacent event edges satisfy both
exact affine propagation equations. None is a changing-label return.
After 75248 the maximum remaining value is 37624; after 95498 it is
71624. These particular finite orbits cannot supply increasing output
events. For any fixed $y$, a finite positive palette bounds
$x\le(y+\max|b|)/\min a$, so a paused output cannot occur cofinally
on a divergent input.

The failed repair enlarged the same finite exact segment. The next
construction must give actual recurrence of the fixed paid output.

## A shared original-source recurrence

Fix $j$, the low $j$ source bits, and let $r_t$ be the binary prefix
already read at clock $t\ge j$. Let $x,y$ be its endpoints at clocks
$t,t-j$, with odd counts $O,Q$. Appending the same source bit
$\epsilon\in\{0,1\}$ gives, for the map with odd branch $(qz+c)/2$,

$$
\begin{aligned}
e&=(x+\epsilon)\bmod2,& f&=(y+\epsilon)\bmod2,\\
x'&=\frac{q^e(x+\epsilon q^O)+ce}{2},&
y'&=\frac{q^f(y+\epsilon q^Q)+cf}{2},\\
r_{t+1}&=r_t+\epsilon2^t,& (O',Q')&=(O+e,Q+f).
\end{aligned}
$$

Adding $2^t$ to the original source changes its endpoint by $q^O$;
the same change adds $2^{t-j}$ to the paid source and changes its endpoint
by $q^Q$. This proves the recurrence and
$e\mathbin{\mathrm{XOR}}f=(x-y)\bmod2$. The two parity choices are
dependent. For one fixed ordinary $n$, every bit after its last nonzero
bit is zero: there are then no free choices in either word.

The recurrence is checked against literal prefixes for 270271 and
$270271+255\cdot2^{146}$ through 32 positions beyond their bit lengths,
on positive three, signed three, and positive five. The formal tape of
[[theory/g2_divergence/L4541_formal_polynomial_h2_tape/_index|L4541]]
violates the zero-tail condition. Nevertheless the identity alone supplies
no positive-three return law. The remaining input is such a law, using
fixed ordinary sources, full output depth, and the entire output clock.

## Scope checks on proposed obstructions

A divergent H2 minimum does not forbid a merger-based contradiction:
constructing its paid merger is precisely a sufficient supplier. Likewise
a universally certified supplier is logically equivalent to L528 by
descent in one direction and vacuity in the other; that observation does
not refute it or classify its difficulty as strictly weaker. A bridge
without output H2 is not automatically equivalent. L4541 refutes only
deductions from its formal premises. No positive-five orbit here is
claimed proved divergent.

A uniform claim demanding a growing number of post-bit hits from every
source retaining its original order through time $T$ fails at
$n=2^B-1,T=B$: $T^t(n)=3^t2^{B-t}-1$ for $0\le t\le B$,
and there are no post-bit cuts. A source-dependent eventual assertion is
still open. Numerical first descent below $n$ is not first loss of
$(u,d)$: sources 898696369947, 2081751768559, 13179928405231 lose that
order at times 3, 23, 5, before bit lengths 40, 41, 44.

A proposed nonnegative lagged completion residual also fails after the
source bits end. For $n=24243964936191,m=(n-1)/2$ at clocks 49/48,
$x=239406129505223$, $y=x-1$, $P_y=2P_x$, and
$2H_y-H_x=-1/P_x=-562949953421312/5559060566555523<0$.

Finally an exceptional-edge bound $x_t\le C3^{\max(1,k_t)}$ and
$\sum k_t\le M(T+1)$ only imply a weighted logarithmic budget and
$o(T)$ exceptional edges on a divergent input. Word completeness permits
arbitrarily rare killing words. Neither that budget nor qualitative H2
supplies the missing frequency or ordinary incidence theorem.

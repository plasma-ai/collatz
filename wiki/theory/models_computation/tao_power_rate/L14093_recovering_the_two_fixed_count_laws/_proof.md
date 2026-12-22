---
name: theory/models_computation/tao_power_rate/L14093_recovering_the_two_fixed_count_laws/_proof
desc: |
  Align the durations, add a random shift and couple two
  shortcut paths with different initial odd counts.
tags: []
sources: []
created: 2026-12-18T01:24:01Z
updated: 2026-12-18T01:24:01Z
---

# theory/models_computation/tao_power_rate/L14093_recovering_the_two_fixed_count_laws/_proof

[[theory/models_computation/tao_power_rate/L14093_recovering_the_two_fixed_count_laws/_index|..]]

***

Use the notation of the statement. We first recover the two
laws at count $N$. Write $\gamma_{i,h}=3^i2^{-h}$. Powers of
two in denominators use modular inverses in ternary residues.

## 1. One common duration adjustment

Apply [[theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts/_proof|L14092 (7)]]
conditional on $r,n$. Use the same cell length $2\cdot3^{m+e}$
for every choice. Indeed when $|h-2n|\le L/2$ the log base
two of $3^n2^{M-h}/3^{m+e}$ is at least
$L/2-(2+c)w\ge L/3$ eventually. Thus the cell estimate holds
even if $m$ is outside the support. The error per law is
$O(t/L^2+2^{-L/3})$ in total variation. It permits retaining
the choices and the duration, so also any report.

Specifically, keep the endpoint residue $v$ modulo $3^{m+e}$
and replace the endpoint by a uniform real $y$ in its cell.
The cell and residue determine the original odd integer.
In the approximating law, draw $(h,v_0)$ from $\mu_n$ or
$\nu_n$ respectively. Set
$$
 v=v_0+\gamma_{n,h}r\bmod 3^{n+e},\qquad
 z=\log_2 y-M+ce=c(n+e)-h+u,
$$
adjoining independent uniform high trits to $v$ through
precision $m+e$. Translation preserves the second law at fixed
$h$. Here $u$ has density $(\ln 2)2^u$ on $[0,1)$ independently
of the word and the choices.

Ignore the report. Put $B=P+1+\lceil cw\rceil$ and draw $Q$
uniformly among odd integers in $[0,2^{B+1}3^w)$ independently.
Output
$$
 \ell=P+1+\lceil c(m+e)-z\rceil,\qquad
 v'=v+\gamma_{N,\ell}Q\bmod 3^{N+e}.                          \tag{2}
$$
An invalid duration can be mapped to any fixed admissible pair
at the end. Given $r,n,u$ in the approximating law,
$$
 k=n-N,\qquad d=\ell-h=P+1+\lceil c(m-n)-u\rceil
$$
are fixed, with $0\le k\le w$ and $P+1\le d\le B$.
In particular the word still has its original law.

## 2. Balanced fusion for the first law

Use the representative $r_0=a2^{-P}$. Take $V$ Haar uniform
among odd binary integers, independent of $Q$, and set
$$
 b=-Q-2^d3^k r_0,\qquad U=b+2^d3^k V .
$$
The integer $b$ is odd. For fixed $Q$, $U$ is uniform in
the class $b+2^d$ modulo $2^{d+1}$. These classes have equal
weights since $d\le B$. Thus $U$ is also odd Haar.

Let $T$ be the shortcut, $x/2$ on even inputs and $(3x+1)/2$
on odd inputs. Let $j$ count odd departures through $d$ steps
from $b$. Then
$$
 T^d U=T^d b+3^{j+k}V .
$$
As in the affine comparisons of
[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_proof|L13820, Section 2]]
and [[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_proof|L13875 (2)]],
compare this site to $V$, starting the odd counts at $j+k$
and zero respectively. The first track has $k$ extra units
of count beyond its actual departures. The initial intercept
in [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1)]]
satisfies
$$
 \frac{|T^d b|}{1+3^{j+k}}\le 1+2^{-d}3^{-k}|b|
 \le 1+2^{B+1}3^w+2^H.
$$
Indeed the additive terms after division by $3^j$ are bounded
in sum by $2^{-d}\sum_{i<d}2^i$.

For fixed $Q$ first allow unrestricted Haar $V$ in this pair.
The left slope is odd, so its driving bits are independent
and fair. The contraction in Step 1 of L13744 (b1) makes the
expected square root of the normalized absolute intercept
bounded after $b_0=\lceil C(1+B+w+H)\rceil=o(N)$ steps for
an absolute large $C$. The count difference is a martingale
with increments bounded by one. Its expected absolute value
then is at most $j+k+\sqrt{b_0}$. Applying the absorption
bound of Step 2 for the remaining $\lfloor N/2\rfloor-b_0$
steps and then conditioning on odd $V$ at cost at most two,
the two sites and credited counts agree by $\lfloor N/2\rfloor$
except with probability
$$
 O\big((1+w+P+\sqrt H)/\sqrt t\big).                           \tag{3}
$$

The common count at fusion is below $n$ since the second
track started at zero. Continue to the odd site at credited
count $n$. The actual counts are $N$ on $U$ and $n$ on $V$,
with durations $h+d$ and $h$ respectively. This also holds if
the prefix of length $d$ ended at an even site.

For each odd Haar start its forward gaps are independent
with the stated masses, by the binary parity bijection.
Write $Z_i(V)$ for the actual affine offset after $i$ odd
returns, and likewise for $U$. Reading the gaps in reverse
in the formula for $Z_i$ gives this offset without changing
its joint law with the duration. Substitute $U$ in the common
endpoint and cancel the equal coefficients of $V$ to obtain
$$
 Z_N(U)=Z_n(V)+\gamma_{n,h}r_0+\gamma_{N,h+d}Q .
$$
The equality holds for dyadic rationals since it holds in
$\mathbb Q_2$. Reducing gives exactly (2) on success.
Thus the first output law is within (3) of $\mu_N$, using
the unconditional marginals throughout.

## 3. Filling the missing digits

Condition on $r,n,h,u$ and the word. Eventually $n\le N+e$.
For the second law the digits above $n$ are independent and
uniform. Since $Q\bmod 3^k$ is uniform, (2) makes the trits
from $N+1$ through $n$ uniform as well. Any carry higher up
preserves the independent uniform fill. The low $N$ digits
and $\ell$ have the same joint law in both experiments.
Thus the second output law in the approximation is precisely
the first with independent uniform trits above $N$. It is
within (3) of $\nu_N$. Both estimates hold after mixing.

## 4. Reverse direction and one deterministic event

From either law at $N$, draw $r,n$ independently of the pair
with the prescribed joint distribution. Prepend $k$ fresh
gaps, one at a time by
$$
 (h,v_0)\longmapsto(h+g,2^{-g}(1+3v_0)).
$$
Each step increases the precision by one and preserves
the uniform fill on the reference side. This gives exactly
$\mu_n$ or $\nu_n$ conditional on the choices. Generate the
translation, high digits, octave variable and report as in
Section 1, then invert the cell randomization. This simulates
the observations to within the cell error.

In particular prepending $t-N$ gaps takes the recovered pair
of laws to the targets at $t$. To go from $t$ to $N$ apply
Sections 1 to 3 in the approximating law for the singleton
$r=0,n=t$ using the same enclosing interval. This operation
starts directly from $\mu_t$ or $\nu_t$ and costs at most
(3). Composition gives both comparisons claimed at $t$.
Contraction of total variation proves (1). The reverse
construction at $N$ allowed arbitrary rows, which proves
the upper bound without a size assumption on the rows.

Take the maximizing event for $\mu_t-\nu_t$ and let $f$ be
its probability after recovery as a function of the integer
endpoint. For any permitted experiment let $\sigma$ be its
first observation law minus its second, and $A$ the set
where the difference is positive. Then
$$
 \int |1_A-f|\,d|\sigma|=\delta-\int f\,d\sigma=O(E).
$$
Replacing $f$ by $1_{\{f\ge1/2\}}$ costs at most twice the
integrand pointwise. This gives one deterministic test
independent of the choices, their distribution and the report.

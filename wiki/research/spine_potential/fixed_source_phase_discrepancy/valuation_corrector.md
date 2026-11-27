---
name: research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector
desc: "An exact run-valuation corrector retains every cut, terminal and mod-four payment; its signed aggregate upper bound remains open."
tags: []
sources: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:25:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector

***

Use the fixed-source notation in
[[research/spine_potential/fixed_source_phase_discrepancy/abel_area|the Abel construction]].
Put $c=\log3/2$, $b=\log2$, $d=b-c>0$ and

$$
k_u=v_2(x_u+1),\qquad
r_u=1_{x_u\text{ even}}(k_{u+1}-1),\qquad t_u=s_u+c k_u.
$$

At an odd input $k$ decreases by one; at an even input its current value
is zero. Thus

$$
2\,1_{x_u\text{ odd}}-1=k_u-k_{u+1}+r_u,
\qquad t_{u+1}-t_u=-d+c r_u. \tag{1}
$$

The new height decreases at every odd step. An even step is charged the
actual subsequent odd-run length, with its sign retained. Exactly,

$$
r_u=\sum_{j\ge1}1_{x_u\equiv-2\pmod{2^{j+1}}}-1_{2\mid x_u}. \tag{2}
$$

The sum is finite for every positive $x_u$. Each indicator has its exact
character expansion
$1_{x\equiv a\pmod M}=M^{-1}\sum_{\ell=0}^{M-1}
\exp(2\pi i\ell(x-a)/M)$, by summing a geometric progression.
At even $x_u$, (2) also equals
$\operatorname{popcount}(x_u/2)-\operatorname{popcount}(x_u/2+1)$:
adding one replaces the trailing ones by zeros and creates one new one.
These adjacent integers are determined by the same orbit.

## Both boundaries and the signed area

For any original cut $q<K=\min(H,\sigma)$, write $n=K-q$.
Summation by parts in (1) gives

$$
\begin{aligned}
(1-z)\sum_{u=q}^{K-1}z^{u-q}s_u={}&t_q
-d z\frac{1-z^n}{1-z}
+c z\sum_{u=q}^{K-1}z^{u-q}r_u-z^n t_K\\
&-c(1-z)\sum_{u=q}^{K-1}z^{u-q}k_u. \tag{3}
\end{aligned}
$$

Both boundary terms are necessary. No surviving-terminal sign is asserted
when $K=\sigma$. The original $I_{16}$ cuts for 27 and 31 are respectively
$(10,8)$ at $H=22$ and $(11,8)$ at $H=55$. Exact rational coefficients of
$\log2,\log3$ verify (3) there and at $H=65$, including the two dip
boundaries. The evidence also checks longer fixed sources and moving
all-odd sources; the latter are tests of uniformity, not one infinite orbit.

For $1\le H\le\sigma$, ordinary summation gives

$$
A_m(H)=Hc k_0-d\frac{H(H-1)}2
+c\sum_{u=0}^{H-2}(H-1-u)r_u-c\sum_{u=0}^{H-1}k_u. \tag{4}
$$

Consequently the exact signed obligation equivalent to
[[theory/models_computation/pair_trace/L7757_factorial_area_budget/_index|FACT]]
is

$$
c\sum_{u=0}^{H-2}(H-1-u)r_u
\le H\log(m+1)+\log(H!)-Hc k_0
+d\frac{H(H-1)}2+c\sum_{u=0}^{H-1}k_u. \tag{5}
$$

The initial charge satisfies $c k_0\le(c/b)\log(m+1)<\log(m+1)$.
The unresolved input is the accumulation of later signed bursts at their
actual positions. Equation (5) is a reformulation, not an estimate proved
by the identity.

## The failed absolute envelope and its exact repair

Replacing $r_u$ by $|r_u|$ in (4) gives $A_{\rm abs}$.
[[theory/models_computation/pair_trace/L7758_absolute_burst_budget/_index|L7758 refutes its FACT envelope]]
at $m=63728127,H=327$, with $\sigma=376$:

$$
A_{\rm abs}=40413\log3-53301\log2,\qquad
A_m(H)=35287\log3-53301\log2.
$$

The unsigned expression violates FACT, while the signed one satisfies AREA.
Since $r_u=-1$ exactly when $4\mid x_u$ and is otherwise nonnegative,

$$
A_{\rm abs}(H)-A_m(H)
=\log3\sum_{u=0}^{H-2}(H-1-u)1_{4\mid x_u}. \tag{6}
$$

The weighted count is exactly 5126 at the witness. This arithmetic phase
pays the entire difference; it cannot be deleted by an absolute-value norm.

## What the local and odd-core repairs establish

[[theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction/_index|L7759 excludes a precise linear local certificate class]]:
bounded-below log-height potentials with arbitrary signed future-valuation
coefficients, even time-dependent ones with window $h_u=o(u)$, cannot
make the coefficient drift at most $\log((u+2)/(u+1))$ on every live
ordinary source. Its proof uses actual integer burst families. It does not
exclude (5), nonlinear functions, source-dependent coefficients, longer
windows, or an aggregate bound without pointwise drift.

For a nonlocal arithmetic test, write $x+1=2^kC$ at an odd-run start,
with $C$ odd. A word of length $L$ has $P=3^o,Q=2^L$ and affine carry
$B$; write $E=B+Q-P$. Its shifted action is
$y\mapsto(Py+E)/Q$. Returning to the same core with exponent $k+r$
requires

$$
C=\frac{E/2^k}{Q2^r-P}. \tag{7}
$$

If the word is coefficient-positive, begins with exactly $k$ odds and
contains an even step, then $E>0$ and a return forces $2^r>P/Q\ge1$.
If (7) is a positive odd integer and the word ends in an even step, it is
also sufficient: $m=2^k C-1$ makes the complete affine numerator divisible
by $Q$, identifying the unique parity cylinder; the endpoint is
$2^{k+r}C-1$. One may also see the unique cylinder by successively lifting
residues modulo powers of two, since every homogeneous numerator is odd.

Exhausting positive words through length 30 visits 26,708,606 prefix nodes
and tests 1,291,837 possible quotients, with none integral. The retained
depth-first enumeration uses a stack, not a census-sized array. Actual
descending and neutral returns $3\to1$ in five steps and $1\to1$ in two
steps check the identity outside this restricted positive-word class.

This finite exclusion does not prove all-horizon uniqueness. A word between
two run starts in an original surviving prefix can have a relative dip,
so the enumeration does not cover all such pairs. Even distinct cores
would give a lower product bound. The harmonic upper bound
$\sum 1/C\le1+\log r$ for $r$ distinct positive cores controls injections
of $2^k/\lambda=\Gamma/C$; no signed conversion from that bound to an
upper coefficient area has been established. Core uniqueness is not a
replacement sufficient input.

## Controls and remaining task

For $3x-1$, use $y=x-1$ on $5,7,10$. Its valuations are $2,1,0$ and the
burst is $+1$ at $10\to5$. The corrected height gains
$-3d+c=\log(9/8)>0$ per period, so the construction does not exclude
this cycle. For $5x+1$, use $y=3x+1$, which maps to $5y/2$ at odd
steps and $(y+1)/2$ at even steps. The centered drift has
$d_5=\log2-(\log5)/2<0$; the fair reference loses downward drift.
The finite FACT failures are recorded in
[[research/spine_potential/fixed_source_phase_discrepancy/factorial_supplier|the conditional supplier argument]].

The remaining task is (5), or the weaker logarithmic Abel upper bound,
using ordered signed integer phases. Both absolute burst control and the
specified linear local architecture fail. An estimate using nonlinear or
aggregate arithmetic structure remains unproved and unrefuted; no theorem
here excludes all such correctors.

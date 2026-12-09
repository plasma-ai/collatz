---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_phase_content
title: Original clearing pairs with balanced terminal phases
desc: Actual terminal continuations select nonvanishing original pairs with fully computed content; the cofinal content-to-height rate remains open.
tags: []
sources: []
created: 2026-10-28T01:05:00Z
updated: 2026-12-09T06:46:49Z
---

# Original clearing pairs with balanced terminal phases

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_phase_content/evidence/_index|evidence/]]: Ordinary histories, complete future envelopes, primitive pair content, actual terminal balancing, clock collisions and control-map witnesses.

***

This is an author-recorded construction toward
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|the exclusion of divergent positive orbits with shallow present-dominated returns]].
It preserves one ordinary source and provides an exact pair family.
The required unbounded primitive quality has not been proved.

## Original clearing coordinates

Use the shortcut map $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd
$x$, extended to rationals with odd denominator by their parity modulo
two. Fix odd $n\ge3$, $h=(n-1)/2$, and at paired time $t$ put

$$
N=t+1,\quad X=T^N(n),\quad Y=T^t(h),\quad
s=O_n(N),\quad r=O_h(t),\quad a=s-r.
$$

Write the original input row as $F(z)=3^s z+C_u$, so
$F(n)=2^N X$. Suppose $a>0$ and $c=Y-X/3^a>0$. Its exact
denominator is $3^a$, because $3\nmid X$. Its rational orbit first
reaches an integer $M>0$ after some finite $k$ steps, exactly $a$
of them odd. Indeed an odd step reduces the denominator's ternary
valuation by one; an infinite string of even steps is impossible for
a nonzero rational with a fixed odd denominator. Let $w$ be this
first-clearing word and $K=t+k$.

If the actual half-source prefix has deposit $C_h$, set
$C_v=3^a C_h+2^t C_w$. Composing the two affine words gives

$$
G(z)=3^s z+2C_v-3^s
     =F(z)+2^{K+1}M.
$$

Both $F$ and $G$ are primitive: their constant coefficients are units
modulo three. The constant coefficient of $G$ is positive.

Put $e=v_2(X)$. The two starting points $Y,c$ share exactly $e$
parity letters. If $k\le e$, the actual half-source follows $w$,
while the input takes $k$ even steps; the actual pair returns to
lag zero, with states $X/2^k$ and $M+X/2^k$. On an eventually
positive-lag tail every sufficiently late clearing therefore has
$k>e$. In that case

$$
v_2(G(n))=N+e=v_2(F(n)),\qquad
\operatorname{height}(G)>\operatorname{height}(F).
$$

Clearing alone supplies no new original precision. Its terminal
length is not the precision of its evaluated row.

## Balanced actual terminal paths

For two clearings ending at the same $M$, eliminate the terminal
term to obtain $2^{K_j}F_i-2^{K_i}F_j$. More generally, suppose
$M_i,M_j$ have actual paths to the same positive integer $P$, with
lengths $r_i,r_j$ and odd counts $b_i,b_j$. The continued row is

$$
G_i^+=3^{b_i}F_i+2^{K_i+r_i+1}P.
$$

If $b_i=b_j$, cancellation and removal of the common ternary factor
give the same original pair, with adjusted clocks $K_i+r_i$.
[[theory/g2_divergence/L4913_original_pair_content/_index|L4913 computes its complete primitive content and proves nonvanishing on a divergent original]].
Its intervening odd count is positive unless the coefficient row is
zero. An all-even input segment follows the same clearing, leaves its
landing unchanged, and decreases $k$ by exactly its length. Equal
odd-count paths from that landing to the same state then have equal
length: a nonempty positive cycle cannot consist only of even steps.

If $P$ lies on a cycle of length $\ell$ and odd count $o$, equalizing
$b_i,b_j$ by cycles is possible exactly when they agree modulo $o$.
The resulting relative clock is

$$
(K_j-K_i)+(r_j-r_i)-\ell(b_j-b_i)/o.
$$

The invariant $\tau_i=or_i-\ell b_i$ is unchanged by extra cycles.
For a path actually verified to reach $1$, use $(\ell,o)=(2,1)$
and $\tau(M)=r(M)-2b(M)$. Every such pair can be balanced, and its
relative clock is given by $K_i+\tau(M_i)$. This is conditional on
the supplied terminal paths; no convergence theorem for an arbitrary
bank is assumed.

Common additional terminal paths multiply the canceled row by
$2^r3^b$ and leave its primitive quality unchanged. If the appended
odd counts are unequal, the continued pair has exactly
$3^{\min(b_i,b_j)}$ ternary content, because each $C_i$ is a
three-adic unit. No further original ternary content remains after
that factor is removed. Other odd factors are not excluded.

For a fixed pair and unequal padding by $m$ cycles, its odd content
prime to six divides the fixed determinant of the two original rows.
The dyadic valuation of its evaluation is eventually constant, and
its height grows as $2^{m\ell}$, since $2^\ell>3^o$ on a positive
plus-map cycle. Its quality tends to zero. This argument applies to
a fixed original pair; it does not bound a sequence of moving pairs.

## Exact ordinary witnesses

All paired times below refer to input cut $N=t+1$. A full-pd cut is
one satisfying $3v_2(T^{N+j}(n)+1)-2j\le3v_2(T^N(n)+1)$ for
every $j\ge0$. The evidence computes this whole future envelope
through the exact eventual cycle, not a truncated horizon.

At $n=27$, full-pd times $t=10,14$ have depths $2,2$ and landings
$1,3$. Append two cycles at $1$ (length four, two odd steps), and
the actual path $3,5,8,4,2,1$ (length five, two odd steps). Their
primitive pair is

$$
1215n-37=2^{15},\qquad H=1252,\qquad Q=8192/313.
$$

All input values through these cuts are at least $n$. This improves
the best same-landing shallow-pd quality $4194304/356119$ in the
same floor prefix, but remains below the source ceiling $n$.

Literal common terminal suffixes do not exhaust numerical content.
For $n=27$, times $4,8$ have one common terminal odd letter but
$\rho=2$; times $5,8$ also have the extra odd factor $\gamma=5$.
For $n=4591$, times $21,26$ have $X_i=424187$, $X_j=1073726$,
$k_i=k_j=16$, $M=3$, and only one common terminal odd letter,
whereas $X_j-X_i=11\cdot3^{10}$ and $\rho=10$.
For $n=6811$, full-pd times $30,35$ give $X_i-X_j=1728=2^6 3^3$
and quality $2199023255552/411980477$.

The six retained sources are $27,31,111,2815,Z_6-1,Z_{16}-1$,
where $Z_a=7(3^{3a+2}-1)/22$. Their balanced nonzero pair counts
before the first input descent are respectively $1403,1009,129,0,140,0$;
requiring both full-pd depths at most three gives $319,204,27,0,39,0$.
Zero coefficient rows and empty cases are retained separately.
These changing finite histories give no infinite occurrence rate.

## The arithmetic rate still required

Write $\kappa_i=K_i-t_i$ for the adjusted clock. On the verified
terminal component, $U_i=X_i/2^{\kappa_i}$ is constant during an
eligible input-even step. At an eligible odd step, with
$\delta=\kappa_{i+1}+1-\kappa_i$,

$$
U_{i+1}=2^{-\delta}(3U_i+2^{-\kappa_i}).
$$

The finite fixtures have both positive and negative odd-step
$\delta$. This identity is automatic once the actual clearing clock
is supplied; it is not an independent arithmetic bound on that clock.
For $R\le s_i$, the ternary condition $\rho\ge R$ is exactly

$$
\kappa_j-\kappa_i=\log_2(X_j/X_i)
\pmod{2\cdot3^{R-1}},
$$

where the logarithm denotes the unique exponent residue in the unit
group modulo $3^R$. The order of two is $2\cdot3^{R-1}$, by
$v_3(4^{3^m}-1)=m+1$ and induction. Each lift selects one of
three possible new exponent digits.

Plain residue counting does not provide an unbounded guaranteed rate.
For $J$ distinct odd input cuts in one balanced component, put
$P_{\max}=\max_i 3^{s_i}/2^{N_i}$,
$B_*=\max_i\kappa_i-\min_i\kappa_i$ and
$C_*=1+\max_i C_i/3^{s_i}$. If $R\le\min_i s_i$ and
$J>2\cdot3^{R-1}$, a collision gives

$$
Q\ge\frac{3^R}{C_*P_{\max}(1+2^{B_*})}.
$$

To see the full price, divide the unreduced pair height by
$2^m$, where $m=\min(N_i+d_+,N_j+d_-)$. Its two terms are at
most $C_*P_{\max}$ times $1$ and $2^{|\kappa_j-\kappa_i|}$.
Its evaluation has dyadic valuation at least $m$ and odd content
at least $3^R$.

The pigeonhole choice forces only $3^R<3J/2$. Conditional on a
finite original completion bound $X_i\le\Lambda(n)3^{s_i}/2^{N_i}$,
distinct positive odd states already imply
$2J-1\le\Lambda(n)P_{\max}$. Thus this guaranteed expression
remains bounded on a source scale. This does not upper-bound the
actual quality or the depth of special congruence pairs. The first
test checks all 70 collisions at the largest forced precisions in
the six fixtures, using a finite-prefix maximum instead of any
infinite completion premise.

## Remaining gaps and controls

The route needs cofinal positive centers, an original landing-price
bound if a finite bank is used, actual terminal connectivity or
another selector, shallow full-pd pairs, and enough full content
after every original prefix and phase cost. None is implied by a
finite landing bank alone. The first-integer assertion $M<n$ is
still open; it is distinct from a bound on the normalized carry.

The integer consumer says $2^\nu\le|An+B|\le n(|A|+|B|)$ for
a nonzero primitive evaluation. An unbounded quality supplier would
therefore contradict one fixed positive source.
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 identifies the unrestricted supplier with the whole target]];
the restricted terminal family has no independently confirmed keystone
standing. Finite gains do not establish such a supplier.

The content algebra also holds for native five-map pairs. Actual
cycle controls show why divergence is required: the signed ternary
source $5$ at input cuts $1,4$ gives row $(-3,15)$, and the
five-map source $13$ at cuts $1,8$ gives $(15,-195)$, both with
zero evaluation. A ternary three-row combination at $n=27$ also
vanishes: paired times $6,7,9$ have $M=1$, $K=15,16,18$, and
weights $(-160,-28,27)$ cancel the terminal term but yield
$-729z+19683$. Pair nonvanishing must not be extended to arbitrary
linear combinations. No claim here excludes a divergent control-map
orbit or proves L528.

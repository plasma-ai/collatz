---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge
desc: "Boundedness implies two published generalized Z-number nonexistence instances; their weighted native subproblems retain an unpaid original-integer restriction."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-12-04T05:14:11Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge

***

The [[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|published source]]
is A. Dubickas and M. J. Mossinghoff, *Lower bounds for Z-numbers*,
Math. Comp. 78 (2009), 1837–1851,
[DOI 10.1090/S0025-5718-09-02211-X](https://doi.org/10.1090/S0025-5718-09-02211-X).
Sections 1–3 state the generalized proper-residue stopping problem and
define a Z$_{p/q}$-number by $\lambda>0$ and
$\{\lambda(p/q)^n\}<1/q$ for all $n\ge0$. The definition is on
printed page 1839. The original Mahler instance is $3/2$.

[[theory/models_computation/L9570_negative_cycle_z_transfer/_index|The native negative-cycle reduction]]
proves, at author standing,

$$\text{positive shortcut boundedness}
\Longrightarrow \text{stopping at }(9,8,\{0,7\})
\Longrightarrow \text{no Z}_{9/8},$$

$$\text{positive shortcut boundedness}
\Longrightarrow \text{stopping at }(2187,2048,\{0,221\})
\Longrightarrow \text{no Z}_{2187/2048}.$$

The native encodings are $x=2g-5$ for $\{110,101\}$ and
$x=128g-17$ for $\{11110111000,11110110100\}$. The theorem also
equates existence of a Z-number at each base with existence of one ordinary
integer chain $qg'=pg+\epsilon$ whose every future weighted digit sum
is below $p/q$. This is an exact native subproblem, not a similarity claim.
No converse to boundedness, implication to the $3/2$ or $4/3$ problem,
or identification with the original seven-step binary exclusion is proved.

For the original binary macro, the general published stopping assertion
would imply its exclusion by specializing to $p=243,q=128,S=\{0,127\}$
and initial coset $106\pmod{115}$; [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/native_arithmetic|the entry dictionary]]
proves that conditional direction. It does not show the converse to the
general assertion. No general stopping theorem is assumed.

Each new grammar has exact rate $\log_2(p/q)/b$. Therefore the complete
SLOW$_C$/FAST$_{C'}$ consumer, $C<C'$, covers it: FAST must exclude it
when $C'\ge b/\log_2(p/q)$, and SLOW excludes it when
$C<b/\log_2(p/q)$. These inequalities cover every possible location of
the threshold. Both uniform suppliers remain open.

## The whole language does not satisfy the real band

The actual positive source $x=121$ follows $101,101$ to $155$.
Its normalized source is $g=63$ and its digits are $11$. But
$1+8/9>9/8$, so no continuation of this prefix satisfies the Z-tail
bound. This refutes identification of the whole formal native grammar
with the weighted sublanguage; it does not refute an unproved logical
converse between their nonexistence statements.

## Grouping does not transfer the zero/one construction to GE_bin

An affine embedding $x=Au+B$ of $qu'=pu+\epsilon$ into two native
same-profile words with offsets $c_0,c_1$ necessarily has

$$A=c_1-c_0,\qquad B=-c_0/(p-q). \tag{1}$$

For the original pair, $B=-251/115$ or $-287/115$ is nonintegral,
while $A$ is an integer. Thus even a restriction on the integer $u$
cannot give integer $x$. Multiplying the whole state by $115$ changes
the native odd offset; it does not repair the ordinary $3x+1$ identity.

For every nonempty $k$-block word of that pair with offset $B_w$,

$$\frac{251}{115}\le
\frac{B_w}{243^k-128^k}\le\frac{287}{115}. \tag{2}$$

Indeed the ratio is a weighted average of the single-block ratios, with
positive weights proportional to $243^{k-1-j}128^j$ and total
$(243^k-128^k)/115$. Both endpoints in (2) lie strictly between two
and three. Thus every grouped affine attempt (1) retains its nonintegral
constant. The proof is uniform in $k$; the evidence separately checks
all $510$ grouped words through $k=8$. Nonlinear or changing-profile
embeddings are not excluded by this argument.

For base $(3/2)^k$, a native word of that profile has exactly $k$ odd
inputs in $k$ steps and is uniquely $1^k$. There is no second word to
encode another correction. This explains the failure of the analogous
same-profile transfer for the original Mahler instance, without claiming
that every possible connection is impossible.

A power of a base ratio needs no new argument. Let $P/Q=(p/q)^j$ with
$j\ge2$ and $P<2Q$, and let positive integers satisfy
$Qg_{n+1}=Pg_n+e_n$ with $e_n\in\{0,1\}$, as the integer parts of a
Z$_{P/Q}$-number do after a finite shift. Put
$G_{jn+i}=p^iq^{\,j-1-i}g_n$ for $0\le i<j$. Then
$qG_{m+1}=pG_m+\epsilon_m$, with $\epsilon_m=e_n$ at $m=jn+j-1$ and
$\epsilon_m=0$ otherwise: a positive chain at the base $p/q$. So if no
positive integer chain $qg'=pg+\epsilon$ exists, there is no Z-number
at $(p/q)^j$ for any such $j$. At the two bases above these are
$(9/8)^j$ for $j\le5$ and $(2187/2048)^j$ for $j\le10$, and the step
uses nothing of the map. The remark is from a working note with no
second reader; the computation above was checked for this page.

Nor can one affine map carry a grouped system to the system itself. An
affine conjugacy keeps the slope of a map. When every block has the
same number $a\ge1$ of odd letters, a word of $n\ge2$ blocks has a
slope $3^{an}/2^s$, and by unique factorization that is not the slope
$3^a/2^b$ of a block. This holds for every pair of same-profile
words. It does not exclude a conjugacy that is affine on pieces with
different slopes. This remark too is from a working note with no
second reader.

## A genuine zero-run source bill, with its missing recurrence

If an actual positive stopped chain has $L$ consecutive zero digits at
time $n$, integrality gives $q^L\mid g_n$. Since
$g_n\le r^n(g_0+1/(p-q))$, this pays the original source:

$$q^L\le r^n\bigl(g_0+1/(p-q)\bigr). \tag{3}$$

A theorem forcing $L/n$ above $\log r/\log q$ along unbounded times
would contradict (3). The real Z-band alone does not force it. Write
$\beta=q/p$. If successive ones are at least $L$ positions apart, all
future fractional tails are bounded by

$$\frac1{p(1-\beta^L)}<\frac1q
\quad\text{when}\quad\beta^L<(p-q)/p.$$

Exact choices are $L=19$ at $9/8$ and $L=42$ at $2187/2048$.
Arbitrary concatenations of $10^{L-1}$ and $10^L$ consequently meet
every real-tail bound, have positive entropy, and include nonperiodic codes
with bounded zero runs. Each finite prefix has a positive native realizer
in its exact $q$-power source cylinder; the evidence checks all $64$
fixtures from five independent gap choices, up to $101$ and $216$ blocks.
Their original integers vary with the prefix. They give no infinite
integer counterexample and no compactness argument in the positive integers.

Thus the zero factor has a paid exponential floor but the required actual
recurrence is unpaid. A mechanical rotation theorem does not apply to an
arbitrary selector of these two gaps. The missing input is an arithmetic
restriction on that selector for one fixed integer, beyond the real band.

## A transfer from L528 to the base 3/2, and where it stops

*Report, not derived here. No second reader has read these arguments,
and the finite checks named below were not rerun.* This section
records one route from
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
to the nonexistence of Z-numbers at the base $3/2$, and three results
on it. None of them gives the implication.

Put $a=3/2$, $b=9/8$, and write $\|y\|$ for the distance from $y$ to
the nearest integer. For a real $\lambda>0$ call an integer $s\ge0$ a
**successful phase** of $\lambda$ when

$$\|\lambda a^s b^j\|\le\tfrac19\quad\text{for all sufficiently large }j.$$

[[theory/g2_divergence/L10303_guarded_map_small_window_equivalence/_index|By L10303 a real $\eta\ne0$ with $\|\eta b^j\|\le1/9$ for all large $j$ gives an infinite allowed run of the guarded map $h\mapsto\lceil9h/8\rceil$]],
[[theory/g2_divergence/L10300_native_block_ceiling_maps/_index|by L10300 such a run is a positive orbit with parity blocks $110$ and $101$]],
and
[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|by L10297 that orbit diverges with pd times of depth at most 3 beyond every time]].
So one successful phase of one positive real contradicts L528. The
route is to show that every Z-number has a successful phase. Since
$a^2=2b$, one has $\lambda a^sb^j=\lambda a^{s+2j}/2^j$: for a
Z-number the test reads the binary digits near position $j$ of the
integer part of $\lambda a^{s+2j}$.

**(a) With bounded waiting the first lemma is Mahler's conjecture.**
For every real $\lambda>0$ the phases that are not successful contain
arbitrarily long intervals of consecutive integers. So the statement
"there is $H$ such that every Z-number has a successful phase in
$[0,H]$" is equivalent to the nonexistence of Z-numbers: if $\lambda$
is a Z-number so is $\lambda a^t$ for every $t\ge0$, and the statement
would put a successful phase of $\lambda$ in every interval
$[t,t+H]$.

*Argument.* Suppose that every interval of $H+1$ consecutive integers
holds a successful phase of $\lambda$. For $r=2k+\epsilon$ with
$\epsilon\in\{0,1\}$ put $D_r=2^{k+1}a^{\epsilon}$, and let $F$ be the
set of the $y\in\mathbb R/\mathbb Z$ with $\|D_ry\|\le1/9$ for some
$0\le r\le H$. Each $D_r$ is a power of $2$ or $3$ times a power of
$2$, so $F$ is closed and does not contain $1/5$. Put
$x_j=\lambda b^j/2$ modulo $1$. For $u,v\ge0$ put $p=u+3v$ and choose
$r\le H$ with $2p+r$ successful. Then

$$D_r\,2^u9^v\,\lambda b^j/2=\lambda a^{2p+r}\,b^{\,j+v-p-k},$$

so every limit point of the $x_j$ lies in the set $K$ of the $x$ with
$2^u9^vx\in F$ for all $u,v\ge0$. $K$ is closed, it is not the whole
circle, and multiplication by $2$ and by $9$ map it into itself.
Furstenberg's theorem says that such a set is finite
([[../library/bourgain_lindenstrauss_michel_venkatesh_2009_effective_xaxb/_index|the held paper of Bourgain, Lindenstrauss, Michel and Venkatesh states it in its section 1.1; the corpus has not read a proof]]).
Its points are then rational. With $D$ a common denominator,
$\|D\lambda b^j/2\|\to0$. The nearest integers $z_j$ satisfy
$8z_{j+1}-9z_j\to0$, so $8z_{j+1}=9z_j$ from some $j$ on, and then
every power of $8$ divides one positive integer.

A finite example shows that long prefixes of the classical condition
do not help: $\lambda=237568=2^{12}\cdot58$ has $\lambda a^n$ an
integer for $n\le12$, and at $j=6$ the five distances
$\|\lambda a^sb^{\,6-\lfloor s/2\rfloor}\|$, $s=0,\dots,4$, are $52$,
$50$, $24$, $28$ and $48$ over $128$, all above $1/9$.

**(b) Successful phases are rare.** For every real $\lambda>0$, any
two successful phases differ by a multiple of $6$. Any $6\cdot9^n$
consecutive integers hold at most $3^n$ successful phases, for every
$n\ge0$. So no four successful phases are in arithmetic progression.

*Argument.* For a successful parameter $\eta$, after a finite shift,
write $\eta b^j=m_j+r_j$ with $m_j$ the nearest integer. Then
$8m_{j+1}-9m_j=9r_j-8r_{j+1}$ is $-1$, $0$ or $1$. With $e_j=1$ when
$r_j<0$ and $e_j=0$ otherwise, the integers $h_j=8m_j-e_j$ are the
chain $8h_{j+1}=9h_j+e_j$ of the first section, with $x=2h_j-5$, and

$$8\eta b^j-h_j=\tfrac19\sum_{i\ge0}e_{j+i}(8/9)^i\in(0,1).$$

The digits $e_j$ are not eventually periodic: a period $q$ from time
$J$ gives $8^{\ell q}\mid(9^q-8^q)h_J+C$ for every $\ell$, with
$C\ge0$, and the right side is a positive integer. Now take two
successful parameters with ratio $m/n$ in lowest terms, chains $h$,
$g$ and digits $e$, $f$. Then $c_j=ng_j-mh_j$ is an integer in
$(-n,m)$ and

$$8c_{j+1}=9c_j+nf_j-me_j.$$

If $0$, $n$, $-m$ and $n-m$ are distinct modulo $9$, the head of an
edge determines its labels and then its tail, so every value has at
most one edge into it. A walk in a finite graph of that kind ends on
a cycle, and the digits would be eventually periodic. Two phases at
distance $2k+\epsilon$ are two parameters of ratio $2^ka^{\epsilon}$,
after the earlier one is advanced by $k$ powers of $b$. For
$\epsilon=1$ the reduced ratio is $3/2$ or $3\cdot2^{k-1}$ and the
four residues are distinct. For $\epsilon=0$ they are distinct unless
$2^k\equiv\pm1\pmod9$, that is unless $3\mid k$. So the distance is a
multiple of $6$. For the count, a pair of successes at distance $6k$
needs $k$ in the set $B$ of (c), and no $k$ in $B$ has $v_3(k)$ odd.
So the successful phases, divided by $6$ after a shift, differ
pairwise by numbers of even $3$-adic valuation. Inside a class modulo
$9^j$, each of its three subclasses modulo $3\cdot9^j$ can then hold
successes from one class modulo $9^{j+1}$ only, which gives at most
$3^n$ classes modulo $9^n$. Four equally spaced successes would give
the differences $d$ and $3d$.

**(c) The carry graph.** For $k\ge1$ put $M=9^k$. The graph has the
vertices $0,\dots,M-1$, and an edge labelled $(e,f)\in\{0,1\}^2$ from
$c$ to $v$ exactly when

$$8v=9c+f-Me.$$

Two phases at distance $6k$ have ratio $8^k$, since
$a^{6k}=8^kb^{3k}$, and after $k$ further powers of $b$ the ratio is
$9^k$; the differences $c_j$ of (b) then walk in this graph. Let $B$
be the set of the $k$ for which some strongly connected component has
two labelled edges, inside it, that leave one vertex. A pair of
successful phases at distance $6k$ needs $k\in B$, because on a
component without such a vertex the labels of a walk are periodic.
The reports:

- $B$ has upper Banach density zero;
- no $k$ in $B$ has $v_3(k)$ odd or $v_2(k)\equiv2\pmod3$;
- computed twice, and not rerun: no $k\le15$ is in $B$.

The corpus has no proof that $B$ is empty. That statement would rule
out two successful phases of one real at every distance, and then
even a transfer with unbounded waiting would need the nonexistence of
Z-numbers.

*Argument for the two valuations.* Let $k\in B$. From the vertex with
two edges take two closed walks with different first edges, repeated
to a common length, and subtract their words of digits:
$E(X)=\sum\delta e_iX^i$ and $F(X)=\sum\delta f_iX^i$, with
coefficients in $\{-1,0,1\}$. The edge equation and the common ends
give $F(r)=9^kE(r)$ at $r=8/9$. At one vertex $e-f\equiv c\pmod8$, so
the two first edges are $(0,0)$ and $(1,1)$, and $E$ and $F$ have the
same constant term $\pm1$. A polynomial $P$ of degree $d$ with
coefficients in $\{-1,0,1\}$ has $v_3(P(r))=-2d$, so
$\deg E=\deg F+k$. Reversing each polynomial at its own degree gives
$F^*(t)=8^kE^*(t)$ at $t=9/8$, with $E^*(0),F^*(0)=\pm1$. In $F-E$
the first non-zero coefficient is $\pm1$ or $\pm2$, and its term at
$r$ has the least $2$-adic valuation, which is $0$ or $1$ modulo $3$;
that valuation is $v_2(9^k-1)=3+v_2(k)$. In $F^*-(-1)^kE^*$ the first
non-zero coefficient is prime to $3$, and its term at $t$ has an even
$3$-adic valuation; that valuation is $v_3(8^k-(-1)^k)=2+v_3(k)$.

*Argument for the density.* Let $K_3$ be the set of the $3$-adic
integers $\sum_{j\ge0}a_jt^j$ with $a_j\in\{-1,0,1\}$, and $R$ the
set of the quotients of two units of $K_3$. By the last identity,
$k\in B$ gives $8^k\in R$. The text shows that $R$ has Haar measure
zero, in two steps. First, for a $3$-adic unit $u$ the set
$D=K_3-uK_3$ is the union of the nine sets $a-ub+tD$ over pairs of
digits. If $D$ had positive measure, these nine pieces and their
$9^n$ successors would be disjoint up to null sets, one residue class
would be covered, and $\mathbb Z_3$ would be a finite union of
translates of $D$, disjoint up to null sets. The integral over $D$ of
a character of order $3^{2s}$ is not zero, so the sum of such a
character over the translations would vanish for every large $s$,
which the divisibility of a polynomial with coefficients $0$ and $1$
by $1+X^P+X^{2P}$ excludes. Second, splitting a quotient after $n$
digits shows that the proportion of the classes modulo $9^{2n}$ that
meet $R$ is at most the largest proportion of the classes modulo
$9^n$ that meet a set $K_3-uK_3$, and this tends to $0$ uniformly in
$u$. The powers of $8$ run once through their residues modulo $9^n$
in each period $2\cdot9^{n-1}$, so the proportion of the $k$ of a
long interval with $8^k\in R$ tends to $0$.

**What this does not give.** No implication between L528 and Mahler's
problem, in either direction. The first lemma of the route, with
bounded waiting, is the conjecture it was meant to prove. With
unbounded waiting it needs infinitely many successful phases of one
real, since every $\lambda a^t$ is again a Z-number; (b) and (c)
restrict them, and the corpus has no proof that a positive real can
have two successful phases or that it cannot. The ordinary positive
integer enters where a periodic chain is excluded: a periodic word of
digits has the rational start $h=-C/(9^q-8^q)$, and every binary word
has a $2$-adic start. A third result of the same text, a test on the
limiting digit sequences of one chain that leaves finitely many
successes, is not restated here.

## Source standing

The section on the transfer to the base $3/2$ is a report and is not
proved here. The elementary digit and native arguments of the other
sections are proved here. The source's
general Proposition 3.1 is not consumed, nor is any rational-base normality
conjecture. The source card records the limited reading scope. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/evidence/_index|exact checks]] establish finite dictionaries and witnesses;
they do not prove stopping or either Z-number nonexistence assertion.

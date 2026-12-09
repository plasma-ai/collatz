---
name: theory/g2_divergence/pole_excursions/L4603_finite_bank_reset_rigidity/_proof
title: "Finite-bank resets become exact identities above a height threshold \u2014 argument"
desc: "Exact proof, controls and limitations of L4603."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-12-09T08:21:53Z
---

# Finite-bank resets become exact identities above a height threshold — argument

***

We first prove the finite ordinary reciprocal estimate used in the argument.
For a nonrepeating positive orbit segment $x_0,\ldots,x_L$ and $k\ge1$,
consider the segment values at most $2^k$. A length-$k$ word with $a$ ones
satisfies, for $1\le x\le2^k$,

$$
T^k(x)<2\,3^a.                                      \tag{1}
$$

Indeed its homogeneous term is at most $3^a$. Dropping all even halvings
can only increase the sum of its positive injections; the latter is at most
$(3/2)^a-1<3^a$. There is one input residue modulo $2^k$ per parity word.
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
Thus the number of small input values having more than $3k/5$ ones is at most

$$
(5/2)^k(3/2)^{-3k/5}<2^{39k/40}.                    \tag{2}
$$

For the other small inputs, their $k$-step endpoints are distinct ordinary
integers below $2\,3^{3k/5}<2\,2^{39k/40}$, except for at most $k$
indices at the segment's end. The inequality $k\le2^{39k/40}$ follows
directly for $k\le3$ and from $k\le2^{k/2}$ for $k\ge4$. Therefore

$$
\#\{i:x_i\le2^k\}\le4\,2^{39k/40}.                \tag{3}
$$

The exact exponential certificates for (2) and the endpoint bound are
$5^{40}<2^{55}3^{24}$ and $3^{24}<2^{39}$.
Suppose every segment value is at least $M\ge1$, and put
$K=\lfloor\log_2 M\rfloor$. Summing shells
$[2^{K+j},2^{K+j+1})$ by (3) yields

$$
\sum_i\frac1{x_i}
\le\frac{4\,2^{39/40}\,2^{-K/40}}{1-2^{-1/40}}
\le\frac{8}{1-2^{-1/40}}M^{-1/40}
<512M^{-1/40}.                                     \tag{4}
$$

The final inequality follows from $2\,63^{40}>64^{40}$.
This proof uses distinct ordinary integers, the exact binary residue census
and their actual endpoints. It does not apply to a family of freely chosen
formal words. Applied to arbitrary initial segments of a divergent orbit,
it also proves reciprocal summability. This agrees with
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's ordinary reciprocal conclusion]].
The counting in (2)–(3) follows
[[../library/garcia_tal_1999_dossier/_index|Garcia–Tal (1999), Proposition 2, cited for method credit and comparison, not as a premise]]:
a census of the inputs whose words have many ones, in the manner of
Heppner's census, which Garcia–Tal state as their Proposition 1 (from
E. Heppner, Arch. Math. (Basel) 31 (1978) 317–320), followed by an
injection of the remaining small inputs into small $k$-step endpoints.
Estimate (3) and the middle bound of (4) are filed as
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's finite prefix reciprocal bound]].
(1)–(4) are a self-contained finite proof, so no external paper premise is
needed.

For the paired segments write $u_i=4x_i+1$, $v_i=4y_i+1$ and
$\Delta=O_Z-O_U$. Their actual step identities are

$$
u_{i+1}=\frac{3^{e_i}}2(u_i+1),\qquad
v_{i+1}=\frac{3^{f_i}}2(v_i+1).
$$

At an endpoint $y=ax+b$ the shifted relation is $v=au+c$, with
$c=4b+1-a$. Multiplying the exact step ratios gives

$$
a'+\frac{c'}{u_L}
=3^\Delta\left(a+\frac c{u_0}\right)
\prod_{i<L}\frac{1+1/v_i}{1+1/u_i}.                 \tag{5}
$$

For finitely many positive endpoint slopes, their ratios can approach a
power of three only within a finite range of exponents; outside that range
the normalized separation tends to one. Hence the minimum positive separation
$\sigma$ exists and is positive, with $\sigma\le1$.

If $a'\ne3^\Delta a$, take logarithms in (5). Use
$|\log r|\ge|r-1|/\max(r,1)$ for $r>0$ and
$|\log(1+s)|\le |s|/\min(1,1+s)$ for $s>-1$.
The logarithm is 1-Lipschitz on $1+[0,\infty)$. These facts give the exact
rational majorant

$$
\sigma\le
\frac{|c|}{\min(au_0,v_0)}+
\frac{|c'|}{\min(a'u_L,v_L)}+
\sum_{i<L}\left|\frac1{u_i}-\frac1{v_i}\right|.      \tag{6}
$$

The endpoint terms cannot be dropped, even for an unfinished excursion.
If $u_0,u_L\ge2\beta$, they are at most
$2\beta(1/u_0+1/u_L)\le\beta/M$ when every paired value is at least $M$.
Equation (4), $u_i>4x_i$ and $v_i>4y_i$ bound the last sum by
$256M^{-1/40}$. Consequently

$$
\sigma\le\beta/M+256M^{-1/40}.                      \tag{7}
$$

For $M\ge M_F$ the endpoint-height condition holds, and the right side of
(7) is less than $\sigma/2$. This is impossible. Therefore
$a'=3^\Delta a$. The two affine compositions $T_Z\phi$ and $\psi T_U$
now have equal leading coefficients, and their actual equality at $x_0$
forces equality of their constant terms. This is the full word identity.

At cofinal finite-bank relations a divergent input forces an unbounded output
subsequence by positivity of the finite slope list. An ordinary orbit with an
unbounded subsequence diverges and has no repetition. Both tails eventually
exceed $M_F$, so all sufficiently late paths between visits satisfy the result.
Their successive slope ratios are powers of three, proving the recurrent-class
assertion. Interior slopes, offsets, lengths and count excursions remain
unrestricted.

For the three maps in the statement, all slopes equal $17/32$; the nearest
distinct powers give $\sigma=2/3$, and the largest $|c|/a$ is $285/17$.
The displayed threshold follows immediately. The retained evidence also
checks (5) and (6) on eleven isolated ordinary resets; these finite resets
illustrate the charged transitions, not a divergent realization.

For comparison, summability implies that
$x_t/(3^{O_t}/2^t)=n\prod_{i<t,\ e_i=1}(1+1/(3x_i))$
has a finite positive limit along a divergent ordinary orbit, and its
homogeneous multiplier tends to infinity. A critical formal count tape need
not have this completion; ordinary integrality is the decisive extra input.

The compression in (2) uses a threshold between $1/2$ and $\log_3 2$.
There is no such threshold for multiplier five. A corresponding argument on
nonrepeating $3x-1$ segments would not exclude that map's repeating cycles.
This is a reset-rigidity result, not a source supplier or cousin exclusion.

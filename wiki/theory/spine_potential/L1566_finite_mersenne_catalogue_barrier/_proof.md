---
name: theory/spine_potential/L1566_finite_mersenne_catalogue_barrier/_proof
desc: A finite-cylinder argument at a negative parameter, with every shifted-Mersenne exponent handled by parity counts or explicit rational trajectories.
tags: []
sources: []
created: 2026-10-28T06:40:00Z
updated: 2026-10-28T06:40:00Z
---

# theory/spine_potential/L1566_finite_mersenne_catalogue_barrier/_proof

***

For a fixed word \(w\), let \(\ell(w)\) be its length and \(o(w)\)
its number of odd letters. Its affine map has slope
\(3^{o(w)}/2^{\ell(w)}\). Two fixed affine expressions in
\(P=9^r\) either agree identically or agree at at most one value of
\(P\). Hence finitely many nonidentity entries cover at most finitely
many exponents and can be discarded from an alleged cofinal cover.

For an identity between words \(u,v\) acting at \(P-5,3^kP-1\),
unique factorization applied to their slopes gives

\[
 \ell(u)=\ell(v)=t,\qquad o(u)=k+o(v).                \tag{1}
\]

We show that no such identity is literal at

\[
                            P_0=-39.                 \tag{2}
\]

Rationals with odd denominator have a well-defined parity. The
shortcut formula acts on them by the numerator's parity in reduced
form. This agrees with the map on 2-adic integers and makes (2)
legitimate even for negative \(k\).

## The negative control excludes every integer shift

The original row at (2) is \(-44\), with orbit

\[
 -44,-22,-11,-16,-8,-4,-2,-1,-1,\ldots.               \tag{3}
\]

Write \(E_o(t),E_d(t)\) for the numbers of even steps of the original
and donor by time \(t\). From (1), a symbolic merger requires

\[
                         E_d(t)=E_o(t)+k.             \tag{4}
\]

The original has at most six even steps for all time and at most one
odd step before time seven. If \(k<-6\), (4) is impossible.

Suppose \(k\ge2\). Before time seven, (1) is impossible because the
original has at most one odd step. At or after time seven the common
value would have to be \(-1\), and (4) requires exactly \(k+6\)
donor even steps. The negative integer donor starts at
\(-39\,3^k-1\). Its absolute value follows the shortcut \(3x-1\)
map. Odd steps never decrease a positive integer, and even steps
halve it. Reaching 1 with \(E\) even steps therefore requires the
initial value to be at most \(2^E\). But

\[
                       39\,3^k+1>2^{k+6}\quad(k\ge2), \tag{5}
\]

since at \(k=2\) the two sides are 352 and 256, and increasing \(k\)
preserves the strict inequality. This excludes every \(k\ge2\).

Only \(-6\le k\le1\) remain. Here are their donor trajectories,
stopped as soon as the even count exceeds \(k+6\), or displayed
through entry into a disjoint periodic orbit. Each arrow is one
shortcut step.

| \(k\) | Initial trajectory | Reason |
| --- | --- | --- |
| \(-6\) | \(-256/243\to-128/243\) | One even step exceeds zero. |
| \(-5\) | \(-94/81\to-47/81\to-10/27\to-5/27\) | Two even steps exceed one. |
| \(-4\) | \(-40/27\to-20/27\to-10/27\to-5/27\) | Three even steps exceed two. |
| \(-3\) | \(-22/9\to-11/9\to-4/3\to-2/3\to-1/3\to0\to0\) | Four even steps exceed three. |
| \(-2\) | \(-16/3\to-8/3\to-4/3\to-2/3\to-1/3\to0\to0\) | Five even steps exceed four. |
| \(-1\) | \(-14\to-7\to-10\to-5\to-7\) | No value meets \(3\). |
| \(0\) | \(-40\to-20\to-10\to-5\to-7\to-10\) | No value meets \(3\). |
| \(1\) | \(-118\to-59\to-88\to-44\to-22\to-11\to-16\to-8\to-4\to-2\to-1\) | No same-time equality through time nine; at time ten there are eight even steps, exceeding seven. |

For the first five rows, no value before the even-count cutoff equals
the original value at the same time. Once that cutoff is exceeded,
(4) is impossible forever. The periodic rows \(-1,0\) stay in
\(\{-7,-10,-5\}\), disjoint from (3). This completes the exclusion
of every integer \(k\).

## Why the negative obstruction leaves positive exponents uncovered

A fixed finite word is literal on a closed and open residue cylinder
in \(\mathbb Z_2\). The same is true after either affine substitution
\(P-5\) or \(3^kP-1\), since multiplication by any integral power of
3 is a 2-adic unit. Therefore the parameter domain of each fixed
identity entry is closed. A finite union of these domains is closed.

The positive odd exponent powers \(9^r\), even after discarding
finitely many \(r\), are dense in \(9+16\mathbb Z_2\). Indeed
\(v_2(9^{2^j}-1)=j+3\), proved by repeated squaring, shows that 9
generates all residues \(1\pmod8\); odd exponents are exactly the
residues \(9\pmod{16}\). Each finite admissible exponent residue
has arbitrarily large positive representatives.

Since \(-39\equiv9\pmod{16}\), a closed finite union covering
all sufficiently large odd exponent powers would contain \(-39\).
The preceding section excludes it from every identity entry. The
finitely many nonidentity exceptions cannot change this contradiction.

Equivalently, for each finite catalogue there is a dyadic neighborhood
of \(-39\) disjoint from its identity domains. Arbitrarily large
ordinary positive exponents land in that neighborhood and avoid the
finite set of nonidentity exceptions. The resulting source changes
with the catalogue; no infinite negative-shadow orbit of one positive
integer is constructed.

## Fixed odd cores do not repair a finite catalogue

If an entry instead uses \(q3^kP-1\) for fixed odd \(q>0\), equality
of slopes requires

\[
 \frac{3^{o(u)}}{2^{\ell(u)}}
       =\frac{q3^{k+o(v)}}{2^{\ell(v)}}.
\]

Unique factorization forces equal lengths and \(q=3^b\) for some
integer \(b\ge0\). Its donor row is then \(3^{k+b}P-1\), already
excluded at \(-39\). Every other fixed odd core yields only
nonidentity entries and hence at most one covered exponent per
entry. The same closed-cylinder argument proves the added assertion.

## Scope and controls

The obstruction uses the exact plus-three rows and parity counts, not
a density heuristic. Negative rational inputs certify finite parameter
cylinders only. This is a failure of one covering method, so its use
of negative periodic templates asserts no convergence or divergence
for either the \(3x-1\) or \(5x+1\) control map.

The result leaves open variable suffixes at unbounded clocks,
unbounded catalogues, and paid donors with a source-dependent odd part. It
does not refute any of their infinite-source suppliers.

---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/demand_set
title: The corrected demand-set theorem for DE_sel: HR, WR, CP exactly
desc: |
  Candidate proof awaiting adversarial audit (tier 0). The full
  selector-availability question has an exact three-clause demand set:
  HR (a dyadically normalized continuant condition -- NOT an
  arithmetic-average condition: the exact periodic word (2,2,1,2,1,2,1)
  averages 11/7 > 3/2 and still fails (G)), WR (active depths renew
  before their exact (W) windows expire), and CP (a surviving depth is
  cross-conductor coprime, decidable from the small determinant
  d = |p_r q_j - p_j q_r| via H_d = gcd(2^d-1, 3^d-1) without ever
  constructing a conductor). Together: DE_sel(J) iff the conjunction at
  every Cond_3-failing level (an iff with no O(1)); the finite engine
  certifies all three clauses at every 8 <= j <= 117 (110 levels, max
  chosen determinant 667). The reconciliation with the 2-bar wall is
  exact: an all-2 tail self-repairs (G) forever and dies through (W)
  expiration. Checker: evidence/depth_free/demand_set_check.py.
tags: []
sources: []
created: 2026-07-30T21:05:00Z
updated: 2026-07-30T21:15:53Z
---

# The corrected demand-set theorem for DE_sel: HR, WR, CP exactly

(Retitled at 2.15 per the pool7 lot-4 verdict: theorem (D) assigns the
three-clause conjunction to DE_sel — full selector availability — and
DE_b is obtained by dropping CP; the original title's "DE(b)" contradicted
the page's own §"The exact demand-set theorem".)

**Ladder label:** candidate proof awaiting adversarial audit.  This is
author-work at tier 0.  The finite range is a candidate computer-assisted
proof, not an independently verified tier.

## Result

The full selector-availability question has an exact three-clause demand set:

1. a dyadically normalized continuant condition, not an arithmetic-average
   condition, is the exact `1`-heavy-run clause;
2. the active depths that survive that clause must renew before their exact
   (W) windows expire; and
3. at least one surviving depth must be cross-conductor coprime.

This gives an if-and-only-if with no asymptotic constants hidden in `O(1)`.
The proposed replacement of clause 1 by “the run average is at least `3/2`”
is false, even as an asymptotic criterion; the exact witness: the periodic
word `(2,2,1,2,1,2,1)` has run average `11/7 > 3/2` and still fails (G) —
the correction is exactly HR's dyadically normalized continuant condition.
(The 2.15 repair inlines this witness; the page originally cited a
companion file `average_failure_and_correction.md` that was never
committed — the pool7 lot-4 verdict's dangling-citation finding.)

The exact computation in `demand_set_check.py` additionally certifies all
three clauses, including actual cross-conductor coprimality, at every
`8 <= j <= 117` (110 levels, hence at all 68 Cond_3-failing levels there).
The earlier finite certificate checked only (W)/(G); the determinant-modulus
leg below supplies the missing coprimality decision without constructing an
enormous conductor.

## Definitions

Let

\[
 \alpha=\log_2 3=[a_0;a_1,a_2,\ldots],
 \qquad \frac{p_i}{q_i}=[a_0;\ldots,a_i],
 \qquad D_i=2^{p_i}-3^{q_i}.
\]

For \(j\ge8\) and \(3\le r\le j-2\), put

\[
\begin{aligned}
 N_r&=p_{r+1}-3p_r-21,\\
 W(r,j)&:\Longleftrightarrow
 N_r\ge0\quad\hbox{and}\quad
 2^{N_r}q_{r+1}^4>
 \bigl(q_j(q_j+q_{j+1})9^{j-r-2}\bigr)^4,\\
 G(r,j)&:\Longleftrightarrow q_j>2^{j-r+1},\\
 C(r,j)&:\Longleftrightarrow \gcd(D_r,D_j)=1.
\end{aligned}
\]

These are exactly (W), (G), and conductor coprimality from the conditional
selector statement.  Define nested sets

\[
\begin{aligned}
 {\cal A}_j&=\{r:3\le r\le j-2,\ N_r\ge0\},\\
 {\cal G}_j&=\{r\in{\cal A}_j:G(r,j)\},\\
 {\cal W}_j&=\{r\in{\cal G}_j:W(r,j)\},\\
 {\cal C}_j&=\{r\in{\cal W}_j:C(r,j)\}.
\end{aligned}
\]

Let \({\cal U}_J\) be the Cond\(_3\)-failing levels \(j\ge J\).  To avoid a
nomenclature ambiguity already present in the working pages, write

\[
\begin{aligned}
 DE_b(J)&:\Longleftrightarrow
  (\forall j\in{\cal U}_J)\ {\cal W}_j\ne\varnothing
  &&\text{(the size/depth question)},\\
 DE_{\rm sel}(J)&:\Longleftrightarrow
  (\forall j\in{\cal U}_J)\ {\cal C}_j\ne\varnothing
  &&\text{(full selector availability)}.
\end{aligned}
\]

The 2.10 plan asks for the latter by explicitly naming coprimality.

## The exact demand-set theorem

For a level \(j\), use the following ordered clauses.

- **HR(j), exact heavy-run clause.** \({\cal A}_j\ne\varnothing\), and if
  \(r_j=\max{\cal A}_j\), then \(G(r_j,j)\).
- **WR(j), window-renewal companion.** If HR(j) holds, then
  \({\cal W}_j\ne\varnothing\).
- **CP(j), coprime-alignment companion.** If \({\cal W}_j\ne\varnothing\),
  then \({\cal C}_j\ne\varnothing\).

Name their joint continued-fraction demand
\[
 {\mathfrak D}(J):\Longleftrightarrow
 \bigl(\forall j\in{\cal U}_J\bigr)
 \bigl(HR(j)\wedge WR(j)\wedge CP(j)\bigr).
\]
Then, for every \(J\ge8\),

\[
 DE_{\rm sel}(J)
 \quad\Longleftrightarrow\quad
 {\mathfrak D}(J).                               \tag{D}
\]

Likewise \(DE_b(J)\) is obtained by dropping CP.  The ordering is a
convention, not a theorem: it assigns each failed level a unique FIRST
obstruction—heavy-run, window, or coprimality—instead of calling three
unrelated nonempty sets “companions.”  (D) itself is the bookkeeping
frame; the substance is HR's exact recurrence form, the all-1 Fibonacci
ceiling with its exact constant, WR's expiration inequalities (7)–(8),
and identity (9).

### Proof of (D)

For fixed \(j\), \(G(r,j)\) is monotone in \(r\): its left side is fixed and
\(2^{j-r+1}\) strictly decreases as \(r\) increases.  Hence
\({\cal G}_j\ne\varnothing\) if and only if \({\cal A}_j\ne\varnothing\) and
its greatest element \(r_j\) satisfies \(G(r_j,j)\).  This is HR(j).

Under HR(j), WR(j) says exactly that a \(G\)-surviving active depth also
satisfies (W), so \({\cal W}_j\ne\varnothing\).  Under WR(j), CP(j) says
exactly that one such common witness also satisfies conductor coprimality,
so \({\cal C}_j\ne\varnothing\).  Thus the three clauses hold at \(j\) if
and only if \({\cal C}_j\ne\varnothing\).  Quantifying over
\({\cal U}_J\) proves (D). \(\square\)

This elementary equivalence is useful rather than tautological because the
three sets admit the structural descriptions proved next.

The finite certificate below verifies the left-hand side at every level
\(8\le j\le117\), not only at the Cond\(_3\)-failing ones.  Consequently the
exact post-certificate obligation is
\[
 DE_{\rm sel}(8)\quad\Longleftrightarrow\quad
 {\mathfrak D}(118),
\]
where the displayed equivalence consumes that finite certificate.  This is
the promised separation between decided finite content and the asymptotic
demand.

## Clause HR: exact dyadic continuant, and the `3.27` constant

The activation identity is

\[
 N_r=(a_{r+1}-3)p_r+p_{r-1}-21.                 \tag{1}
\]

Thus \(a_{r+1}\le2\) always makes \(r\) inactive.  A digit \(3\) activates
exactly when \(p_{r-1}\ge21\); beyond this finite boundary,
activation is equivalent to \(a_{r+1}\ge3\).

Assume \({\cal A}_j\ne\varnothing\), put \(r=r_j\), \(h=r+1\), and
\(t=j-h\).  For the terminal word \(v=(a_{h+1},\ldots,a_j)\), let

\[
 M(a)=\begin{pmatrix}a&1\\1&0\end{pmatrix}.
\]

Then

\[
 \binom{q_j}{q_{j-1}}
 =M(a_j)\cdots M(a_{h+1})\binom{q_h}{q_{h-1}},
\]

and HR(j) is exactly

\[
 \frac{q_j}{2^t}>4.                              \tag{2}
\]

Equivalently, with \(u_s=q_{h+s}/2^s\),

\[
 u_s=\frac{a_{h+s}}2u_{s-1}+\frac14u_{s-2},
 \qquad u_0=q_h,\quad u_{-1}=2q_{h-1},           \tag{3}
\]

and HR(j) is \(u_t>4\).  Equation (3) is the corrected exact definition of
the `1`-heavy debt.  Since \(q_{n-2}<q_{n-1}\), a digit \(1\) strictly
decreases \(u_s\), while a digit \(2\) strictly increases it.  This is the
precise sense in which `2` self-repairs the (G) side.

For an all-\(1\) terminal word,

\[
 q_{h+t}=F_{t+1}q_h+F_tq_{h-1},                 \tag{4}
\]

so the exact all-\(1\) ceiling is the greatest \(t\) satisfying

\[
 F_{t+1}q_h+F_tq_{h-1}>2^{t+2}.                 \tag{5}
\]

Because the continuant is coefficientwise increasing in its digits, (5) is
also an exact universal sufficient condition for every word in
\(\{1,2\}^t\).  As the incoming scale tends to infinity (uniformly for
\(0<q_{h-1}/q_h<1\)), solving (5) for \(t\) gives
\[
 t=\frac{\log_2 q_h}{\log_2(2/\varphi)}+O(1).
\]
Thus its asymptotic coefficient of \(\log_2q_h\) is

\[
 c_\varphi=\frac1{\log_2(2/\varphi)}
 \quad
 (\varphi=(1+\sqrt5)/2),                         \tag{6}
\]

not a load-bearing decimal (`3.270559...` merely displays it).  Formula
(5), not the decimal, is the exact constant used by the theorem.

For an all-\(2\) tail, \(q_{n}>2q_{n-1}\) at every step.  Hence
\(q_{h+t}>2^tq_h\), so once \(q_h>4\), HR holds forever.  This proves the
claimed self-repair on (G), but says nothing about (W).

## Clause WR: exact expiration and a re-derived sufficient bound

For a fixed active depth \(r\), the left side of (W) is fixed while

\[
 q_j(q_j+q_{j+1})9^{j-r-2}
\]

strictly increases with \(j\).  Therefore every active depth has a unique
finite expiration: once it fails (W), it fails (W) at every later level.
WR is consequently an interval-cover condition: new active depths must
arrive before all \(G\)-surviving old intervals expire.

For comparison with the 2.9 renewal statement, here is an in-seat
re-derivation with exact constants.  Assume
\(a_{r+2},\ldots,a_j\le2\), put \(m=j-r\),
\(\ell=\operatorname{bitlength}(q_{r+1})\), and use L328's live
denominator interface

\[
 q_{n+1}<360q_n^{133/10}.
\]

The low run gives

\[
 \log_2q_j<\log_2q_{r+1}+\frac85(m-1).
\]

One, and only one, use of L328 gives

\[
 \log_2q_{j+1}
 <9+\frac{133}{10}\log_2q_j.
\]

Using \(q_j+q_{j+1}<2q_{j+1}\) and \(\log_2 9<4\), one obtains

\[
\log_2\!\left(
\frac{q_j(q_j+q_{j+1})9^{m-2}}{q_{r+1}}
\right)
<
\frac{133}{10}\ell+\frac{572}{25}(m-1)+4m+2.    \tag{7}
\]

Thus the exact rational sufficient condition

\[
 N_r>
 4\left(
\frac{133}{10}\ell+\frac{572}{25}(m-1)+4m+2
\right)                                         \tag{8}
\]

implies (W).  No approximate coefficient is load-bearing in (7)–(8).
The raw integer predicate defining \(W(r,j)\), rather than (8), is used in
the if-and-only-if theorem and finite engine.

The reconciliation with the \(2\)-bar wall is now exact.  On an eventual
all-\(2\) tail there are no new active depths by (1).  The last old depth
can satisfy HR forever by all-\(2\) self-repair, but every one of the
finitely many old (W) intervals expires.  Hence the beta tail dies through
WR, not HR.  (The kill level itself, j*(10) = 950 for beta_10, is 2.9's,
proved in `selector_l328_obstruction.md`; what is new here is the clause
attribution — (W) expiration with (G) still alive.)

## Clause CP: exact conductor decision from a small determinant

Put

\[
 d_{r,j}=|p_rq_j-p_jq_r|,
 \qquad
 H_d=\gcd(2^d-1,3^d-1).
\]

Then

\[
 \gcd(D_r,D_j)
 =
 \gcd\bigl(H_d,\ D_r\bmod H_d,\ D_j\bmod H_d\bigr).       \tag{9}
\]

Here \(d_{r,j}>0\), since two distinct convergents are unequal.  If a
prime power divides both \(D_r\) and \(D_j\), it is coprime to \(6\);
cross-powering
the two congruences \(2^{p_i}\equiv3^{q_i}\) shows that it divides both
\(2^d-1\) and \(3^d-1\), hence \(H_d\).  The reverse containment in the
three-way gcd is immediate.  This proves (9), including prime powers.

Equation (9) is computationally decisive when \(r\) is near \(j\): it
requires only \(2^d,3^d\) and modular exponentiation with the huge
\(p_i,q_i\), never the impossible integers \(2^{p_i}\) or \(3^{q_i}\).
It is also stronger than merely testing whether \(H_d=1\): for example,
at \((r,j)=(8,13)\), \(d=12\) and \(H_d=455\), but neither conductor is
divisible by any common factor of 455, so their actual gcd is 1.

## Finite certificate, exact scope

`demand_set_check.py` certifies 120 CF digits from rational bounds for
\(\ln2=2\operatorname{atanh}(1/3)\) and
\(\ln3=\ln2+2\operatorname{atanh}(1/5)\), with explicit positive-series
tail bounds.  It then exhausts every \(3\le r\le j-2\) for (W)/(G) and
searches until it has an exact conductor-coprime witness at each level.

The executed result is:

- every one of the 110 levels \(8\le j\le117\) has a common
  (W)/(G)/coprime depth;
- in particular, all 68 Cond\(_3\)-failing levels do;
- every (W) and Cond\(_3\) comparison is decided in both directions, with
  zero undecided brackets;
- the largest determinant used by a chosen coprimality certificate is 667;
- direct construction of the conductors at \(8\le j\le13\) independently
  gives gcd 1 at every chosen pair; and
- the minimum exact last-activation (G) ratio on the range is
  \(665/8\), at \((r,j)=(6,8)\).

Re-run:

```sh
python3 evidence/depth_free/demand_set_check.py /tmp/demand_set_recheck.json
```

The checked output is `evidence/depth_free/demand_set_output.json`; the
independent second implementation is `evidence/depth_free/independent_audit.py`
(run it with the output json's path and a scratch output path).

## Sign-site and scope

HR, WR, and CP are hypothesis feeders and are sign-neutral by role.  The
\(+1\) enters only after they select a usable depth, through the
Böhm--Sontacchi equation \(D_jx=\rho(w')\); L372's carried pinch targets the
divisibility site \(D_j\nmid\rho(w')\).  Negating the affine constant negates
\(\rho\), so bare divisibility is unchanged, but the sign of the quotient
that could represent a positive orbit is not.  The exact transfer is
therefore “CF demand \(\to\) selector available \(\to\)
\(D_j\nmid\rho\),” with no sign inference made in the CF arithmetic.

This draft does not independently re-prove the tier-0 selector theorem, so it
does not claim an area-3 exclusion by itself.  It proves the exact availability
demand and a finite full-availability certificate.  The asymptotic clauses for
the actual CF of \(\log_2 3\) remain open.

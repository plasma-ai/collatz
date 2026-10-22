---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/rank_failures
desc: Exact ascending return witnesses, independent reset depths and the obstruction to finite polynomial-coordinate exit ranks.
tags: []
sources: []
created: 2026-10-21T04:42:46Z
updated: 2026-10-21T04:42:46Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/rank_failures

## The rank and the first genuine same-type return

For a nonzero integer coordinate let

$$
R_\sigma(x)=\frac{|N_\sigma(x)|}{3^{\nu_3(N_\sigma(x))}}.
$$

This positive integer divides by $2^{k+e}$ during every repetition of
$\sigma=(k,e)$. Removing the power of 3 retains more information than
binary precision alone. It nevertheless fails across a genuine return to
the expanding type $A=(2,1)$, whose coordinate is $N_A(x)=x+5$.

The exact raw-run entrances are

$$
187387\ \xrightarrow{A}\ 210811\ \xrightarrow{A}\ 237163
\ \xrightarrow{A}\ 266809\ \xrightarrow{(1,1)}\ 200107.
$$

The complete shortcut segment is

```text
187387, 281081, 421622, 210811, 316217, 474326,
237163, 355745, 533618, 266809, 400214, 200107.
```

All positive-time values exceed the initial value, every climb is at most
two, and both endpoints have actual type $A$. Yet

$$
R_A(187387)=62464<66704=R_A(200107).
$$

There is also an equal-valuation return with the same word $(110)^3 10$:

```text
19553275, 29329913, 43994870, 21997435, 32996153, 49494230,
24747115, 37120673, 55681010, 27840505, 41760758, 20880379.
```

At both endpoints $(\nu_2(x+5),\nu_3(x+5))=(10,1)$ and the maximal
number of consecutive $A$ runs is three. The height and the reduced
quotient both increase. Thus arbitrary changes to the weights on these
two valuations cannot make a magnitude-increasing rank decrease on every
such return.

**Post-mortem.** Same-type depletion is exact, but a switch can exchange
valuation and quotient size in either direction. The rank fails on actual
positive integers, not just on formal words. A repair must do more than
rebalance its two valuation weights or retain a fixed precision of the
odd quotient.

## The inherited tests and the all-length reset

The raw-run segment

$$
7163\to8059\to9067\to10201\to7651
$$

has the same word $(110)^3 10$, stays above its initial value, and ends
with climb length two. Its final exact type is $(2,6)$, however, so it
alone is not a return to $A$. It refutes first-reset descent, while the
two preceding witnesses address a rank evaluated at the same type.

For every $r\geq1$ and positive odd $u$, the start $8^r u-5$ follows
the prefix $(110)^r$. Its block endpoints are

$$
9^j8^{r-j}u-5,\qquad0\leq j\leq r.
$$

All positive-time values through that prefix exceed the start, and the
climbs are at most two. The last endpoint is even, so the claim is about
the displayed prefix, not $r$ complete exact raw runs. This proves that
a descent horizon depending only on the climb cap cannot work.

For an exact odd return, take $r\geq3$, $B\geq4$, and positive odd $u$
such that $\nu_2(9^r u+1)=B+1$. There is one such odd class modulo
$2^{B+2}$. Then

$$
n=2^{3r+1}u-5,\qquad
n'=\frac{3\cdot9^r u-7}{2}                         \tag{1}
$$

are joined by the actual word $(110)^r10$. The first $r$ raw runs are
exactly $A$, followed by exactly one $(1,1)$ run; every intervening value
exceeds $n$. Moreover

$$
\nu_2(n+5)=3r+1,\qquad \nu_2(n'+5)=B,\qquad
n'-n=\frac{(3\cdot9^r-2^{3r+2})u+3}{2}>0.          \tag{2}
$$

The endpoint has type $A$ because $B\geq4$. The weaker condition $B=3$
still gives climb two but need not give type $A$; this is the distinction
in the 7163 witness. Choosing $u$ outside the zero class modulo 3 gives
initial ternary depth zero and final ternary depth one. Such a choice is
always available in the indicated binary progression.

**Post-mortem.** The next binary depth is unbounded independently of the
old repetition count. A height-dependent horizon is not refuted, since
the starting integer grows with the requested depth. The full quotient
in (1), rather than a bound on the old depth alone, is the surviving input.

## A uniform obstruction to nonnegative monomial repairs

Write $x+5=2^v3^t h$ with $(h,6)=1$ at positive $A$ entrances. For fixed
$\alpha,\beta,\gamma\geq0$, not all zero, consider
$2^{\alpha v}3^{\beta t}h^\gamma$, with any fixed positive weight for
type $A$. No such function is nonincreasing on all the returns (1).

Choose $u$ prime to 3. The ratio of final to initial values is

$$
2^{\alpha(B-3r-1)}3^\beta
\left(\frac{9^r u+1}{2^{B+1}u}\right)^\gamma.       \tag{3}
$$

If $\alpha>\gamma$, fix $r=3$ and let $B$ grow; the remaining factor
$(9^r u+1)/u$ stays between $9^r$ and $9^r+1$, so (3) grows without
bound. If $\gamma>0$ and $\alpha\leq\gamma$, choose $u=7$ and
$r\equiv5\pmod8$. Since 9 has order 8 modulo 64,
$9^r7+1\equiv32\pmod{64}$ and $B=4$ exactly. The exponential rate in
(3) is $\gamma\log_2 9-3\alpha>0$. Finally, if $\gamma=0$, the first
case covers $\alpha>0$; otherwise $\beta>0$ and the ratio is $3^\beta$.
These are all-length algebraic families, not a finite fitted exponent test.

The broader
[[theory/g0_cycles/L866_finite_coordinate_return_loops/_index|L866 construction]]
allows any fixed finite polynomial catalogue, freezes both valuations and
arbitrary fixed quotient residues, and increases every nonconstant
magnitude. Its scope concerns fixed finite data and magnitude-monotone
ranks. It does not exclude every well-founded function of the full integers.

## A fixed whole-word repair also fails

Let $W=(110)^3 10$ and $V=(110)^4 10$. Their affine triples $(p,q,c)$ are

$$
(2187,2048,3767),\qquad(19683,16384,41071),
$$

so $N_W(x)=139x+3767$. The following positive integers are joined by
the actual word $WV$, and the initial point also realizes $(WV)^2$:

$$
x=81020403577900391419,\qquad y=103940448407092091899.
$$

Every intervening value exceeds $x$ and all climbs are at most two.
Both $N_W(x)$ and $N_W(y)$ have binary depth 21 and ternary depth 8;
thus both entrances admit exactly one complete copy of $W$. Nevertheless

$$
\operatorname{free}_3(N_W(x))=1716481648731619328
<2202061016397774848=\operatorname{free}_3(N_W(y)).
$$

The constants and starting integer are sufficient exact inputs to recover
the full literal orbit; the L866 evidence does so. This failure includes
every offset within $W$, so it is not repaired by remembering those
offsets while keeping the word fixed.

**Post-mortem and remaining construction.** Enlarging the coordinate to the
actual word $WV$ does restore decrease on this particular return: its
affine triple is $(43046721,33554432,158259269)$, and its 3-free
coordinate divides by $2^{25}$. L866 shows why no fixed finite list of
such enlargements suffices for the stated monotone rank architecture.
The remaining candidate is adaptive and uses unbounded word information;
its well-foundedness and zero-coordinate obligations are specified in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/cyclic_returns|the cyclic and adaptive account]].

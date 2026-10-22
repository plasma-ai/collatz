---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/radix_normalization
desc: Finite rational-base words retain exact Collatz paths without an integer-language filter on cycles; digit counts and unbanked suffix credits fail, leaving an explicit carry-birth obligation.
tags: []
sources: []
created: 2026-10-21T12:47:08Z
updated: 2026-10-21T12:47:08Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/radix_normalization

***

The full target is either the uniform bounded-climb descent theorem or
a cycle-specific replacement excluding a positive cycle above two.
This construction retains whole words and exact halving carries across
switches. It supplies an exact representation and a paid elimination
of fractional paths. Its integer termination and cycle-exclusion steps
are open. All new arguments here are author-recorded by Plasma AI.

## A legal finite-word interface

For $w=d_{L-1}\cdots d_0$ over $\{0,1,2\}$ without leading zeros,
put $[w]=\sum_i(d_i/2)(3/2)^i$. Appending one, A, gives
$[w1]=(3[w]+1)/2$. Halving, H, is a partial operation computed by
the padded three-carry table in
[[theory/g0_cycles/L869_finite_radix_path_reduction/_proof|L869's proof]].
It accepts only terminal carry zero and trims leading output zeros.
The halving arithmetic is already present in
[[theory/spine_potential/L606_halving_realizer_correctness/_index|L606]],
author tier 0; it is not a new transducer claim. L869 derives the needed
arithmetic directly and proves the following additional reduction.

For a noninteger word value, let $s=-\nu_2([w])$ and $R=L-s$.
Then $R\geq0$, A preserves it, and H lowers it by at least one.
With at most $M$ consecutive A edges, such a path has at most
$(M+1)R+M$ edges. Thus an infinite bounded-climb path in this
unrestricted finite-word graph automatically has integer values and
correct Collatz parity. So does every directed cycle. Conversely every
positive integer Collatz path is represented. These are
[[theory/g0_cycles/L869_finite_radix_path_reduction/_index|L869]],
author tier 0, not a termination theorem for the integer states.

The vertex condition $[w]\geq3$ is a regular language. Every word of
length at least six has value at least
$\tfrac12(3/2)^5=243/64>3$; only finitely many shorter words need
to be removed. Appending uses a fixed digit, and halving a fixed finite
carry rule. A bounded climb adds a finite counter. No nonregular
canonical-integer language is needed as an external restriction.

There are two distinct remaining statements:

1. Acyclicity of this graph on $[w]\geq3$ is equivalent to L526.
   Every graph cycle is an actual integer cycle, and every nontrivial
   positive integer cycle lies above two. The known $2\to21\to2$
   represents the excluded trivial cycle.
2. Termination on $[w]\geq3$ for every finite climb cap is equivalent
   to the full bounded-climb descent target. L869 removes noninteger
   infinite paths. The target, iterated at strictly lower odd starts,
   makes every bounded-climb actual trajectory fall below three.
   Conversely termination below three implies descent below any
   original odd start at least three.

These equivalences expose the remaining strength of the problem; they
are not a weaker surrogate theorem. Finite-state operations on unbounded
words do not imply a finite state space. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/quotient_returns|failed
fixed-radix transfers]] remain failed: a periodic sequence of whole-word
rewrites is not an eventually periodic outward path in the rational-base
tree. No Akiyama--Frougny--Sakarovitch pumping conclusion is imported.

## Digit counts lose an actual selected return

The first complete raw-run word reaching the binary height at 187503 is

$$
W=1111011011011001010,
\qquad187503\xrightarrow{W}190063.
\tag{1}
$$

It has one maximal copy. Every literal value is at least 187503,
the climb record is four throughout, and both endpoints have binary
height 18 and next raw type $(4,1)$. Their canonical words are

```text
187503   21202202100012112022211211020
190063   21202202121002120021111102202
```

Both have exactly eight zeros, nine ones and twelve twos. Therefore no
function solely of these digit counts, binary height, current raw type,
original floor, fixed cap and observed climb record can strictly decrease
on every selected exit: all those inputs agree on (1). This is an actual
initialized return above its own floor, not an arbitrary state assignment.
The two complete words differ, so full word order and history remain
available. No all-floor-threshold obstruction is inferred from this
single witness.

**Post-mortem.** Commutative digit statistics discard the exact ordering
where the normalization carries occur. Reweighting the same counts
cannot fix (1); retain the noncommutative carry path or a richer history.

## A fractional-suffix rank and its missing births

One proposed repair applies L869's natural rank to every proper suffix
of a canonical word whose value is noninteger. Strip leading zeros and
give such a suffix $u$ the credit
$R(u)=|u|+\nu_2([u])$. Let

$$
S(w)=\sum_{r\ \mathrm{decreasing}}\omega^r c_r,
\qquad c_r=\#\{\text{proper suffix positions with credit }r\},
\tag{2}
$$

where the ordinal sum is written in decreasing exponent order. Count
positions, even when stripping zeros makes two suffix words equal.
An individual fractional shadow spends credit under a legal halving
and keeps it under appending. This does not yet control births of new
fractional shadows from integer suffixes or nonzero terminal carries.

The actual selected block

$$
31,47,71,107,161,242,121
\tag{3}
$$

has word $111110$, one maximal copy, floor 31 and unchanged climb
record five. Its source and target words are `21011212` and
`21202011112`. Formula (2) gives

$$
S(31)=5,\qquad S(121)=\omega\cdot3+6.
\tag{4}
$$

The unpaid birth already occurs at $31\to47$. The proper suffix `212`
has integer value four, so (2) assigns it no fractional credit. After
appending one it is `2121`, of value $13/2$, length four and credit
three. Thus $S(47)=\omega^3+6$. Charging the existing fractional
shadows alone cannot pay for this creation, even when the climb counter
is included in their individual ranks.

**Post-mortem.** L869 pays a path after its value becomes fractional;
it does not pay the creation of that path. The full-state multiset
proposal (2) fails on (3). A repaired construction must bank the integer
suffixes and price the nonzero-carry births, preserving their ancestry.
This is a specific missing term, not failure of the fractional theorem.

## What an integer-suffix bank can use

There is an exact scale bound for the proposed bank. Let a proper suffix
of length $\ell\geq1$ have positive integer value $s$, and let the
preceding prefix have integer value $p$. Every prefix of a canonical
integer word is canonical, so

$$
n=(3/2)^\ell p+s,
\qquad2^\ell\mid p,
\qquad n\geq3^\ell+s.
\tag{5}
$$

The alphabet bound gives

$$
s\leq2\bigl((3/2)^\ell-1\bigr).
\tag{6}
$$

In particular $s\leq n/4$. For $\ell=1,2$, verify
$6((3/2)^\ell-1)\leq3^\ell$ directly; for $\ell\geq3$, use
$6/2^\ell\leq3/4$. Equations (5)--(6) then give $3s\leq3^\ell$
and $4s\leq n$. More sharply, $s<2n^\theta$ with
$\theta=\log(3/2)/\log3<1$.

If $s\geq n_0$, monotonicity of canonical integer-word length implies
$\ell\geq|\operatorname{rep}(n_0)|$, so such a suffix can occur only
at a state satisfying

$$
n\geq3^{|\operatorname{rep}(n_0)|}+n_0.
\tag{7}
$$

These bounds refer to the **current** integer. They do not prove that
the bank's seeds remain below the original floor. The revised live
construction would retain both integer suffix seeds and fractional
credits with their exact birth carries. Its two open obligations are:

- Prove a strict selected-exit inequality including the birth terms,
  or produce a full-history counterexample to a specified payment rule.
- Justify well-founded payment for the integer seeds. An induction on
  the original floor may use only seeds below that floor; (7) locates
  where this justification can fail, but supplies no bound on reaching
  those heights. A seed entering the trivial cycle also needs its
  remaining matching $10$ blocks paid, rather than being called extinct.

No global bank satisfying these obligations is claimed. A
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/carry_ancestry|persistent-cut
construction]] supplies an exact local payment: a halving carry $c$ at
the cut replaces its integer prefix $p$ by $(p-c)/2$. The weighted sum
of those carries is bounded by the initial prefix, which disappears
within its binary height many halvings. Disappearance need not yield a
smaller integer: the initialized cut at 31 is absorbed at 445 before
descent or a new climb record. Thus the proper-suffix estimate (7)
cannot pay the whole integer left at absorption. The canonical radix
budget can instead be charged at those renewals, with a proved
comparison to the earlier rule and an open positive non-exhaustion
condition.

## Two direct prices for those births fail

Giving every positive integer suffix priority over all fractional
credits does not close the bank. Order the integer seeds as a descending
multiset and use $S(w)$ only after that multiset agrees. At the exact
selected exit

$$
63\xrightarrow{111111000}91
$$

the source word `2101100200` has no positive integer proper suffix;
the target `2122111202` has two positions of value one. There is one
maximal copy, every value remains at least 63, and the climb record stays
six. Even omitting trivial seeds one and two does not repair this rule:

$$
1519\xrightarrow{111101110100}2435
$$

is another one-copy selected exit, above floor 1519 with unchanged cap
four. Its words `21202221220211122` and `2101100011220102101` have,
respectively, no integer proper suffix of value at least three and two
such suffix positions of value five. This rejects the stated absolute
priority rule, not every finite price for a known smaller integer.

A second repair retains all padded suffix positions, including zero
suffixes and leading zeros. For a cut with suffix length $\ell$, let
$p_\ell$ be the value of the preceding canonical prefix. Give the
suffix the capped credit

$$
C_\ell=\min(\nu_2(p_\ell),\ell).
$$

This is the clipped valuation of $2^\ell[u]$, since
$2^\ell[u]=2^\ell n-3^\ell p_\ell$; a zero numerator has clipped
valuation $\ell$. It banks precision lost by prematurely trimming
zeros and includes integer suffixes with credit $\ell$.
Order the multiset by $P(w)=\sum_{r\ \mathrm{decreasing}}\omega^r
\#\{\ell:C_\ell=r\}$. It repairs the displayed 31 and 63 returns,
but the actual selected exit

$$
7\xrightarrow{1110}13
$$

has padded credits $(0,1,1)$ at `2122` and $(0,1,0,0,1)$ at
`210112`. Hence $P(7)=\omega\cdot2+1$ and
$P(13)=\omega\cdot2+3$. All literal values stay at least seven and
the climb record stays three. This second explicit price fails too.

**Post-mortem and route choice.** Integer seeds cannot simply have
absolute priority, and static capped suffix precision does not pay all
normalization carries. These failures decide against those two proposed
prices. A further bank must retain the creation history, not merely
recalculate one of these multisets at the endpoint. The persistent-cut
ledger supplies that history for one ancestor, but leaves the global
integer renewals unpaid. Combining it with the variable-base deadline
gives the absorption-packet construction above; a complete unconditional
inequality remains open.

## A second attempted induction: remove the leading digit

Removing the leading two from $\operatorname{rep}(n)$ subtracts
$t(n)=(3/2)^{L(n)-1}$. This operation commutes with an odd append.
For an actual even step, let $d=L(n)-L(n/2)$. The defect of commuting
deletion past halving is exactly

$$
\frac{n-t(n)}2-\bigl(n/2-t(n/2)\bigr)
=t(n/2)\left(1-\frac{(3/2)^d}{2}\right).
\tag{8}
$$

At $26\to13$, $d=1$ and the factor is $1/4$; at $20\to10$,
$d=2$ and it is $-1/8$. Both occur on the actual path from seven
before its first descent below seven. The defects have opposite signs,
so removing the leading digit does not produce a smaller closed orbit
or a one-sided comparison by itself. If $a_i$ is the branch slope and
$t_i$ the removed top at position $i$, the defect is
$\varepsilon_i=t_{i+1}-a_it_i$. Composing a hypothetical period of
length $q$ gives only the identity

$$
\sum_{i=0}^{q-1}\left(\prod_{j=i+1}^{q-1}a_j\right)\varepsilon_i
=\left(1-\prod_{i=0}^{q-1}a_i\right)t_0.
\tag{9}
$$

The removed tops cancel with the displayed weights; this is not an
additional strict cyclic constraint.

**Post-mortem.** A corrected deletion argument would have to control
the signed boundary carries. Dropping those terms or replacing them
by a favorable sign is false on the displayed positive trajectory.
This rejects the proposed uncorrected induction, not every word-based
cycle argument.

The [local evidence](evidence/main.py) reconstructs (1)--(4), the scale
bounds on a finite integer grid, and both signs in (8). The all-word
fractional rank is proved in L869. Neither finite checking nor the
regular vertex set closes either full target.

---
name: theory/wall/wallb/d2_d3/L14374_delayed_rank_descent
desc: |
  Every rank that eventually respects large size ratios within each
  residue and valuation class has many starts with no lower rank
  through a deadline beyond the binary length. The counting exponent
  is sharp as a guarantee over all such ranks.
  This rules out the one-hop score of L247 without deciding its
  chain supply hypothesis.
tags: []
sources: []
id: L14374
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. Use binary logs.
  Fix a positive modulus q, finitely many primes p and finitely many
  nonzero integer polynomials F. On the domain where all F(x) are
  nonzero let L(x) consist of x mod q and all exact v_p(F(x)).
  Let V take values in any totally ordered set. For each label l
  suppose some C_l>1 and x_l exist such that L(z)=L(x)=l, x>=x_l
  and z>=C_l x imply V(z)>=V(x). Set a=log_3 2 and
  H=-a log a-(1-a) log(1-a). Fix 0<c<1/2 and epsilon>0.
  For every sufficiently large real X there are at least X^(H-epsilon)
  distinct integers 4<=y<=X such that through all integer times
  0<=i<=log y+c log log y the sites T^i y are in the domain,
  exceed 2 and satisfy V(T^i y)>=V(y). Their minimum size can tend
  to infinity uniformly. Along an unbounded sequence of X one can
  require one common initial label fixed independently of X.
  For V(y)=y the count is X^(H+o(1)) as X tends to infinity.
  In particular, set U=(x,x+1,x-1,x+3,3x+1), h(x)=T^(floor(log x))(x),
  R(x)=alpha log x+sum_(u in U) beta_u v_2(u(x))+gamma_(x mod 2^m)
  for x>=2. For every integer m>=0, real coefficients and real
  table gamma, arbitrarily large x have h(x)>=2 and R(h(x))>=R(x).
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:35:36Z
updated: 2026-12-23T01:03:31Z
---

# theory/wall/wallb/d2_d3/L14374_delayed_rank_descent

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L14374_delayed_rank_descent/_proof|_proof]]: Join expanding parity blocks and nearly balanced final blocks
with common boundary residues. Sample every label in a fixed
prefix and use a spacing estimate modulo powers of two to
realize small positive starts. Two explicit families handle
the logarithmic coefficient in the one-hop score.

***

**Even with arbitrary priorities between labels, every rank below
has many starts whose first lower rank must wait past the binary
length.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and binary
logarithms unless a base is indicated. Fix a positive integer $q$,
a finite set of primes and a finite list of nonzero polynomials
in $\mathbb Z[X]$. Where all the polynomial values are nonzero,
give $x$ the label
$$
 L(x)=\big(x\bmod q,\ (v_p(F(x)))_{p,F}\big).
$$
These valuations are exact, with no upper cutoff. A rank $V$ on this
domain may take values in any totally ordered set. For each label
$l$ require constants $C_l>1$ and $x_l$ such that
$$
 L(z)=L(x)=l,\quad x\ge x_l,\quad z\ge C_l x
 \quad\Longrightarrow\quad V(z)\ge V(x).
$$
Set
$$
 a=\log_3 2,\qquad H_2(u)=-u\log u-(1-u)\log(1-u),\qquad H=H_2(a).
$$
For every fixed $0<c<1/2$ and $\epsilon>0$, for all sufficiently
large real $X$ at least $X^{H-\epsilon}$ distinct integers
$4\le y\le X$ satisfy
$$
 T^i y>2,\qquad V(T^i y)\ge V(y)
 \qquad(0\le i\le\log y+c\log\log y,\ i\text{ integral}).       \tag{1}
$$
All the displayed ranks are defined. The least site over all
selected segments can tend to infinity with $X$. Along an unbounded
sequence of $X$ one can take the same initial label $L(y)$ for
all these starts. The label may depend on $c$ and $\epsilon$.
For $V(y)=y$ the total count in (1) is $X^{H+o(1)}$.

For the one-hop application take
$$
 U=(x,x+1,x-1,x+3,3x+1),\qquad
 h(x)=T^{\lfloor\log x\rfloor}x,
$$
$$
 R(x)=\alpha\log x+\sum_{u\in U}\beta_u v_2(u(x))
                        +\gamma_{x\bmod 2^m},\qquad x\ge2 .
$$
For every fixed integer $m\ge0$, real coefficients and real table,
there are arbitrarily large $x$ with
$$
                 h(x)\ge2,\qquad R(h(x))\ge R(x).              \tag{2}
$$
Thus even strict decrease at this one hop fails above every input
threshold. The output need only lie in the domain of the score.

## What it says

Even a rule that inspects the segment and chooses the most favorable
date in (1) cannot guarantee a strict decrease. No assumption of
well-foundedness or of a uniform drop is needed. The
[proof](_proof.md) constructs many words whose blocks can follow
each other without changing the labels inside a block. A bounded
initial sequence samples every later label. Starting anew at its
minimum rank protects the whole remaining segment.

## What it does not give

The starts vary with the length. There is no conclusion about an
infinite path from a fixed start or about later descent. The
condition on $V$ need not hold for negative $\alpha$ in (2).
That sign is treated only for the specified score and date.

The chain supply hypothesis $H_{\rm Fa}$ of
[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]
remains open. It asks, for every $n_0\ge2$ and $r\ge1$, for
$x_0,\ldots,x_r$ with $x_{j+1}=h(x_j)$ and $x_j\ge n_0$ for
$0\le j<r$, and $x_0\equiv x_r\equiv2\pmod4$. Here the comparison
uses a single hop. It does not settle the scoped multi-hop
inequality with an arbitrary additive constant in
[[theory/wall/wallb/d2_d3/L248_growth_amortization/_index|L248, reading A at unit rate]].

## What was on file and what is new

[[theory/g0_cycles/L866_finite_coordinate_return_loops/_index|L866]]
preserves arithmetic data at returns, and
[[theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction/_index|L1562]]
tests potentials on first-record edges. Here every intervening date
matters. The bounded adaptive windows of
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]]
have a fixed maximum length. On their finite-place Subspace Theorem
input, L14143 counts survival by size and L14144 controls
continuations after a ballot prefix. Here the labels are fixed
at every departure within each block, even when each block has a
prescribed odd count.

L247 obtains the one-hop obstruction conditionally by composing
windows and using the bound of
[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]]
on the total drop between two endpoints congruent to $2\bmod4$.
Equation (2) avoids this supply requirement.

**Search scope.** A search on 2026-12-23 of the claim ledger,
theory and research pages and library cards for L247, the chain
hypothesis, shallow chains, JUMP_X1 and U_PRIMARY located the
chain argument and the unresolved
[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events/_index|landing problem in the backward construction]].
The comparison is internal to the corpus. No literature search
was run.

## Standing

Proved at tier 0. The construction and application come from
working notes on ranks with exact valuations. Two separate Astra
readers, independent of the writer and the card's author, checked
the construction and the one-hop application. The author derived
the argument here, including the spacing bound for odd multipliers,
the count after changing the starting date and both slopes. These
readings confer no verification tier.

**Dependency roles.** The proof is elementary and self-contained.
It derives the two special cases of
[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558 (i) and (ii)]]
used for comparison with the score, including the restriction
$t\equiv3\pmod4$ on the expanding family. No result about chains
or about continuation probabilities is assumed.

## How to verify

Check that both block weights yield the same boundary data, then
check the last binary window using the imposed output residue.
In the spacing estimate condition on the first translated point
and count partners separately at each binary valuation. Finally
count only departures when moving the start to a minimum. The
slope with endpoint $4$ uses the threshold on the input alone.
No finite computation is needed.

## Roadmap

The count and the one-hop obstruction are proved. Existence of
the chains in L247 is a separate question.

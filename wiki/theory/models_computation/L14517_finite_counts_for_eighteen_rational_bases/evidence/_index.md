---
name: theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/evidence
desc: |
  Reconstruct the supports of the digit sums and test all
  22 integer vectors. Compute two renewal bounds and check
  both tables, the mixed estimate at 7/3 and its interpolation.
tags: []
sources: []
created: 2026-12-24T02:15:13Z
updated: 2026-12-24T02:15:46Z
---

# theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/evidence

[[theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/_index|..]]

[[theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/evidence/main.py|main.py]]: ...

***

Run from the repository root with the evidence dependencies
and the three large vectors fetched through Git LFS.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/evidence/main.py
~~~

A full replay took eight seconds and less than 100 MB of memory.
Allow a minute and 200 MB. It checked 5,230,155 coordinates of
the lifted operators, including all zero entries, and 984 rows of
the equal-sum graphs. It ended with `ALL CHECKS PASS (72 checks)`.
With `--quick` the lifted tests cover only rows $0,101,202,\ldots$
of each array, or 53,382 coordinates in total. Both modes check all
supports, equal-sum graphs, renewal sums and scalar inequalities.

## Integer inputs

The 22 vectors in `assets/` come from searches for upper bounds
on the moment operators in the working notes on rational bases.
The [program](main.py) reconstructs the operators independently
of those searches. The [proof](../_proof.md) explains why the
inequalities suffice at every length and how to pass from those
bounds to the counts. The program does not check the separation
argument or decide existence of an infinite survivor.

Each file is one zlib stream. All numbers are unsigned and
little-endian. The growth factor consists of two eight-byte
integers, numerator and denominator, with denominator $10^8$.
All other integers, including entries, use four bytes. Below
$a$ denotes the digit cutoff, $d$ the depth, $k'=a'/b'$ the finite norm,
$n$ the number of rows, $W$ the width and $s$ the number of
positive entries. The program checks the complete header and
payload length.

* The twelve `cert_p_q_G...` vectors have header
  `0x4D414834`, $G,p,q,a,d,a',b'$, growth factor, $n,W$.
  Each stores all $nW$ entries in row order, with increasing
  column within each row.
* The five `left` vectors start with the eight bytes `L4CRT001`,
  followed by mode, $p,q,a,d,a',b',n,W,s$ and growth factor.
  Mode one encodes the signed digits separately and mode zero
  uses residues modulo $p^d$. The `right_3adic` vector starts
  with `Q2CRT001` followed by $p,q,a,d,n,W,s$ and growth factor.
  These six files give only the positive entries, in row order.
* The four `right_e4zc` vectors start with `E4ZCCRT1` followed
  by $p,q,a,n$ and growth factor. Each stores one positive
  entry per reachable equal-sum row.

## Coordinate reconstruction

Compute the first $a$ greedy digits of one. In every nonempty
prefix, increasing its last digit to any larger allowed digit
gives a forbidden factor. Reverse these factors for every input
except the five right vectors. Track the longest suffix which is
a proper prefix of a forbidden factor. Reject any completed factor.
For the forward $7/3$ array keep all prefix lengths below $a$ of
the expansion of one. Otherwise refine the single accepting
class by the successor classes of every digit, with rejection
separate, until stable. Number states by first encounter from
the empty prefix in breadth-first order with digits increasing.

Sort the states within each half of the tuple and put the
lexicographically smaller half first. List the resulting rows
in lexicographic order. For the four equal-sum graphs use
breadth-first order instead, from the all-zero state tuple.
Consider binary quadruples in lexicographic order and retain
only accepted choices with equal sums on the two halves. Test
that the sum of child entries with multiplicity is at most
the growth factor times the parent entry.

In the modular case use $(B,U)=(p,q)$ for reverse reading
and $(q,p)$ for forward reading, with $W=B^d$. List all
accepted words of length $d$ from each state, with place
values $(B/U)^i\bmod W$ in reading order starting at $i=0$.
Take differences of half sums modulo $W$. In mode one use
place values $5^i$ and add $(5^d-1)/2$ to the difference.
This gives a column with base-five digits $\sigma_i+2$ for
signed digit sums $\sigma_i\in[-2,2]$. No carry occurs.
In either case take the union of the shifts of the bit mask
of negated second-half values, including the offset in mode
one. This gives the entire support. The program checks exact
agreement with the positive entries of the expanded vector.

## Lifted inequalities

At column $w$ and lift $0\le j<B$, sum over ordered digit
tuples with signed sum $\sigma\equiv w\bmod B$. The child
column is
$$
 U(w+jW-\sigma)/B\bmod W .
$$
For separate signed digits use $B=5$, $w\bmod5=\sigma+2$
and child column $\lfloor(w+jW)/5\rfloor$. Exchanging
the two halves negates the child column modulo $W$ in the
modular case and replaces it by $W-1$ minus the column in
the separate-digit case. Equal halves stay in order.

For each $j$ the sum $A_j$ of child entries counts every digit
choice with its multiplicity. The program uses signed 64-bit
sums in NumPy. There are at most $4^6$ terms smaller than
$2^{32}$, so each sum is less than $2^{44}$. The remaining
products and powers use arbitrary precision.

Write $v$ for the parent entry and $P/10^8$ for the growth
factor. The forward $7/3$ test is $10^8\max_j A_j\le Pv$.
For finite $k'=a'/b'$, use $S=1$ for $b'=1$ and $S=10^{12}$
otherwise. With $u_j=\lceil(S^{b'} A_j^{a'})^{1/b'}\rceil$, test
$$
 (10^8)^{a'}\left(\sum_j u_j\right)^{b'}\le S^{b'}(Pv)^{a'} .
$$
The program uses integer roots from gmpy2 and verifies each
upper rounding by raising it back to the required power.

## Renewal and scalar bounds

For $19/5$ use length two, $m=32$ and $\lambda=3.649467245$.
For $21/5$ use length one, $m=64$ and $\lambda=4.110844450$.
For each initial type $0\le i\le14$, enumerate continuations
of length $l$ ending at type zero. Starting with a unit mass
at zero, add the continuation values $C_l$ modulo $p^l$ a total
of $m$ times with multiplicity. The sum of squares of the
resulting counts gives the $2m$-th power of the coefficient.
Round its root upward to a multiple of $10^{-15}$. The sum of
these bounds weighted by $\lambda^{-l-i}$ plus
$$
 (\beta/\lambda)^l\lambda^{-15}/(1-1/\lambda)
$$
is strictly below one in both rows.

For every logarithm remove a power of two to put the remaining
argument $x$ in $[1,2)$. For this argument and for two itself,
put $z=(x-1)/(x+1)$. Sum $2z^j/j$ over odd $1\le j\le39$.
The missing positive tail is bounded by
$2z^{41}/(41(1-z^2))$. Keep rational endpoints through every
operation. The program checks that each moment calculation gives
an exponent strictly below the displayed $\gamma$ and that
$\gamma<\theta$. At $7/3$ the mixed bound uses the same two
vectors as the left sixth and right fourth moments. The checker
uses $c=4\alpha/27$, verifies $\log_3 L/6+c\log_3 R/4<0.73961402$,
and checks that the exponent at the shorter of the two tabulated
deadlines is less than $0.741709$. The other deadline allows the
full mixed estimate. For the eight common short tests it checks $c>1/20$ and
$(\theta-\gamma)/(20c)>0.006$. This last margin exceeds $0.0071$
for the seven bases other than $7/3$.

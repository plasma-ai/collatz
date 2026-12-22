---
name: theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_proof
desc: |
  Minimize the source length for a target. Growth on paths with
  normal digits forces zero cost per digit and a row containing
  all targets prime to three. Use both bases to constrain the
  exceptions and bound the odd departures to realize each degree.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_proof

***

For [[theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_index|L14155]]
use the results below from
`paper/parts/p06_certificates/automatic_relations.tex`.
Write $\ell_b(y)$ for the length of the canonical base-$b$ numeral.
A set is automatic in a base if its numerals form a regular language.
Call it thin if its count through $X$ is $O(X^{1-\delta})$ for
some $\delta>0$.

## Finding one row

Under `def_synchronous_automatic` each row $R_x=\{y:R(x,y)\}$ is
automatic in base $b$ by keeping track of the position on the fixed
source tape, allowing silent moves on the target. Transitivity gives
$R_y\subseteq R_x$ for $y\in R_x$. In particular every row is
closed under $T$ at sites greater than one. If a row is nonthin,
then for any $y\in U_3$, `automatic_relations_first_visits` with
both moduli one gives an element of the row visiting $y$ at a
positive time with every earlier site at least $2y$. Closure gives
$y\in R_x$. The construction there uses `automatic_relations_finite_block`
to bring a block of consecutive starts to the same site.

To obtain a nonthin row with source in $U_3$, consider
$$
 g(y)=\min\{\ell_a(x):x\in U_3,\ R(x,y)\}
$$
on the union of these rows. This domain contains $U_3$ by taking
$x=2y$, so is nonthin. For $y>1$ in the domain a minimizing source
also supplies $Ty$, whence $g(Ty)\le g(y)$.

Test canonical syntax on both tapes and the source residue modulo
three in the transducer states. Charge one for each source digit.
For each pair of states and each target digit take the minimum cost
of a path reading exactly that target digit, allowing moves silent
on the target tape before and after it. Keep an edge when such a
path exists. The finitely many costs are bounded and nonnegative.
Since the target word is nonempty, every accepting path splits into
these pieces. Conversely minimizing pieces concatenate with the
syntax and residue states intact. The resulting automaton reads
one target digit per edge and has minimum accepting cost $g(y)$.

Call a sequence of base-$b$ numerals normal if lengths tend to
infinity and each fixed nonempty word of length $f$ has overlapping
frequency tending to $b^{-f}$. By `automatic_relations_cost`,
$g(y)/\ell_b(y)$ has lower limit at least $\mu\ge0$ on every
normal accepted sequence and tends to $\mu$ on every normal
sequence in some nonthin regular sublanguage. Apply
`automatic_relations_growth` to that sublanguage in base $b$.
It gives pairs $(u_i,v_i)$ along positive-length paths with every
departure above one, $u_i$ in the sublanguage and $v_i\in U_3$.
Both sequences are normal and
$$
 \ell_b(v_i)/\ell_b(u_i)\longrightarrow
 \beta=1+\tfrac18\log_b(3/2)>1 .
$$
Both endpoints are in the domain of $g$. Monotonicity along the
path gives
$$
 \beta\mu\le\liminf_i g(v_i)/\ell_b(u_i)
 \le\lim_i g(u_i)/\ell_b(u_i)=\mu .
$$
Thus $\mu=0$. The zero case of `automatic_relations_cost` puts
every finite digit word inside an accepted numeral at bounded cost,
with one bound for all words. Only finitely many sources in $U_3$
have length at most that bound. One row realizes every factor,
since otherwise concatenating a missing word from each row gives a
factor missing from the union. By `automatic_relations_regular_sets`
this row is nonthin. Its source $x_*\in U_3$ therefore has
$U_3\subseteq R_{x_*}$.

## Counting the exceptions

Now $R(x,x_*)$ implies $U_3\subseteq R_x$ by transitivity, and
the converse uses $x_*\in U_3$. Hence $E$ is the complement among
positive sources of the column at $x_*$. It is automatic in base
$a$ by fixing the target and complementing on canonical numerals.
If it were nonthin, `automatic_relations_first_visits` in base
$a$ with target $x_*$ and moduli one would produce a path from
$E$ to $x_*$ with all departures above one. Its edges compose in
$R$, a contradiction.

Put $F=\bigcup_{x\in E}R_x$. Restricting the source tape to $E$
and projecting makes $F$ automatic in base $b$. If $x\in E$ and
$y\in R_x$ then $R_y\subseteq R_x$ misses $x_*$, so $y\in E$.
Thus we have the inclusions of `automatic_relations_column`,
$$
 T(E\setminus\{1\})\subseteq F\subseteq E .
$$
Both sets are thin and both are closed under $T$ off one. Since
$Tx\le2x$ and each site has at most one predecessor of each parity,
$$
 \#(E\cap[1,X])\le1+2\#(F\cap[1,2X]).
$$
When $E$ is infinite so is $F$. The theorem
`automatic_relations_thin_sets` applies to each in its own base.
It forces both $a$ and $b$ to be powers of two, and its formula
`automatic_relations_count` for $E$ gives
$c(\ln X)^d+O((1+\ln X)^{d-1})$ with $c>0$ and integral $d\ge1$.

In detail, the polynomial bound in the numeral length proved there
forces each cyclic component of the trimmed deterministic automaton
for $E$ to be a simple cycle. A branch inside such a component
would give two return words beginning with different letters.
Repeating them to equal lengths and concatenating freely would
give exponential growth. On a fixed route through $j\ge1$ cycles
of lengths $l_i$ the count through length $n$ is
$$
 \#\{(r_1,\ldots,r_j)\in\mathbb Z_{\ge0}^j:
                 \textstyle\sum_i l_i r_i\le n-n_0\}
   =\frac{n^j}{j!\prod_i l_i}+O(n^{j-1}),
$$
where $n_0$ counts the fixed arcs. The cubes $r+[0,1)^j$ based
at those tuples cover the nonnegative simplex of threshold $n-n_0$
and lie in that of threshold $n-n_0+\sum_i l_i$.
Determinism prevents double counting, so
the largest $j$ gives $d$, positive by infinitude. The counts
through lengths $\lfloor\log_a X\rfloor$ and $\lfloor\log_a X\rfloor+1$
bound the count through any real $X$ with the same leading term.

In either the finite or infinite case, thinness leaves infinitely
many $x\in U_3\setminus E$, all with $R(x,x)$. This excludes a
strict order.

## Realizing the degree

As in `automatic_relations_degrees`, fix $d\ge1$, put $h=d-1$ and
let $A_h$ consist of starts reaching one with at most $h$ odd
departures before first arrival, allowing time zero. Define
$R(x,y)$ by $x\notin A_h$ or $y\in A_h$. This is transitive since
membership in $A_h$ passes along each comparison. Closure of $A_h$
under $T$ off one gives the required edges.

The powers of two form $A_0$. To obtain $A_{j+1}$ add to $A_0$
all $2^m u$ with $m\ge0$, $u>1$ odd and $Tu\in A_j$. In binary,
test $3u+1=2v$ by finite carry and project away the track for
$v\in A_j$, allowing its extra high digits. Prefixing any number
of low zeros is regular. Induction proves automaticity. Testing
both memberships in parallel gives a synchronous binary relation.
The automaton can guess the last nonzero digit on each track and
check any remaining padding. A transducer can simulate this by
reading nothing on a finished tape, so the relation is rational too.

For $x\in A_h$ with $x\le X$ the path to first arrival has at most
$\log_2 X+h$ even steps since each odd step at most doubles the
site. The odd count and the lengths of at most $h+1$ halving runs
determine the start by reversal. Thus
$\#(A_h\cap[1,X])=O_h((1+\ln X)^{h+1})$.
Some target in $U_3$ is missing from $A_h$, so $E=A_h$.

For the reverse bound put $L=\lfloor(\log_2 X)/(h+1)\rfloor$ and
$u_0=1$. For $1\le i\le h$ choose $3\le e_i\le L$ with
$2^{e_i}u_{i-1}\equiv4$ or $7\bmod9$ and set
$u_i=(2^{e_i}u_{i-1}-1)/3$. Each $u_i$ is odd, greater than one
and prime to three. Two classes of exponents modulo six work at
each step because two has order six modulo nine. All $2^m u_h$,
$0\le m\le L$, are at most $2^{(h+1)L}\le X$. The odd step from
$u_i$ gives $2^{e_i-1}u_{i-1}$, so the halving runs up to first
arrival have lengths $m,e_h-1,\ldots,e_1-1$. They recover all choices,
including just $m$ for $h=0$. This gives $\gg_h(\ln X)^{h+1}$ distinct
starts in $A_h$. The count already proved must have degree $h+1=d$.

---
name: research/g0_cycles/shared_integer_values/cyclic_algebra/signed_returns
desc: The exact signed-difference graph, a failed magnitude rank, and its live repair using the necessary ternary valuation of a closed walk.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# research/g0_cycles/shared_integer_values/cyclic_algebra/signed_returns

Fix $t\ge1$, $B=2^t-1$. On nonzero odd integers, omit vertices with
$3z+B=0$ from outgoing transitions. Otherwise let $b=v_2(3z+B)$ and use

$$
z\longrightarrow (3z+B)/2^b,
\qquad z\longrightarrow -(3z+B)/2^b\quad\hbox{if }b\ge t+1.
$$

Call the first edge unreflected and the second reflected. This graph is
a relaxation of the actual two-sheet difference system supplied by
[[theory/g0_cycles/L8671_two_sheet_signed_difference/_index|L8671]].
Exclusion in the relaxation is sufficient for that class; arbitrary graph
vertices do not supply an original common-source cycle.

An odd-reflection closed walk must visit a critical vertex
$-a$ with $a>0$ odd and $3a<B$. Multiply the signs of the literal rows:
$\operatorname{sgn}((3z+B)/z)$ is negative exactly on that interval.
Every closed walk also has

$$
v_3(z)=v_3(B)\quad\hbox{at every vertex}.
$$

If $v_3(z)<v_3(B)$, the valuation strictly increases until reaching or
exceeding $v_3(B)$; from then on the next valuation is exactly $v_3(B)$.
Periodicity forces equality throughout. This condition comes from exact
integer closure and is absent for general rational differences.

## The false rank and its repair

The unqualified proposal was that every finite unreflected path from a
critical $-a$, followed by one permitted reflection to $-b$, satisfies
$b<a$. [[theory/g0_cycles/L8673_unrestricted_anchor_return/_index|L8673 refutes
that proposal]] at $t=14,B=16383$: 163 unreflected steps take $-5$ to
453291, and
$3\cdot453291+16383=2^{16}\cdot21$ permits reflection to $-21$.
The full path has 164 edges, exponent sum 302, and maximum absolute
vertex 5298027. Every edge is retained as an exact input in
`evidence/assets/negative_anchor_counterexample.json`.

The failing anchor has $v_3(5)=0$, whereas $v_3(B)=1$, so it cannot lie
on a closed walk. The repaired assertion is:

> For every $t\ge1$ and every critical odd $a$ with
> $v_3(a)=v_3(2^t-1)$, every finite unreflected path from $-a$
> followed by a permitted reflection to $-b$ satisfies $b<a$.

[[theory/g0_cycles/L8674_saturated_anchor_return/_index|L8674 records this
precise open supplier]]. If it holds, an odd-reflection closed walk
starts at a critical vertex of the required valuation. Before its next
reflection it follows only unreflected edges; the reflected endpoint is
another critical vertex of strictly smaller magnitude. Repeating is
impossible. This implication is proved, but the uniform antecedent is not.
It does not address varying odd forcing profiles or more than two sheets.

## Complete finite tests

The finite checker starts from every critical vertex, explores both allowed
edges, and requires the entire reachable graph to close. A state-count or
bit-length cutoff is a failure to certify, never a successful exclusion.
For $t=1,2$ the critical seed set is empty, giving an elementary exclusion.
For $3\le t\le18$, the graph sizes are

```text
4, 3, 23, 18, 119, 135, 431, 518, 1853, 1597, 7111, 8202,
29287, 32661, 118385, 93680.
```

Strongly connected components with sign-parity reachability contain no
odd-reflection closed walk. A second check propagates the least eligible
critical magnitude reaching each vertex by unreflected edges. Testing
every possible reflection against that least magnitude proves the repaired
assertion for $1\le t\le20$. It examines all possible such returns, not
a selected greedy reflection. The last two graphs contain 469889 and
525575 vertices. No cutoff is reached in either check.

At $t=14$ the least eligible anchor reaching the formerly bad edge is 39,
and $21<39$. At $t=19,20$, the least returning anchors are $965\to1$
and $7899\to3$. [[theory/g0_cycles/L8672_finite_signed_return_exclusion/_index|L8672
combines the exact finite check with the closure reduction]], yielding
an all-period exclusion for the two-sheet class with $t\le20$ at author
standing. Neither graph finiteness nor the return inequality is known
uniformly in $t$.

Literal forcing is essential. The actual $3x+59$ cycle through 133,
with word $(1,1,1,1,1,5)$, has $t=2$, folded word $(1,1,3)$,
$z=(-57,3,93)$, and signs $(+,+,-)$. Its forcing is $59B=177$:

$$
3(-57)+177=2\cdot3,\quad
3\cdot3+177=2\cdot93,\quad
3\cdot93+177=-8(-57).
$$

This native integer cycle survives. The corresponding unit rational
word has differences $(-57,3,93)/59$ and supplies no integer vertices to
the target graph. The signed $3x-1$ and changed-multiplier controls likewise
retain their own coefficients; the target exclusion does not apply to
their changed equations.

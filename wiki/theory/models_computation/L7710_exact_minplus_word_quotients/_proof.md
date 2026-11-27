---
name: theory/models_computation/L7710_exact_minplus_word_quotients/_proof
desc: "Suffix-cost invariants justify exact clipping; finite state and potential identities justify every retained word presentation."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# theory/models_computation/L7710_exact_minplus_word_quotients/_proof

This is the author-recorded proof of
[[theory/models_computation/L7710_exact_minplus_word_quotients/_index|L7710]].
Use the matrices and seeds at the paths in its statement. A vector entry is
the minimum cost of a path ending in that state. For a suffix \(w\), let
\(r_i(w)\) be its minimum future cost starting in state \(i\), including
the final row. The output after a vector \(v\) and suffix \(w\) is
\(\min_i(v_i+r_i(w))\).

## The first sparse coordinate

Its final row is zero. Put \(x=r_0-r_2\), \(y=r_1-r_2\). The set

\[
D=\{(x,y):x\geq0,\ y\geq-1,\ x\leq4\text{ or }y\leq3\}
\]

contains the empty suffix. Prepending zero transforms the pair to
\((\min(x+2,y+2,3),\min(x+2,y+1))\), whose first component is in
\([1,3]\) and second is nonnegative. Prepending one gives
\((x+4-c,h-c)\), where \(h=\min(x+1,y+2)\) and
\(c=\min(h+1,4)\). On \(D\), \(1\leq h\leq5\);
the second component is in \([-1,1]\), and the first is at least two.
Prepending two gives \((4-c,y+4-c)\), where \(c=\min(x,2)\).
Its first component is in \([2,4]\) and second is at least one.
Thus \(D\) is invariant and

\[
\min(r_0(w),1+r_1(w))\leq r_2(w)+4
\quad\text{for every suffix }w.
\]

Let \(H=\max(v_0,v_1-1)\). Replacing
\(v_2\) by \(\min(v_2,H+4)\) preserves every future output:
the first two old paths already have minimum at most
\(H+\min(r_0,1+r_1)\leq H+4+r_2\). The added cheaper path cannot
improve the output.

The seeds satisfy \(-1\leq v_1-v_0\leq4\) and \(v_2\geq v_0\).
For \(v=(0,a,h)\) with these inequalities, direct substitution in the
three matrices gives the next first gap respectively in \([-1,2]\),
\([1,2]\), and \([-1,4]\), and keeps the third coordinate at least
the first. Clipping preserves this and gives \(v_2-v_0\leq7\).
Subtract the common minimum after each transition and record it as a
nonnegative transition cost. Only finitely many normalized integer vectors
remain. The full reachable table has 16 states, including its fresh start.
The finite replay checks every transition and seed against this construction.
Preservation for every suffix justifies repeated clipping, so this is an
all-word equality, not an extrapolation from short words.

Without clipping the word \(1^{k+1}\), \(k\geq1\), gives
\((2k,2k+1,4k+4)\). The case \(k=1\) is direct, and multiplication
by the one matrix proves the induction. Its normalized third entry is
unbounded, proving the raw projective orbit infinite.

## The second sparse coordinate

Its zero final row and literal digit matrices satisfy the finite matching
inequalities for

\[
B=\begin{pmatrix}0&1&1\\4&0&4\\3&2&0\end{pmatrix}.
\]

For each digit, each pair \(i,j\), and every allowed \(j\to j'\),
there is an allowed \(i\to i'\) with

\[
M_d[i',i]-M_d[j',j]+B_{i'j'}\leq B_{ij}.
\]

The evidence enumerates all these finite choices. Induct on the suffix,
matching a minimizing path from \(j\), to obtain
\(r_i(w)\leq r_j(w)+B_{ij}\). The empty word follows from the zero
final row and nonnegative \(B\).

Choose \(i\) attaining \(\min(v)\). Since every \(B_{ij}\leq4\),
the path from \(i\) has cost at most \(\min(v)+4+r_j(w)\).
Consequently clipping every entry to \(\min(v)+4\) preserves all
future outputs, even if an old entry was infinite. Normalize as above;
the exact reachable table has 22 states. Its product with the first table
has 50 states, checked by a complete breadth-first enumeration.

On the word \(10^k\), \(k\geq1\), the raw vector is
\((2k,4+4k,k)\). The zero matrix gives the induction. Again the
normalized orbit is infinite despite the finite scalar presentation.

## Dense presentations and weighted state quotients

For a finite matrix all its entries are finite. For any vector with finite
minimum, each difference between two output entries lies between the
minimum and maximum of the corresponding row differences. Hence finite
natural matrices bound the normalized vector entries after one digit;
the two seeds add only finitely many possibilities. Normalization gives
an exact finite presentation. The evidence verifies every state, outgoing
transition, accumulated minimum and final value of the retained closures,
with 251 and 978 reachable states.

For any deterministic weighted presentation with transition \(t\),
cost \(w\), and end cost \(f\), form
\(g(q,d)=w(q,d)+f(t(q,d))-f(q)\). Partition refinement on
\((g(q,d),[t(q,d)])\) identifies equal future functions after subtracting
the current end cost. The retained quotients have nonnegative weights
and ends. Their finite certificates give a state map \(b\) and integer
potential \(p\), with \(b(0)=0\) and \(p(0)=0\), satisfying

\[
\begin{aligned}
f(q)&=p(q)+f'(b(q)),\\
b(t(q,d))&=t'(b(q),d),\\
w(q,d)+p(t(q,d))&=p(q)+w'(b(q),d).
\end{aligned}
\]

These identities telescope along every word. They independently certify
equality, without relying on the discovery algorithm or a claim of minimal
state count. The evidence checks all 3687 transition identities and all
1229 final identities. The quotients have 187 and 529 states, and complete
reachable-product enumeration gives 20916 states. This proves every
presentation equality in the statement.

## Scope and controls

The result concerns scalar series on canonical ordinary words. No changes
of realizing integer, parity relaxation, or statistical assumption enter.
These representation arguments also apply to series proposed for signed
or quinary maps. They do not establish descent: literal control cycles
still preclude any strictly decreasing well-founded rank. In the ternary
construction the sparse pair already fails at \(43\to65\), and the
dense pair fails at \(55\to83\).

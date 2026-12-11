---
name: theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/evidence
desc: |
  Exact integer and Fraction checks for L13773: the dictionary with L9960, J
  on the difference box, F_k on every binary word for k <= 6 with the worst
  ratios for k <= 5, the eight-digit control 20630 and the 348 failing words
  at k = 3, each step of the proof of clause (b) on orbits with any octal
  digits, the interval inequality, Q_k by direct search, and the constants
  of clause (e).
tags: []
sources: []
created: 2026-12-11T00:09:00Z
updated: 2026-12-11T00:09:00Z
---

# theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/evidence

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|..]]

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/evidence/main.py|main.py]]: Evidence program for L13773.

***

## What is checked

[main.py](main.py) checks the finite facts of
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
and the steps of its proof in Python integers and `fractions.Fraction`. No
floating-point number enters a comparison, and no check is a bare `assert`:
each of the eight checks is recorded by the shared `Checker`, so the run fails
under `python -O` exactly as without it.

The program lists the collisions of a word completely. It tabulates the
residues modulo $D_k$ of the last coordinates of $b \in \{-8, \dots, 8\}^k$ and
matches every choice of the leading coordinates against the table. For
$k \le 3$ it compares this list, on every binary word, with the differences of
all pairs of points of $\{0, \dots, 8\}^k$ that have the same residue.

1. **The dictionary with L9960.** For every odd $x$ below $2^{15}$ ($2^{13}$
   in quick mode), the number of leading blocks $110$, $101$ of the shortcut
   parity word of $x$, each followed by an odd value, equals the number of
   leading digits in $\{0, 1\}$ of $M = (x + 7)/2$, up to six blocks, with
   $110$ matching the digit $1$ and $101$ the digit $0$, and the endpoints
   agree.
2. **Block algebra.** $0 \le A(u) \le D_k$ on every binary word of length
   $k \le 10$; the relation $8^k X_k = 9^k X_0 - A(w_0 \cdots w_{k-1})$ for
   $-300 \le X_0 < 3000$ and $k \le 9$; and the truncated digit sums
   $\sigma_i$, with $X_i - \sigma_i = (9/8)^i (X_0 - \sigma_0)$, for
   $8 \le X_0 < 400$ and $k \le 4$.
3. **Clause (a).** $J(b) \ne 0$, with $J(b)/9^j \equiv b_j 8^{k-1-j} \pmod 9$
   at the first nonzero index $j$, for every nonzero $b$ with $k \le 4$
   ($k \le 3$ in quick mode); $J$ injective on $\{0, \dots, 8\}^k$ for
   $k \le 5$ ($k \le 4$); $D_k < 9^k$ for $k \le 60$; a collision for every
   binary word with $k \le 5$ ($k \le 4$) and for every word of length $3$
   over $\{0, \dots, 7\}$.
4. **Clause (d).** For each $k \le 6$ ($k \le 5$ in quick mode) and each
   binary word of length $2k - 1$, the collisions are listed until one with
   $|J| \ge 9H$ appears; a word fails when its complete list has none. The
   counts of failing words are pinned at $2, 4, 0, 0, 0, 0$, and the failing
   words at $k = 2$ at $001, 010, 101, 110$. For $k \le 5$ ($k \le 4$) the
   maximum of $|J|/H$ over the complete list is computed for every word, and
   its minimum is pinned at $1, 8, 64, 359/3, 10715/13$, with the two words
   that attain $359/3$.
5. **Negative control.** The word $20630$ over $\{0, \dots, 7\}$, which is the
   word of the first five digits of $32754$, must fail the property at
   $k = 3$: the check passes only if its complete list of collisions has none
   with $|J| \ge 9H$ and its largest $|J|/H$ is $5/9$. The same detector must
   accept the binary word $00010$. The full run also decides all $32768$ words
   of length $5$ over eight digits and pins the count of failing words at
   $348$, none of them binary.
6. **The steps of the proof of clause (b).** For $k = 3, 4, 5$ ($k = 3, 4$ in
   quick mode), every integer $8 \le X < U_k$ and every collision $b$ of the
   word of its first $2k - 1$ digits: the identity
   $8^k (F_k - m) = 9^k (F_0 - m)$; the equalities $F_0 = F_k = m$; the
   expansion (3.2) of the proof page; the interval $[-dN, dP]$ that holds $m$
   and $\sum_j b_j \sigma_{j+k}$, with $d$ the largest digit of the word; and
   $|J|\, (9/8)^k (X - \sigma_0) \le d\, 8^{k-1} H$. The full run tests
   $1164$, $20766$ and $249034$ collisions at $k = 3, 4, 5$. For the $200$
   integers from $\lceil U_k \rceil$ on, the identity is checked again and at
   least one collision with $F_0 \ne m$ must appear.
7. **Clause (c).** $(9/8) L_k < U_k$ for $2 \le k \le 300$, its failure at
   $k = 1$, and its reduced form; $S(M) \ge M + 1$ and $8 S(M) \le 9M$ for
   $8 \le M < 20000$; and, for $k = 1, 2$ and each $k$ at which check 4 found
   $F_k$, a direct search showing that no integer of $(L_k, U_k)$ has $2k - 1$
   leading binary digits.
8. **Clause (e).** $9^{18} > 8^{19}$ and $9^{24} > 2^{76}$; $U_2 = 64/17$ and
   $U_k > (64/9)^k/64$ for $k \le 300$; the bound $T \le 22$ at the three
   integers from $\lceil U_{k-1} \rceil$ on, for $3 \le k \le 120$; and, for
   each $k$ at which check 4 found $F_k$, the bound $2k - 2 + T \le 19k - 2$ on
   the number of leading binary digits of every integer $2 \le X < U_k$.

## What the run cannot show

- **Clause (b) has no instance.** No integer satisfies its hypothesis for
  $k \le 6$ (check 7), so check 6 tests the steps of its proof on orbits with
  larger digits, where the same steps give the bound with the largest digit
  $d$ in place of $1$, as Section 7 of [the proof page](../_proof.md) states.
  On those orbits the last inequality holds with room, so check 6 would not
  detect a constant wrong by a small factor; the constant $9$ rests on Step 5
  of the proof.
- **Clauses (c) and (e) are implications for every $k$.** The run checks their
  arithmetic, and their conclusions only for the $k$ at which it found $F_k$.
- **No $F_k$ with $k \ge 7$ is checked**, and quick mode stops at $k = 5$.

## How to run

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/evidence/main.py
```

The full run takes under a minute, and `--quick` a few seconds. The program
reads no input file and writes none.

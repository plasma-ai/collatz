---
name: theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/evidence
desc: |
  Exact checks for L15010: the census of every two-seam word at every
  coprime cell with r <= 430, the proof steps of the size bound on
  every word at sample cells, the threshold r >= 406, and L576's levels
  4 <= j <= 11 by definition and by single-cell censuses.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/evidence

[[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_index|..]]

[[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
nice -n 19 uv run --no-sync python \
    wiki/theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/evidence/main.py
```

The full run takes five to ten minutes at low priority, by the
machine's load, and `--quick` under a minute, in one process with
modest memory. All arithmetic is with Python
integers and `fractions.Fraction`; no floating-point value enters a
check. The program writes no files.

**Clause (i).** For every coprime cell with $2\le r\le430$ (quick:
$r\le100$) the program computes $T_j\bmod|D|$ by the exact step
$T_{j+1}=T_j2^{e_j}/3$ and tests all $2r(r-1)$ words for
$D\mid2N$ from the definition, by a hash join on the low 64 bits of
the seam values with exact confirmation of every candidate. A word
closes only if its two seam values add, as integers, to one of two
known targets, so the join misses no hit. The hits must be exactly
the four words at $(2,3)$, where $|D|=1$, the two at $(3,5)$ and the
four at $(5,8)$. The cell and word counts for $4\le r\le430$ are
pinned at $56206$ and $10362289704$. A brute-force evaluation of the
integer $2N$ for every word with $r\le30$ (quick: $r\le16$) must give
the same hits, and the four words at $(5,8)$ are confirmed by direct
evaluation.

**Clause (ii).** On every word at every coprime cell with
$3\le r\le24$ (quick: $r\le14$), and at $(406,643)$, $(406,645)$,
$(431,647)$, $(433,700)$ and $(665,1054)$ (quick: $(406,643)$ only),
the program checks: $Y^r\equiv1/2$, $Y^A\equiv1/3$ and
$T_j\equiv3^{r-1}Y^{Aj\bmod r}$; at most five support phases,
$W\le18$ and $P(1)\in\{1,2,4\}$; that $P$ has a nonzero coefficient
divisible by 3 exactly for the words of classes (a), (b), (c), and
that these number $6r-12$; the identity
$P(Y)\equiv2(1-Y)(2N)/3^{r-1}$; for the first largest gap, the
congruence of $M$ with $3^{l+s}2^{-\lfloor sA/r\rfloor}P(Y)$,
$G\ge\lceil r/5\rceil$, the bound
$|M|\,3^r<2W3^{r-G}\max(3^r,2^A)$, $M\not\equiv0\pmod3$ when the
coefficient at $\tau$ is prime to 3, $|M|<|D|$ when the gap
satisfies the bound of (ii), and that $D\mid M$ exactly when
$D\mid2N$. The cells vary the sign and size of $A-r\log_23$. At the
five large cells the numbers of words for which no qualifying gap
starts with a coefficient prime to three are $2$, $44$, $168$,
$284$ and $2$. A separate check excludes all hits at those cells.
The bound $523\,r^{133/10}|D|>\max(3^r,2^A)$, which
L328 gives, is tested with tenth powers at every coprime cell of the
census range. The rational steps $\ln2>1327/1920>69/100$ and
$69+36000<523\cdot69$ are checked. The threshold
$3^{10\lceil r/5\rceil}>18828^{10}r^{133}$ must fail at $r=405$ and
hold at $406,407,408$; the base of the induction for $r\ge409$
($3^{818}>18828^{10}409^{133}$ and $410^{133}<9\cdot409^{133}$) is
checked, and the threshold is also checked directly for
$406\le r\le3000$. For the card's comparison with L13575 (3b), the
program checks that its two-move bound holds for every $A>r$ when
$411\le r\le3000$ and fails at $(410,411)$; larger $r$ follow since
$(1+1/r)^{429}<2^{10}$.

**Clause (iii).** The program certifies that the partial quotients of
$\log_23$ begin $1,1,1,2,2,3,1,5,2,23,2,2$, by placing $\log_23$
strictly between $p_{11}/q_{11}$ and
$(p_{11}+p_{10})/(q_{11}+q_{10})$ with exact powers. It checks that
$s_j$, built from its recursion, is a rotation of the lower
Christoffel word for $2\le j\le11$; this is the fact the proof of
clause (iii) uses at those levels. It tests L576's definitions
directly, every rotation of $s_j$ with every pair of seam moves, at
$j=3$ (20 hits, none letter-valid) and $j=4,5,6$ (no hit; quick:
$j\le5$). It runs the
census of clause (i) on the single cells $(q_j,p_j)$ for
$j=8,\dots,11$ (quick: $j=8,9$).

**What is not checked.** No program reaches $r\ge431$ beyond the
named cells: clause (ii) there rests on the proof, and its residual
classes are open. The analytic steps (the rotation lemma, the
classification of coefficients for general $r$, the monotone tail of
the threshold for $r>3000$, and L328 itself) rest on the
[proof](../_proof.md) and on the cited claims. The checks of clause
(ii) at sample cells test the steps of the proof, not further
instances of the claim, since those cells lie in the census range or
have their own census.

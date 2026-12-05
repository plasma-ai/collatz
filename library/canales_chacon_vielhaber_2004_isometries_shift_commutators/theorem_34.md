---
name: canales_chacon_vielhaber_2004_isometries_shift_commutators/theorem_34
title: "Theorem 34 (p. 17): tree complexity of the Collatz isometry and of its shift commutator"
desc: |
  Theorem 34 of Canales Chacón–Vielhaber (2004), read on the page
  image: for the parity map c of the shortcut Collatz map on the
  2-adic integers, T(c,h) >= h+1, while its shift commutator has
  T(C(c),h) <= 5, from a five-state transducer; part (iii) only
  restates the two. The printed argument for (i) separates h
  subtrees, not h+1; either bound is unbounded in h.
tags: []
sources: []
created: 2026-12-05T07:05:00Z
updated: 2026-12-05T07:05:00Z
---

# Theorem 34 (p. 17): tree complexity of the Collatz isometry and of its shift commutator

[[canales_chacon_vielhaber_2004_isometries_shift_commutators/_index|Source digest]]

***

## Statement

**Source.** M. del P. Canales Chacón and M. Vielhaber, *Structural and
Computational Complexity of Isometries and their Shift Commutators*,
Electronic Colloquium on Computational Complexity, Report TR04-057 (2004).
Theorem 34 is on p. 17, in Case Study I of Section V; its proof is on the
same page. The edition read is identified on the
[[canales_chacon_vielhaber_2004_isometries_shift_commutators/_index|source card]].

**Objects.** $\mathbf c$ is the isometry of
[[canales_chacon_vielhaber_2004_isometries_shift_commutators/definition_30|Definition 30]]:
the map that sends a 2-adic integer $a$ to the sequence of parities of
$a,\mathcal C(a),\mathcal C^2(a),\ldots$ for the shortcut Collatz map
$\mathcal C$. $\mathbf C(\mathbf c)=[\sigma,\mathbf c]$ is its shift
commutator, which by Proposition 31 is $a\mapsto a$ for even $a$ and
$a\mapsto3a+2$ for odd $a$.

**Tree complexity** (Definition 7 (iii), p. 6, and Definition 18, p. 12).
For an isometry $f$ of $A^\infty$, $A=\{0,1\}$, and a finite word $w$, the
label $\hat f(w)\in\{0,1\}$ is the symbol that $f$ adds modulo 2 to the next
input symbol after the prefix $w$: for every $a$ that begins with $w$,
$f(a)_{|w|+1}=a_{|w|+1}+\hat f(w)$. The labels sit on the infinite binary
tree, the node $w$ having the children $w0$ and $w1$. The subtree of height
$h$ at $w$ is the family of labels $\hat f(wu)$ over the words $u$ of length
less than $h$, and $T(f,h)$ is the number of distinct such families as $w$
runs over all finite words, for $h\in\mathbb N$.

**The theorem** (p. 17), as printed, in three parts:

- (i) $T(\mathbf c,h)\ge h+1$;
- (ii) $T(\mathbf C(\mathbf c),h)\le5$;
- (iii) $T(\mathbf c,h)=\Omega(\exp(T(\mathbf C(\mathbf c),h)))$.

The theorem prints no quantifier. $T(f,h)$ is defined for every
$h\in\mathbb N$, and the sentence that opens Section V (p. 15) announces
isometries with $T(f,h)=\Omega(\exp(T(\mathbf C(f),h)))$ "for all $h$", so the
bounds are read for every height $h\ge1$. In the print $y=\Omega(x)$ means
that $y/x$ tends to infinity (p. 2). Part (iii) is printed with one closing
parenthesis missing.

**What part (iii) says.** The print's proof of (iii) is one sentence: since
$T(\mathbf C(\mathbf c),h)\le5$ and $\exp(5)$ is a constant, "the claim is
$h+1=\Omega(O(1))$". So (iii) is the conjunction of (i) and (ii) and no
more: the tree complexity of $\mathbf c$ is unbounded and that of its
commutator is bounded. The words of the abstract, that $\mathbf c$ is
"structurally *exponentially* more complex" than its commutator, and the
introduction's $\Omega(\exp(\frac1{12}T(\mathbf C(f),h)))$ carry this
meaning for $\mathbf c$ and no growth rate beyond $h+1$.

## Proof pointer, and what the printed argument gives

**Part (ii)** rests on Definition 32 and Theorem 33 (p. 16). Definition 32
is a transducer with the five states $S$, $I$, $R0$, $R1$, $R2$: from the
start state $S$ an input 0 leads to $I$, which copies the rest of the input,
and an input 1 leads to the states $R0$, $R1$, $R2$, which multiply by 3 and
keep a carry of 0, 1 or 2. Theorem 33 says that it computes
$[\sigma,\mathbf c]$, by an induction on the identity
$3\sum_{i\le k}a_i2^{i-1}+2=\sum_{i\le k}b_i2^{i-1}+q_{k+1}2^k$ for the
input $a$, the output $b$ and the carry $q$. The proof of (ii) is then that
the tree representation of a map computed with five states has at most five
distinct subtrees at every height.

**Part (i)** argues with the integers $n=2^{2^k}-1$. Their first $2^k$ steps
are all odd and reach $3^{2^k}-1=2^{k+2}r_k$ with $r_k$ odd, so that
$\mathbf c(1^{2^k}0^\infty)=1^{2^k}0^{k+2}1\ldots$, and after the prefix
$1^{2^k}00$ the further input $0^\infty$ gives the further output
$0^k1\ldots$. The print concludes that the subtrees of $\mathbf c$ at the
$h+1$ words $100,1100,111100,\ldots,1^{2^h}00$ are distinct in their first
$h$ levels.

**The count, checked here.** The factorization $3^{2^k}-1=2^{k+2}r_k$ with
$r_k$ odd holds for $k\ge1$: the print gives $r_1=1$ and the recursion
$r_{k+1}=r_k(2^{k+1}r_k+1)$ "for all $k\in\mathbb N$". It fails at $k=0$,
where $3-1=2$, yet the proof opens with $k\in\mathbb N_0$ and its list
starts at the word $100$, which is $k=0$. The subtrees at $100$ and at
$1100$ are in fact the same subtree. For every 2-adic integer $m$,

$$
\mathcal C^3(1+8m)=2+9m=\mathcal C^4(3+16m),
$$

through $2+12m$, $1+6m$ in the first case and $5+24m$, $8+36m$, $4+18m$ in
the second, so after either prefix the rest of the output is
$\mathbf c(2+9m)$, where $m$ is the rest of the input. The other $h$ words
do have distinct subtrees, as the print argues: along the path of zeros the
first $h$ labels begin with $0^k1$ for $1\le k<h$ and are $0^h$ for $k=h$.
So the argument as printed gives $T(\mathbf c,h)\ge h$. The bound $h+1$ is what the print
states; it was not established here for general $h$, and needs one subtree
beyond the print's list. For the use made of the theorem the difference
does not matter: either bound is unbounded in $h$, so $\mathbf c$ is not in
the class $T$-FIN of bounded tree complexity (Definition 24, p. 13), and by
the argument of part (ii) no finite transducer computes it.

**Read depth.** Claims checked: the theorem and its proof, Definition 32
and the statement of Theorem 33 were read clause by clause on the page
images of pp. 16–17, with Definitions 7 (iii), 18 and 24 for the notation.
The proof of Theorem 33 was read once and not verified. The check of part
(i) above is this page's own. Nothing here is independently reviewed.

## The Remark after the theorem

Pages 17–18 extend the definition to odd integers $m$, $n$: with
$\mathcal C_{m,n}(a)=a/2$ for even $a$ and $(ma+n)/2$ for odd $a$, the
parity map $\mathbf c_{m,n}$ is again an isometry, and its shift commutator
is $a$ for even $a$ and $ma+n+1$ for odd $a$. The print notes that
$\mathcal C_{3,1}=\mathcal C$, that $\mathcal C_{1,-1}$ is the shift, with
$\mathbf c_{1,-1}$ the identity, and that every such commutator is computed
with at most $3+\frac{|m|+|n|}2$ states. It leaves open whether
$\mathbf c_{m,n}$ lies outside $T$-FIN in general: "It remains to be shown
whether (apart from the cases $m=\pm1$) the isometry
$\mathbf c_{m,n}\notin T$–FIN in general" (p. 17). So the unbounded tree
complexity is proved for the 3x + 1 map alone, and the report claims nothing
of the kind for the 3x - 1 map or for 5x + 1.

## Dependencies

Within the report: Definition 30 and Proposition 31 (p. 15); Definition 32
and Theorem 33 (p. 16); the tree representation and tree complexity of
Definitions 7 and 18. Outside it: the isometry property of $\mathbf c$,
which Definition 30 takes from
[[lagarias_1985_generalizations/_index|Lagarias (1985)]] and
[[terras_1976_stopping_time_problem/_index|Terras (1976)]].

## Bears on

- [[../wiki/research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_realization/_index|L527's unexplored-leads door]]
  cites parts (i) and (ii) to separate the parity map from its shift
  commutator, and adds that the five-state construction computes the
  commutator and gives no bounded-state model of the parity map. The print
  supports each clause, and more: by part (i), in either form of its bound,
  no finite transducer computes the parity map. The door quotes the bound
  as $h+1$, which is the print's statement and one more than its printed
  argument yields. It is a warning for instrument design there, and nothing
  consumes it.

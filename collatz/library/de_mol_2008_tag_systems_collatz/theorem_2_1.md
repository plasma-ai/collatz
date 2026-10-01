---
name: library/de_mol_2008_tag_systems_collatz/theorem_2_1
title: Theorem 2.1 — three-symbol tag reduction
desc: |
  Theorem 2.1 in the held 2007 manuscript: the three-symbol tag construction,
  its parity displays and counts, with printed map names distinguished from
  the account's shortcut-map and halt-endpoint interpretations.
tags: []
sources: []
created: 2026-09-13T08:35:36Z
updated: 2026-09-13T08:35:36Z
---

# Theorem 2.1 — three-symbol tag reduction

***

**Source.** Liesbeth De Mol, *Tag systems and Collatz-like functions*, held
17-page manuscript dated 22 October 2007, section 2.1, **PDF pp. 7-8**, ending
before section 2.2. The statement and construction are on p. 7; the step counts,
parity explanation and reachability conclusion are on p. 8. Definitions used
here are in section 1.1, p. 2, and the opening of section 2, pp. 5-6. See the
[[library/de_mol_2008_tag_systems_collatz/_index|source card for the held file's identity and scoped reading coverage]]
and the [[library/de_mol_2008_tag_systems_collatz/de_mol_2008_tag_systems_collatz.pdf|primary manuscript]].
All page references are one-based PDF positions; the inspected numbered pages
carry the same printed numbers. The journal citation's 92-101 pagination does
not locate passages in this file.

## Printed statement and map names

**Theorem 2.1 (PDF p. 7).**

> The function $C(n)$ is reducible to a tag system $T_C$ with $\mu=3$, $v=2$.

Here $\mu$ is the alphabet size and $v$ the deletion or shift number. The
paragraph following the theorem takes $n\in\mathbb N$, encodes it by
$\alpha^n$, and says that one iteration produces $\alpha^{C(n)}$.
The theorem's printed name $C$ must be read with the following discrepancy
visible:

- On **PDF p. 5**, section 2 defines $C:\mathbb N\to\mathbb N$ by
  $C(n)=n/2$ for even $n$ and $C(n)=3n+1$ for odd $n$.
- On **PDF p. 6**, it introduces $C'(2m)=m$ and $C'(2m+1)=3m+2$ as an
  equivalent form of the Collatz function.
- On **PDF pp. 7-8**, Theorem 2.1 and the construction's prose repeatedly use
  $C$, but the displayed output exponents are $n/2$ and $3m+2$. These are the
  values of $C'$ from p. 6, not the odd value of $C$ from p. 5.

Thus the displayed block arithmetic is that of the **shortcut map $C'$**.
Calling the native block output $C'(n)$ is this account's explicit
interpretation of the displays, not a silent correction to the quoted theorem.
It does not make the odd block compute the charter value $3n+1$. No separately
inspected erratum or journal version resolves the manuscript's naming here.
The source names the tag system $T_C$ on p. 7; the first count sentence on p. 8
prints $C_T$ instead.

## Tag convention, alphabet and input

**Definition used (section 1.1, PDF p. 2).** A tag system has a finite alphabet
$\Sigma$ of $\mu$ symbols, a shift number $v\in\mathbb N$, and one production
word over $\Sigma$ for each symbol; production words may be empty. Given a
current word, the source describes appending the production associated with its
leftmost symbol and deleting its first $v$ symbols. Iteration halts at a word
whose length is smaller than $v$.

For an enabled word of length at least $v$, the head is the **pre-step** head:
read it, append its production, then delete the first $v$ symbols. Equivalently,
in L17's indexing notation, the result is `w[v:]` followed by `P(w[0])`.
Deleting first is an equivalent description only when the production still
comes from that old head. Words shorter than $v$ are halt states, not enabled
inputs for this formula.

**The construction (section 2.1, PDF p. 7).** The source uses
$\Sigma=\{\alpha,c,y\}$, $v=2$, and the three rules in the table. Its unary
input is $\alpha^n$; the exponent denotes repetition, not an arithmetic power
of a symbol. The explicit renaming into L17 is:

| Source symbol | Corpus symbol | Source production | Renamed production |
| --- | --- | --- | --- |
| $\alpha$ | $a$ | $\alpha\to cy$ | $a\to bc$ |
| $c$ | $b$ | $c\to\alpha$ | $b\to a$ |
| $y$ | $c$ | $y\to\alpha\alpha\alpha$ | $c\to aaa$ |

In particular, the source's $c$ becomes the corpus's $b$; it is not the
corpus's $c$. Under this renaming, $T_C$ is L17's system $D$, and
$\alpha^n$ becomes $a^n$. The source's $C'$ is L17's $T$; the p. 5 map $C$
is L17's charter $C$.

The source writes $n\in\mathbb N$ without spelling out in these passages
whether zero belongs to $\mathbb N$. The comparison with L17 concerns positive
integer inputs. With the p. 2 halt convention, an enabled even unary input has
$n=2m\ge2$ and an enabled odd one has $n=2m+1\ge3$, in both cases $m\ge1$.
These endpoint qualifications are explicit restrictions for interpreting the
construction operationally, not additional hypotheses printed in Theorem 2.1.

## Displayed blocks and iteration counts

On **PDF p. 7**, the source defines $A^i$ as $i$ repetitions of the string $A$.
Its circled arrow $A\overset{\circ}{\longrightarrow}B$ denotes the word $B$
produced after all the letters of the starting string $A$ have been erased.
It describes an erasure block, not one elementary tag step. The following
chains combine the two consecutive displays in each parity case; no additional
intermediate word inventory is asserted by that notation.

For the source's even case $n=2m$:

$$
\alpha^n\overset{\circ}{\longrightarrow}(cy)^{n/2}
\overset{\circ}{\longrightarrow}\alpha^{n/2}.
$$

For its odd case $n=2m+1$:

$$
\alpha^n\overset{\circ}{\longrightarrow}y(cy)^{(n-1)/2}
\overset{\circ}{\longrightarrow}\alpha^{3((n-1)/2)+2}
=\alpha^{3m+2}.
$$

The opening sentence on **PDF p. 8** gives the total number of ordinary tag
iterations for a simulated iteration as $n$ when $n$ is even and $n+1$ when
$n$ is odd. For the enabled positive inputs specified above, the source's
endpoint and count information therefore reads:

| Input | Displayed unary output | Ordinary tag steps stated on p. 8 |
| --- | --- | --- |
| $n=2m\ge2$ | $\alpha^m=\alpha^{C'(n)}$ | $n$ |
| $n=2m+1\ge3$ | $\alpha^{3m+2}=\alpha^{C'(n)}$ | $n+1$ |

The explanation on **PDF p. 8**, before the minimal-condition remark, describes
why only $c$ is scanned in the even second block. For the odd block, it says
the leading $c$ is deleted when the last original $\alpha$ is scanned; the
subsequent scanned symbols are $y$. Their productions would give
$3((n-1)/2)+3$ copies of $\alpha$, but deletion of the leading $\alpha$ when
the last $y$ is scanned leaves the displayed exponent $3((n-1)/2)+2$.
This is the source's parity explanation and a pointer to its argument, not a
new verification of that argument.

## Reachability and the halt endpoint

The last paragraph of **section 2.1, PDF p. 8**, reduces the question of an
input's Collatz iteration reaching 1 after finitely many iterates to whether
$T_C$ ever produces the word $\alpha$. The paragraph prints $C_n$ in its
arithmetic question and calls the tag question a reachability problem. Its
specified target is the whole one-letter word $\alpha$, not merely the
appearance of the symbol somewhere in a word.

By the p. 2 length criterion, that target word is halted because $1<2$.
In particular, starting with $n=1$ already starts at the halted target: zero
tag steps, with no following unary block. Reading reachability as including
the starting word makes this endpoint explicit. The source's broad
one-iteration and odd-count language on pp. 7-8 does not state this exception
separately; this account does not apply its odd block or its $n+1$ count at
$n=1$. Nor does reaching $\alpha$ simulate further visits around the numerical
Collatz cycle.

## Scope of the attribution to L17

[[theory/models_computation/L17_tag_system_equivalence/_index|L17 cites this construction as provenance for its self-contained bridge]].
The source locations above supply the rules, encoding, parity-block endpoints,
stated counts and reachability target. The theorem itself is a reducibility
statement with $\mu=3$, $v=2$; it does not state L17's full inventory theorem.

The [[theory/models_computation/L17_tag_system_equivalence/_proof|self-contained L17 proof]]
provides its complete per-step word lists, the exclusion of halts and pure
unary words strictly inside each segment, and hence its first-arrival claims.
It also provides the exact ordered unary checkpoint list, summed total count,
exhaustiveness of the halt location, and explicit shortcut/charter orbit
interleaving used for composition and the halting equivalence. Those stronger
clauses are not extracted here as clauses of De Mol's Theorem 2.1. Reading this
source does not audit, replace or extend the warrant of L17's argument.

**Read status: claims checked** for the statement and construction information
located above, by clause-by-clause reading against the held page images.
PDF pages 1, 2, 5, 6, 7 and 8 were read in full for identity, layout and notation
context. Extraction is limited to the p. 2 tag convention, pp. 5-6 map
definitions and section 2.1 through its final paragraph on p. 8. Other material
on those pages, including the beginning of section 2.2, is context only.
Theorems 2.2/2.3 and general universality constructions are not extracted or
claims checked. PDF pp. 3-4 and 9-17 were read for the whole-manuscript
comparison below only to locate every further mention of $T_C$ (p. 11 and
p. 13, both in passing) and to confirm that nothing there bears on the map,
halting convention or step counts of $T_C$; they are context only, and nothing
on them is claims checked.
Source proofs have not been verified. The separate
[[library/de_mol_2008_tag_systems_collatz/evidence/verify/source_fidelity/_index|focused source-fidelity examination]]
found the required literal comparisons complete, with no contradicted literal
clause found in its frozen packet. It left the map dictionary, operational
endpoint and other reasoning-dependent interpretations unresolved as mathematics.
Its report applies to the retained examined version, not to later editorial
clarifications on this page, and carries no verification tier.

## What the paper prints and what L17 adds

This section sets L17's attribution against the whole held manuscript, all 17
PDF pages, to separate what the paper prints from what is this repository's
re-derivation. Section 2.1 prints the three productions, the unary encoding
$\alpha^n$, and the two erasure-block displays ending at $\alpha^{n/2}$ and
$\alpha^{3m+2}$ (p. 7), and the counts of $n$ (even) and $n+1$ (odd) tag
iterations per simulated iteration of $C(n)$, asserted for any $n$ with an
informal scanning explanation (p. 8); Theorem 2.1 and its prose name $C$, the
charter map of p. 5, and announce a proof. The paper does not print: any
statement that $T_C$ computes $C'$ (the shortcut form appears only in the p. 6
display, with no link to $T_C$, and the word "shortcut" occurs nowhere); any
application of the p. 2 halting rule to $T_C$, whose terminal condition it
states as reaching the word $\alpha$ (p. 8); any treatment of $n=1$, where under
the p. 2 rule the word $\alpha$ is either already halted or steps to $y$ and
halts, so the printed $n+1$ count does not apply; any per-step inventory,
first-arrival or side condition (the circled arrow is an erasure block, p. 7);
any orbit-sum total; or any equivalence of reaching 1 under $C$ and under $C'$
beyond the p. 6 label "equivalent form of the $3n+1$-function", which names no
sense of equivalence and gives no argument. Outside section 2.1, $T_C$ is named
only in passing (p. 11, the lead-in to Theorem 2.3; p. 13, "TS(3, 2) contains
$T_C$"), and the only other count of tag iterations per simulated iteration of
an encoded function is the bound for $T_G$, "maximally takes
$2(\lfloor n/d\rfloor+1)$ iterations" (p. 10; that page's exact counts are for
$T_G$'s intermediate phases), whose wording by contrast marks the p. 8 counts
as exact.

**Attribution in L17.** L17's attribution matches this inventory. Remark 1 of
the [[theory/models_computation/L17_tag_system_equivalence/_proof|L17 proof]]
credits the paper with the construction, the displays and the printed counts,
and does not credit it with the correctness of the simulation as L17 uses it:
the paper's correctness claim is for $C$, its displays compute $C'$, and its
argument reaches neither halting nor $n=1$. The shortcut identification, the
halting convention and step order, the word inventories, the first arrivals and
the composition are this repository's own. Source proofs remain unverified;
L17's statement, tier and Lean pin do not rest on the source.

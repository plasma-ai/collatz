---
name: canales_chacon_vielhaber_2004_isometries_shift_commutators/definition_30
title: "Definition 30 (p. 15): the Collatz function on the 2-adic integers and the isometry c"
desc: |
  Definition 30 of Canales Chacón–Vielhaber (2004), read on the page
  image: the map a/2 for even a and (3a+1)/2 for odd a on the 2-adic
  integers, and the map c that sends a to the sequence of parities
  along its trajectory, called an isometry by citation of Lagarias
  and Terras. With Proposition 31: the shift commutator of c is a
  for even a and 3a+2 for odd a.
tags: []
sources: []
created: 2026-12-05T07:05:00Z
updated: 2026-12-05T07:53:16Z
---

# Definition 30 (p. 15): the Collatz function on the 2-adic integers and the isometry c

[[canales_chacon_vielhaber_2004_isometries_shift_commutators/_index|Source digest]]

***

## Statement

**Source.** M. del P. Canales Chacón and M. Vielhaber, *Structural and
Computational Complexity of Isometries and their Shift Commutators*,
Electronic Colloquium on Computational Complexity, Report TR04-057 (2004).
Definition 30 is on p. 15, in Section V, "Two Complex Isometries with Simple
Shift Commutators", under "Case Study I: Collatz' 3N+1 Conjecture". Its
printed title is "Collatz Function $\mathcal C$ and Isometry $\mathbf c$ on
$\mathbb Z_2$". The edition read is identified on the
[[canales_chacon_vielhaber_2004_isometries_shift_commutators/_index|source card]].

**Setting** (Definitions 1 and 2, pp. 2–3). $A=\{0,1\}$, and $A^\infty$ is
the set of infinite sequences over $A$. A 2-adic integer is written by its
digits with the lowest first, $a=a_1a_2a_3\ldots=\sum_{i\ge1}a_i2^{i-1}$,
which identifies $\mathbb Z_2$ with $A^\infty$. The distance of two sequences
that first differ at index $k$ is $2^{-k}$, and an isometry is a selfmap that
keeps every distance.

**The definition** (p. 15), in two parts.

- Part (i) extends the rule of the conjecture to $\mathbb Z_2$. A 2-adic
  integer $a$ is even if $a_1=0$, and then $a/2=a_2a_3a_4\ldots$; it is odd
  otherwise. Then $\mathcal C(a)=a/2$ for even $a$, which the print calls
  operation "0", and $\mathcal C(a)=(3a+1)/2$ for odd $a$, operation "1".
- Part (ii) maps every $a\in\mathbb Z_2$, "rational integer or not", to the
  sequence of its operations. With $a^{(1)}=a$ and
  $a^{(k+1)}=\mathcal C(a^{(k)})$, the $i$-th symbol of $\mathbf c(a)$ is
  $a^{(i)}\bmod2$, so $\mathbf c(a)=\mathbf c(a)_1\mathbf c(a)_2\ldots$ is a
  point of $A^\infty$.

Both parts refer to the print's [7] and [17], which are
[[lagarias_1985_generalizations/_index|Lagarias (1985)]] and
[[terras_1976_stopping_time_problem/_index|Terras (1976)]]. The definition
ends with the sentence "$\mathbf c$ is an isometry (see [7], [17])": the
isometry property is asserted by that citation, and the report gives no
argument for it.

**In the corpus's terms.** $\mathcal C$ is the shortcut map $T$ on
$\mathbb Z_2$, and $\mathbf c$ is its parity map, the $Q_\infty$ of the
Collatz literature: the first symbol of $\mathbf c(a)$ is the parity of $a$
itself, and the $i$-th is the parity of $T^{i-1}(a)$. The print's example
before the definition is the trajectory $3,5,8,4,2,1,2,1,\ldots$, whose
parities begin $1,1,0,0,0,1$.

**Proposition 31** (p. 15), printed directly after. With the shift
$\sigma(a)=(a_2,a_3,\ldots)$, its inverses
$\sigma_\alpha^{-1}(a)=(\alpha,a_1,a_2,\ldots)$ and the shift commutator
$[\sigma,f]\,(a)=\sigma_\alpha^{-1}\circ f^{-1}\circ\sigma\circ f(a)$, where
$\alpha=f(a)_1$ is the symbol that $\sigma$ shifts out (Definitions 11 and
12, p. 8), the shift commutator of $\mathbf c$ is

$$
[\sigma,\mathbf c]\,(a)=a\quad\text{for even }a,\qquad
[\sigma,\mathbf c]\,(a)=3a+2\quad\text{for odd }a.
$$

The print's proof is two lines, one for each parity, and was followed here:
$\mathbf c(a)$ is its first symbol $\alpha$ followed by
$\mathbf c(\mathcal C(a))$, so shifting and applying $\mathbf c^{-1}$ returns
$\mathcal C(a)$, and putting $\alpha$ back as the lowest digit gives
$2\,\mathcal C(a)+\alpha$, which is $a$ for even $a$ and $3a+2$ for odd $a$.

**Read depth.** Claims checked: Definition 30 and Proposition 31 were read
clause by clause on the page image of p. 15, with Definitions 1, 2, 11 and
12 for their notation. The isometry property of $\mathbf c$ is taken by the
print from its references and was not checked here. Nothing here is
independently reviewed.

## Bears on

- [[../wiki/research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_realization/_index|L527's unexplored-leads door]]
  names this definition, with
  [[canales_chacon_vielhaber_2004_isometries_shift_commutators/theorem_34|Theorem 34]],
  as the printed separation of the parity map from its shift commutator. The
  definition supplies the object: the door's `c=Q_infinity` is the print's
  $\mathbf c$, on all of $\mathbb Z_2$ and for the shortcut map. The door
  uses it as a warning for instrument design, and nothing consumes it.

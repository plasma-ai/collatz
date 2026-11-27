---
name: research/g0_cycles/higher_support_literal_descent/repairs
desc: "Exact failures of surplus, zero sums, affine extensions and grouped resets, with a higher-support bridge and a live full-conductor selector."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:34:45Z
---

# research/g0_cycles/higher_support_literal_descent/repairs

***

The [[research/g0_cycles/higher_support_literal_descent/_index|whole-source sketch]]
needs full ordinary closure and strict primitive-rank descent. Each
failure below concerns its stated construction or implication, not
the whole cycle statement.

## Arithmetic supply is not target supply

A primitive conductor fiber can be a singleton. Exact enumeration of
each cell gives these witnesses, unique up to rotation among primitive
words with the displayed conductor:

| Word | Totals | Conductor |
| --- | --- | --- |
| (1,2,3,2) | (4,8) | 25 |
| (1,1,2,2,1,1,3,3) | (8,14) | 11 |
| (1,1,3,1,2,1,3,3) | (8,15) | 73 |
| (1,1,2,2,1,2,1,3,4) | (9,17) | 29 |

Thus uniform partner surplus is false on rational sources. Carry
intervals do not guarantee integral words either: the six carries
of shape $(3,5)$ are $19,23,29,31,37,49$, omitting interior odd
multiples $25,35,45$ of determinant five.

The ordinary offset-59 source $(1,2,1,2,1,3)$ has maximum 559.
Its full same-shape ordinary cell has six maxima
$559,571,751,775,967,1399$, hence no strict maximum descent from
that source. These are finite cell statements, not assertions about
the hypothetical ordinary unit-offset fiber.

The stronger zero-sum repair with more than h positive equal-shape
blocks also fails. The
[[theory/g0_cycles/L2533_positive_block_zero_sum_lift/_index|seven-block offset counterexample]]
has ten proper ordered zero sums modulo $h=5$, but no ordinary proper
selection in any order. Full target divisibility, rather than a
shortage of blocks or a zero exponent, is missing. Only extra
unit-forcing arithmetic could reopen this implication for the
intended ordinary unit source.

## Affine extensions lose closure or rank

Use the V,W,P,E words on the sketch page. The reverse dictionary
sends $V_1V_2$, of conductor 233, to $W_1W_2$, of conductor
$1631=7\cdot233$. The exact peak bound survives, but the ordinary
offset-233 control loses integrality.

The successful $H=(71x-177)/32$ dictionary for $V_r$, $r\ge2$,
does not tolerate inserted short blocks or resets. On all
$V_1^sV_rE^t$ with $0\le s\le12$, $2\le r\le15$, $0\le t\le4$,
it gives a literal same-shape target only for $s=t=0$. This is a
bounded failure of this law, not of every dictionary.

For $A_r=V_1V_r$, three common dyadic maps working literally for
$A_2,A_3,A_4$ are

$$
(\alpha,\beta)=
(825/1024,5569/1024),\quad
(275/256,1771/256),\quad
(2475/2048,17731/2048).
$$

Each fails literalness at $A_5$. All three also fail rank on
$A_2A_4^{16}$, whose coprime primitive totals are $(200,317)$.
The source minimum exceeds 6307; its maximum is strictly between
24882 and 24883, while every target maximum is strictly between
63396 and 63397. Thus a large-entry restriction does not repair these
maps. The exact words and maps reconstruct all values without stored
decimal approximations.

At slope $71/32$, even arbitrary dyadic translation cannot repair
the rational source $V_1V_2$: its complete same-cell,
conductor-compatible lower-maximum target set consists of the
necklace $v=(1,2,1,2,1,2,2,2)$. At every target rooting,
$\beta=y-(71/32)(1807/233)$ has denominator $7456=32\cdot233$.
This rules out this slope on this rational source only.

## The eight-support mixed bridge

Full-row transport survives that affine failure. Take
$e=V_1V_2=(1,1,3,1,1,2,1,3)$ and $v=(1,2,1,2,1,2,2,2)$.
Their phases are respectively

$$
\frac{(1807,2827,4357,1663,2611,4033,3083,4741)}{233},\qquad
\frac{(1907,2977,2291,3553,2723,4201,3209,2465)}{233}.
$$

Two complete certificates in L2530's notation are

$$
\gamma=0,\quad c=(56,-6,25,-24,38,-24,14,-17)/62,
$$

and

$$
\gamma=1,\quad c=(180,-68,56,-148,100,-86,76,-48)/31.
$$

Both use all eight actual source phases, have denominator coprime
to $D=1631$, and preserve every edge and the return. The maximum
drops from $4741/233$ to $4201/233$. For the ordinary offset-233
control, scale the constant correction as well as the phases by 233.
This is a literal closed repair, not merely an integer seed. It does
not supply a target for every source.

## Grouping resets fails twice

For run sum R and N blocks, $P^RE^N$ is not a supplier. The following
rows compare maximum carry numerators over a common D:

| Source runs | Totals | D | Source maximum numerator | Grouped maximum numerator |
| --- | --- | --- | --- | --- |
| (1,1,1,3) | (16,26) | 24062143 | 535282307 | 575582399 |
| (1,1,1,6) | (22,35) | 2978678759 | 492159166219 | 521537933287 |
| (1,1,1,1,2,3) | (24,39) | 267326277407 | 6305926356835 | 8564274349855 |

These include coprime totals and odd gcd three. At source runs
$(1,1,1,1,1,7)$, totals $(30,48)$ and $D=75583844616007$,

$$
G_{\rm source}=49,\qquad G_{\rm inverse}=7,\qquad G_{\rm grouped}=91.
$$

Grouping raises the maximum and loses a second factor of seven.
A congruence modulo seven is not full conductor preservation.

## Full placement remains live

Instead enumerate $P^{t_1}E\cdots P^{t_N}E$ with nonnegative runs
of sum R, retain exactly those whose carries are divisible by the
full source G, and minimize primitive rank. Four exact repairs are:

| Source V runs | Target W runs | Totals | Target primitive period |
| --- | --- | --- | --- |
| (1,1,1,3) | (0,3,0,3) | (16,26) | 8 |
| (1,1,1,6) | (1,3,2,3) | (22,35) | 22 |
| (1,1,1,1,2,3) | (0,3,0,3,0,3) | (24,39) | 8 |
| (1,1,1,1,1,7) | (2,2,2,2,2,2) | (30,48) | 5 |

In the coprime row the maximum falls from
$70308452317/425525537$ to $50390355649/425525537$. In the last row
the target maximum is $557/13$ and $G_{\rm target}=5814141893539$,
divisible by 49.

The [[theory/g0_cycles/L2532_full_conductor_binary_placement/_index|uniform placement claim]]
remains open. Its finite first test succeeds on all 89,312 singular
primitive sources in the declared cells, after enumeration of
6,007,232 binary target necklaces. Every target is literal and every
comparison uses the original primitive source. No tested source is
ordinary with unit forcing; the census proves no universal supplier.

## Controls and the remaining boundary

The controls include $3x-1$ through 5 and 17, $5x+1$ through 13 and
17, the corresponding negative $3x+1$ cycles, and offset 59.
Full-row transport permits the valid $5x+1$ maximum descent 83 to 43
and no other accepted same-shape control descent. H closes only on
the original cycle for the 17 control and its negative counterpart.
The binary selector returns only the original rank on the $3x-1$
cycle through 5 and no positive ordinary target on the other named
control shapes. Coprime totals are included throughout.

These tests prevent silent false exclusions; they do not establish
the V-grammar supplier outside its hypotheses. The remaining live
link is full-G placement, followed by independent arbitrary-source
coverage. The
[[research/g0_cycles/higher_support_literal_descent/evidence/_index|evidence entry point]]
recomputes the constructions, displayed failures and controls.

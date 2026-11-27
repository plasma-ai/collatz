---
name: theory/g0_cycles/L8634_normalized_first_one_residue_cover/_proof
desc: "Five coupled residual bits close 80 parameter classes of the C=2 first-one cancellation interface, uniformly in valuation, odd parameter and ordinary height."
created: 2026-10-29T10:40:00Z
updated: 2026-10-29T10:40:00Z
---

# theory/g0_cycles/L8634_normalized_first_one_residue_cover/_proof

***

## One residual at its two actual cuts

Put $s=t+7=2j+2$, $G=3^{16m}$ and

$$V=-\frac{15(G-1)}{17G\,2^{t+6}}.$$

By the literal seam in
[[theory/g0_cycles/L8629_first_left_one_interfaces/_index|L8629]], after the
initial $16m+1$ pure right rows, at phase $B$,

$$Y_{\rm crit}-1=2^s\,3G(v-V).\tag{1}$$

After the left's $j$ twos and its first one, its actual value and phase are

$$W=2+3^{j+1}v,\qquad O_1.\tag{2}$$

Both equations contain the same ordinary positive $v$. The left cut
has time $j+1$; the right cut has time $16m+1$. No equality of those
times, nor an independent choice of residues, is used.

Let $F_t=(3^{16\cdot2^t}-1)/2^{t+6}$. Then $F_0=672605\equiv29\pmod{32}$
and $F_{t+1}=F_t+2^{t+5}F_t^2$. Thus $F_t\equiv29\pmod{32}$ for all
$t\ge0$. The binomial expansion and $G\equiv1\pmod{32}$ give

$$V\equiv29n\pmod{32},\qquad
3^{j+1}\equiv3^{(t+7)/2}\pmod{32}.\tag{3}$$

Here $-15/17\equiv1\pmod{32}$, and three has order eight modulo 32.
Therefore the two units depend only on $n\pmod{32}$ and $t\pmod{16}$.

## Complete five-bit decision rule

For each odd residue $v\pmod{32}$, read (2) at phase $O_1$ with five
bits of precision. A forced forbidden exponent is a left failure.
Otherwise, if $v\not\equiv V\pmod{32}$, put $r=v_2(v-V)<5$ and
$u=s+r$. Literal iteration of (1) about the fixed point one gives:

| Case | Native right continuation from the seam | Accepted price Q |
|---|---|---:|
| u even | $(u-2)/2$ twos, then exponent at least 3 | $r-1$ |
| u odd, $h=(u-1)/2$ odd | h twos, then a forbidden one in phase T | r |
| u odd, h even | h twos and one allowed one, reaching $Z$ in phase $O_1$ | $1+r$ before the next tail |

In the third case the new right value is

$$Z=2+3^{h+2}G\frac{v-V}{2^r}.$$

It is fixed modulo $2^{5-r}$ by the same five bits and $G\equiv1\pmod{32}$.
Read its native grammar until the known precision ends or a failure
is forced. A further accepted tail of $C$ divisions followed by failure
has price $Q=1+r+C$. If the remaining bits cannot decide a failure,
the residue stays unresolved. In particular $v=V\pmod{32}$ stays
unresolved unless the earlier left test has already failed.

For clarity, reading a k-bit odd residue means computing $3x+1$ modulo
$2^k$. If its known valuation is a forbidden exponent, stop. A residue
zero modulo $2^k$ proves an exponent at least three only when $k\ge3$.
An allowed exponent $a<k$ consumes exactly a bits and updates the phase.
No decision is made from an unknown bit.

Exhausting these rules over the sixteen odd residual classes gives:

| t modulo 16 | n modulo 32 with a complete cover |
|---:|---|
| 1 | 1,5,9,11,15,19,23,25,29,31 |
| 3 | 3,5,11,13,19,21,25,27,29,31 |
| 5 | 1,7,17,19,21,23,25,27,29,31 |
| 7 | 3,5,7,11,13,17,19,21,27,29 |
| 9 | 3,7,9,13,15,17,21,25,27,31 |
| 11 | 3,5,9,11,13,15,19,21,27,29 |
| 13 | 1,3,5,7,9,11,13,15,17,23 |
| 15 | 1,3,5,11,13,19,21,23,27,29 |

This is a finite modular exhaustion, reconstructed with the full
per-residue decisions by `normalized_interface.py`. The program checks
the displayed table and never counts an unresolved leaf as complete.
The identities (1)--(3) lift each table row to all ordinary $t,n,v$
in its stated class.

## Confinement through the actual failure

Every right-failure entry has $Q\le4$. A left-failure entry fails within
at most three further rows after the first one. Before that failure,
the conservative bound $Q\le8-e$ follows from at most $j+4$ rows.
Since $m\ge2$, $e\ge51$, both

$$11e-20>80,\qquad16e-40>80$$

hold. Thus
[[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|L8631 confines every accepted prefix]]
up to whichever failure occurs first. Long right stretches are paid by
the actual subtraction $2j$ in $Q$, not by resetting the carry height.

For odd $t$, interface (I) of L8629 is impossible. Its non-interface
exclusion handles every other first-one position; its all-two subcone
handles the remaining case. If the initial left phase has the wrong
parity for this $j$, interface (II) is impossible too. This proves the
stated conclusion for both entrance phases of the corresponding initial
states. It does not classify later internal resets.

## A short direct infinite-family proof

Take $t\equiv15\pmod{16}$ and $n\equiv1\pmod{32}$. Then $j$ is
even, $3^{j+1}\equiv27$, $V\equiv29$, and $W\equiv2+27v\pmod{32}$.
If the left takes a one from $O_1$, $v\equiv3\pmod4$, so $r=1$.
The right takes $j+1$ twos and tries a forbidden one in phase $T$,
at price one. If the left takes a two, its phase $T$ requires a second
two. Those two native twos require $W\equiv1\pmod{32}$, equivalently
$v\equiv13\pmod{32}$. Then $r=4$ and the right takes $j+2$ twos
before an exponent at least three, at price three. Every other residue
has already failed the left grammar. This proves the whole infinite
family without relying on the rest of the table.

## Evidence and boundary of the result

The replay performs all 128 parameter-class tests, 1536 remote modular
identity checks, and 7680 original-coordinate failure/price checks.
It also rebuilds 24 complete original-cylinder covers for the direct
family at $t=15,31,47,63,95,127$ and $n=1,33,65,321$.

The other 48 classes retain their precise surviving $v$ residues in the
regenerated certificate. The first is
$t=1\pmod{16},n=3\pmod{32},v=25\pmod{32}$. Twelve adaptive first
tests in that class complete with at most 17 residual bits and $Q\le15$;
they do not settle its uniform continuation. An ordinary open pair and
a local residue cover supply neither source half-conductor. The full
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|seeded cone bound]] remains open.

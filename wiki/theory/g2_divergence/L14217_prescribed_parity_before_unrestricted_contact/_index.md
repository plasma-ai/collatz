---
name: theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact
desc: |
  Any nonempty parity word can end a distinct segment on which
  exactly two positive starts through 4n/3 ever visit each site.
  Even with the same initial parities and window odd count, the
  sum of periods divided by window length can tend to zero or one.
  The starting integers vary.
tags: []
sources: []
id: L14217
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2. A departure
  bit is the parity before the step. For every nonempty binary
  word w of length L with D-1 zeros, put k=L+9D+10 and
  N=2^(512k). At least N/(10*2^(k+1)*3^32) odd n in
  [N,2N) with n=1 mod 3^32 have first k bits 1^(7D+9) 0 1^(2D) w,
  distinct sites through k and odd T^k n, and for each 0<=i<=k
  the positive integers x<=4n/3 with T^s x=T^i n for some
  integer s>=0 are exactly n and (4n-1)/3. For every length-t
  word u with z zeros and 9z+19<=t, w=1^(t-9z-19) u places u
  at dates [t,2t) with k=2t. For integers r>=1 let P_r(u)
  minimize the sum of periods of at most r nonempty consecutive
  pieces partitioning u. For a piece of length l, a period
  is an integer 1<=p<=l giving equal bits at distance p
  whenever both are in the piece.
  For t=20*2^q, integer q>=4, two such choices with identical
  first t bits before u and 18*2^q ones in u give respectively
  P_r(u)<=20 and P_r(u)>=t-r*(20*(q+1)-1) for every r.
  Thus for each fixed r the two ratios P_r(u)/t tend to zero
  and one as q tends to infinity. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:15:07Z
updated: 2026-12-22T23:22:16Z
---

# theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_proof|_proof]]: A dyadic denominator forces enough even steps in every
long inverse history. Cut 32 odd returns beyond the
prescribed odd count and sum first crossings over the cuts.
Count late targets by a fractional moment on complete binary
periods. Use aligned blocks to separate the two period costs.

[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence/_index|evidence/]]: Check the inverse and counting constants, six lifted cuts
per suffix, a stopped class at eleven extra trits and the
two period examples at order four.

***

**An arbitrary parity word can occur before contact with any smaller
start, even when the complete list of visitors through $4n/3$ is
prescribed at every site.**

## Statement

On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$. The bit at
date $i$ is $T^i n\bmod 2$. A power of a bit denotes repetition.
Write $|w|_0$ for the number of zeros in $w$.

**(1) Prescribing the suffix.** For any nonempty binary word $w$ set
$$
 D=1+|w|_0,\qquad k=|w|+9D+10,\qquad N=2^{512k}.
$$
At least $N/(10\cdot 2^{k+1}3^{32})$ odd integers $n\in[N,2N)$
with $n\equiv1\pmod{3^{32}}$ have all of the following properties.
Their first $k$ bits are
$$
                    1^{7D+9}0\,1^{2D}w .
$$
The sites $n,Tn,\ldots,T^k n$ are distinct and $T^k n$ is odd.
At **each** integer $0\le i\le k$,
$$
 \{x\in\mathbb Z_{>0}: x\le4n/3,\ T^s x=T^i n
                      \text{ for some integer }s\ge0\}
                  =\{n,(4n-1)/3\}.                              \tag{1}
$$

**(2) Periods on a doubling window.** Any word $u$ of length $t$
with $z$ zeros and $9z+19\le t$ can occupy $[t,2t)$ in (1).
Take $w=1^{t-9z-19}u$. Then $k=2t$ and
$\lfloor\log_2 n\rfloor=1024t$.

For a piece $v$ of length $l$, a period is an integer $1\le p\le l$
with $v_i=v_{i+p}$ for $0\le i<l-p$. For integers $r\ge1$ let
$P_r(u)$ be the least sum of periods over partitions of $u$ into
at most $r$ nonempty consecutive pieces. For $t=20\cdot 2^q$,
integer $q\ge4$, there are two choices $u_0,u_1$ giving identical
bits on $[0,t)$ and $18\cdot 2^q$ odd departures on $[t,2t)$,
with
$$
 P_r(u_0)\le20,\qquad P_r(u_1)\ge t-r\big(20(q+1)-1\big)          \tag{2}
$$
simultaneously for all $r$. Each choice has the supply of starts
in (1). For fixed $r$ the ratios to $t$ tend to zero and one,
respectively.

## What it says

The incoming time $s$ is unrestricted. The second visitor in (1)
reaches $n$ in two steps. With the same source formula, the
same first half of the word and the same multiplier on the
second half, the normalized period cost can approach either
extreme.

## What it does not give

The starting integer varies with the word. In (2), $T^t n\ge n$
by (1), so its binary logarithm is at least $1024t$. The examples
give no control over arbitrarily late windows on one fixed orbit.
They do not exclude escape or a second cycle.

## What was on file and what is new

[[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|L13878]]
counts avoidance of smaller visitors through the first halving
after a rise. The
[[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_proof|signed images in L13915]]
use the exact dyadic denominator after the first zero. That law
concerns smaller visitors prime to three for starts $4\bmod27$.
Indeed $4+27v$ has the smaller visitor $3+24v$ in three steps,
as in [[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_index|L13879]].
L14072 bounds the increment in contact density on another run of
ones. L14065, L14067 and L14068 sample continuations of copied
parities.

Choosing the
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|least ancestor of a marked site in L14061]]
excludes smaller visitors but can change the path to the mark.
Here the argument retains the entire prescribed word, counts the
starts for each prescription and identifies all visitors up to
$4n/3$, including those larger than $n$. This permits the
comparison in (2).

**The search behind "new".** The comparison used the ledger,
theory and research pages and library cards on 2026-12-22.
Search terms included “first contact”, “smaller visitor”,
“least ancestor”, “prescribed suffix”, “prescribed parity”,
“sum of periods”, “4n/3”, “7D+9” and “9D+10”. This compares
the stated results within the corpus. There was no literature
search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. The construction and
period examples come from working arguments on unrestricted
visitors. Two readers (Astra), distinct from the writers of
those arguments and the author of this card, checked the inverse
cuts, the arrival cutoff $192k$ and the two block words. The author
derived the estimates and both constructions in the
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_proof|proof]].
No independent verification record or formal proof is filed.

**Dependency roles.** The proof is elementary and self-contained.
The other claims above serve only for comparison.

## How to verify

Check the nonvanishing of the integer discrepancies, the
multiplicity at each residual source after 32 extra odd returns
and the count of distinct late targets. For (2), check the
alignment argument in both directions. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence/main.py
~~~

The [[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence/_index|finite checks]]
cover the constants and examples of the cuts and words. The
conclusion at unrestricted visitor times requires the proof.

## Roadmap

The finite construction is complete. To force a proportional
saving in period cost on a fixed least escape would require
further information about that same orbit.

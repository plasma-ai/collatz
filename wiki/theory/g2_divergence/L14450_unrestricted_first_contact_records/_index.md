---
name: theory/g2_divergence/L14450_unrestricted_first_contact_records
desc: |
  A uniform total variation bound for the first date reached by
  a smaller start, the reference prefix and the shortest incoming
  word. Both dates are unrestricted. The error is absolute within
  each prescribed binary and ternary class.
tags: []
sources: []
id: L14450
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Fix integers
  b>=1 and p,d>=0. Draw x uniformly in any nonempty class in
  [2^b,2^(b+1)) given p initial departure parities and a residue
  modulo 3^d. Record the first i>=0 with T^i x=T^s y for some
  positive y<x and s>=0, the first i departure bits of x and
  the first incoming forward word in order of length s then
  lexicographically with 0 first. Give absence a separate symbol.
  For comparison extend the prescribed bits by independent fair
  bits. Independently draw one ternary integer z with the given
  low d trits and independent uniform remaining trits. Compose the
  indicated branches to get g_i u+C_i for a reference prefix of
  length i and G u+C for a candidate incoming word of length s
  with q ones. Take the same record using the first i and first
  word passing 2^s(g_i z+C_i-C)=0 mod 3^q and either G>g_i or
  (G=g_i and C>C_i). This comparison record is finite almost
  surely. For alpha=log_3 2, eta=1+alpha log_2 alpha+
  (1-alpha)log_2(1-alpha), the total variation distance is
  O(2^p 3^d 2^(-eta b)/sqrt(b)) with an absolute constant.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T02:48:19Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14450_unrestricted_first_contact_records

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_proof|_proof]]: Truncate both dates by counting how long each visitor survives.
Mark every change from failure to success. Bound the extra
marks and compare adjacent tests on each binary prefix.

***

**One random ternary integer and a fair parity continuation
approximate the full first contact record in each prescribed
class, with no deadline on either path.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. A departure
bit is the parity before the step. Use binary logarithms and put
$$
 \alpha=\log_3 2,\qquad h=-\alpha\log\alpha-(1-\alpha)\log(1-\alpha),
 \qquad \eta=1-h .
$$
For integers $b\ge1$ and $p,d\ge0$, prescribe the first $p$
departure bits and a residue modulo $3^d$. Put $D=2^p3^d$.
Draw $x$ uniformly among the integers satisfying both conditions
in $[2^b,2^{b+1})$, assuming the sample is nonempty.

Record the least $i\ge0$ such that
$$
                 T^i x=T^s y,\qquad 1\le y<x,\quad s\ge0
$$
for some integers $y,s$. Include the first $i$ departure bits
of $x$ and the first witnessing word of $s$ departure bits of
$y$. Read both words forward. Order incoming words first by
length and then lexicographically with $0$ before $1$. Allow the
empty word. Use a single symbol for no contact ever.

For comparison, append independent fair bits to the prescribed
bits. Independently choose one $z\in\mathbb Z_3$ with the
prescribed low $d$ trits and independent uniform higher trits.
Use this same $z$ at every date. Compose the branches
$u\mapsto u/2$ and $u\mapsto(3u+1)/2$ in the indicated order.
Write $g_i u+C_i$ for the reference prefix of length $i$,
and $Gu+C$ for a candidate incoming word of length $s$ with
$q$ ones, so $G=3^q2^{-s}$. Use the same record with the
meeting condition replaced by the two tests
$$
 \begin{aligned}
 &2^s(g_i z+C_i-C)\equiv0\pmod{3^q},\\
 &G>g_i\quad\text{or}\quad (G=g_i\ \text{and}\ C>C_i).
 \end{aligned}                                                   \tag{1}
$$
The first test uses inverses of powers of two modulo powers of
three. The second compares rational numbers in the real order.

The comparison record is finite almost surely. The laws $P$ of
the integer record and $Q$ of the comparison record satisfy
$$
                 d_{\rm TV}(P,Q)\ll D\,2^{-\eta b}/\sqrt b        \tag{2}
$$
with an absolute constant, uniformly over all the data.

## What it says

The estimate applies to any event in the record, including
absence through a specified date. It gives convergence for
$D=o(2^{\eta b}\sqrt b)$ even when the prescribed bits and
trits vary with $b$. The record retains both lengths and all
bits up to the meeting on each path.

## What it does not give

The bound is absolute. It need not resolve the probability
of a rare record relative to its size. It does not force a
smaller visitor at a particular positive integer.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]]
gives a contact density at a fixed date on a progression with
unrestricted visiting time.
[[theory/g2_divergence/L14068_first_contact_through_a_copied_prefix/_index|L14068]]
uses a common ternary input for the first date and word through
a copied prefix under a conditioned continuation law.
[[theory/g2_divergence/L14186_delayed_first_contact/_index|L14186]]
counts starts avoiding contact through specified deadlines.
The latter two comparisons use the finite-place rational Subspace
Theorem. Here the sample is uniform in a prescribed class in
an octave. The bound controls the joint record over all dates.
Counting changes between consecutive tests avoids paying for
every earlier ternary test at every final binary prefix.

**The search behind "new".** On 2026-12-23 the comparison
covered the ledger, theory and research pages and library cards
for “first contact”, “first incoming”, “smaller visitor” and
“unrestricted visitor”. The comparison concerns these sampling
laws and error bounds. No literature search was made.

## Standing

Proved at tier 0. The argument comes from working notes on first
contact in arithmetic progressions. A separate Astra reader checked
the two unrestricted dates and the count of ternary classes
independently of this writeup. No independence from the writers
of the notes is assumed. The [proof](_proof.md) derives the
estimates, including the bound on repeated use of a source.

**Dependency roles.** The proof is self-contained. The
[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_proof|three-block count in L14059 (3)]]
is derived here with a variable terminal interval. The other
claims above serve as comparisons.

## How to verify

Check the slope separation through the cutoff, then count
how many starts one long visitor can serve before it drops
below itself. For a change from success to failure, check
uniqueness of both the start and the date for a given source.
Finally sum the ternary class discrepancies using the full
sample size on each binary prefix.

## Roadmap

To detect a visitor on a single prescribed infinite path would
require control beyond the absolute error in (2).

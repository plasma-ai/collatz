---
name: theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/evidence
desc: |
  Exact checks of window minima and Theorem R on all short tapes, the first
  three height thresholds, the small prime orders of the inverse step, a
  compact path on 275250 binary digits, the scale of sampled compact
  multipliers for two and eight digits, and the orbit of 8.
tags: []
sources: []
created: 2026-12-11T16:32:52Z
updated: 2026-12-11T17:13:09Z
---

# theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/evidence

[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|..]]

[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/evidence/main.py|main.py]]: ...

***

## What is checked

[The evidence program](main.py) checks finite parts of
[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|L13777]]
using integers and fractions. Both modes run all seven checks.

1. **Window centers.** For $h=1,2$ enumerate all $8^{2h}$ possible starts
   below $8^{2h}$ by the integer map. Check uniqueness of the digit window,
   both modular deposits and the range $[0,72^h)$ of its center. On every
   binary tape of length 8 and octal tape of length 4, replay the least
   nonnegative start and its translate by $8^L$. At every fitting window the
   actual center must exceed or equal the enumerated least center and be
   congruent to it modulo $72^h$. Quick mode uses tape lengths 6 and 3.
2. **Theorem R.** On every nonempty binary tape through length 6 and octal
   tape through length 3, search successive positive multipliers for the first
   numerator in $[-2G,G]$. Separately search positive $q$ for the least
   $\max(q,|Y|)$ outside that cone. A witness with $q=1$ bounds the search
   by $8^L$, so only the two representatives nearest zero can improve it.
   Replay both witnesses, check $G_*\nu\le8^L\le3G_*\nu$, and compute the
   maximum of $(8^L+P)/G$ by enumerating every $G$ that could improve it.
   Its ratio to $\nu$ must be in $[1/3,3]$ and its value must bound the
   least integer entrance above 1 from below. Both constant words are
   included. On the zero word $\nu=8^L$ although $a_w=0$. Full mode covers
   126 binary and 584 octal tapes. Quick mode covers 30 and 72.
3. **First height thresholds.** At every $d=40,80,\ldots,14040$, compare
   the three bounds with 8. For the count, write
   $J=\lfloor(8^{2h+m}-1)/(256n^2 9^m)\rfloor$. The comparison is
   $2^d<J^{16}$. For the single-frequency test set
   $I=\lfloor(8^{2h+m'}-1)/(128n 9^{m'})\rfloor$. The comparisons are
   $I\ge1$ for $r=1$ and $2^d<(I+1)^{50}$ for $r=H$.
   The maxima between jumps of $h$ occur at the left endpoints. The first
   crossings must be $14040,760,7880$ in that order.
4. **Prime divisors in the inverse proof.** Factor $9^s-8^s$ at
   $1\le s\le4$, enumerate the orders at $5,7,17,29,31$, and check the
   rational upper bound on the averaged kernel. At 17 and 31 compare the
   selected orbit phases with a regular polygon in turns. The distance bound
   $2\pi<8$ suffices for the strict comparisons.
5. **One compact certificate.** Interleave three binary tracks of respective
   lengths $379,383,419$. Track $i$ is the indicator of the squares modulo
   its modulus, including zero. Let $v_i$ put one period of that track in
   positions congruent to $i$ modulo 3, with zeros in the other positions.
   The entrance fraction is
   $\sum_i A(v_i)/(9^{|v_i|}-8^{|v_i|})$, since each summand is the fixed
   point of its period. Reduce the sum and replay all $275250$ digits for
   $d=262144$. Its denominator $G$ has $11216$ bits, every numerator
   including the endpoint is integral and in $[0,G]$, and
   $\lfloor\log_2(8^{275250}/G)\rfloor=814534$.
6. **Fair binary and octal samples.** For each $L=45,90,180,315$ and each
   alphabet $0,\ldots,b$ with $b=1,7$, generate three words by uniform
   draws with the seeds in the program. Compute the least positive
   multiplier of either parity giving a path in $[0,bG]$ through the end.
   In terminal coordinates let $D'=9^L$ and $r=-8^{-L}A(w)\bmod D'$.
   Such a path exists exactly when $[(r-b)/D',r/D']$ contains a fraction
   with denominator $G$. A search between adjacent fractions finds the
   least denominator. When the bracketing fractions have determinant one,
   each strictly intermediate fraction is a positive integral combination
   of their two vectors in lowest terms. The first mediant in the closed
   interval therefore minimizes the denominator. Each of the 24 minima
   lies strictly between $3^L/16$ and $16\cdot3^L$. Quick mode uses $45,90$.
7. **Negative control.** On the octal orbit of 8 at $d=20000$, exact
   comparisons force $B>2^{d/16}$ and $|U(r)|>1/2$ for every $1\le r\le H$.
   Section 2 of [the proof](../_proof.md) applies its kernel with
   $K=1+\lfloor Q/(16nO_{h+m})\rfloor$ here since the states are
   nondecreasing and the program verifies $K-1\le R$. On the first six
   digits every interval fails the test for gain greater than 8, even
   allowing both parities. On 32 digits, take the first odd $G$ with
   $GO_{32}\ge9^{32}$. Backtrack from $GO_{32}-9^{32}$ and verify a path
   in $[0,7G]$ with $8G-P_0=8^{32}$. Thus the entrance correction gives
   exactly 8. On the two-digit prefix the program also checks the signed
   cone witness $(7,-8)$, for which the same correction matters.

## What the run cannot show

The threshold computation concerns the sizes of the bounds. It does not
certify the few-coefficients hypothesis on any tape at those lengths.
The sample of compact denominators gives a comparison at four lengths.
Exhaustion of short words tests Theorem R and the window arithmetic.
The inverse step for large $d$, the equivalence, and the all-length control
on the orbit of 8 rest on the proof. The hypotheses of the inverse step
require $T>8$, since a one-digit prefix with $G=1$ has gain 8. Hence
$t\ge11$ and $d\ge110000$, and no tape meeting them is known. That step
is not tested on any instance. The universal exponential lower bound
for rational followers remains open.

## How to run

From the repository root run

```sh
.venv/bin/python -O \
  wiki/theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/evidence/main.py
```

Append `--quick` for the smaller ranges. Both modes take seconds and return
a nonzero exit status on a failed check.

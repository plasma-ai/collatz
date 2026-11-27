---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/arithmetic
desc: |
  Direct affine proof of the signed repetend predictor, exact unread-seed
  quotient, full-word realization, layer decomposition, phase maxima and
  resonant Fourier coefficient.
tags: []
sources: []
created: 2026-10-27T10:28:19Z
updated: 2026-10-27T10:28:19Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/arithmetic

***

All proofs here are author-recorded. The construction and its finite use are
on the [localization page](_index.md).

## Affine identity and quotient

Iterating the literal shortcut recurrence gives

\[
 2^t x_t=a^{K_t}n+C_t,\qquad
 C_t=\sum_{j=1}^{K_t}a^{K_t-j}2^{\tau_j}.
\]

Put \(M=a^{K_t}\). Since 2 is invertible modulo \(M\), the numerator
\(V_t=MS_t=\sum_j a^{K_t-j}u_j(t-\tau_j)\) is an integer congruent to
\(x_t\) modulo \(M\). Thus \(R_t=M\{S_t\}=[x_t]_M\). Reduction
modulo 2 gives \(R_t\equiv E_t-N_t\), since every power of \(a\) is odd.
Writing \(x_t=Mq_t+R_t\) proves

\[
 w_t\equiv N_t+E_t+q_t\pmod2.
\]

The next normalized iterate is

\[
 \frac{x_{t+1}}{a^{K_{t+1}}}
 =\frac{q_t}{2}+\frac{R_t}{2M}+\frac{w_t}{2a^{w_t}M}.
\]

The last two terms belong to \([0,1/2)\): their sum is at most
\((M-1+1/a)/(2M)\) on an odd step, and at most \((M-1)/(2M)\) on an
even step. Therefore \(q_{t+1}=\lfloor q_t/2\rfloor\), including negative
\(q_t\), and \(q_t=\lfloor n/2^t\rfloor\). This proves the exact
quotient law and both signed horizons. Zero remains fixed at every clock.
For \(n\geq0\), the first time \(x_t<a^{K_t}\) is exactly the first
time \(n<2^t\). For \(n<0\), the first time \(-a^{K_t}\leq x_t<0\)
is exactly the first time \(|n|\leq2^t\). When either onset clock is
nonzero, the immediately preceding quotient has the wrong parity for the
final fixed or anti-fixed relation. These are also the permanent-tail onsets.

## Carry update and full-word dictionary

Modular halving sends each old residue to

\[
 u_j\longmapsto\frac{u_j+a^j(u_j\bmod2)}2.
\]

An odd step appends \((a^{K_t+1}+1)/2\) at the new level. Hence, for every
word, not just for a realized orbit,

\[
 S_{t+1}=\frac{S_t+E_t+w_t}{2}
              +\frac{w_t}{2a^{K_t+1}},\qquad
 N_{t+1}=\left\lfloor\frac{N_t+E_t+w_t}{2}\right\rfloor.
\]

For the second equality, the fractional addition after extracting \(N_t\)
is strictly less than \(1/2\), by the same least-residue bound. On a fixed
tail \(N_t+E_t+w_t\) is even. On an anti-fixed tail it is odd, so the
floor subtracts one from the numerator before division.

There is a unique integer \(r_t\in[0,2^t)\) realizing each length-\(t\)
word. To see this without an infinite-adic premise, start with \(r_0=0\).
Congruent integers modulo \(2^h\) have the same next parity and their
images are congruent modulo \(2^{h-1}\). Thus every integer representative,
including a negative one, follows the same prescribed finite prefix.
The two lifts of a representative modulo \(2^{t+1}\) differ by \(2^t\).
Their first \(t\) parities agree, and their time-\(t\) endpoints differ by
the odd integer \(a^{K_t}\), so exactly one has the demanded next parity.
The quotient law on \(r_t\) shows its endpoint lies in \([0,a^{K_t})\).
It is therefore \(R_t\), and its parity is \(p_t\). Consequently

\[
 r_{t+1}=r_t+2^t(w_t\mathbin{\mathrm{XOR}}p_t).
\]

If \(w_t=p_t\) for all \(t\geq T\), these representatives freeze at
\(r_T\), and the entire word is the word of that nonnegative integer.
If \(w_t=1\mathbin{\mathrm{XOR}}p_t\) for all \(t\geq T\), then
\(r_t=r_T+2^t-2^T\), and the entire word is the word of \(r_T-2^T<0\).
The converse implications follow from the quotient law. In particular this
is the existing tape forecast itself, rather than an additional forecast
constraint. An arbitrary finite word does not acquire an infinite exclusion.

## Layers and lift averaging

If \(u_j=\sum_{i<j}d_i a^i\), then \(u_j\bmod2=\bigoplus_{i<j}(d_i\bmod2)\).
For \(j>i\), the digit \(d_i\) is determined by \(u_j\bmod a^{i+1}\),
which is \([2^{-k}]_{a^{i+1}}\). Rearranging this finite sum gives exactly
the layers on the localization page, with the restriction \(j>i\).

For base 3, 2 has order 2 modulo 3 and
\(v_3(2^{2\cdot3^i}-1)=i+1\). For base 5, its order modulo 5 is 4 and
\(v_5(2^{4\cdot5^i}-1)=i+1\). Each valuation follows by induction from
the binomial expansion of \((1+a^{i+1}v)^a\), with \(a\nmid v\), starting
from \(4-1=3\) or \(16-1=15\). These facts prove the stated periods and
show that inverse powers traverse all units.

The \(a\) lifts of \(r\) from modulus \(a^{J-1}\) have parity characters
\((-1)^{r+\ell a^{J-1}}=(-1)^r(-1)^\ell\), so their mean is
\((-1)^r/a\). For \(J\geq2\), all lifts of a unit are units, and the
three lifts are encountered over one base-3 period.

Define the old-layer statistic with arbitrary phases by

\[
 D_J(\tau_1,\ldots,\tau_J)
 =\frac{1}{P_J}\sum_{k=0}^{P_J-1}
       \left(\bigoplus_{j=1}^J b_j(k-\tau_j)\right),
 \quad b_j(k)=[2^{-k}]_{3^j}\bmod2,\quad P_J=2\cdot3^{J-1}.
\]

Any phase choices can be ordered as actual old odd times by adding periods.
This statistic freezes those times; it is not an orbit-density bound.

Half a period replaces every unit by its negative, flipping its least-residue
parity. A shift by \(P_J/2\) flips every \(b_j\), so for odd \(J\) the
density is exactly \(1/2\), for every phase choice. For even \(J\), put
\(s_j=(-1)^{b_j}\). Averaging the top layer over its three lifts gives

\[
 1-2D_J=\frac13\,
 \frac1{P_{J-1}}\sum_{k=0}^{P_{J-1}-1}
 \left(\prod_{j<J}s_j(k-\tau_j)\right)s_{J-1}(k-\tau_J).
\]

For the exact finite maximization, translate all phases so
\(\tau_{J-1}=0\). Each other phase may be reduced modulo its half-period
when maximizing the absolute mean; an omitted half-period flips only the
overall sign. Thus only 1, 27 and 59,049 reduced phase combinations are
needed at \(J=2,4,6\). Exhausting them, and checking the maximizing words
over the full unreduced period, gives:

| \(J\) | Period | Maximum number of ones | Maximum density | Maximizing phases |
|---:|---:|---:|---:|---|
| 1 | 2 | 1 | \(1/2\) | \((0)\) |
| 2 | 6 | 4 | \(2/3\) | \((1,0)\) |
| 3 | 18 | 9 | \(1/2\) | \((0,0,0)\) |
| 4 | 54 | 34 | \(17/27\) | \((0,0,0,7)\) |
| 5 | 162 | 81 | \(1/2\) | \((0,0,0,0,0)\) |
| 6 | 486 | 284 | \(142/243\) | \((0,0,0,0,0,79)\) |

The checker also compares unreduced exhaustive maxima for \(J\leq3\).
These finite maxima neither control the changing number of past odd steps
nor account for the carry \(N_t\).

## Resonant coefficient

On all residues modulo the odd number \(M\), the parity character is simply
\(f(r)=(-1)^r\). The normalized discrete Fourier coefficient is a geometric
sum:

\[
 \widehat f(h)=\frac{2}{M(1+e^{-2\pi i h/M})},\qquad
 |\widehat f(h)|=\frac1{M|\cos(\pi h/M)|}.
\]

Its maximum occurs at \(h=(M\pm1)/2\) and equals
\(1/(M\sin(\pi/(2M)))\), tending to \(2/\pi\), not to zero. The finite
calibration computes the full transform for \(M=3^J,5^J\), \(J\leq6\).
This transform is over all residues, not the unit orbit alone.

At a resonant frequency,
\(e^{2\pi i hR/M}=(-1)^R e^{\pm\pi iR/M}\). On a positive fixed tail
\(R=x_t\) and \(R/M\to0\): this follows from
\(x_t/M=n/2^t+\sum_j1/(a^j2^{t-\tau_j})\), by splitting the latter
sum at a fixed odd index and bounding its remaining geometric tail. If
there are only finitely many odd times, the finite sum tends to zero directly.
Thus the resonant phase reads parity itself up to a vanishing factor. Its
persistent coefficient provides no cancellation theorem along the orbit.

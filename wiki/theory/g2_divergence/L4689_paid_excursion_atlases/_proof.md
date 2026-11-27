---
name: theory/g2_divergence/L4689_paid_excursion_atlases/_proof
title: Proof of the paid excursion atlases
desc: The variable-depth reset, its complete arithmetic guards and three finite-state continuation proofs.
tags: []
sources: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Proof of the paid excursion atlases

***

## Exact recurrence with a variable excursion depth

Let I=110, and write

    U(r,d)=I^r 1^d 0,       r>=6, d>=0.

Thus U(r,0)=W_r. At a block boundary keep the actual source relation

    y=a(x+5)+q,             a=(p/2^k)3^delta.

Here p is a positive odd integer, 0<=k<=18, delta is an integer and q
is a rational with odd denominator. The three graphs below use k=4 or 10.

Both x and y belong to their fixed original positive integer orbits. A formal
q is an auxiliary reference and never replaces either original. The input
block implies the exact integral identities

    x+5=2^(3r) u,
    2^(d+1)(x'+5)=3^(2r+d) u+c_d,
    c_d=9*2^d-4*3^d.

In particular the second identity includes every required ternary congruence;
the binary guard at the next boundary is x'+5=0 modulo 2^18. Put

    K=3r-k,
    q_K=T^K(q),   o=O_q(K),
    e=delta+o-2r-d,
    v=q_K-p*c_d*3^e,
    q'=T^(k+d+1)(v),
    delta'=e+O_v(k+d+1).                         (ER)

Here rational T is evaluated only on odd-denominator rationals. The first K
actual output parities agree with those of q because the other summand in y
is divisible by 2^K in the 2-adic valuation. After these K steps,

    y_K=p*3^e*2^(d+1)(x'+5)+v.

The next-boundary guard makes its first summand divisible by 2^(k+d+1) for
k<=18. Hence the next k+d+1 output parities are those of v. This proves (ER)
with the actual source, including cancellation of the displayed odd
denominators through the exact input identity above. The resulting endpoint
is y'=p*3^(delta')*(x'+5)/2^k+q'.

If q has entered {-5,-7,-10} by time 18-k, adding one to r adds three
reference steps and exactly two reference odd steps. Thus q_K, e and the
last k+d+1 output letters are independent of r. This proves every-r
transitions, rather than extrapolating a finite list of r values.

## Three originally paid continuation theorems

For each row below let n be a positive integer whose whole input future is
an infinite concatenation of U(r,d), with r>=6 and d in the displayed set.
If n diverges, the stated fixed original m is positive, J9-cheaper than n,
divergent, and H2. The three rows are separate theorems; their alphabets
cannot be united by changing sources at later boundaries.

| Allowed d | k,p | Original m | States (delta,q) | Full output D bound |
| --- | --- | --- | --- | --- |
| 0,3 | 4,13 | (13n-15)/16 | A=(0,-5), B=(1,-13) | 12 |
| 0,4 | 10,631 | (631n-1965)/1024 | A=(0,-5), B=(1,-13) | 15 |
| 0,5 | 10,835 | (835n-945)/1024 | A=(0,-5), B=(1,-14) | 30 |

All three original formulas are m=p(n+5)/2^k-5. The initial I^6 implies
n+5 is a positive multiple of 2^18. Thus m is a positive integer, m<n,
and d(m)=d(n)=2. This proves strict payment at the original with exponent
nine, without any later acquisition or rational replacement.

For the first two rows, either state goes to B on d=0 and to A on the
nonzero d. For the third row, either state goes to A on d=0 and to B on
d=5. These assertions follow by (ER). In the first row, in particular,

    A -- I^r 1110 / I^(r-1) 1011110 --> A

for all r>=2 whenever the next guard is supplied. Its finite induction
identity is 1101110 / 1011110, with

    a=13/16, b=-3/4,   y+1=a(x+1)+b.

This directly repairs the depth-three departure of the 15/16 source with
a different source paid before the entire input run. It does not refresh
the source at the departure.

Here is a compact complete check of the output words for the three graphs.
The first 3r-k output letters are the q reference, whose odd runs have length
at most two. They end in 11, and their initial odd run has length at most
two. Their remaining suffixes are as follows, independent of r and of the
choice of the two states.

| k,p | d=0 suffix | Nonzero-d suffix |
| --- | --- | --- |
| 4,13 | 10011 | 01011110 |
| 10,631 | 11010111001 | 010101111101110 |
| 10,835 | 11110001100 | 0101011111111110 |

The prefixes are long enough to contain a zero, even at r=6. Counting runs
inside these suffixes and across the two interfaces gives whole-future
output odd-run bounds 4,5,10 respectively, including adjacent block
boundaries. Therefore the respective complete D bounds are 12,15,30.
At the cofinal block boundaries the source slopes lie in {p/2^k,3p/2^k}
and q lies in a fixed finite set. Input divergence consequently forces
source divergence. This completes each restricted continuation proof.


## Standing and controls

These are three separate languages and three fixed originals. The ternary
tables fail the native signed and quinary substitutions. The algebra uses
the literal negative reference cycle {-5,-7,-10} and the displayed integral
input identities; neither a rational shadow nor a finite positive completion
is substituted for an original. The proofs are author-recorded.

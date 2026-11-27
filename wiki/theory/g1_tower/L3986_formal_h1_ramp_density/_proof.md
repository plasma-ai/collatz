---
name: theory/g1_tower/L3986_formal_h1_ramp_density/_proof
desc: "A recurrent formal H1 and DIV* word has odd density two thirds, without an asserted integer realizer."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:13:09Z
---

# theory/g1_tower/L3986_formal_h1_ramp_density/_proof

***

For a Boolean word with infinitely many zeros let d_t be the number of
remaining ones at t (zero at an even letter), and put B_t=3d_t-2t.
A position is pd precisely when B_t>=B_u for every u>=t.
H1 means that for every V there is K such that t>=K and pd(t)
imply d_t>V. These are the positional conventions of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]].
Use O_N,S_N,P_N and DIV* as defined there.

Take

    w=1^2 0^1 1^4 0^2 1^6 0^3 ...,

with block n equal to 1^(2n)0^n. Its start is
t_n=3n(n-1)/2. For n>=2 the start score is

    B_(t_n)=6n-2t_n=-3n^2+9n,

strictly decreasing with n. The highest subsequent start score after
block n begins is B_(t_(n+1))=6-2t_n. At offset i in its odd run,

    B_(t_n+i)=6n-2t_n-5i.

Every later point in that same run has a smaller score; every even
point is beaten by the next start. Thus the pd offsets are exactly

    0<=i<=floor((6n-6)/5),

and their depths are at least

    2n-floor((6n-6)/5) >= (4n+6)/5 -> infinity.

The word satisfies H1 with recurrent pd times. Its odd density is
exactly 2/3 in the limit, strictly below 37/50. It also has DIV*: at the end
of n blocks,

    O=n(n+1), T=3n(n+1)/2,
    3^O/2^T=(9/8)^(n(n+1)/2) -> infinity.

Within-block fluctuations have logarithmic size O(n), whereas this
growth is quadratic in n, so the product tends to infinity along all
times, not just the displayed endpoints. Since the positional S_N is
nonnegative, P_N(1+S_N) also tends to infinity.

This is a formal H1/DIV* word, **not** a positive integer realizer and
not a refutation of L527. It refutes a 37/50 lower bound on the odd density of formal H1
words. A bound proposed only for actual integer H1 orbits is a different
claim and cannot be deduced by silently applying a formal density assertion.

The explicit recurrence of pd positions removes any vacuity issue.
The counts and pd window are checked for blocks 2 through 100.
The infinite conclusions follow from the displayed formulas, not
from that finite check. No integer realization of this word is claimed.
In particular neither the positive integer conjecture nor its signed
or multiplier-five controls are decided by this formal construction.

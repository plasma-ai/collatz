---
name: theory/models_computation/source_elimination/L10026_early_ternary_donation/_proof
desc: "A native four-step merger with an exact ternary discount, including j=25 modulo 27 in the prescribed family."
tags: []
sources: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10026_early_ternary_donation/_proof

***

Use the native shortcut T. The congruence n=27 modulo 48 makes n
odd and divisible by 3, so R=n+1 is already canonical. The integer
m=8n/3+1 is positive. Its shifted value has the canonical normalization
Q=(m+1)*(2/3)^r. Thus Q is positive, even and 3-free, and Q-1 reaches
m in exactly r native O letters.

## Native words and complete price

Since n=11 modulo 16 its next four letters are OOEO. Writing n=27+48k
gives m=73+128k, whose next seven letters are OEOOOEE. Affine
composition yields

    T^4(n)=(27n+23)/16=T^7(m).

Consequently the complete head clock is 7+r, not 7. In terms of the
unchanged original price,

    Q=(8R-2)/3*(2/3)^r.

For R>=2 the cases r=0,1,2 all give Q>=R: it is enough to check
r=2, where Q-R=(5R-8)/27>0. For r=3,

    Q=(64R-16)/81 < 64R/81 < R,

and additional normalization only decreases Q. Also r>=3 is
equivalent to 27 dividing m+1, which is equivalent to n=60 modulo 81.
Combining this with n=27 modulo 48 gives exactly
n=1275 modulo 1296. The example n=1275 has m=3401, r=5, Q=448,
and common value 2153 at clocks 4 and 12.

Under H(R), the hypothesis that all cheaper canonical heads terminate,
this literal merger proves that each original on the guard terminates.
H(R) supplies no merger on the complementary originals.

## Specialization to the exponential family

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the original's integrality and entry]].
In particular n is divisible by 3 and n=-5 modulo 2^30; hence its
binary guard above is automatic. Put N0=181549864782 and
DN=188286357654=2*3^23. Direct substitution gives

    m_j+1=(2^39*2^(N0+DN*j)-3054839192054)/3^24.

Lifting powers of 4 gives v3(2^DN-1)=24. In the expansion
(2^DN)^j=(1+(2^DN-1))^j, terms of degree at least two are divisible
by 3^48. After division by 3^24 they vanish modulo 27. Exact modular
exponentiation for the constant and linear terms gives

    m_j+1 = 13+20j modulo 27.

The retained evidence calculates both coefficients as residues of the
displayed integers, with no approximation to the enormous original.
It follows that r>=3 exactly when j=25 modulo 27.

The donor reaches the common value three steps later than n, with
one extra O in the seven-letter word. Continuing along the same native
orbit, its head reaches the chart 3^A-10 at clock N+39+r, with
A+24+r O letters. At j=25 one has r=3, giving total count A+27.
No normalization clock is discarded and the price is still n+1.

## Checks and controls

The finite evidence replays 300 ordinary n=27+48k, their canonical
heads, and all clock and price identities; it evaluates 32 parameter
values for the ternary guard. The proof above supplies uniformity.
On n=1275 the 3x-1 source begins OEEE and the 5x+1 source OEEO.
The same proposed donor words and terminal equalities fail for those
controls. Their positive cycles therefore defeat a generic transfer
of the conclusion.

This is an infinite guarded family of originally priced mergers. The
guard has a nonempty complement and supplies no exhaustive selection
rule for that complement.

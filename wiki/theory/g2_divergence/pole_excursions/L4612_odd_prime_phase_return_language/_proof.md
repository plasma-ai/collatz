---
name: theory/g2_divergence/pole_excursions/L4612_odd_prime_phase_return_language/_proof
title: An odd-prime guard gives a paid recurrent phase language — argument
desc: Exact argument and scope of L4612.
tags: []
sources: []
created: 2026-10-27T00:38:47Z
updated: 2026-12-09T08:21:53Z
---

# An odd-prime guard gives a paid recurrent phase language — argument

***

Fix the ordinary ternary shortcut map. Let
$P_n(t)=3^{O_n(t)}/2^t$, $K_n(t)=(T^t(n)+1)/P_n(t)$ and
$D_n(t)=\max_{s\ge0}(3v_2(T^{t+s}(n)+1)-2s)$.
Use the exact words
`U=11110111000`, `V=011`, `Z=11101110001`. They satisfy

$$
T_U(x)+17=\frac{2187}{2048}(x+17),\qquad
T_V(x)+10=\frac98(x+10),\qquad
T_Z(x)+25=\frac{2187}{2048}(x+25).
$$

Set $\mu=2187/2048$. The literal negative itinerary from $-225$ to $-17$
has 29 steps. Prefix it by seven ones to obtain

`B=111111111111010010101001001110111000`.

Its length is $q=36$, its weight is 23, and $P_0=3^{23}/2^{36}$.
Direct composition gives

$$
T_B(n)+17=P_0(n+30859/2187).
$$

For an actual positive input with prefix $B$, put $x_0=T^q(n)$.
Negative integers or rationals below specify finite parity cylinders;
the original sources in every ordinary conclusion are positive integers.


## Odd-prime phase matching

The bad binary shadow is -1801/9, while repetition of U makes
the same input close to -17 in the ternary coordinate. Match these
two shadows to two different phases of the same negative cycle:

    A(x)=-17+9(x+17)/206,
    A(-17)=-17,          A(-1801/9)=-25.              (8)

The denominator is forced by the difference of the shadows:
(-17)-(-1801/9)=1648/9 and (-17)-(-25)=8. Their ratio is 9/206.
This is an arithmetic choice of the endpoint, not a larger blind
binary word census.

The actual guard is 103 | x0+17, together with the already supplied
binary guard. It is preserved by U. With one original smaller
m=A(x0),

    T^(11k)(m)=A(x_k),
    K_m(11k)=(9/206)P0 K_n(q+11k)
                 +16(9/206-1)/(2187/2048)^k.         (9)

The gap is negative and the leading coefficient is below 0.06.
At the original n, the odd-prime condition is simply n=6 mod103;
this follows from x0+17=P0(n+30859/2187).
The original-source inequality is also explicit. With
A0=(9/206)P0, the source is

    m=A0*n+A0*(30859/2187)-17.

The displayed fractions give 1/32<A0<0.06 and an intercept strictly
between -17 and zero. The original twelve-one guard implies n>=4095,
so every integral source of this form satisfies 0<m<n.

The shared `odd_guard` evidence imposes this guard by the displayed
CRT lift of the same input parity word in the F counterfamily of L4611. On each one
new ordinary n, it compares the old source F(x0)=(9x0-247)/16 and the new A source.
For r=32,64,128, all forty full input envelopes are twelve, the old
F output still obeys the lower bound 33r-852+22k, and every new A full
output envelope is at most twelve. The new local outputs have at
least 853,1210,1914 bits respectively. All three input and companion
histories are explicitly convergent.

This is a passing finite test. The CRT changes n between fixtures
and cannot install the guard on the fixed hypothetical n. No occurrence
of n=6 mod103, or of the required binary entry, has been proved.


## Exact phase bridges and a recurrent state

The phase edges are constructed arithmetically. For a state
F_(c,a)(x)=c+a(x-c), choose an ordinary negative cycle phase b and
solve R=c+(b-c)/a. Follow the two negative rational histories R,b.
If they meet at a common negative cycle phase, the resulting finite
words give an affine edge. Its endpoint slope is a*3^(O_out-O_in).
The ordinary use of this edge requires its actual input word and
terminal integer guard, exactly as for the old pole bridges.

For c=-17, a=9/206, choose b=-91, R=-15397/9. The paired histories
meet at -61 after 65 steps. Five common steps rotate the center to
-17. This gives a 70-step entry into

    G(x)=-17+243(x+17)/206.                           (10)

Its input and output weights are 40 and 43. For G choose b=-41 and
R=-3025/81. The histories meet at -61 after 23 steps and the same
five-step rotation gives a 28-step return to G, with words

    input  1111111010111000011110011000,
    output 1110001111011100011110111000.

Both weights are seventeen. The 70-step entry words are

```text
input  1100011111010101111111111011010101000101001110110001001010011110011000
output 1000111101110001111011100011110111000111101110001111011100011110111000
```

The checker derives both edges from the
negative rational pairs and checks the affine polynomials coefficient
by coefficient. U is also a G-to-G edge. The 103 guard carries along
these edges, and a terminal odd input guard supplies the factor two.
Equivalently, the entire paired affine identity and terminal integrality
certify the whole literal output cylinder.

Twelve U blocks pay each 28-step return; sixty-five initial U blocks
pay the entry after B. Arbitrarily many additional U repetitions are
allowed. Every output block and crossing run has depth at most four.
Thus the infinite token language has D_output<=12; if a least divergent
H2 source actually realizes this language with the original entry,
the one original smaller companion is divergent and H2. At recurrent
G cuts its positive slope transfers divergence. Its normalized leading
coefficient remains (9/206)P0; the positive G gap is divided by a
multiplier tending to infinity, so it does not erase the strict margin.

One ordinary test uses eight returns with different U-padding lengths.
It has 2,373 paired steps after B and a 2,421-bit original source.
The same original companion is paid at all nine recurrent endpoints.
The first eight input cuts are globally pd of depth four; the last
is the deliberate depth-five terminal guard. All full output envelopes
there are at most twelve. Both actual original orbits reach one.

This is a proper guarded language, without actual-source coverage. At the
integral G state x=189, y=226, the input has depth one and full D=3.
Neither U (initial depth four) nor the 28-step return (initial depth
seven) can start there. This is a counterexample to local completeness
of those two token choices. It is not a claim that x=189 is reached
from the paid original entry on a divergent orbit.


## Literal guards and the whole language

Let $E_i,E_o$ be the 70-step entry and $H_i,H_o$ the 28-step return.
For any word $w$ of length $L$, weight $O$, and affine carry $C$,
$T_w(x)=(3^O x+C)/2^L$. Since $3^O$ is odd, a positive integer $x$
follows $w$ if and only if this affine expression is an integer. This
follows from the unique residue modulo $2^L$, or by induction on the
first parity bit. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

The identities are $T_U A=A T_U$, $T_{E_o}A=G T_{E_i}$,
$T_U G=G T_U$, and $T_{H_o}G=G T_{H_i}$. In both exceptional input
words, the value of $C+17(2^L-3^O)$ is a multiple of 103. For $E_i$
this follows from its rational start $-15397/9$, whose difference from
$-17$ is a multiple of 206 divided by 9; for $H_i$ the denominator is
81 and the same argument applies. Thus each word preserves
$103\mid x+17$. Their weights exceed the respective denominator powers
of three, so these are integer divisibilities.

At every token boundary the next input token starts with one; hence
$x+17$ is even. Together with the preserved odd-prime guard this makes
$A(x)$ or $G(x)$ an integer. The whole-word affine identities and this
terminal integrality force the displayed output words literally on
the same original positive integer $m=A(x_0)$. No intermediate division
chooses a new source.

The full paired language is
$U^e E_i (U^{p_1}H_i)(U^{p_2}H_i)\cdots$ on the input after $B$,
with output $U^e E_o (U^{p_1}H_o)(U^{p_2}H_o)\cdots$,
where $e\ge65$ and $p_j\ge12$. A tail of $U$ repetitions is also
allowed. Its output tokens end with zero and every output run has length
at most four, including token joins; therefore $D_m(t)\le12$ for every
output time. The minimum prefix multipliers, including the empty prefix, are

| Input word | Minimum prefix multiplier | Final multiplier |
|---|---|---|
| B | 1 | P0 |
| U | 1 | 2187/2048 |
| E_i | 3^40/2^70 | 3^40/2^70 |
| H_i | 3^17/2^28 | 3^17/2^28 |

These are finite exact comparisons over the displayed words. The
inequalities P0*mu^65*3^40/2^70>=1 and mu^12*3^17/2^28>1
pay every input prefix and each complete group. Additional U factors
increase the multiplier since mu>1. These inequalities also give
all-time multiplier divergence within this particular grammar, so the
positive G gap divided by the output multiplier tends to zero.

All intermediate affine states range over the finitely many positions
of $U,E,H$ and have positive slope. If the fixed ordinary input diverges,
the same original output therefore diverges. Its bounded output depths
give H2 directly. With $0<m<n$, this contradicts the least divergent
H2 source property. This is conditional on the whole actual grammar
and its original 103 guard, neither of which is supplied for an arbitrary
source.


## Controls

For the unchanged words, the residuals of the identities
T_U(x)+17=P_U(x+17), T_V(y)+10=P_V(y+10), and
T_Z(y)+25=P_Z(y+25) are respectively

* ternary +1: 0,0,0;
* ternary -1: -2363/1024, -5/2, -3475/1024;
* quinary +1: -633343/1024, -39/2, -936703/1024.

These are exact, checked residuals. Equal-count time compression alone
also exists for cousins; it is not the separating premise. The fixed
negative centers, literal positive-integer guards, complete future
depth bounds, and source budget are the premises used here. In the
signed map the corresponding negative cycles become positive cycles,
so transporting the centered identities would not exclude them. The
ordinary ternary cutoff also uses 27<32.

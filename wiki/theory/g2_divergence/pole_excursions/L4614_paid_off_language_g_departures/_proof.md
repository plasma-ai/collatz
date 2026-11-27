---
name: theory/g2_divergence/pole_excursions/L4614_paid_off_language_g_departures/_proof
title: "Paid guarded departures can defeat present and later fixed cuts \u2014 argument"
desc: "Guarded G departures, nested pole bursts and their original costs."
tags: []
sources: []
created: 2026-10-27T02:59:36Z
updated: 2026-10-27T02:59:36Z
---

# Paid guarded departures can defeat present and later fixed cuts — argument

***

Let $T(x)=x/2$ on even ordinary integers and $T(x)=(3x+1)/2$
on odd ones. Write $P_n(t)=3^{O_n(t)}/2^t$,
$K_n(t)=(T^t(n)+1)/P_n(t)$, $d(x)=v_2(x+1)$, and
$D_n(t)=\max_{u\ge0}(3d(T^{t+u}(n))-2u)$. A bounded full-envelope
subsequence is the H2 condition. Negative rationals with odd denominator
are used only to specify finite binary cylinders; every claimed ordinary
history has fixed positive original sources.

## Original words and payment

The constants used below are

    B = 111111111111010010101001001110111000,
    U = 11110111000,
    E_i = 1100011111010101111111111011010101000101001110110001001010011110011000,
    E_o = 1000111101110001111011100011110111000111101110001111011100011110111000.

The original input prefix is B U^65 E_i U^12; the output prefix from m is
U^65 E_o U^12. L4612 supplies these literal paired identities and the
original condition n=6 mod103. L4613 supplies the full terminal completion.
Every source in a claimed finite family is an ordinary positive integer;
the original m is fixed through its entire history.

## A paid G entry that immediately leaves the two-token language

Retain the exact L4612 notation:

    U = 11110111000,          mu = 2187/2048,
    B = 111111111111010010101001001110111000,
    q = 36,                  P0 = 3^23/2^36,
    A(x) = -17+9(x+17)/206,
    G(x) = -17+243(x+17)/206.

Let E_i,E_o be L4612's 70-step entry words, of weights 40,43. Use the SAME
ordinary original source n=6 mod103 and m=A(T^36(n)), with input prefix

    B U^65 E_i U^12.

At its end the input clock is t=953 and the output clock is s=917. The
original output is in state G. Its source coefficient is

    gamma = (9/206)P0 = 847288609443/14156212207616 < 3/50.

Choose the rational input shadow

    R = -253/27,       G(R) = -8.

Its actual rational itinerary is

    -253/27, -122/9, -61/9, -29/3, -14, -7, -10, -5, -7, ...

Thus its preperiod is 10110 and its cycle is 101. In contrast the output
shadow takes 000 to -1 and then remains at that odd fixed point. This is an
off-language input of depth one, not an initial U or H return token.

For any integer r>=2 append the input word

    10110 (101)^r 11111.                                      (G1)

Use the completion lemma with h=6. It supplies ordinary convergent positive
sources at arbitrarily large height, preserving the original A guard and
every preceding L4612 entry. In particular m is one fixed integer on each
whole history, not a restarted tail source. The initial twelve-one guard
gives n>=4095; the original source formula gives 0<m<n.

The minimum multiplier through 10110 and one cycle is 81/128. Exact rational
comparison gives

    P0 mu^77 (3^40/2^70) (81/128) > 1.

The already checked B and entry prefixes, all U repetitions, and every
prefix of (G1) therefore keep the entire original input multiplier >=1.
The terminal completion itself eventually contracts, as a convergent
completion must; no all-time no-descent condition is asserted for it.

At time t the complete input envelope is exactly D_n(t)=3. The preperiod
has initial depth one, and its depth-two run begins at offset two. Each
cycle has maximum crossing run two. The last run, including the terminal
five ones, has length six and starts at offset 3r+4, contributing
18-2(3r+4)=10-6r<=-2. The zero terminal envelope just proved accounts for
the entire remaining ordinary future.

The input agrees with R to exactly 3r+6 binary digits: after the r cycles
the first terminal one agrees and the next differs. Since v2(243/206)=-1,
the output agrees with -8 to exactly 3r+5 digits. After three even steps
it therefore has EXACTLY 3r+2 consecutive odd steps. Consequently

    D_m(s) >= 3(3r+2)-2*3 = 9r,       D_n(t)=3.              (G2)

This disproves a uniform output-depth bound at the paid G entrance, even
with the actual original odd-prime guard, the specified entry, full input
pd status, and every original finite prefix paid. It strengthens the local
x=189 missing-token example only in that precise respect. It does not
refute a divergent-source-conditioned eventual exit theorem.

## The same source stays paid through the specified burst

Write Py=P_m(s), Kx=K_n(t), and alpha=243/206. Exact coefficients give

    K_m(s) = gamma Kx + 16(alpha-1)/Py.

The next three output steps are even, depositing (1+2+4)/Py=7/Py. All the
following odd steps deposit zero. Thus throughout that long odd run

    K_m = gamma Kx + (16(alpha-1)+7)/Py.                      (G3)

Here Py>1, Kx>=n+1>=4096, and 16(alpha-1)+7=1017/103<10. Hence the full
original price ratio in (G3) is below 3/50+10/4096<1/10, uniformly in r.
At the explicit candidate exit

    e = s+3r+1

the output has depth exactly four and its original price is still paid.
What is NOT established for every completion is D_m(e)<=12: its complete
future can raise the envelope. A shallow present depth is not a full-depth
certificate. This is the exact point at which the all-parameter derivation
stops.

For four small CRT lifts, the full future was computed exactly with the
ordinary cutoff and also followed to one. The SAME original n,m was used
for both the bad entrance and the later exit:

| r | full input D at t | full output D at s | later exit delay | full exit D | exit bits |
|---|---|---|---|---|---|
| 32 | 3 | 288 | 97 | 12 | 1118 |
| 64 | 3 | 576 | 193 | 12 | 1271 |
| 128 | 3 | 1152 | 385 | 12 | 1576 |
| 256 | 3 | 2304 | 769 | 12 | 2184 |

The ratio K_m(e)/K_n(t) is about 0.0598527768 in each row, with its exact
fraction retained. These are convergent finite examples. They supply no
cofinal output family on a fixed divergent original source.

The entire forward histories of these four pairs contain NO further
synchronous G return after s. The checker extends their eventual 1,2 cycles
and exhausts every preceding time. Those cycles themselves cannot satisfy
206(y+17)=243(x+17). Thus a universal claim that every paid G departure
returns to G is false on ordinary convergent histories; yet a paid full-D
exit occurs in all four. A return to the named state is not necessary for
the direct consumer. The divergent-source-conditioned return statement is
still unproved, not refuted by these examples.

## The depth-four candidate can fail a second time

Use the notation and the original source construction in
L4613 and the original words above. In particular the input prefix is

    B U^65 E_i U^12,

of length t=953, its original companion has output time s=917, and the
relation at that cut is G(x)=-17+243(x+17)/206. The SAME original source
m=A(T^36(n)) is used throughout. Its normalized coefficient is

    gamma = 847288609443/14156212207616 < 3/50.

The first bad departure had shadow R=-253/27, output G(R)=-8, and, for
parameter r, candidate exit e=s+3r+1 of present depth four. To test its
uncontrolled future, fix r=16, put k=3r-2=46, and require the output at
that candidate to shadow b=-689. After the initial three even steps and
k odd steps, exact inversion gives the input shadow

    R* = -253/27 + (1648/243)(2/3)^46(-688)
       = -20180989884219743491137469/2153693963075557766310747.

Every rational has odd denominator here. Literal rational parity
iteration, checked with exact fractions, gives:

* R* takes a preperiod I of length 79 to -10, followed by the cycle 011.
* G(R*) takes a preperiod J of length 79 to -1, followed by all ones.
* At output time 49 its value is -689. That integer has present depth
  four and takes another 30 steps to -1.
* I starts with `10110 (101)^16 11111`. Thus this is within the earlier
  finite r=16 family, including its five final prescribed ones; it changes
  only the future that the first candidate did not control.

The complete words are

    I = 1011010110110110110110110110110110110110110110110110111111001111100110110110100,
    J = 0001111111111111111111111111111111111111111111111111100101100101001011001000000.

Their full affine coefficients are recomputed in the executable evidence. The common original padding is sufficient without alteration:

    min_{prefixes of I 011} P = 81/128,
    P0 mu^77 (3^40/2^70) (81/128) > 1.

For every q>=1, append I(011)^q11111 to the original input prefix. Use
the proved ordinary convergent-completion lemma with source residue 6
modulo 103 and terminal full envelope zero. This supplies arbitrarily
large positive n with the same original guard. The resulting m is a
positive integer below n, and all prefixes of the displayed input word
have original multiplier at least one. The terminal completion is not
asserted to preserve that multiplier bound forever.

The input's FULL envelope at t is exactly three. Checking the fixed
preperiod establishes its contribution; a 011 cycle has maximum run two
and contracting envelope discount. The terminal five ones join the last
two cycle ones to make a run of seven, at offset 77+3q, whose contribution
is 21-2(77+3q)<0. The zero terminal envelope accounts for every later step.

At that cut the input agrees with R* in exactly 79+3q binary digits:
the final first one differs from the cycle's next zero. G has binary
valuation -1, so after its 79-step preperiod the output has an odd run of
EXACTLY 3q-1. Consequently, at the first depth-four candidate,

    d_m(s+49) = 4,
    D_m(s+49) >= 3(3q-1)-2*30 = 9q-63.              (P1)

Thus the unproved universal assertion D_m(s+3r+1)<=12 is FALSE. Its
failure remains compatible with a later exit on the same original orbit.

## The actual off-language affine bridge

The 79-step pair supplies more than its shadow calculation. Its input
and output weights are 52 and 59, and exact comparison of both affine
coefficients gives the whole-word identity

    T_J(G(x))+1 = (3^12/206)(T_I(x)+10).             (P1a)

On the actual positive guarded history, write X=T_I(x), Y=T_J(G(x)).
The paired block input 011/output 111 sends the state

    Y+1 = a(X+10)

to the same relation with slope 3a, since

    T_011(X)+10 = (9/8)(X+10),
    T_111(Y)+1 = (27/8)(Y+1).

Thus after h such actual blocks,

    Y_h+1 = (3^(12+h)/206)(X_h+10).                 (P1b)

The families above realize h=0,...,q-1 before their terminal guard.
Both the integral relation and the actual binary words are checked.
An h-block continuation requires v2(X+10)>=3h+1. It cannot continue
forever from a fixed ordinary positive X: X+10 is a fixed positive
integer. The family increases X and the guarded precision with q.

The complete original cost equation at these states is particularly
simple. The normalized coefficient a_h P_n/P_m remains gamma, so

    K_m = gamma K_n + 9 gamma/P_n.                  (P1c)

Each 011 block increases K_n by 1/P_n and multiplies P_n by 9/8. The
decrease of 9 gamma/P_n exactly cancels the increase of gamma K_n.
The output's K is constant, as it must be on its all-odd blocks. These
are arbitrarily long paid finite excursions with slopes growing as
3^h. They are a countercontrol on a universal bounded-slope or
bounded-discrepancy inference from payment alone, not an ordinary
infinite no-exit orbit.

There is also a useful forced ternary guard at the first candidate.
At the G entrance write x+17=206u, so y=243u-17. After its three even
steps, y'+1=9(27u-1)/8 has ternary valuation exactly two. After the
following 46 odd steps, the actual candidate therefore satisfies

    v3(y_candidate+1)=48.                           (P1d)

Although it approximates -689 to arbitrarily high binary precision,
it does not have the ternary valuation of -689+1. The exact ordinary
guard is checked in every retained fixture. Binary shadow agreement
must not be mistaken for agreement at the odd prime.

## The second burst is still paid

Let Py=P_m(s) and Kx=K_n(t). As before,

    K_m(s) = gamma Kx + 16(243/206-1)/Py.

The exact sum of even-step reciprocal multipliers through J is

    S_J = 62040954147135461534159/8862938119652501095929
        < 7.01.

Therefore at its end, and throughout the ensuing second odd run,

    K_m = gamma Kx + [16(243/206-1)+S_J]/Py.         (P2)

The bracket is less than ten, Py>1, and Kx>=4096. Thus the complete
original ratio stays below 3/50+10/4096<1/10. This charges the whole
transient, including both the first run and the second approach to -1.

The second present-depth-four candidate is s+74+3q. It need not be a
full-depth exit for every completion: (P1)'s lesson applies again. On
the following four explicitly retained ordinary CRT lifts it is the
FIRST full-D<=12 exit after s. Both ordinary n and m reach one, separately
verified by their entire positive trajectories.

| q | full input D | full D at s+49 | first full exit delay | full exit D | exit bits |
|---|---|---|---|---|---|
| 32 | 3 | 225 | 170 | 12 | 1209 |
| 64 | 3 | 513 | 266 | 12 | 1361 |
| 128 | 3 | 1089 | 458 | 12 | 1666 |
| 256 | 3 | 2241 | 842 | 12 | 2274 |

The all-q argument guarantees convergence of the input completion only.
It does not infer companion convergence, a full-depth second exit, or
arbitrary-source occurrence from the four finite checks.

## Controls and coverage scope

For R=-253/27, the first step is -122/9 for 3x+1 but -131/9 for 3x-1
and -619/27 for 5x+1. The latter two values are odd, so the displayed
input word fails at its second bit. All three maps send -8 through three
even steps to -1, but each cousin then sends -1 to -2. The all-odd output
pole is specific to the stated map. The ordinary full-depth cutoff also
uses 27<32 and is not the same assertion for multiplier five.

The preset depth-four selector is refuted; a later full-depth selector is
not. Four finite ordinary examples have later exits without any subsequent
synchronous G return. An actual-source-conditioned divergence theorem
could require more structure than those convergent examples possess.
No cofinal entrance family on one fixed divergent n is supplied here.

---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/envelopes
desc: "Source rotation packets, the strict minimum rank consumer, the four-phase return, and the complete native minimum-class obstruction."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/envelopes

***

For S(i+K)=S(i)+A define

    H^j_i=S(i+j)-S(i)-floor(jA/K),
    R^j_i=2^(H^j_i)x_(i+j),    LR^j=b2^(H^j).

These identities use both incident equations and the seam of one actual
source. On an ordinary input, rotations provide admitted original profiles.

## Packet exchanges preserve a sum, not individual admission

Choose two shifted profiles f,g. At each coordinate assign one entry to h
and the other to j, retaining positivity of both new exponent words. Then
2^h+2^j=2^f+2^g and C_h+C_j=C_f+C_g. If the original profiles are
admitted, either new profile is admitted exactly when the other is, but
neither admission follows from the sum identity. The required full-modulus
subset equation is

    sum_(i in I) m^(K-1-i)2^S(i)(2^g_i-2^f_i)
        == -C_f mod(abs(D)/gcd(abs(D),abs(bQ))).

For ordinary5x+1 word115 take f=(1,1,1),g=(0,0,4), with carries78
and99. Their minimum(0,0,1) and maximum(1,1,4) have carries43 and134,
residues1 and2 modulo3. The new literal words124 and142 have conductor3.
Both old clocks were admitted; neither sorted component is ordinary.

The exact constructor exhausts all coordinate choices for each distinct
rotation pair and relative balanced shift-2 through2, imposing both new
words' positivity. There are525 tested pairs on the retained source, for
each finalQ13 andQ1, with no admitted matches. On the hard native source
there are680 pairs with no lower return. Some nonleast controls pass.
This specified two-profile operation fails; larger signed circuits are
outside its scope.

## Minima supply rank without supplying admission

[[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]] proves
that h=min_j(H^j+c_j) gives positive exponents and a positive literal
rational return. The operator bL^(-1) is strictly positive, including for
positive3x-1 cycles. Comparing the forcing with each chosen rotation,
then selecting a touching rotation at each phase, proves max y<max x
unless the whole height profile is one chosen rotation. This rank proof
does not need target values or a constant odd-mass hypothesis.

At K=d t,A=d a, taking rotations0,t,...,(d-1)t gives a literal fold
of period dividing t. Its remaining determinant need not be removed.
The ordinary3x+59 source

    e=(1,2,1,2,1,3), x=(217,355,281,451,353,559)

has D295,C1085. Its minimum fold has h=(0,1,0,1,1,1), word(2,1,2)
repeated twice and phases(1711,1357,2183)/5. The source is ordinary,
but the lower rational target retains five. This is a direct all-row
control for the remaining admission gap.

## A retained literal higher-support construction

Enumerate all nonempty subsets of the fixed balanced source profiles,
normalize common height shifts and test full-D admission before decoding.
For e=(1^12,2,3,7), the32767 subsets give2355 distinct profiles.
Twelve profiles passQ13, yielding three primitive target classes;
none passesQ1. The three displayed constructions use3,6 and6 rotation profiles.
These are known rational cycle classes.

[[theory/g0_cycles/L10598_four_phase_minimum_return/_index|L10598]] gives
the six-profile choice J={0,2,5,7,10,12}, height

    (0,1,1,2,3,3,4,4,5,6,6,7,7,7,6),

and C_h=90594605=485*186793. The target is
(485,367,557,421,319)/13, word(2,1,2,2,1). Its root satisfies

    y_0=x_12+(-708*x_11+324*x_13+768*x_14)/13.

The coefficients are obtained by telescoping actual source rows at the
changes of minimizing strand. The source-only minimum selection precedes
that certificate and every target row is proved. This cancels186793,
retains13 and gives rank(5,557/13) below the original primitive rank.
It is not an integer seed accepted after a transient.

## The complete minimum class fails on a native hard instance

For arbitrary target heights h define c_j*=max_i(h_i-H^j_i) and
P(h)_i=min_j(H^j_i+c_j*). The complete membership test is P(h)=h.
Every majorizing shifted source column requires at least c_j*, so using
all minimally shifted columns is already the best possible cover by minima.
This tests unbounded integer shifts and all supports.

[[theory/g0_cycles/L10596_native_height_obstruction/_index|L10596]] gives
the ordinary3x+5 cycle through347, counts(17,27), maximum3397. Complete
odd-start iteration below that maximum leaves only the smaller same-count
cycle through187, maximum2773. All seventeen rotations of that target
have eight uncovered coordinates in P(h). Hence no minimum construction
in this entire class yields an ordinary lower return on this input.

Minima of minima and integer shifts remain minima of the original columns.
Rotation also preserves the class because the H profiles satisfy their
cyclic cocycle identity, with only a common integer shift when indices wrap.
Thus iterating these minimum operations on the same counts does not escape
the obstruction. The successful radius-two return lies outside the class.
The narrower balanced-subset test has131071 subsets,3648 distinct profiles
and only17 admitted original rotations. None of these native obstructions
is a hypothetical nontrivial positive ordinary unit source.

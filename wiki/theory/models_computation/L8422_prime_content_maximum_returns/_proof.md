---
name: theory/models_computation/L8422_prime_content_maximum_returns/_proof
desc: "Two explicit cyclic return languages have complete unit guards and strict whole-maximum descent with fixed prime-to-six slope content."
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/models_computation/L8422_prime_content_maximum_returns/_proof

Use T(x)=x/2 on even integers and (3x+1)/2 on odd integers.
A word records the branch before each shortcut step. Its affine map is
(A*x+C)/D, where D=2^p and A=3^k for length p and odd count k.
Reading a one replaces (A,C) by (3A,3C+D); either letter doubles D.

For a positive ordinary closed source, multiplying its step ratios gives
2^p=product over odd rows x of (3+1/x). If it is nonterminal, all its
odd rows exceed one, hence 2^p<4^k and 2k-p>0. Every construction below
preserves total p and k, including repeated source traversals. It also
preserves the literal offset +1. Once the complete physical output closes,
its positive carry and 2^p>3^k make its fixed point positive. The preserved
strict excess excludes every repetition of the terminal two-cycle. Equal
total type need not mean equal primitive period.

## Center -136

Use v=-136 and F(x)=(53*x-27608)/256. Let

    N = 00011110111
    P = 00011110010101111111011001011011111111110111011111010101000010100
    U = 11110111000111110111010010111111010011110111100110000011111010001.

N is the native negative unit period at -136. Both source blocks start with
its eight-letter prefix 00011110. Replace N by N and P by U. Their complete
guards, including that prefix at the next block, are

    N: 524152 mod 524288;
    P: 8296280862827253299832 mod 9444732965739290427392.

The length/odd-count pairs are (11,7) and (65,41), and each replacement has
the same pair as its source. The identities T_N F=F T_N and T_U F=F T_P
hold as affine functions. To check them, start (A,C,D)=(1,0,1) and
read each word: at a one set (A,C)=(3A,3C+D), and at either letter double D.
For equal-type w,u the constant test is

    C_u/D = rho*C_w/D + (1-rho)*v*(1-A/D).

At either displayed source representative, F is integral and follows the
displayed output word. Incrementing the source by its modulus increments F
by 53*2^length, so all physical output parities persist on the whole class.
Cyclic concatenation supplies the next eight source bits, including at the
last join. No later row is assigned a separate residue lift.

Every output row of N is rho times its source row plus (1-rho) times the
corresponding negative native phase, and is strictly smaller than its source
row. For P, write each source prefix as a_i*t+b_i and each output prefix
after F as c_j*t+d_j, including both endpoints. Source prefix 50 is

    a_50 = 150094635296999121/1125899906842624,
    b_50 = 525306997978564225/140737488355328.

The 66 exact prefix comparisons give a_50>c_j for every j and

    max_j (d_j-b_50)/(a_50-c_j)
      = -17949273569711860061009368/628898172935414583980331 < 0.

Consequently every output row of P is below that actual source prefix for
every positive t. The words and affine recurrence above specify every input
to these finite rational comparisons.

A positive ordinary source with this cyclic N/P decomposition therefore
produces a closed ordinary output below its whole maximum. Positivity follows
from the positive unit carry and the source multiplier A<1. The total excess
is 3*number(N)+17*number(P)>0, so the output is nonterminal. This contradicts
least-maximum minimality if the extremal source has this decomposition.

The single-P rational calibration has source minimum 120665/551 and maximum
181986766/551. Its output minimum is 146489/551 and maximum 11674708/551.
Thus the minimum increases while the whole maximum decreases. The two
extremal arguments must remain separate. Here 53 is coprime to 551, so this
particular chart preserves the denominator.

## Center -91

Use v=-91 and

    F(x)=(1349*x-9919)/1458,
    rho=1349/1458=(19*71)/(2*3^6),
    N=10001111011,
    P=11101101111101101011110000110100011010110001101011101101111111001,
    U=01011010100101101111011111111010011010111111101100001001100111110.

Again replace N by N and P by U. N is the native negative period at -91.
Both source blocks begin with one. Their affine maps satisfy the same
constant identity displayed above; for P and U their triples (A,C,D) are

    P: (36472996377170786403,
        1242409710207539054443,
        36893488147419103232),
    U: (36472996377170786403,
        1146666557750944533482,
        36893488147419103232).

The odd denominator is paid by the source itself. For both w=N and w=P,
3^6 divides A_w and C_w+91*D_w. Therefore the incoming ordinary source
block forces its endpoint to be -91 mod 729. This holds at every cyclic
boundary, including the first. It does not assume an independently selected
3-adic representative.

The next block's first source bit supplies the dyadic guard. The full guards
are

    N: x=4005 mod 4096, x=638 mod 729,
       equivalently x=2985893 mod 2985984;
    P: x=51557143146121072807 mod 73786976294838206464,
       x=638 mod 729,
       equivalently x=31337235092157520613543
                     mod 53790705718937052512256.

They pay F's entire denominator 1458. At either representative the output
has its specified physical word. Incrementing by the full modulus increments
F by 1349*2^length, preserving that word. The affine identities close the
entire output around any cyclic N/P source, with no scalar residual.

At N, every output row is strictly below its corresponding source row by
the negative-phase comparison. At P, source prefix 22 is

    S_22(t)=(129140163*t+224759243)/4194304.

Writing all 66 output prefix functions after F as c_j*t+d_j gives

    c_j < 129140163/4194304 for every j,
    max_j (d_j-224759243/4194304)
           /(129140163/4194304-c_j)
      = 21145684200734743/782885362684689 < 28.

The least positive P guard representative is greater than 28. Hence every
literal output row of P lies below S_22(t), an actual source row. All output
rows are strictly below the source maximum. The same positivity and excess
argument gives an ordinary nonterminal output. No faithful terminal-input
recovery is needed because the output cannot be terminal.

The rational calibration starts at 1628017/551, mapped to
1502558/551=79082/29. Its complete source has minimum 132977/551 and maximum
50155216/551; the complete output has minimum 7055/29 and maximum
1577104/29. Both primitive periods have type (65,41). The denominator
changes from 551 to 29, while the maximum decreases. The chart applies to
the literal +1 map on both sides. Multiplying these values to view offset
numerators is only a checking convention, not a unit-integer conclusion.
## Controls and standing

This is an author-recorded conditional proof, tier 0. No independent
verification or universal source-selection theorem is asserted. The
construction needs a complete cyclic decomposition, not isolated residue
representatives. Rational calibrations use their original reduced
denominators; clearing them changes the offset and proves no unit integrality.
At offset -1 the native negative template becomes a positive fixed
template, so the strict unit height argument does not exclude its cycles
through 5 and 17. At multiplier five the native chart commutation fails;
the cycles through 13 and 17 remain. Terminal repeats have excess zero.
The rational cycles 19/5 and 5/7 remain controls.

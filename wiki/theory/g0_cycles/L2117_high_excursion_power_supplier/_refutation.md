---
name: theory/g0_cycles/L2117_high_excursion_power_supplier/_refutation
desc: "Two cube-free run prefixes give a large primitive rational excursion without fourth powers; compressed arithmetic certifies its minimum, spread and missing integrality."
tags: []
sources: []
created: 2026-10-26T15:56:48Z
updated: 2026-10-26T15:56:48Z
---

# theory/g0_cycles/L2117_high_excursion_power_supplier/_refutation

***

Let t_j be the parity of the number of ones in the binary expansion of j.
Put C_l=AB^l, and choose the following positive integers:

```text
k   = 94759610431306473948161935573627536918612688156029088340794694
ell = 82376410242117127183174953459459130505595436551525977626149195
```

The chronological word consists of C_(12+t_j) for 0<=j<2k,
then C_17, then C_(14+t_j) for 0<=j<2ell. Every pair t_(2j),
t_(2j+1) contains one zero and one one. Its counts are therefore

$$m=2k+2\ell+1,\qquad n=25k+29\ell+17,\qquad N=m+n.$$

The evidence checks that N is odd and
gcd(v,u)=1 for v=12m+10n, u=17m+16n. The unique B-run of
length seventeen also makes the macro word primitive.

## Positive closure, minimum and excursion

Use p=3^12, q=2^17, s=3^10, r=2^16 and K=111031013. In W,

$$C_l(W)=\lambda_l(W+c),\qquad
\lambda_l=\frac{3^{12+10l}}{2^{17+16l}},\quad c=K/p.$$

Let alpha=log(p/q), beta=log(r/s), and delta=n beta-m alpha.
The exact logarithm enclosures retained with the evidence give
0<delta_-<delta<delta_+<1/100. Thus the rational fixed point
is positive. At any cut before A, if P_j is the homogeneous prefix
product through j complete returns, variation of constants gives

$$W=\frac{c}{e^\delta-1}\sum_{j=0}^{m-1}P_j^{-1}. \tag{1}$$

Every run is at least twelve, so P_j<=rho^j with
rho=3^132/2^209>1. The exact inequality

$$c\frac{1-\delta_+}{\delta_+}
  \sum_{j=0}^{99}\rho^{-j}>3^{140} \tag{2}$$

is checked from the retained counts. Since e^x<=1/(1-x) for 0<x<1,
equations (1)-(2) bound every pre-A value above 3^140. A increases W,
and every B decreases it, so the same minimum bound holds at all macro
boundaries.

Every expanding-phase return has l=12 or 13 and increases W by a
factor greater than lambda_13>1. Exact lower logarithm bounds give

$$2k\log\lambda_{13}>10\,\operatorname{bitlength}(N)>10\log N.$$

Consequently max W/min W>N^10>1+N^9. The positive affine Y
coordinate has relative spread exceeding 1+N^9 as well: its additive
term 70025 is smaller than 288W_min, so its ratio is more than half
the W ratio. No ordinary integrality is used in these size estimates.

## No fourth power containing A

The binary sequence t has no cube. Here is an elementary proof. It has
no equal triple, because every length-three interval contains an aligned
pair t_(2j),t_(2j+1) of opposite bits. It has no alternating word of
length five: in either starting parity such a word would force three
consecutive equal bits in the sequence at half the scale.

Suppose there were a cube of least period d. If d is even, taking every
second bit gives a cube of period d/2 in t or its complement, by
t_(2j)=t_j and t_(2j+1)=1-t_j. Repeated halving reduces to odd d.
For odd d, an equal adjacent pair in the cube would repeat d positions
away with the opposite starting parity. That is impossible, since an
equal pair can start only at an odd position. Thus the cube must be
alternating. Period one would be an equal triple; odd d>=3 would contain
an alternating length-five word. Both are impossible.

Each run prefix is therefore cube-free. A cube of runs in one traversal
of the cyclic list cannot contain the unique 17: a repeated block would
repeat that entry three times. If it crosses the other junction, from
the alphabet {14,15} to {12,13}, its three equal pieces would repeat a
transition which occurs only once. Hence the whole cyclic run list has
no cube of length at most m.

Suppose a cyclic macro factor of length at most N were R^4 and R
contained a occurrences of A, with a>=1. The 4a occurrences of A
inside it contain 4a-1 complete intervening B-runs. These runs are
periodic with period a. Since 4a-1>=3a, they contain a cube in the
cyclic run list. This is impossible. This argument says nothing against
B powers or against powers of exponent two or three containing A.

## Literal paired source and exact missing integrality

Use the paired physical exponent words

$$e_A=(2,1,2,1,2,3,1,3,1,1,2,1),\quad
f_A=(1,1,1,1,1,2,2,1,1,1,1,1),$$

$$e_B=(2,1,2,1,3,1,1,3,4,1),\quad
f_B=(1,1,1,1,2,2,1,2,1,1).$$

Their direct affine identities send (8Y+1,Y,3) to
(F(Y),8F(Y)+1,-3). At every physical phase the normalized
difference U is independent of Y and is an integer; the evidence checks
the complete coefficient tables. The absolute height changes from three
to two at the first step, so it is not constant. Since N is odd, the
two coordinates exchange after the macro traversal. Joining the two
physical paths gives a positive rational cycle of length 2v and total
exponent 2u. Its displayed valuations are exact: at every phase the
ordinary closing numerator and denominator of this literal rational
exponent word are odd.

Any repetition multiplicity of the physical word divides gcd(2v,2u)=2.
Multiplicity two would make the half shift fix the initial value, but
the displayed half shift exchanges the unequal positive values 8Y+1
and Y. The physical source is therefore primitive.

Its centered affine numerator c_w and conductor D obey

$$D=2^u-3^v\equiv0\pmod7,\qquad c_w\equiv2\pmod7. \tag{3}$$

The compressed computation of (3) is exact. For a Thue-Morse block of
length 2^j let its affine product and its complemented product be T_j
and T'_j. Then T_(j+1)=T_j T'_j and T'_(j+1)=T'_j T_j in
chronological order. Decompose each prefix length into binary blocks,
complementing the remaining prefix after each chosen block. These
recurrences compute all products modulo seven without expanding the word.
The retained script also compares the recurrences with literal products
for every prefix length zero through 128, for both run alphabets and
three moduli.

Equation (3) makes W nonordinary. Since 7 divides none of 288, 6487
or 16, the reconstructed Y and the initial sum coordinate S=16Y+1
also have a denominator divisible by seven. This is the missing
hypothesis of the ordinary selector, not a refutation of that selector.

## The successful correction: separated equal contexts

Let j be the largest integer with 4·2^j<=2k. Here j=204. The first
four Thue-Morse blocks of length 2^j are T_j,T'_j,T'_j,T_j. Thus
the expanding phase has equal run blocks beginning at positions zero
and 3·2^j. As j>=1, each contains equal numbers of runs twelve
and thirteen, and their common physical weight is 137·2^j. Exact
arithmetic gives

$$50\cdot137\cdot2^{204}>v.$$

They are proper separated blocks of the macro word. L2116 therefore
excludes ordinary closure of this control, conditional on its qualified
logarithm premise, without a power extraction. The independent
modulo-seven test already proves this particular nonintegrality.

The repaired consumer does not prove that all large excursions have
such long repeated contexts. No membership or nonmembership in the
full recursive-power grammar is asserted for this compressed word.

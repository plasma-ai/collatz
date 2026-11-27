---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/calibrations
title: "Complete matched-source calibrations"
desc: "Two compressed complete words distinguish actual cross divisibility, strict windows and prefix transport."
created: 2026-10-29T05:11:14Z
updated: 2026-10-29T05:11:14Z
---

# Complete matched-source calibrations

***

Let the canonical return be

    P_a(X) = (3^(a+4)(X+1)+2^(a+1))/2^(a+8).

Use the complete padding word

    w(r,s) = (3,5,4,0), followed by s copies of 3, then r copies of 0.

The following two exact sources were constructed and checked. The words are
stored by these parameters, not by expanding hundreds of millions of rows.

| quantity | first source | perturbed source |
|---|---:|---:|
| r | 1093595 | 2492178 |
| s | 19163808 | 43672133 |
| gcd(r+1,s) | 12 | 1 |
| N=4+r+s | 20257407 | 46164315 |
| k=28+4r+7s | 138521064 | 315673671 |
| e=44+8r+11s | 219550692 | 500330931 |
| floor(C/D), the physical minimum | 4702603 | 1762763 |
| floor(U) | 14238663319862 | 12163255835666 |
| v43(D), v43(G) | 1,0 | 1,0 |

Here D=2^e-3^k, the canonical composite is (3^k X+C)/2^e,
C+D=258G, and U=k*2^e/(3D). Both D>0, C>5D, and C/D is nonintegral.
The latter is checked by C != floor(C/D)*D, without a huge denominator gcd.
Both are therefore complete rational missing-43 sources, not hypothetical
integer cycles or a claim that such cycles exist.

For reproducibility, put L3=3^(4r), H3=3^(7s), L2=2^(8r), H2=2^(11s),

    c_low = 83(L2-L3)/175,
    c_high = 2203(H3-H2)/139.

If C_F is the integer affine constant of the four-return head, whose exponent
sum is 44, then

    C = L3*(H3*C_F + 2^44*c_high) + 2^(44+11s)*c_low,
    D = 2^e - L3*H3*3^28.

These exact integers certify the signs and height inequalities. Modular
affine exponentiation independently agrees with C,D modulo 43^2 and
certifies the two exact 43-valuations. A float scan discovered the parameters;
none of its approximate heights is a warrant for the final results.

### Least phase, primitivity, and actual matching

The four successive slopes of the head, multiplied from its beginning,
are all greater than one. Its constants are positive. The following P_3
returns increase every positive value, and the final P_0 returns decrease
toward 83/175, ending at X0=C/D>5. Thus the least canonical value is X0.

To check the physical phases, an A_a block begins at X and ends at 2P_a(X)+1.
After its padding and exponent-three step its value z satisfies

    z-P_a(X)
      = (5*3^(a+1)(X+1)-33*2^(a+1))/2^(a+8) > 0

for X>=5. Its earlier values are at least X and its subsequent internal
values exceed z. In a B_a block, every value before the final step is at
least its input 2X+1, and its last value is P_a(X). Consequently no physical
phase falls below the least canonical value. This proves the minimum
statement in the table, rather than assuming a convenient rotation.

The physical exponent word has exactly one maximal run of seven ones:
the head's unique padding 5 on the B sheet, joined to the preceding A
block's final one. An A padding a gives a run of a ones; a B padding a
joins that preceding one to give a+2. All other pads are 0,3,4, so none
gives another seven-run. A repeated cyclic word would repeat this marker.
Hence the physical word is primitive. The positive rational affine cycle
has exactly that exponent itinerary (its cyclic numerators and odd
denominator are odd), so determinism makes its physical values distinct.

The physical half has k steps and exponent e-1; its opposite has exponent
e+1. Their constants are respectively C+2^(e-1) and 2C-3^k. These formulas
come from the literal identities T_first(X)=2P_w(X)+1 and
T_second(2X+1)=P_w(X); no independent matching was supplied.

### The same ordinary candidate for both sources

Both have j*=28 and the unique height-prefix candidate

    M = 6718442632655,
    M < U < 2^44,
    prefix class = M mod 2^45.

M follows all 28 prescribed physical steps of the head, with exact
valuations; every matched opposite endpoint is positive odd and every
opposite row is exact. The first four canonical returns end at
8736629850311, and M is the minimum of this ordinary physical prefix.
Both initial incoming mod-three rows pass. Also M=131 mod243 and the
specified ordinary preceding return is

    P_0(21233596468637) = M.

This states one preceding return, not an indefinitely compatible backward
path. The stronger forward survival is still bounded: in both words the
actual integer orbit first deviates at physical step 31, whose input is
19657417163201 and whose valuation is 2 instead of the prescribed 1.
Thus the examples do not establish that cross contents can outperform
arbitrarily long ordinary simulation. They do establish new restrictions
beyond the stated 28-row test, including all its matched endpoints.

**Standing: proved for these two complete sources and this bounded prefix.**

## Actual cross divisors and unrefined image failures

No full cross-segment gcd or full physical orbit was needed. For a short
prefix j, write (p,t,c)=(3^j,2^S,c_j) and the actual match as uX+v,
where u=2^tau. The opposite prefix has

    S' = S+1-tau,
    c' = 2c+2^S' v-p.

The two cross segments each have k-j steps, exponents e-1-S and e+1-S',
and constants

    c_2 = (C+2^(e-1)-3^(k-j)c)/2^S,
    c_4 = (2C-3^k-3^(k-j)c')/2^S'.

For each tested prime ell, the script checks that both the segment's
constant and 2^(segment exponent)-3^(k-j) vanish modulo ell. This proves
ell divides that *actual full segment content*. It then tests the actual
endpoint difference. The prime scan is ell<5000 and j<=28; it is not a
census of all contents or all rectangles.

For the first source, j=24 supplies cross divisors 7,13,17,37,97,193,673
on both cross edges; j=21 also supplies 229 on edge 2. The candidate's
edge-2 difference at j=24 is -41787244158876. Every listed divisor fails.
The first three give empty sections, with D=0 mod ell and C nonzero.

For a sharper test use the chosen divisors (1,97,1,1), rather than all
four full contents. Since each chosen divisor divides its full content,
the integral-difference and image arguments remain necessary conditions
for an integer source. This is a sound adaptive-divisor extension of the
consumer, not a claim that the fixed full-content L8709 section has these
same numbers. Its exact section at (0,24) is

    (X,Y) = (7543076353487,62002438299731) + (39994735460352,328747980463884) Z,
    H = 46432612545408 + 246193988826240 Z,
    gap = 46432612545408, zero forbidden,
    H(M) = 4011575439252096/97 < gap.

Here D=76 mod97, so 97 does not divide the reduced source denominator.
This is a correct new-prime strict certificate. Prime 37 at the same cut
does *not* give a strict window: H(M)=1504340789719536/37 exceeds its
gap 26712793166112. Nonmembership still does not imply the unrefined
consumer's strict inequality.

The first tail has an identifiable special source of divisors. At j=24
the remaining canonical tail is conjugate to P_0^(r+1) after P_3^s. For
prime 97 these affine maps have orders 12 and 24, respectively; r+1 and
s have those divisibilities. Its cross divisibility is therefore no
reason to assert a prime supplier on arbitrary switched words.

The perturbed source removes that resonance (gcd(r+1,s)=1). It gives the
following failed divisibility tests, all at primes not dividing D:

    (j,edge,ell) = (14,4,5), (18,2,11), (13,4,13), (23,2,17),
                   (24,2,19), (24,4,19), (23,4,37).

All seven separate sections are nonempty, forbid zero, and fail the
strict-window test. This is the exact failure of the tested unrefined
single-prime prescription: ordinary eligibility plus a failed cross
division is not enough for its unrefined H gap. It does not refute larger
primes, composite divisors, other cuts, or the fixed full-content L8709.

## Prefix transport

The [[theory/g0_cycles/L11794_prefix_refined_image_gap/_index|prefix-refinement lemma]] says that a section A=b+dZ not containing M becomes a strict image exclusion after intersection with M+LZ whenever H(X)=alpha X+beta, alpha is nonzero, and 2|H(M)|<|alpha|L. The [[theory/g0_cycles/L11794_prefix_refined_image_gap/_proof|complete proof]] is elementary; the application must supply its hypotheses from the same source.

For the perturbed source, L=2^45 and all seven sections satisfy (PR).
Every one becomes a strict certificate after this intersection. For
example, the (14,4,5) section, whose original gap was only 5422296, becomes

    (X,Y) = (217824675165647,3974337267884707) + (527765581332480,9629388484116480) Z,
    H = 620607713444424 + 1503665231757312 Z,
    gap = 620607713444424 > 95708103707496/5 = H(M).

The simultaneous ordinary-X class from all seven refined constraints is

    X = 80249613294185412047 mod 901947684138138992640,

whose least nonnegative representative exceeds U. The first source's
nonempty sections also pass the refinement; its empty sections already
exclude it. The combined class there is therefore empty, not the class
obtained by silently dropping its empty constraints.

This improves the consumer/supplier division: once one suitable cross
constraint rejects the surviving M and (PR) holds, it is unnecessary to
demand that the *unrefined* image itself have a fortunate residue. It does
not prove that a rejecting cross constraint exists on every word.

### Controls and full forcing

`control_refinement.py` recomputes the native cycles through 5,17 for
3x-1; 13,17 for 5x+1; 19,23,187 for 3x+5; 133,217 for 3x+59; 65 for
3x+47; and the trivial 3x+1 cycle. For every rotation and every proper
prefix it intersects the actual prefix with the complementary-segment
content condition. All 412 sections contain their actual integer source.
It therefore never invokes the lemma's false nonmembership premise there.
These tests do not pretend the controls have the R_B grammar.

For both compressed rational sources, clearing by D changes the forcing
to the full D and all matched offsets accordingly. The script checks
C=D*M mod2^45 and, modulo every exhibited prime, that the cleared actual
endpoint difference passes the cross constraint. Thus the calculation
does distinguish the unit trial M from that clearing; it does not discard
the clearing's forcing, offsets, or common cyclic source. The usual 27
transient and the step-31 deviation above remain reminders that a local
prefix is not closure.



**Verification.** Author-recorded exact checks; no independent review. The replay uses compressed integer affine formulas and small-prime reductions, never an expanded long orbit. The minimum and primitivity reductions are the mathematical arguments above.


## A smaller content witness and its limitation

The retained coprime_contents_61 source also has an actual content witness
at its least phase and cuts (0,5). The candidate X=1487 follows
128Y=243X+259 to Y=2825. Its matched endpoints are
(1487,2825,2975,11299), with contents (1,1,1,7). These endpoints pass
this rectangle's parity and incoming-modulo-three rows, but the fourth
normalized difference is -9812/7. The section is
(3791,7199)+(5376,10206)Z, with image 21432+30384Z, forbidden zero
and gap 8952; the trial value is 58872/7, strictly inside the gap.
The replay recomputes the section. This example fails a stronger canonical
incoming condition modulo81, so it only isolates the extra content at the
specified rectangle. It does not meet the stronger eligibility test of the
two compressed sources above.

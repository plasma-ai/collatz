---
name: theory/g1_tower/L12587_clock_zero_transfer/_proof
title: "Clock-compatible literal words with zero old-cap transfer \u2014 proof"
desc: |
  Two bounded-mass full-H1 literal words retain zero old-cap modules even under bounded or nearly tight depth clocks.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# Clock-compatible literal words with zero old-cap transfer — proof

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

Start with 1^64, endpoint odd count U_1=64, even count E_1=0. At endpoint i
set b_i=floor(U_i/8) and append

    (0 1^20)^(b_i) 0 1^(14b_i+2i+24).                             (CW)

Then

    U_(i+1)=U_i+34b_i+2i+24,  E_(i+1)=E_i+b_i+1,
    r_(i+1)=14b_i+2i+24,  G_i=21b_i+1,
    Q_i=3r_(i+1)-2G_i=6i+70.

Every U_i is even, U_(i+1)>=5U_i, and E_i<=U_i/32. The latter follows from
`34b+2i+24-32(b+1)=2b+2i-8>=0`.

**Full H1.** Middle odd runs have depth <=20 and score <=58 relative to the
preceding exit. Q_i>=76 exceeds that score. Deep-anchor scores decrease by
Q_i-5r_i<0 and tend to minus infinity. Future maxima are attained; exactly
the deep runs supply pd anchors, and the minimum pd depth in run i is
ceil((6i+70)/5), tending to infinity. This includes interior pd positions.

**Bounded real mass.** For w_i=2^E_i rho^U_i, the middle deposit mass is at
most `w_i/(1-2rho^20)`, and

    w_(i+1)/w_i=2rho^(2i+24)(2rho^34)^b_i <1/2.

The entire mass is finite. Every deposit is a complete literal block; all
cumulative binary identities hold.

**Clock.** At middle odd-run starts,
`kappa<=21+E_i-beta U_i<0`, with later starts lower by 20beta-1>0.
At the next deep-run start,

    kappa=E_i+(15-20beta)b_i+2i+25-beta U_i
          <=-(13/96)U_i+2i+25.

Use beta>7/12 (3^12>2^19), E_i<=U_i/32 and b_i<=U_i/8. This is <64 at
first and negative at all subsequent stages. Inside any odd run kappa
decreases; initially kappa<=64. Thus kappa<=64 everywhere, satisfying
the bounded-clock condition with K=64 since log2(1+M_j)>=0. The finite test checks the equivalent
integer comparison `2^(d+E+j-64)<=3^j`, not floating logarithms.

## Complete old-cap lattice is zero

At endpoint U=U_i put m=U/2+1, m'=U_(i+1)/2+1, Delta=17b_i+i+12. Set

    P=F_<U,  q=1-2z^20,  p=qP+2^E_i z^U,
    J=U+20(b_i+1),  T=U+Delta.

The previous deep run has length >20, so deg p=U. Also gcd(p,q)=1 since
`p mod q=2^E_i z^U` and q(0)=1. The entire middle gives
`F=p/q mod z^J`.

For B in K_(m,Delta), the polynomial q^2 B(z,p/q) has order at least
min(T,J), and degree at most

    max(U/2+40,3U/2+19,5U/2-1)=5U/2-1.

Both T and J exceed that degree for every U_i>=64. Hence the polynomial is
zero. Gauss divisibility gives `B=(qX-p)(h1 X+h0)` over Q[z,X]. The old P0
cap forces h0=0 because deg p=U>U/2. The old P1 cap then forces h1=0. Thus

    K_(m_i,m_(i+1)-m_i)={0} at EVERY successive designated endpoint. (CZ)

This retains every image, coefficient and saturation in that restriction.

## Fresh full heads repair this same word

At m' use A_i=(qX-p)^2. It has contact 2J>=U_(i+1), with every native cap
satisfied since U_(i+1)>=5U. Both p(rho),q(rho)>0, so A_i is in Q_+; its
constant P2 head is one. If S is the finite REAL mass of F, then

    ||A_i||_w <= ((1+2rho^20)(1+S)+w_i)^2,

uniformly in i, with every coefficient included. This is a full-head repair,
not a zero-head transfer. If a fixed ordinary positive C realized this formal word, the positive
point image would give a nonzero integer
I=3^(m'-1)A(rho,-C). Integral contact makes v2(I)>=2m'-2, whereas
|I|<=3^(m'-1)C^2||A||_w. The resulting lower price
(4/3)^(m'-1)/C^2 contradicts the uniform upper price. Thus no such ordinary
realization exists. It is not a counterexample to L527
or to the full selected-price statement.

## Tight clock repair also fails

Start instead with 1^256. Let s_i=2 ceil(log2(i+2)), and choose the LARGEST
nonnegative integer b_i satisfying

    2^(E_i+U_i+35b_i+2i+25+s_i) <= 3^(U_i+20b_i).                 (CT)

Use the same middle and deep-run rule. The ratio per increment of b is
2^35/3^20>1, so this determines a finite integer. The earlier bound shows
b=floor(U/8) satisfies (CT):
`-(13/96)U+2i+25+s_i<0` for U>=256*5^(i-1). Thus b_i>=floor(U_i/8), and
all growth, H1, mass, zero-transfer and fresh-square proofs remain valid.

At every new deep-run anchor, maximality gives

    -s_i-(15-20beta) < kappa <= -s_i.

The clock is within fewer than 3.301 bits of its logarithmically relaxed
upper limit at every such anchor. Middle clocks are negative; the initial
run is covered by K=256. Yet (CZ) still holds cofinally. Restricting the same
old-cap mechanism to nearly saturated clock words does not repair it.

## Exact first tests

The shared exact clock-window evidence checks literal
coefficients, the clock, fresh caps/contact/signs/full prices and pd depths.
Full column rank of the old high-row matrix modulo 65537 certifies zero
kernel over Q and Z. This avoids an unnecessary large HNF. The degree proof
works for all stages.

| word | U -> U' | m -> m' | T | J | degree bound | old high-row rank |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| CW | 64 -> 362 | 33 -> 182 | 213 | 244 | 159 | 64/64 |
| CW | 362 -> 1920 | 182 -> 961 | 1141 | 1282 | 904 | 362/362 |
| CW | 1920 -> 10110 | 961 -> 5056 | 6015 | 6740 | 4799 | degree proof |
| CT | 256 -> 1472 | 129 -> 737 | 864 | 976 | 639 | 256/256 |
| CT | 1472 -> 9626 | 737 -> 4814 | 5549 | 6272 | 3679 | degree proof |

The first two CT clock values are about -7.2242,-7.1856 with s_i=4. All fresh
full log2 prices are about 0.001735; exact arrays/prices are in the retained exact input records. The initial long run does not justify an inference from cheap early
samples: both the obstruction and the repair are proved at EVERY successive
endpoint of one infinite formal word.

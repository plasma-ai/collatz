---
name: theory/models_computation/L9680_narrow_strip_eventual_cycle_bound/_proof
desc: "A width-5/4 walk has too few factors for an ordinary cycle of period at least 2^262144, using the recorded minimum bound."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# theory/models_computation/L9680_narrow_strip_eventual_cycle_bound/_proof

***

Put alpha=log_2 3. This proof consumes only the minimum consequence
of L2921, m<(2^18433/3)K^(17/3), at that claim's author-recorded
standing. It does not independently verify L2921's logarithm estimate.

## Factor count in a fixed strip

A finite exponent walk lying in an interval of width 5/4 has at most

    P(n) <= 4(n+1) 2^(11 ceil((n+1)/41))          (1)

distinct nonwrapping factors of length n. Translate the interval to
[0,5/4]. For a factor start, its successive heights have fractional
parts {t+j alpha}. There is one possible integer lift except when
the phase belongs to the closed quarter arc [0,1/4], where there
can be two. The phase cut points at 0 and 1/4 for each of n+1
positions partition the phase parameter into at most 4(n+1) open
cells and boundary points combined. On each cell the floor increments
are fixed, and the selected lifts determine the exponent factor.

In every 41 consecutive phases at most eleven belong to any closed
quarter arc. Indeed exact integer comparisons give

    3^41 < 2^65,  3^6560 > 2^10397,
    0 < 65/41-alpha < 3/6560.

The 41 rational phases for 65/41 form a grid spaced by 1/41.
Their displacement to the alpha phases spans at most 40 times the
last error. Twelve alpha phases in a quarter arc would give twelve
grid points in an arc of length strictly less than

    1/4+40(3/6560)=11/41,

an impossibility. Break n+1 positions into blocks of at most 41;
a shorter block embeds in a block of 41. There are at most
11 ceil((n+1)/41) ambiguous lifts, proving (1).

## A repeated factor longer than the height budget

Suppose K>=2^262144, put t=log_2 K and n=floor(11t/3).
There are K-n+1>K/2 nonwrapping length-n factors. From (1),

    log_2 P(n) <= (121/123)t+16+log_2 t < t-1.

For the second inequality use log_2 t<=t/256 for t>=262144;
the resulting linear difference is positive at 262144 and increasing.
Thus two different starts a,b have the same next n exponents.
The corresponding rotations are different: equality would force all
future exact valuations equal and make the primitive word periodic.
Their difference has binary valuation phi at least E_n+1, since the
endpoint rotations are odd. The strip bound gives E_n>=n alpha-5/4.

For the full source, x_j=2^S_j(m+sigma_j) with
sigma_j=(1/3)sum_(l<j)2^(-S_l). Since S_0=0 and the strip has
width 5/4, both S_j and -S_j are at most 5/4. Therefore

    X=max_j x_j < 2^(5/4)(m+K 2^(5/4)/3)
                < 2^18436 K^(17/3).

The exact comparison 3^12>2^19 gives alpha>19/12. Using alpha<2,

    phi >= n alpha-5/4+1
         > (209/36)t-9/4
         > 18436+(204/36)t.

The last inequality holds throughout t>=262144. Consequently
0<|x_a-x_b|<X<2^phi, contradicting integer binary divisibility.

## Literal cost

Let r<K be the maximal common forward context of these starts.
At the first mismatch interchange them so its two exponents satisfy
e<f. Put E for their common exponent sum, phi=E+e,
M=2^phi and P=3^(r+1). Source composition cancels the equal offsets:

    P(x_a-x_b)=M(x_(a+r+1)-2^(f-e)x_(b+r+1)).

Choose centered uP=1 modulo M and v=(1-uP)/M. This gives the
literal four-coordinate representation

    (x_a-x_b)/M
      =u x_(a+r+1)-u2^(f-e)x_(b+r+1)+v x_a-v x_b.

Its endpoint coefficient mass is at most 2^(E+f)<=2^A;
2|v|<=P+2<=3^K+2. Its odd image has magnitude below one.
A nonterminal ordinary cycle has an exponent-one edge, since every
step with exponent at least two decreases an odd x>1. Subtract from
its unit as in L9679, adding at most five mass and two support.

This is a global-strip, eventual statement. A word with occasional low
visits and unbounded intervening excursions does not satisfy its language
count. Neither that extension nor the remaining finite period range is
covered. The exact arithmetic replay checks the quarter-arc constants;
the infinite argument is the proof above.

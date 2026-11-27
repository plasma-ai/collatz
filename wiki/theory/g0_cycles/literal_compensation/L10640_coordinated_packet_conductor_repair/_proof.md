---
name: theory/g0_cycles/literal_compensation/L10640_coordinated_packet_conductor_repair/_proof
desc: "Complete author argument and exact scope for L10640."
tags: []
sources: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:44:25Z
---

# theory/g0_cycles/literal_compensation/L10640_coordinated_packet_conductor_repair/_proof

***

**False:** removing the 59 guard from the uniform rewrite, even within
the {P,u} source language. The exact primitive source

    w=P^21 u^16,             (K,A)=(242,384)

has D>0 with v_59(D)=1, gcd(D,N)=59, and gcd(D,N')=1 for the full
R^21 u^16 target. Its source conductor is q=D/59, while the target
conductor is D. At the native forcing b=q the entire source is positive
integral and odd, but its target is not integral. Both still close as
rational words, and the target maximum is lower. The exact D,N,N', all
words and conductors are retained in wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/assets/pairing.json. No ordinary
counterexample is asserted.

The first repair menu tested every ordering of the two u and two v
letters for P, retaining u unchanged and choosing the corresponding
chart that fixes -5b. Its complete result on this source is:

| Replacement | Integral native target | Strictly lower maximum |
| --- | --- | --- |
| uuvv | yes | no |
| uvuv | no | yes |
| uvvu | yes | no |
| vuuv | no | yes |
| vuvu | no | yes |
| vvuu | yes | no |

Thus this six-choice uniform menu cannot repair this source. This is a
finite menu obstruction, not a theorem about all higher-support charts.

The next repair coordinates several actual P occurrences instead of
replacing every P. Number the 21 P packets from zero. If J is the chosen
subset, replacing those P by R changes the full carry by

    Delta N=(N(R)-N(P)) * sum_{i in J} 2^(16i) 3^(10(20-i)+32).

This formula is exact over the integers. It specifies the entire target
word, whose full seam and every row are then checked. The finite test
required Delta N=0 modulo gcd(D,N)=59 and strict maximum decrease.
There are no admitted one- or two-packet choices. Among three-packet
choices, 23 preserve admission, but only two also lower maximum:

    J={0,2,10},       J={0,5,9}.

Every partial-rewrite word here is primitive. Parsing into u=12 and
v=122 is determined by the gaps between consecutive exponent-1 letters.
The final u^16 joins the initial packet's one or two u letters, giving
one cyclic u-run of length 17 or 18; all other u-runs have length at
most two. A repeated cyclic word would repeat this unique long run.
Thus each target keeps primitive odd period 242, and comparing maxima
also compares the original lexicographic rank. The checker tests this
for every admitted subset in the stated finite domain.

For J={0,2,10}, the target is primitive with the same original K=242 and
the same conductor q. The checker evaluates all 242 native target phases,
verifies positivity, oddness, both adjacent equations and full closure,
and compares exact integer maxima. It also rederives the changed carry
independently from the full target word. No numerical trajectory or
finite transient is used. The second retained witness passes the same
checks. Both exact words, carries and maxima are in the output.

**Exact remaining gap:** this finite repair tests, but does not prove, a
source-conditioned subset supplier. In general let G=gcd(D,N). A partial
rewrite must satisfy Delta N=0 modulo **G**, and must also lower the full
maximum. For an ordinary source G=D. Checking modulo 59 alone does not
preserve the other source factors and cannot establish ordinary admission.
The successful native fixture has G=59, so its test is complete for that
fixture only. The 21 admitted-but-not-ranked triples also refute the
suggestion that cancellation by itself supplies a rank bound.
One explicit counterexample is J={1,3,11}: it preserves the native integer
return but strictly increases maximum. Its exact carry and both maxima
are saved as admitted_failure in wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/assets/pairing.json.

This is a credible tested continuation: use the exact carry increments
and actual source maximum to select coordinated packets modulo the full
G. The uniform selector and coverage of arbitrary source words remain
OPEN. No assertion is made that every exceptional ordinary source admits
one of the two displayed triples.

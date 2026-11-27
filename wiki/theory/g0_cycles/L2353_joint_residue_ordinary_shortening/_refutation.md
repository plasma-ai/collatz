---
name: theory/g0_cycles/L2353_joint_residue_ordinary_shortening/_refutation
desc: "A complete positive ordinary changed-forcing source with equal joint residues but a nonintegral shortened sum and inverse grid."
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g0_cycles/L2353_joint_residue_ordinary_shortening/_refutation

***

**Verification record.** Author-recorded exact refutation on the stated changed-forcing domain. Every original and shortened inverse phase is reconstructed by the evidence.

The antiperiodic packing theorem forces more than B variable columns in
any repeated source, and more than B^2 when k>=5 and H>=3. Thus actual
W residues, and in the latter case joint z,w fractional residues, repeat.
The latter statement gives only a residue pair. It does not itself give
an odd reversal arc, positivity of a shortened source, its full conductors,
its inverse grid, or a useful decrease in original primitive rank.

Even granting an odd arc with both fractional returns, ordinary shortening
can fail. Suppose such an arc has length N, total A, X=2^A, Y=3^N,
D_arc=X-Y>0 and M_arc=X+Y. Let

    m_z=z_end-z_start in Z,
    m_w=w_end-w_start in Z.

The unique closed sum and difference on that same arc obey

    S_star=S_start+(B+1)*X*m_z/D_arc,
    W_star=W_start+(B-1)*X*m_w/M_arc.

Therefore integrality of the new planes requires, respectively,

    q_D_arc=D_arc/gcd(D_arc,B+1) | m_z,
    q_M_arc=M_arc/gcd(M_arc,B-1) | m_w.

Returning to the same fractional residue implies only the small original
denominators divide the arc return denominators. It supplies neither of
these complete quotient divisibilities. The inverse grid and rank would
still have to be checked after the plane conditions.

The exact retained control has

    H=4, B=16, forcing f=108472552647921371,
    gamma=(1,3,5,5,2,5), beta=gamma^2,
    reversal positions {3,8,11} (zero based).

It is a primitive ordinary cycle of rank 24, with both full planes and
every inverse phase checked. Its actual normalized sum denominator is 17,
its actual normalized difference denominator is 5, and its coarse guards
are (17,5). The pairs at cuts 0 and 4 are

    (98773893842942497, 431013951841825),
    (64121881330167595, 280863112462123).

Both fractional planes return, with

    m_z=-2179672114285302,
    m_w=-2149973272179978.

The four-letter arc has one reversal and total 14. Its complete quotients
are q_D_arc=959 and q_M_arc=3293. Exactly,

    m_z=763 mod 959,
    m_w=0 mod 3293.

The shorter fixed point therefore preserves the complete W integrality
but loses the complete S integrality. Its initial inverse pair is

    (8782954495505472425/137, 37010829316554665/137).

All four shortened S phases have denominator 137, all W phases are
integers, and every shortened inverse pair has denominator 137. This
is the precise failed link, even with both original conductors and both
fractional residues present. No forcing-one ordinary counterexample is
claimed: the forcing is the displayed large odd f and H is four.

Consequence: the new count bound does force repeated residues, so the
pigeonhole step is usable. Closing a repeated-residue segment is not an
ordinary word-changing operation. The repair needs the complete arc
divisibilities (and then all inverse phases and rank), rather than another
residue count. No mechanism selecting such an arc is supplied.
In the primitive-sum branch this remains the same actual-q_M-conditioned
sum cancellation gap, now with an explicit failure of the proposed
residue-based shortening.

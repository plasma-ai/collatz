---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/witness
title: "A fixed small-coordinate sourceful first carry"
desc: "An exact 48-macro original history and filter give a zero line followed by a nonzero row, with full content and the cost of every single-unit repair."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:16:58Z
---

# A fixed small-coordinate sourceful first carry

***

Use the coordinate and full pairs on the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/notation|notation page]]. The exact input is
`evidence/assets/first_carry.json`. Its word is

    001100111100010100010101011100100110011110111010

and its original sources are

    y_0=159535601176394234757998893834835081806654575947348689522834886340993920353774157716406272,
    z_0=49941579498697325663373566765687503869909258557430894111496138332832879415094518937309788.

The source can be reconstructed directly. For L=48 put M=Q^L and

    r=D sum_(i<L) s_i Q^i P^(-i-1) mod M,
    y_0=r+M (((107-r)M^(-1)) mod D).

The coefficient vector at indices 0 through 47 is

    (12,41,35,2,72,7,-7,48,22,-10,-86,25,-14,27,-84,20,
     74,-52,-1,-4,9,54,-41,21,16,32,14,-26,-5,-55,-66,-54,
     41,63,1,-64,-31,12,57,-66,-35,-23,-35,49,44,-46,4,3).

Its coefficient sum is zero, positive mass 805 and maximum absolute
coefficient 86. Literal evaluation gives N_0=0, X_0=256 and
N_1=-230. Its complete source A_0=-970030584975 is nonzero.

At shift zero the full pair is A_0(1,-z_0), with content |A_0|.
At shift one,

    A_1=-235717432148925,
    B_1=1693249537094211729973122576548313305737679276451948301041236356949626601798154353857034728841044156908,
    gcd(A_1,B_1)=9.

The primitive pair has source -26190825794325 and height

    H_1=188138837454912414441458064060923700637519919605772033449026261883291844644239372650781636537893795212.

Its nonzero precision is 339. Exactly 2^336<H_1<2^337, so its
surplus lies strictly between 2 and 3. This is a finite attained
value, not an unbounded-surplus sequence.

There are 26 digit changes in this word. At each, adding the
appropriate multiple of X^i(QX-P)(X-1) to X gamma restores zero
evaluation while preserving the polynomial source. All 26 are
checked. The smallest positive mass in this single-unit family is
1416, attained at i=14 with scalar -2; its coefficient box is 658.
The entire content becomes 235717432148925 and the primitive pair
is (-1,z_0). The operation has restored zero evaluation, not
created a nonzero certificate.

**Provenance and scope.** The word and source are the target-107,
n=24 entry in the retained two-ended source fixture
`../evidence/assets/binary_two_ended.json`. A lattice search found
the displayed gamma; the retained checker verifies this vector
directly using only exact integers and fractions. No optimality
claim or dependence on a particular reduced basis remains.
The history is finite, and no actual-H2 hypothesis or long
innovation window is claimed. The counterexample refutes only
the unqualified sourceful/coordinate-box propagation repairs.

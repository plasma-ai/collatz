---
name: theory/g1_tower/L3475_complete_plateau_contacts/_local_filter
desc: The exact primitive geometric plateau filter has a negative cubic precision surplus; retained finite vectors are shifts of that same family.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/g1_tower/L3475_complete_plateau_contacts/_local_filter

***

For f_b=floor(sqrt(b)), let S_b=sum_(i<b) f_i. The uncompressed source is

    h_b = 2^a_b N_(f_b) / 3^beta_b,
    a_b = 36S_b+15f_b+4b,
    beta_b = 29S_b+29f_b+3b+2,
    N_A = 3^(14A+2)-2^(21A+3).

These formulas follow directly by summing the complete source clocks, not by
discarding shallow words. At b=A^2,

    a(A)=24A^3-14A^2+9A,
    beta_start(A)=(116A^3-69A^2+145A+12)/6.

Within the plateau A^2<=b<(A+1)^2 the source ratio is
r_A=2^(36A+4)/3^(29A+3). Put A>=1 and

    d_A=beta_start(A)-14A+12
       =(116A^3-69A^2+61A+84)/6,
    Q_A(Y)=3^d_A(1-r_A Y),
    P_A(Y)=(Q_A H)(Y) truncated through degree A^2.

**Proved:** P_A,Q_A are integral and jointly primitive. To see the exact price,
beta_k-beta_(k-1)=29f_k+3. At the entrance k=A^2,

    N_A-2^21 N_(A-1)=3^(14A-12)(3^14-2^21).

Thus the entrance coefficient of (1-r_A Y)H has exact three-denominator d_A.
For A>=2 and 1<=k<A^2 its denominator is at most beta_(A^2-2)+29A+3,
which is smaller by 15A-14; A=1 has no such intermediate index. The k=0
coefficient and Q also fit. The entrance
coefficient after clearing is not divisible by three. The constant Q coefficient
is a power of three, so the joint coefficient gcd is one.

Every coefficient from A^2+1 through (A+1)^2-1 vanishes. At the next entrance
the h term and the r_A h term have two-valuations a(A+1) and a(A+1)-15,
respectively. The latter is uniquely least. All later coefficients have greater
valuation. Therefore

    v2(Q_A(1)H_2(1)-P_A(1))
      =E_A=a(A+1)-15=24A^3+58A^2+53A+4.             (1)

Also H_R(1)<=sum_b (16/27)^b=27/11, since
2^a_b/3^(beta_b-14f_b-2)<= (16/27)^b. Hence the full coefficient norm C_A
satisfies 3^d_A<=C_A<7*3^d_A. In particular

    E_A-log2 C_A = (24-(58/3)log2 3)A^3+O(A^2),

whose cubic coefficient is negative. This closes the attempted cofinal
extrapolation from shifted copies of this local geometric construction.

There is an exact uniform cutoff. As 3^12>2^19, log2(3)>19/12. For A=13+t,

    72E_A-114d_A
      =-476t^3-13077t^2-96013t-85236 <0  (t>=0).

Thus E_A<log2 C_A for every A>=13. The exact A=12 test is negative too.
The finite gains for A=2,3,4,5,6,8 are 307,599,923,1241,1512,1754 bits;
at A=12 the certified gain is -78, and at A=16 it is -7123.

The retained n=16,m=80 contact witness is EXACTLY Y^15 times (P_8,Q_8), up to a
common sign. The n=8 and n=10 original-cut witnesses are respectively Y^6 and
Y^14 times (P_5,Q_5). Their polynomial pairs differ, but their evaluated pairs
are identical up to sign. The executable evidence checks these conclusions coefficient by
coefficient, including the complete norm and content. Multiplication by Y^j
changes neither cost nor error at one. No assertion is made here about arbitrary
polynomial multipliers or other vectors in those lattices.


These finite witnesses are stored beside the executable evidence and checked
against the formulas, not trusted as cached success. The three pairs are
specified by (A,shift)=(8,15),(5,6),(5,14); all coefficients can also be
regenerated from the formulas. Their apparent new contact orders therefore
do not produce new evaluated approximants. The obstruction applies to this
geometric family, not every polynomial multiplier or every lattice vector.

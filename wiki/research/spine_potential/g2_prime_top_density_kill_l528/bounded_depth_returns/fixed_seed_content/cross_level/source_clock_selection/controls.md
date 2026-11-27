---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/controls
title: Source, residue and transport controls
desc: |
  Exact counterexamples to seed-floor domination and monotone transport, with corrected binary enumeration.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Source, residue and transport controls

***

**Standing.** Author-recorded identities and finite tests. These controls
limit particular links in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/_index|the selection sketch]], not the
counterexample-conditioned supplier as a whole.

## Actual source versus least residue

For a primitive form f nonzero at a positive ordinary source z,
Q(f)<=z. Equality can occur: z=2, c=(5,-3,1) has F0=(-1,2),
F1=(15,0), full output content 15 and Q=2. Equality for z>1 requires
primitive direction (plus or minus 1,0), z a power of two, and membership
in the specified image. An anchor floor may prevent membership.

For the least shifted source residue R_M of a word, a bound
2^M<=max(1,R_M)*norm1(f) requires f(R_M)!=0. Nonvanishing only at
the actual source is insufficient. At z=1026, M=10, R_M=2 and f=(1,-2),
f(z)=1024 while f(R_M)=0 and Q=1024/3>2. The literal L4915 lift has
e=1,K=1,k=2,w=770 and

    c=(12308,-1536,-2565), price=16409,
    F0=(5,-5130), F1=9231(1,-2).

It is a genuine odd initial root with a nonzero first failure on this source.
It is not a certificate free of positive integer roots. This distinguishes
the actual-source consumer from the stronger certificate class in L1014.

The formal tape (EEC)^infinity has rational 2-adic source -4, least
residue 8^j-4 and endpoint 9^j-4 after 3j steps. Its formal positive
trajectories grow with bounded depth, but every nonzero form at -4 has
Q<=4. The useful root-free form (1,4) instead vanishes there. Repeating
1101110 similarly has shifted rational source -172/115; every nonzero
form there has Q<=172, while (115,172) vanishes. Unbounded least residues
are therefore not an unbounded-nonzero-form theorem on formal sources.

For every finite word with least shifted residue 0<=R<2^T and prefix
(a,E), the terminal value y=(aR+E)/2^T satisfies y<=a. Indeed R-2^T
follows the same first T branches and stays nonpositive under the shifted
map; its terminal value is y-a. Thus terminal smallness in this form adds
no restriction. All 8190 words of lengths 1 through 12 satisfy it, with
274 equality cases. The retained formal countertapes also pass all first
400 cuts. The next estimate must constrain one fixed original more strongly.

## Correct binary finite enumeration

Set p=243,q=128. The shifted macro deposits are 136 and172, at source
residues 40 and92 modulo128. Store a pair (R,Z) after j macros, where
R is least modulo q^j and Z is its actual endpoint. To impose next source
residue t choose

    b=(t-Z)*inverse(p^j) mod q,
    R'=R+bq^j, Z'=(p*(Z+b p^j)+c(t))/q.

There is exactly one digit b for each desired t; all 2^j cylinders are
enumerated without overlap. Using inverse(p^(j+1)) instead is false:
it proposes source12712 from40, whose actual next residue is70, illegal.
Independent direct constant-polynomial enumeration checks depths1 through12.
The complete enumeration through20 gives least shifted sources

    m1=40, m2=4700, m3=244392, m4=16339548,
    m9=9197231643956316, m10=296413753860756572,
    m13=1000944623572098607512744,
    m14=59718906902231428199135912,
    m20=695043993217074413482397858526745180.

No consecutive global minima coincide in this finite range. Each finite
source's own prefix residues may plateau; that is a different assertion.
There is no infinite-source exclusion in these numbers.

## Period windows and their area

On one actual binary source let P_i=(p^i,E_i) at macro cuts, and
V_(i,j)=P_j-q^(j-i)P_i for i<j. Both coordinates are positive, and
V_(i,j)(z)=q^j(z_j-z_i)>0. Its complete gcd is odd. Its constant/leading
ratio is

    E_i/p^i+(q/p)^i*E_(i,j)/(p^(j-i)-q^(j-i)),

which is a geometric weighted average of 136/115 and172/115. Consequently
Q<=(115z+136)/251. This bounds this positive cone, not signed combinations
or all return images. The twenty finite sources give 1540 moving rows and
2543 eligible paid lifts. At m20 the best row uses cuts0/6, primitive
(1891296785,2753224676), precision79 and complete period content106537.

For V_j=P_j-q^jP_0 and c_l=136+36*epsilon_l,

    V_(j+1)=p V_j+q^j(p-q,c_j),
    det(V_j,V_(j+1))=36q^j D_j,
    D_j=(p^j-q^j)epsilon_j
           -(p-q)sum_(l<j)epsilon_l p^(j-1-l)q^l.

Every nonzero term in D_j has the same sign. Its absolute value is
(p-q) times the sum of p^(j-1-l)q^l over mismatching letters.
It is zero exactly on a constant prefix; otherwise the raw area is at
least36(p-q)q^(2j-1). This does not preclude an exceptional short vector.
Primitive area divides by both full gcds; a pair of paid output rows
multiplies it by both actual odd scalars. All190 adjacent-bank tests retain
these factors and coefficient prices.

## Neighbor-center transport

For odd n keep X_t=T^(t+1)(n), Y_t=T^t((n-1)/2), a=s-r and
D=Y-X/3^a. For current parities (ex,ey), literal substitution gives

    a'=a+ex-ey,
    D'=D/2                         at00,
    D'=(3D+1)/2                    at01,
    D'=D/2-1/(2*3^(a+1))           at10,
    D'=(3D+1-3^(-a))/2             at11.

When a>0,D>0,a'>=0 and X is even, this is the literal next clearing
state. Its clearing clock falls by one and first integer stays the same.
If that integer's finite path to1 has length r and b odd steps, define
kappa=k+r-2b. Then Phi=t+kappa is unchanged at this even-X step.
A monotonicity claim at all steps is false: for n=61355,t=9,
X=43681,Y=1619,a=3,D=32/27,D'=61/27, kappa changes10 to6 and
Phi falls by3. The retained22 histories contain1386 applicable transitions,
including420 even-X cases and increments from -28 to28.

Small observed landings do not extend to whole cylinders. All32766 binary
words of depths1 through14 were checked. At depth12, shifted source
4058816784782312586706088 with deposit bits001001101010 (0=136) has
center4503884639/387420489, conductor18, clearing clock20 and landing4786.
The center is constant on its source cylinder, as direct lift checks show.
Growing landings remain possible; a general completion theorem is not assumed.

These failures motivate the actual endpoint and run-junction arithmetic,
not a larger image census or an assertion that no selector can exist.

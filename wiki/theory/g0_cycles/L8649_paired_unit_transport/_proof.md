---
name: theory/g0_cycles/L8649_paired_unit_transport/_proof
desc: "Proof of complete positive unit transfer accounting and its single-move ordinary order bound."
tags: []
sources: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8649_paired_unit_transport/_proof

***

## Numerator convention and local constants

Write a label s for the exponent block B_s=1^s22. For exponent words,
K is length, A is exponent sum, and

$$\rho(uv)=3^{K(v)}\rho(u)+2^{A(u)}\rho(v).$$

Put D_u=2^{A(u)}-3^{K(u)}. Direct subtraction gives

$$\rho(PuvQ)-\rho(PvuQ)
=2^{A(P)}3^{K(Q)}(D_u\rho(v)-D_v\rho(u)).$$

The swap constants for labels (0,1),(0,2),(1,2) are 126,630,756.
Equal original counts determine the number n of blocks and label sum S,
since K=2n+S and A=4n+S, but not their multiplicities. Their integer
kernel is (n0,n1,n2)->(n0+1,n1-2,n2+1). Thus swaps alone are incomplete.
The additional equal-count replacements have

$$\rho(02)=1735,\qquad\rho(11)=1357,\qquad\rho(20)=1105.$$

Consequently 02->11 costs 378 and 11->20 costs 252. Their contextual
factors are the same as above. These four unit transfers cover every
allowed pair (a_i,a_(i+1)) with a_i<2 and a_(i+1)>0.

## Existence of positive transport

Let D_i=sum_(j<=i)(b_j-a_j)>=0, with D_0=D_n=0. If the words differ,
choose a positive-deficit interval p,...,q. At its first position
a_p<b_p<=2, and at its last boundary a_(q+1)>b_(q+1)>=0.
The first positive donor to the right of p gives an adjacent receiving
position: either it is p+1, or the preceding intervening label is zero.
This yields i in [p,q] with a_i<2 and a_(i+1)>0.

Move one label unit left at i. Only D_i changes, decreasing by one;
all deficits stay nonnegative. The integer sum of the deficits decreases
strictly, so this process reaches b. Each move has one of the four
positive costs. Recompute its actual prefix and suffix after every move.
Telescoping then gives exactly rho(a)-rho(b), without a common-tail
assumption or cancellation of signed costs.

The cumulative-label condition is equivalent to dominance of expanded
exponent prefixes. The first two in block t occurs at position
2(t-1)+sum_(j<=t)a_j, using zero-based positions. Smaller cumulative
labels put each of the two twos in every block no later. Conversely,
the positions of the even-numbered twos recover those cumulative sums.

For arbitrary equal-count label words, first move each to the maximal
cumulative-label word. Subtracting their two positive transport sums
gives exact signed accounting. Equivalently, swaps and 02<->11 connect
all multiplicities because the feasible n2 values form the integer
interval [max(0,S-n),floor(S/2)]. These comparisons do not assert that
any intermediate word has an ordinary cyclic realization.

## One move preserves ordinary order

After a common native prefix, the two ordinary odd inputs have positive
even gap L>=2. Across the changed two-block chunk the output gap is

$$\frac{3^\ell L-C}{2^E}.$$

For the four moves C/3^ell equals 14/27,14/27,28/81,28/81,
respectively, all below two. The gap is positive, and the common suffix
preserves its sign. The integer gap bound uses both actual native paths;
it is unavailable for arbitrary positive rational inputs.

## Controls and verification

For map (mx+f)/2^e the four constants are
2fm^2(m+4), 2fm^3(m+4), 4fm^2(m+4), 4fm^3(m+4).
Their signs reverse for f=-1 and remain positive at m=5,f=1.
Thus positivity alone does not exclude the positive 5x+1 controls.

The shared evidence exhausts 4065 comparable pairs through five blocks,
then checks 1200 comparisons with changing prefix and suffix contexts,
replaying 188512 transfers. These checks corroborate the stated infinite
argument; their finite range is not its proof. The current verification
record is author argument and exact author replay only.

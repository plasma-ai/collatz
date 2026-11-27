---
name: theory/models_computation/sparse_transport/L5182_logarithmic_guarded_mergers/_proof
title: "Proof: Logarithmic cost for repeated and changing merger blocks"
desc: "A periodic reserve and guarded contraction turn two infinite classes of terminal companion mergers into logarithmic-cost source certificates."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Logarithmic cost for repeated and changing merger blocks

***

Keep the block notation A,B,D from L5181. For k>=19, s>=0,
A>D and 0<B<100(A-D). At s=0 this follows from
100(3^19-2^30)>16679*2^19 and monotonicity of 3^k/2^(k+11).
For s>0 write F_k(Z)=aZ+16679/2048 and
G_s(Z)=cZ-7(c-1), where a>1 and c=(3/2)^s>=1. The composed
intercept is c(16679/2048-7)+7>0. The s=0 bound implies that
100(ca-1) minus this intercept is positive as well.

For p repeated blocks, put I=(A-D)Z_0+B>0. Under one block,
I is multiplied by A/D. Since A is odd and D is a power of2,
integrality of the p-th state implies D^p divides I. Also
I<A(Z_0+100), so, writing K=k+s and M=K+11>=30,

\[
pM<K\log_2 3+\log_2(Z_0+100).
\tag{1}
\]

Use g<=11p+3, log2 3<8/5 and Z_0+100<8R^2 to obtain

\[
g<11(8/5)+3+\frac{11}{30}(3+2\log_2 R)
<\frac{11}{15}\log_2 R+22<2\ln R+22.
\tag{2}
\]

The last step uses ln2>2/3. The repeated block may have arbitrarily
large k,s and the number p is unbounded; no new source is chosen.

For the changing-block class, first prove a uniform contraction.
For k=7,...,18, the least positive odd solutions of
3^(k-6)u=1025 mod2048 are respectively

\[
1707,569,1555,1201,1083,361,803,1633,1227,409,819,273.
\]

Every guarded input Z=2^k u is at least128*273. If k+s<=18,
the slope of B_(k,s) is at most3^18/2^29<47/64. Its intercept
is (2343/2048)(3/2)^s+7<107, because s<=11. As
128*273>64*107, the intercept is less than Z/64. Therefore

\[
0<B_{k,s}(Z)<3Z/4\qquad(k+s\le18).
\tag{3}
\]

All78 parameter pairs in this finite range are checked exactly; the
residue and affine argument extends the inequality to every guarded input.

For any legal block, regardless of k+s,

\[
B_{k,s}(Z)\le Z^4.
\tag{4}
\]

Indeed 2^k<=Z and 3^k<=4^k give
F_k(Z)<=Z^2/2048+16679/2048<Z^2 for Z>=128. If s>0,
2^s<=F_k(Z)-7 implies
G_s(F_k(Z))<=7+(F_k(Z)-7)^2<F_k(Z)^2.
All intermediate states are positive integers greater than8.

Suppose q<=4 blocks have k+s>=19, and c others occur. Apply (3),(4)
to log Z, divided at each stage by 4 to the power of the number of
large blocks already passed. A large block does not increase this
potential; every other block reduces it by more than ln(4/3)/4^q.
Positivity of the final potential gives

\[
c<\frac{4^q\ln Z_0}{\ln(4/3)}<1024\ln Z_0,
\quad t=c+q<2048\ln R+3076.
\tag{5}
\]

Here ln(4/3)>1/4 and ln Z_0<ln8+2ln R<3+2ln R.
Multiplication by11 and the cost bound g<=11t+3 give
g<22528ln R+33839.

Both classes end at the actual merger of L5181 and have companion rank
at most R/2<8R/9. Their displayed universal constants therefore meet
L5167. This proves summability of their correction costs. It does not
bound the positive occupation after the last admitted merger, prove
the terminal guard for every source, or bound every source's number
of large blocks. Reusing the original-entry height at a later unrelated
entry would be invalid without its actual prior height and clocks.

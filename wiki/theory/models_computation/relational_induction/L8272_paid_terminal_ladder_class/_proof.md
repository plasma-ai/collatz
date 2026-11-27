---
name: theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_proof
desc: "A ternary congruence preserves the full native source; a binary refinement licenses a paid fixed-word ladder identity."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_proof

***

All variables are ordinary integers. Use the native word conventions of
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261]]:

    V=OOOOEOOOEEE, B=EO V^5, P=OOEOOEEEOOEOEEEO,
    W=OOE V^53 B^7 P.

For any word F, its affine data mean
T_F(x)=(A_F*x+C_F)/D_F, with A_F=3^(number of O) and
D_F=2^(length). Here K=633, L=1001, and K+45=678.
Set A0=2^64, B0=2^64-5*3^43 and d0=3^43. Define

    R=(d0*C*2^(-L)-B0)*A0^(-1) modulo 3^678.

The retained finite calculation gives R=-1 modulo 3 and
v3(R+1)=43. The order of 2 modulo 3^678 is 2*3^677:
its order modulo 3 is two, and successive cubing increases
v3(2^(2*3^j)-1)=j+1 by one. Thus powers of 2 run through every
unit residue, and there is one exponent class e=e53 modulo 2*3^677.
Its exponents are odd; the identity v3(2^e+1)=1+v3(e) gives
v3(e)=42 throughout that class.

Write

    AN=2^L*A0, BN=2^L*B0-d0*C, DN=d0*3^K,
    n=(AN*2^e+BN)/DN,
    k=(A0*2^e+B0)/d0, z=(2^e+1)/3^42.

Since 9*DN=3^678, the defining congruence makes n integral and
divisible by 9. Exact finite comparisons give

    128*AN>DN>64*AN,
    e53>bit_length(abs(BN))+610.

The least representative is positive. Integer coefficient comparison
then gives 2^(e-7)<n<2^(e-6) for e>=e53; for example the lower
comparison is (128*AN-DN)*2^e+128*BN>0. The upper comparison
has the positive coefficient DN-64*AN. The stated bound dominates
both constant terms, and all larger representatives work.

The expression k is integral and equals T_W(n). Endpoint integrality
forces every letter of W to be native. Moreover z is positive odd
with v3(z)=1, and

    k+1=4w, w=(2^62*z-3)/3,
    w=3 modulo 4, u=2^60*z-1.

Thus k follows OOEO to 9u+2. Since v2(u+1)=60, the next
twenty OEO blocks are native and end at 3^42*z-7=2^e-6.
No earlier native guard has been discarded.

The further word EOEE O^(e-4) is native and reaches
X=3^(e-3)-1. The positive integer m=2^(e-9)-1 is below n
and follows O^(e-9) to H=3^(e-9)-1. Put

    F=EEEOOOOOEOOEOEOOEEEEOEEEOOOEEEEEEOEEEEEEOEEEEOOEO,
    G=EEEEEOEOOEOEOEOOEOOEEOOEOOEOOOOEEEEOOOOEEOEEOOOEE.

Both words have length 49. Direct affine calculation gives

    A_G=3^6*A_F, D_F=D_G=2^49,
    C_F-A_F=C_G-A_G.

Consequently T_F(Y-1)=T_G(Y/3^6-1) whenever those words
are native. At Y=3^(e53-3), their native guards are checked modulo
2^49. Since 3^(2^47)=1 modulo 2^49, every

    e=e53 modulo 2^47*3^677

has those same two guards and retains the full ternary exponent class.
Taking Y=3^(e-3) gives an actual merger of X and H. Concatenating
the native words above proves n co-orbits the strictly smaller m on
this infinite refinement. The unequal original witness clocks differ
by the lengths of their already performed macros; the local word
identity has equal clocks.

These comparisons and identities are exact finite reductions, replayed
by the maintained evidence. No search coverage, rational continuation,
or presumed convergence of an arbitrary integer is used. Other binary
refinements remain a separate coverage obligation.

---
name: theory/g0_cycles/L10342_first_descent_cost_slices/_proof
desc: Exact first-descent residues give a complete first-run slice and an all-length bounded-cofactor slice for a nonlinear source cost.
tags: []
sources: []
created: '2026-10-29T22:30:00Z'
updated: '2026-10-29T22:30:00Z'
---

# theory/g0_cycles/L10342_first_descent_cost_slices/_proof

***

## Elementary cost and the shared intermediate integer

Write L=log_2(3), A=a+1 and Z=3^(b+1)v+1. The first equation implies

    3^(a+1)r > 3*2^(e-1),
    v < 4*3^a*r/2^(b+e),
    b+e+log_2(v) < La+log_2(r)+2.                         (1)

The additive term is strictly less than one third of the main term.
Also Z<4*3^b*v. Hence

    U < 64*27^(a+b)/(2^(6a+3e)*r^7).                     (2)

If r>=2^b, this is bounded by
2^(6-3e)(27/64)^a(27/128)^b<1. In a fixed first-descent source
class Z=kr+c with k,c>0. For a larger source r_new in that class,
Z_new/Z<r_new/r, so U_new/U<(r/r_new)^7. Taking
r_new=r+2t*2^(b+e), t>=1, preserves the odd quotient and exact run type.
This compares source classes, not successive vertices of one orbit.

For a compatible second descent, put M=3^(b+1)v>1. Its same intermediate
integer v gives

    W=M/2^f+1/2-1/2^f <= (M+1)/4=Z/4.

Thus U<=1 implies 3b+3log_2(W)<=6a+10log_2(r). If
d=b+nu_2(W)-2a>0, use L-1<3/5, justified by 3^5<2^8, to get
(L-1)d<(3/5)d<=2log_2(r). If d<=0 the desired inequality is automatic.
For r=1 the displayed bound forces d<=0. This proves the sufficient
implication, not a converse.

## A first-descent cone

Put x=log_2(r) and W_max=Z/4. Inequality (1) gives

    log_2(W_max)<(L-1)b+La+x+2-e.

If U>1 then b+log_2(W_max)-2a>10x/3. Combining these and L<8/5 yields

    35x<24b-6a-15(e-2).                                  (3)

This is condition C. Comparing (3) with (1) yields

    11b+50(e-2)+35log_2(v)<50a.                           (4)

Consequently 2<=e<=a+1, 1<=b<50(a-e+2)/11 and r<2^b.
Since the actual source is an integer, it must be the least positive
representative of

    r=(1-2^(e-1))*3^(-a-1) mod 2^(b+e).                  (5)

Its quotient v must be odd. This is the finite reduction for fixed a.
The same cone is necessary for a failure of V directly: if
W=2^ell*w with w positive odd, positivity at both descents gives

    ell+log_2(w)<(L-1)b+La+x+4-e-f.

A failure therefore implies

    35x+15log_2(w)<24b-6a-15(e+f-4),                     (6)

which implies (3). It also implies the refined budget

    11b+50(e-2)+15(f-2)+35log_2(v)+15log_2(w)<50a.

The certificate Q=2^[6a+15(e+f-4)]r^35w^15/2^(24b)>=1 is thus
another sufficient condition for V. Its uniform validity is not assumed.

## Complete first-run slice

For each 1<=a<=256, enumerate 2<=e<=a+1 and integers

    max(1,floor((6a+15(e-2))/24)+1)
       <= b <= floor((50(a-e+2)-1)/11).

Compute (5), check (3) exactly as r^35<2^(24b-6a-15(e-2)),
and retain only odd quotients. These are all potential C states,
without any cutoff on r or the second descent. The complete 10104670
tuples leave precisely

    (a,r,b,e,v)=(11,1,5,5,519).                           (7)

Here 3^12+15=2^10*519. The compatible second descent has f=2,
W=94588, ell=2 and w=23647. Its first cost is

    U=(94588/131072)^3=13222943861023/35184372088832<1.

Its Q is 23647^15/512>1. This proves both sufficient bounds and V
through a=256 for all positive odd sources satisfying the stated rows.

## Two logarithms remove the unbounded first-run tail at fixed cofactor height

Assume 3 does not divide r. The first equation gives

    e-1=nu_2(3^A*r-1),
    b+e=nu_2(3^A*r+2^(e-1)-1).                            (8)

Put R=max(1,log_2 r), T=max(ln(4A+4),10). The Bugeaud--Laurent
Theorem 3 interface in L591 gives, for independent 3 and an odd
rational beta with logarithmic height at most h and h>=ln 2,

    nu_2(3^A-beta)<260*h*T^2.                              (9)

Here p=2, D=f=g=1, log A_1=ln 3 and log A_2=h. Its coefficient is
48 ln(3)/(ln 2)^4<260: use ln 3<(8/5)ln 2 and ln 2>2/3.
Its b'=A/h+1/ln 3<(3/2)(A+1), and
ln ln 2+2/5<ln 2, so the variable logarithm term is less than
ln(3(A+1))<ln(4A+4); both constant terms are at most 10.
Every odd rational, including a negative one, is a principal unit at 2.

For the first valuation take beta=1/r. If r>1, normalization gives
multiplicative independence and h=R is valid. If r=1, LTE gives
e-1<=2+log_2 A<260*T^2*R. For the second valuation take
beta=-(2^(e-1)-1)/r. Its logarithmic height and ln 2 are bounded
strictly by max(R,e-1). In the dependent case |beta|=3^z for an
integer z, by rational prime valuations. Then
nu_2(3^A+3^z)<=2, contrary to b+e>=3. Thus (9) applies twice and gives

    b+e<260^2*T^4*R=67600*T^4*R.                         (10)

Condition C implies b>a/4, so it requires a<270400*T^4*R.
These conclusions concern the first row alone; no terminal valuation
or failure of V was assumed in deriving (8)--(10).

For r<=2^20 and a>=2^48, the condition is impossible. On a band
2^k<=a<2^(k+1), k>=48, T<k+4 and R<=20. The exact comparisons

    4*260^2*20*52^4<2^48,
    53^4<2*52^4

give the base and decreasing ratio for every later band. This proves
the infinite tail, rather than extrapolating a finite computation.

## Exact intermediate logarithms and finite bottom

Restrict to the 1365 positive odd r<=4095 prime to three. For
320<=a<2^48, C requires b>a/4>=80. Hence

    3^(a+1)=(1-2^(e-1))/r mod 2^80.                      (11)

The subgroup generated by 3 has order 2^78 and consists precisely of
residues 1 and 3 modulo 8. For every r and e=2,...,80, and one tag
e=81 representing every e>=81, compute its unique exponent
0<=A_0<2^78 when it exists. The last tag has target r^(-1).
After removing the exponent parity, successive binary lifting with 9
uses nu_2(9^(2^j)-1)=j+3. Each answer is substituted into
3^A_0 modulo 2^80; planted small roots test detection in the forbidden
interval as well as at its ends.

There are 54562 roots and 54638 targets outside the subgroup. None
lies in [321,2^48]. The least positive root is 10037714900447485 at
(r,e)=(1051,72). Root zero and later representatives cannot enter
that interval because the period is 2^78.

For 1<=a<320 reconstruct the actual first descent from (a,r):
e=nu_2(3^(a+1)r-1)+1, b+e=nu_2(3^(a+1)r+2^(e-1)-1).
The finite check includes all 2048 odd r<=4095, even multiples of
three: 653312 states, 326639 with b>=1. It finds only (7) in C.
This establishes the all-a classification for normalized r<=4095.

For arbitrary r with h=nu_3(r), replace (a,r) by (a+h,r/3^h).
The product 3^(a+1)r and the first quotient v do not change. The
left-to-right ratio of (3),
F=2^[6a+15(e-2)]r^35/2^(24b), is multiplied by (64/3^35)^h<1.
A C state whose normalized cofactor is at most 4095 must normalize
to (7). But its h>=1 preimages have
F=(3^35/64)^h/512>1. Thus (7) itself is the only C state in that
entire normalized-height region. Since it satisfies U<1 and Q>1,
the claimed union of slices follows.

## Controls, integration and verification scope

At offset q the additive constants are q(2^(e-1)-1) and
q(2^(f-1)-1). The offset-five state (a,b,e,f,r,v,W,ell)=(2,3,2,3,1,1,12,2)
has V ratio 3/2 and Q=3^15/2^45<1. Rational normalization loses
the common positive integer source and quotient. The actual offset-five
17-cycle and offset-59 cycle retain their own constants and are not
excluded. At negative offset the signs change; 3x-1 through 5 and 17
has transplanted unit U values 125/64 and 4913/512 on selected triples.
Multiplier five uses powers of five and the shift n+1/3, so these
formulas and the inequality log_2(3)<8/5 are not its argument. The
trivial unit cycle has no positive ascent run.

The published Theorem 3, as imported in L591 part C, is an external
premise. Its parameter definitions and negative-unit scope have been
checked in the held transcription's section 2; no new independent
verification of its published proof is claimed. The finite computations
verify their stated complete reductions, not the open uniform cost,
arbitrary-run propagation, least-cycle flatness, or L526.

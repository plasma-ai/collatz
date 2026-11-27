---
name: research/spine_potential/g1_tower_kill_l527/finite_boundaries/resonance_drift
desc: "Fixed-offset and scalar resonance drift failures with exact positive integer reset families."
tags: []
sources: []
created: 2026-10-26T16:41:23Z
updated: 2026-10-26T16:41:23Z
---

# research/spine_potential/g1_tower_kill_l527/finite_boundaries/resonance_drift

***

Put alpha=log2(3), fix kappa>0, and write Pi for [[theory/g1_tower/L3580_priced_resonance_resource/_index|the finite fully priced resonance resource, including its pole asymptotics (B14)-(B15)]]. The following arguments test stronger drift claims; they are author deductions, not whole-target exclusions.

The preceding examples suggest recording hidden long all-one blocks before
they are exposed by multiplication. For kappa>0 and a finite set C of positive
odd integers containing 1, consider


```text
R_(kappa,C)(M)=sup_(a>=0,c in C)
                   [v2(3^a M+c)-kappa a],           (B9)
```

on positive odd integer banks M. This uses unbounded arithmetic lookahead
and is outside the finite-pattern obstruction.

The fixed-dimensional estimate (B10), with its nondegeneracy and outside factors,
is derived in [[theory/g1_tower/L3580_priced_resonance_resource/_proof|L3580's source specialization]].
It is the explicit published premise throughout this page.



In particular, (B9) is finite for each positive integer M. Applying (B10)
to 3^a M and c, with epsilon<kappa/alpha, bounds its score by
(1+epsilon)log2 M+constant-(kappa-epsilon alpha)a, uniformly over the finite C.
This finiteness is an arithmetic theorem, not an inference from truncating a.

Nevertheless, R has unbounded upward jumps in exact fixed-depth resets.
Fix d>=2 with C_d=3^d+2^(d+1)>max C. There is an infinite arithmetic
progression of L for which the positive odd integers


```text
M_0=(2^(L+d+2)-C_d)/3^(2d),
M_1=(2^(L+1)-1)/3^d
```

satisfy


```text
3^d M_0+1=2^(d+1)M_1,
3^d M_1+1=2^(L+1).                                 (B11)
```

Indeed 2 generates the units modulo 3^(2d), so solve
2^(L+1)=1+3^d/2^(d+1) modulo 3^(2d); reduction modulo 3^d gives the second
division. The original anchor 2^d M_0-1 has depths d,d,L and gaps 1,1.
All banks are from this one original integer in each member of the family.

The first potential is bounded uniformly in L; the second is at least
L+1-kappa d. Here is the uniform bound, which is not supplied by the finite
table. More generally set M_N=(2^N-C_d)/3^(2d). For a<2d, clearing the odd
denominator leaves 2^N-C_d+c3^(2d-a), whose constant term is nonzero because
C_d is coprime to 3. Its valuation stabilizes. For a=2d+b, put


```text
W=C_d3^b-c,
3^a M_N+c=3^b2^N-W.
```

W is nonzero since C_d>max C. If v2(W)<N, the valuation is v2(W); the
two-term form of (B10), with epsilon<kappa/alpha, bounds its score uniformly.
If v2(W)>=N, the same theorem with epsilon=1 gives N<=alpha b+C_1. The
three-term form applied to 3^b2^N,-C_d3^b,c gives


```text
v2(3^a M_N+c)<=epsilon(N+alpha b)+C_2.
```

Its subsums are nonzero: 2^N>C_d, C_d3^b>c, and the full expression is
positive. Taking epsilon=kappa/(4alpha) makes the score <=C_3-kappa b/2.
The constants depend on d,kappa,C, but not N or b. This proves the bound.

The natural height-minus-resonance repair fails in the other direction.
For any d>=2 let h=2^(d-1), a_0=d+h, and let L run through multiples of
2*3^(a_0-1). Put


```text
B=(3^h-1)/2^(d+1),
M_0=(2^L-1)/3^a_0,
M_1=(2^(L-d-1)+B)/3^h.                              (B12)
```

LTE, or its elementary repeated-squaring proof, gives v2(3^h-1)=d+1,
so B and both banks are odd. They satisfy
3^d M_0+1=2^(d+1)M_1: this is again an actual depth-d to depth-d, gap-one
reset. R(M_0)>=L-kappa a_0, whereas R(M_1) is bounded uniformly in L.
The preceding uniform argument applies with a positive constant B instead
of -C_d; then no constant-term cancellation is possible for positive c.
Since log(M_1/M_0) tends to alpha d-d-1, adding any fixed logarithmic height
term cannot compensate for either unbounded jump in (B11) or (B12).

The price also removes the hoped-for free reset gain. From
2^k M'=3^d M+A and any candidate (a,c) at M', the exact pullback has offset
C'=3^a A+2^k c and


```text
v2(3^a M'+c)-log2 c-kappa a
  <=Pi_kappa(M)+kappa d
         +log2(1+3^a A/(2^k c)).                    (B16)
```

The k bits of denominator precision cancel against the necessary log-offset
price. The displayed estimate is not a strict drift theorem; its last term
is not uniformly bounded over all candidates. On the balanced subrange
3^a A<=2^k c it yields only an upper increase kappa d+1.

Both signs and their logarithmic-height corrections can be tested more
decisively with (B14)-(B15). Consider


```text
H(d,M)=beta Pi_kappa(M)+lambda log2 M+mu d+b(d,M),     (B17)
```

where b(d,M) is bounded in M for each fixed d, and H is bounded below in M
for every d. The positive-limit family M=2^N+1 and (B15) force lambda>=0.

If beta<0, the reset (B12) has Pi(M_0)=L-kappa a_0 and Pi(M_1)=o(L),
while log(M_1/M_0) stays bounded. Hence H has unbounded upward jumps there.

If beta>=0, use an arbitrarily long actual constant-depth chain. Put


```text
A=3^d, B=2^(d+1), d>=2,
C_j=(A^j-B^j)/(A-B),
M_j=(B^(r-j)2^L-C_(r-j+1))/A^(r-j+1), 0<=j<=r.      (B18)
```

For each fixed r there are arbitrarily large L making all banks positive
odd integers. Solve B^r2^L=C_(r+1) modulo A^(r+1), using that 2 generates
its units. The identity
C_(r+1)=A^(r-j+1)C_j+B^j C_(r-j+1) then gives every intermediate division.
The banks satisfy B M_(j+1)=A M_j+1, so every hop has the same depth d and
gap one in one positive integer trajectory.

For each fixed r, (B14) gives, eventually in L,


```text
Pi(M_r)-Pi(M_0)=log2 C_(r+1)-(d+1)r+kappa d r,
log2(M_r/M_0) -> r(alpha d-d-1).                     (B19)
```

Since log2 C_(r+1)=alpha d r+O_d(1), the change in (B17), after first
letting L be sufficiently large for each r, is


```text
r[beta*((alpha-1+kappa)d-1)
              +lambda*((alpha-1)d-1)]+O_d(1).
```

If beta or lambda is positive this grows positively with r. If both vanish,
H is bounded on this fixed-depth slice and cannot decrease by a fixed positive
amount over arbitrarily long such chains. Consequently no member of (B17)
can have uniform strictly negative drift on all depth-d to depth-d, gap-one
resets for every sufficiently large d. This excludes the reset version of
the global drift supplier (B1) in the research index in this explicitly defined class, including either sign of Pi and a
bounded correction at each depth. It is not a theorem about arbitrary
unbounded bank functions or orbit-conditional drift.

## Two nonlinear scalar repairs, and the information their failures lose

The affine obstruction does not rule out nonlinear functions of Pi and real
height. Two such repairs were constructed and tested rather than dismissed.
Write H=log2(2M). In the first, kappa=1/2 and


```text
F(M)=H f(Pi/H),    f(t)=t/(1+t)^5.                    (B20)
```

This nonnegative function passes the earlier one-scale pole tests. At t=1,
f=1/32 and f'=-3/64, so the fixed-depth chain's first-order coefficient is
[((alpha-1-3/4)d)-1]/32<0. The negative-to-positive pole reset also lowers it.
That success is insufficient because two separated valuation gaps change the
maximizing resonance.

For d>=2, put h=2^(d-1), a_0=d+h, P=2*3^(a_0-1),
B=(3^h-1)/2^(d+1), and for positive integers t let N=4Pt+1,K=3Pt. Then


```text
M_0=(2^N-2^K-1)/3^a_0,
M_1=(2^(N-d-1)-2^(K-d-1)+B)/3^h                     (B21)
```

are positive odd integers, and 3^d M_0+1=2^(d+1)M_1 is an actual depth-d
to depth-d, gap-one reset. Divisibility follows from N=1 and K=0 modulo P;
the second bank follows from the recurrence and the displayed exact power
of two. Along this family


```text
Pi(M_0)/H_0 -> 3/4,     Pi(M_1)/H_1 -> 1/4.
```

Here is the all-exponent justification, distinct from a finite scan. Apply
(B10) to the four signed terms after clearing the fixed odd denominator.
For (2^N-2^K-C)/3^h, with fixed C odd and prime to 3, the nondegenerate
candidates have score at most epsilon N+(epsilon alpha-kappa)a+O(1).
The only possible vanishing subsums are
c3^h=C3^a or c3^h=(2^K+C)3^a. Cancellation with 2^K alone is impossible
because c is odd. The first type gives K+O(1), and the second gives
N-K+O(1), provided the 3-adic valuation of its offset is bounded. If that
valuation varies, it must instead be retained explicitly. In (B21) it is
bounded: 2^K+1 is 2 modulo 3. For the positive-constant numerator
2^N-2^K+B, only c3^h=(2^K-B)3^a can cancel a negative subsum; its
3-adic valuation is again bounded in (B21), since K is fixed modulo the
necessary power of 3 and 2^(K-d-1)-B is a 3-adic unit. All other candidates
are o(N), uniformly in a,c, by taking epsilon arbitrarily small. Thus the
initial maximum has ratio 3/4 and the terminal one 1/4. Since


```text
f(1/4)-f(3/4)=1902592/52521875>0,
```

(B20) has an unbounded positive drift. A bounded fixed-depth correction
cannot repair it. The concrete finite tests use d=2 and N=217,433,649.

A second repair is kappa=1 and


```text
F(M)=H max(0,3 Pi/H-2(Pi/H)^2).                       (B22)
```

It passes the preceding 3/4-to-1/4 test and the one-scale pole controls.
To test an interior maximizing gap, take an arbitrarily long fixed-depth
chain with A=3^d,B=2^(d+1), C_j=(A^j-B^j)/(A-B), and


```text
M_j=[B^(r-j)(2^N-2^K)-C_(r-j+1)]/A^(r-j+1),
              0<=j<=r.                             (B23)
```

Fix d>=2 and r. Let P=2*3^(d(r+1)-1), choose K=2Pt and N=5Pt+e,
where 2^e=1+C_(r+1)/B^r modulo A^(r+1). This right side is a unit
modulo 3, equal to 2 there, so an e exists. The same identity for C_j as
in (B18) proves all intermediate divisions and the actual reset equation.
K is even, and C_(s+1)+B^s2^K is 2B^s modulo 3. Hence its winning offset
has no hidden ternary gain. The four-term argument just given now shows,
for s=r-j and h_j=d(s+1),


```text
Pi(M_j)=N-K-kappa h_j+o(1),
Pi(M_r)-Pi(M_0) -> kappa d r,
H_r-H_0 -> r R_d,    R_d=(alpha-1)d-1>0.
```

Indeed the large-offset resonance wins at ratio 3/5, the small-offset
resonance has ratio 2/5, and every nondegenerate candidate is o(N).
For f(t)=3t-2t^2 at t=3/5 one has f'=3/5 and f-t f'=18/25. Therefore


```text
F(M_r)-F(M_0) -> r[(18/25)R_d+(3/5)kappa d]>0.       (B24)
```

Letting r grow after the large-N limit defeats a bounded correction at
fixed depth as well. The finite evidence checks d=2,r=2,N=2581 and 5011.

Only these two nonlinear couplings are refuted. In particular, the examples
show why a single maximizing score loses information about the ordered set
of valuation gaps; they do not prove a barrier for every nonlinear function
of that set or for an orbit-conditional construction.

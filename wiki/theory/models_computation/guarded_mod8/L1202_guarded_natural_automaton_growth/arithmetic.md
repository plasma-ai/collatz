---
name: theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/arithmetic
desc: "Selected integral inverses, 110 chains and a powers-of-three covering argument."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/arithmetic

Write T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. A guarded step has
n not congruent to 7 modulo 8. Write l(n)=floor(log_2 n).

## 1. A selected guarded inverse, with a smaller bound

For every positive y prime to 3 choose J by the following table.

| y mod 9 | 1 | 2 | 4 | 5 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| J | 4 | 3 | 6 | 3 | 4 | 5 |

Then n=(2^J y-1)/3 is an odd positive integer, n=5 mod 8, and 3 does
not divide n. These assertions follow respectively from 2^J y=1 mod 3,
3n=-1 mod 8, and 2^J y not equal to 1 mod 9, checked on the six rows.
The orbit is

    n -> 2^(J-1)y -> 2^(J-2)y -> ... -> y.

All sources are guarded. Since J>=3, n>=y; every other intermediate
point is >=y as well. Thus arbitrarily large y have such predecessors
through arbitrarily large guarded points. Iterating gives a backward
chain with t odd steps and total length p<=6t.

This proof makes one selected predecessor prime to 3. It does not assert
that both 4n+1 and 16n+5 are prime to 3: the latter assertion would be false.

The binary-band conclusion needed for the analogue of r5 Lemma 11.5 is
unchanged except for 6t in place of 4t. If

    y=Y_hi*2^(h+L)+Theta*2^h+Y_lo,

with Theta<2^L, Y_lo<2^h and Y_hi>=3^t, the predecessor has the form

    n=floor(Y_hi/3^t)*2^(h+p+L)+Theta'*2^(h+p)+Y',
    Theta'=floor((Theta+2^L*(Y_hi mod 3^t))/3^t),
    0<=Y'<2^(h+p).

For one inverse step, divide 2^J y by 3 with remainder 1; subtracting
that remainder changes only the low band. Repeat. The composition identity
for the middle band is just nested Euclidean division by 3. In particular
the high and middle bands are independent of the choices of J; only the
bounded low band and p change. A fixed t followed by the pumping limit in
r5 Theorem 11.8 therefore still has a bounded low-band error.

Standing: proved. The exact checks in `wiki/research/models_computation/guarded_mod8_termination/evidence/main.py` test all
y<=200000 prime to 3, including y=1. They are checks of the proof, not its
quantifier justification.

## 2. Guarded 110 chains

For j>=1 and z>=1 put n=2^(3j)z-5. For 0<=i<j, direct substitution gives

    T^(3i)(n)   = 9^i*2^(3(j-i))*z-5,
    T^(3i+1)(n) = 3*9^i*2^(3(j-i)-1)*z-7,
    T^(3i+2)(n) = 9^(i+1)*2^(3(j-i)-2)*z-10.

Their parities are 110 and none is 7 mod 8. After 3j steps the value is
9^j z-5. If 9^j z=2^e y+5, the next e steps halve to y. If 3 divides z,
the start is 1 mod 3. Coprimality to 3 is preserved by T.

For j a positive multiple of 6, (9/8)^j>2^(j/6), since 9^6>2^19.
If y>=5 then

    2^(l(n)+j/6) <= n*2^(j/6) < 9^j z
                  = 2^e y+5 <= 2^(e+1)y < 2^(l(y)+e+2).

The exponents are integers, so l(n)+j/6 <= l(y)+e+1. This gives a linear
bit-length gain using only integer inequalities.

Standing: proved. The check covers j<=30 and z<=128, all three formulas,
and the integer gain inequality when 6 divides j.

## 3. The heavy-family contradiction, with constants

The following implication is proved independently of the existence of a
heavy family for a given automaton. Suppose a nonnegative V satisfies:

1. V(Tn)<=V(n) on guarded steps from sufficiently large n prime to 3;
2. V(n)=0 for positive multiples of 3;
3. V(n)<=C(l(n)+1)^k G^l(n) for n prime to 3, where G>1;
4. for fixed words w,w_in,w_out, an integer h>=1 and c>0, every word
   eps in {0,1}* satisfies

       V(val(1 w_in w(eps) w_out)) >= c G^|w(eps)|,
       w(eps)= (w eps_1)^h ... (w eps_r)^h w.

These conditions are incompatible.

Set L=h(|w|+1), g=2^L, A=|w_in|+|w|+|w_out| and

    delta=2^(|w|+|w_out|) sum_{s<h} 2^(s(|w|+1)).

Changing eps_i from 0 to 1 adds delta*g^(r-i) to the integer represented
by the word. Thus, with Y_r=val(1 w_in w(0^r) w_out),

    y=Y_r+delta sum_{i=1}^r eps_i g^(r-i),   l(y)=A+rL.

By conditions 2 and 4 every Y_r is prime to 3. Put t=v_3(delta) and
e0=2*3^t. The units modulo 3^(t+1) are the powers 2^e with 0<=e<e0:
indeed v_3(4^s-1)=1+v_3(s), so the powers of 4 enumerate each fixed
nonzero residue class modulo 3, and multiplication by 2 switches classes.
Consequently some e<e0 has 3^(t+1) dividing 2^e Y_r+5.

We also need the following elementary covering fact. For g>=2 prime to 3,
M>=1 and r>=8g^2 M^2, the sums sum_{i in S} g^i, S contained in [0,r),
cover every residue modulo 3^M. To prove it, Fourier-count the subsets
with a specified residue xi. The zero character contributes 2^r.
For a nonzero character nu, among every 2M consecutive indices one has
distance ||nu*g^i/3^M||>=1/(2g) from an integer. Otherwise centered
representatives multiply by g for 2M steps, contradicting g^(2M)>3^M
and the nonzero starting representative. At such an index,
|1+exp(2 pi i nu*g^i/3^M)| <= 2(1-1/(2g^2)); this follows from
sin(pi x/2)>=x for 0<=x<=1. There are at least 4g^2 M disjoint runs,
so each nonzero character product has modulus <=2^r exp(-2M)
<2^r 4^(-M). Summing fewer than 3^M such products is strictly less
than 2^r. The subset count is positive. This proves the covering fact.

For any integer N>=1 choose

    j=6 max(N,t+1),  M=2j+1-t,  r=8g^2 M^2.

After selecting e as above, the covering fact, with the invertible
coefficient 2^e delta/3^t, selects eps so that

    3^(2j+1) divides 2^e y+5.

Therefore z=(2^e y+5)/3^(2j) is a positive multiple of 3. Section 2
provides n=2^(3j)z-5 prime to 3 and a guarded chain to y, with

    l(n)+N <= l(y)+e0.

For all sufficiently large N all its points exceed any fixed cutoff:
n>=3*2^(3j)-5 and the 110 portion never falls below its start, while
the halving portion never falls below y, whose length grows at least
quadratically in N. Also

    M <= 13(t+1)(N+1),
    l(y) <= C1(N+1)^2,
    C1=A+1352 g^2 L(t+1)^2.

The lower and upper bounds on V, with weak descent along this chain, give

    c G^N <= C(C1(N+1)^2+e0+1)^k G^(|w_in|+|w_out|+e0).

The right side is a fixed polynomial in N times a constant, contradicting
G>1. This proves the implication, including the cutoff needed because
the literal triple-suffix system does not simulate the small inputs 3,5.

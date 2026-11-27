---
name: theory/spine_potential/paid_excursion/L8987_necessary_original_three_exponent/_proof
desc: "Proof of L8987."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8987_necessary_original_three_exponent/_proof

***

For each integer L>=5 choose b_L in [0,2^(L-2)) with

    5*3^b_L = -1 mod 2^L,

and put k=b_L-2 and m=20*3^k-1. The identity
v2(3^(2^j)-1)=j+2 for j>=1 follows by induction: after the
base case, the additional factor 3^(2^j)+1 has valuation one.
Consequently 3 has order 2^(L-2) modulo 2^L; its powers fill exactly
the 2^(L-2) units congruent to 1 or 3 mod 8. The desired unit
-5^(-1) is 3 mod 8. This proves existence and uniqueness. Its exponent
is odd; b_L=1 is impossible for L>=5 because 5*3+1=16. Thus k>=1.

The source has coordinates (a,b,d)=(2,k,5). Its first two letters are
odd and the third is even. After those three steps the shifted state is
(5*3^(k+2)+1)/2, divisible by 2^(L-1). Therefore its first H=L+2
letters are 110 followed by L-1 odd letters. All coefficients are live:
the only halving after the initial rise leaves coefficient 9/8. At H,

    lambda_H=(3/2)^(L+1)/2.

At the preceding aligned u, at most three odd gains are removed, so
lambda_u is bounded below by a fixed positive constant times (3/2)^L.
For beta>=0, k+1<=2^(L-2) bounds (k+1)^beta above by 2^(beta(L-2));
for beta<0 it is at most one. In both cases beta<kappa makes the
quotient after any fixed polynomial clock unbounded. This proves the
three-map assertion, including constants independent of L.

For five use y=3x+1. Odd steps multiply y by 5/2; even steps send
y to (y+1)/2. The analogous order identity
v2(5^(2^j)-1)=j+2 for j>=0 shows powers of five fill the units
1 mod 4. Choose 7*5^(k+2)=-1 mod 2^L. The least exponent k+2
is even (the target is 1 mod 8) and greater than two for L>=5.
Then m=(28*5^k-1)/3 is a positive integer because k is even.
It has the same word 110 followed by L-1 ones, coefficient
(5/2)^(L+1)/2, and k+1<=2^(L-2). The same comparison forces
beta>=log_2(5/2)>1. No divergent five-map orbit is assumed or proved.

Exact finite illustrations include L=14,k=755,m=20*3^755-1,u=16,
where lambda_u/(u+1)=14348907/1114112>45/4. The source price
(3/2)^2*(k+1)^(1/2)*6 fails at L=128,
k=25140098044020734636080362390231171827,u=128; the evidence
checks a squared integer inequality and its complete finite live word.
For five the exponent-2/3 native price fails at L=14,k=308,u=16.

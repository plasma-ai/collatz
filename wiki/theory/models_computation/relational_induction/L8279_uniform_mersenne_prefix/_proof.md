---
name: theory/models_computation/relational_induction/L8279_uniform_mersenne_prefix/_proof
desc: "Original exponent congruences, the paid OOOE repair, and a complete short-word reduction for two uniform-prefix failures."
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# theory/models_computation/relational_induction/L8279_uniform_mersenne_prefix/_proof

Exact modular exponentiation gives the three stated residues b0.
The order of 2 modulo 3^6 is 2*3^5=486: the cube factorization
shows v3(4^(3^j)-1)=j+1, and reduction modulo 3 forces an even
exponent. Thus every displayed n is an integer. Reducing its formula
modulo 256 gives n=a modulo 256. All are positive since b>=40.

Put u=(2^b-1)/3 and m=4u. Then m=(243n+c)/256<n.
The initial native words F_a, for a=159,239,103 respectively, are
OOOOOEOO, OOOOEOOO, OOOEOOOO. Each reaches 9m+8. Hence

    n --F_a EE--> 9u+2=3*2^b-1 --O^b--> 3^(b+1)-1,
    m --EE-----> u ------------O E^(b-1)--> 1.

These are actual finite paths on the original exponent classes.
The companion v=2^(b+1)-1 follows O^(b+1) to the same source
endpoint. It is not itself paid, because v>n.

## The uniform paid repair

For a=103, b=466 modulo 486 implies b=16 modulo 18. The
word P=OOOE has affine data (27,19,16), so its predecessor at v is

    p=(16v-19)/27=(2^(b+5)-35)/27=(27n+3)/32.

The exponent congruence makes this an integer. It is positive and
smaller than n. Integral input and endpoint force all native guards,
or each of the four letters can be checked directly. Thus
P O^(b+1) from p merges with F_103 EE O^b from n, at clocks
b+5 and b+10 respectively. This closes this whole original family.

## The two uniform-prefix obstructions

Suppose a fixed word P has length L and k odd letters and gives an
integral predecessor at v for every exponent in one of the other
classes. Write its data as (3^k,C,2^L). Integral predecessors at
both b and b+486 imply

    3^k divides 2^(L+b+1)*(2^486-1).

Since v3(2^486-1)=6, necessarily k<=6. Every E divides the
affine constant by two, and every O replaces it by 3/2 times itself
plus 1/2. Thus the normalized constant is at most

    C/2^L <= (3/2)^k-1 <= 665/64.

If L>=10 and 0<p<n, then

    T_P(p)<(729/1024)n+665/64
          =2^b-1-3c/1024+665/64
          <2^b+10<2^(b+1)-1=v.

This contradicts the desired endpoint. The empty word is unpaid too,
since v>n. It remains only to test words of lengths 1 through 9 at
the least exponent b0. For each word, the sole candidate is
(2^L v-C)/3^k. Enumerating every such word gives no positive integer
candidate below n for either (c,b0)=(19,278) or (35,40).
The exact finite test, including the repaired third class, is in
[[research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/_index|the shared evidence]].
The proof has reduced every possible fixed word to that finite domain;
this is not a depth-capped inference about arbitrary incoming words.

Splitting b into finer exponent classes can allow more odd letters.
Choosing a word that depends on b or a different companion also
escapes the hypotheses. No eventual noncoverage or source divergence
is asserted.

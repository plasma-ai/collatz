---
name: theory/models_computation/pair_trace/L6070_deep_occupation_split/_proof
desc: "Canonical endpoint residues, the shallow conductor sum, and the exact geometric-gap law."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6070_deep_occupation_split/_proof

***

Use the shortcut map T_p(x)=x/2 at even x and (px+1)/2 at odd x,
where p>=3 is odd. A chronological binary word w of length t has
odd count P and positive carry C, so its affine formula is
2^t x=p^P m+C. Its unique least positive realizer r lies in
{1,...,2^t}. Write q for its endpoint and D=p^P.

## Canonical endpoint and the entry error

The integer r-2^t is a nonpositive realizer of the same word and has
endpoint q-D. Nonpositive integers are forward invariant. If P>0,
r-2^t is negative, since zero has only even symbols; a negative integer
cannot reach zero under T_p. Thus

```text
1<=q<D for P>0;   q=1 for P=0.
```

In particular q is exactly the least positive normalized-carry
residue C*2^(-t) modulo D, with the all-even convention stated above.
Every positive realizer is r+k2^t, k>=0, with endpoint q+kD. For an
integer B>=0 the exact number of these endpoints in [1,B] is

```text
N_w(B)=floor(B/D)+1_(q<=B mod D),
N_w(B)-B/D=1_(q<=B mod D)-(B mod D)/D.                 (1)
```

The error has absolute value less than one; for P=0 it vanishes.
This uses the least positive *integer* realizer, not an arbitrary
2-adic word or a chosen real representative.

Words in one (t,P,q) collision class have identical errors in (1).
Increasing C decreases their least source r but does not change the
endpoint or the error. For example, 5 --100--> 2 and 4 --001--> 2
have t=3,P=1,q=2. At B=2 both errors equal 1/3. Their combined
weighted error at s=2 is 2(3/8)^2/3=3/32>0. Source-lowering
collisions therefore do not automatically pay nonpositive entry.

## Sum at fixed conductor

Now specialize to p=3 and 1<s<2. Write z=2^(-s),
a_s=(1-z)^(-1), rho=3^s/(2^s-1), sigma=rho/3 and
kappa=log_3 rho. The binomial-series identity gives

```text
sum_(t>=P) binom(t,P) z^t = z^P/(1-z)^(P+1).
sum_(w:O(w)=P) (3^P/2^|w|)^s = a_s*rho^P.           (2)
```

Strict concavity of u^(s-1) at 1 and 3 yields
1+3^(s-1)<2^s. Hence m_3(s)<1, sigma<1, and 0<kappa<1.
For K=floor(log_3 B), the Haar main term of words with P<=K is

```text
H_sh(B)=a_s*B*sum_(P=0)^K sigma^P
       =B(1-sigma^(K+1))/(1-m_3(s)).                   (3)
```

Their signed entry correction R_sh is absolutely summable: by (1)--(2),

```text
|R_sh(B)| <= a_s*sum_(P=1)^K rho^P
           <= a_s*rho/(rho-1)*B^kappa.                (4)
```

This is an all-length bound. It does not truncate the inverse depth.
If P>K, then D>B and N_w(B)=1_(q<=B). There is at most one
positive realizer counted for this word; any further lift adds D>B
to its endpoint. Tonelli's theorem, followed by the finite shallow
partition, therefore gives exactly

```text
S(B)=H_sh(B)+R_sh(B)+Delta(B),
Delta(B)=sum_(m,t:x_t(m)<=B<3^O_t(m)) A_t(m)^s.        (5)
```

L6066 supplies finiteness of S(B), so every term in (5) is finite
for fixed B. This does not make the bound uniform in B. The omitted
deep Haar main term is
B*sigma^(K+1)/(1-m_3(s))=O(B^kappa).
Consequently S(B)=O(B) iff Delta(B)=O(B), and S(B)=o(B^s) iff
Delta(B)=o(B^s). The only unpaid term in this decomposition is
positive; dropping its arithmetic incidence cannot create cancellation.

## Exact count-indexed transfer

Every word with P odds has a unique presentation
0^e0 1 0^e1 ... 1 0^eP, with all e_i>=0. Leading zeros do not
affect q. Appending an odd symbol and e even symbols transforms
the normalized carry by

```text
q_P=(3*q_(P-1)+1)*2^(-(1+e)) modulo 3^P.              (6)
```

This is well defined from the residue modulo 3^(P-1), because the
factor 3 removes any ambiguity of its lift. Each output is a unit
modulo 3^P. Normalize each of e_1,...,e_P by the geometric law
(1-z)z^e. Summing e_0 contributes a_s; summing the total weight at
count P contributes a_s*rho^P by (2). Therefore

```text
Delta(B)=a_s*sum_(P>K)rho^P*mu_P({1,...,B}),            (7)
```

where mu_P is exactly the law (6). This is an auxiliary law on
all words, not random future symbols of one fixed integer. The
event q<=B is the actual integer incidence that still needs a bound.

## Controls and original sources

Original 27 has x_45=4616, O_45=33 and A_45=3^33/2^45.
Its full numerator is 2^45*4616-C=3^33*27. It is a term of
Delta(4616) and cannot be removed by an inverse-depth cutoff.

For the word (110)^j the plus-map least source and endpoint are
8^j-5 and 9^j-5. The minus map realizes the same word from 5 to 5.
Both clocks equal (9/8)^j. These identities follow by iterating
the affine three-step map (9x+5)/8, or (9x-5)/8. For B>=5 the
minus-map deep occupation is infinite: its repeated cycle heads
already have divergent total weight. The plus-map twins eventually
leave [1,B]. This control uses positivity and actual sources.

For p=5, canonical formula (1) still holds, but
sigma_5=5^(s-1)/(2^s-1)>1 on 1<s<2: indeed
5^(s-1)>4^(s-1)>2*2^(s-1)-1.
Thus the sublinear shallow estimate (4) is special to the
three-map range. Neither the canonical identity nor a finite
five-map enumeration is a convergence argument.

The proof supplies (1)--(7). The uniform positive bound on Delta,
or an early-head construction improving the original order, remains
unknown. Neither the conjecture nor its JOIN formulation is refuted.

---
name: theory/g1_tower/L3917_signed_inverse_window_boundary/_proof
desc: An exact signed predecessor language describes odd-run boundary banks and their positive reference across an earlier even step.
tags: []
sources: []
created: 2026-10-28T06:40:07Z
updated: 2026-10-28T06:40:07Z
---

# theory/g1_tower/L3917_signed_inverse_window_boundary/_proof

***

## Exact word correspondence

Use Y=x+1. The inverse odd and even rules are O(Y)=2Y/3 and E(Y)=2Y-1. At the ith run point Y_i=(3/2)^i*Y_0, with 2^i dividing Y_0. Along a backward side path with S<=i odds and e evens write

```text
Y'=2^e*(3/2)^(i-S)*Y_0-K.
```

The offset starts at zero and has rules K->2K+1 at an even and K->2K/3 at an odd. Before the ith odd the leading term is divisible by 3, so the odd guard is exactly 3|K. All leading terms are integers. The first letter is E, hence K>0 thereafter. At S=i put M=K+1; the unshifted bank is z=2^e*(x_0+1)-M.

The M rules are E(M)=2M and O(M)=(2M+1)/3. These are exactly the inverse branches of the signed shortcut map. They start at 1, first leave through 2, and cannot return to 1: neither doubling a value greater than 1 nor its legal odd inverse can produce 1. Thus the forward signed word is a first-hit word. Conversely those rules, together with the integer leading term and the same guards, give the literal positive bank for every signed first-hit word with i<=d. This also proves all intermediate parities. The next positive-map odd inverse requires z=2 mod3 and then has source (2z-1)/3.

Each even contributes one to K, multiplied by subsequent factors 2 or 2/3. The numbers of subsequent evens are 0,...,e-1, so 0<K<=2^e-1. Consequently z>=2^e*x_0>0. The first signed odd cannot occur after one even, since 2 is not 1 mod3; thus e>=2 for i>=1.

## Complete partition and mass

Follow any inverse path from x_d. It either reaches x_0, stops at one of x_1,...,x_d, or first leaves the backward run through the even alternative 2*x_i. This proves the set identity on the claim card. For a side path with more than i odds, stop immediately before the first (i+1)st odd. This gives exactly the bank above, including any evens after its ith odd. No later clock, height or odd-count cap is imposed.

The signed map is deterministic, so M determines its first-hit word and its counts. At a fixed e there are at most 2^e such positive M. Therefore

```text
sum (x_0/z)^2 <= sum_(e>=2) 2^e*4^(-e)=1/2,
sum_(e>E) (x_0/z)^2 <= 2^(-E).
```

The estimate concerns banks before their first extra odd. Their complete predecessor trees can still contain smaller sources.

## Sharp two-odd bound

Starting at signed reference 1, the first inverse odd requires an even number r of initial evens. At r=2 it gives 3. Every later doubling then stays divisible by 3 and permits no further inverse odd, so a word with at least two odds has r>=4.

At r=4 the first odd gives 11, and at least one more even is necessary before the second odd. Its normalized value is at most

```text
(2/3)*(11/16)+1/(3*32)=15/32.
```

If r>=6, the first normalized value is at most 43/64 and the second is at most (2/3)*(43/64)+1/(3*64)=29/64. Subsequent evens preserve M/2^e; every further odd strictly reduces it since (2M+1)/3<M for M>1. Equality is therefore exactly M=15 followed by any number of doublings, with two odds and 5+a evens.

## Crossing the preceding even

For i>=2, if x_0=(3^D*m-1)/2 with D>=1, substitution gives

```text
z=2^(e-1)*3^D*m+p0,
p0=2^(e-1)-M >= 2^(e-5)>0.
```

The leading term is divisible by 3. Thus the extra odd is legal exactly when p0=2 mod3. In that case p0>=2 and its reference p=(2p0-1)/3 is a positive integer. In particular M=15,e=5 has p0=1 and fails; M=30,e=6 has p0=2 and gives p=1.

While R>=1, a state X=2^h*3^R*m+p with positive integer p has exact transitions E:(h,R,p)->(h+1,R,2p) and O:(h,R,p)->(h+1,R-1,(2p-1)/3), the latter iff p=2 mod3. At R=0 the next guard also reads m; the reference may become nonintegral. The positive-reference invariant cannot be extended past that boundary without the full original-source guard.

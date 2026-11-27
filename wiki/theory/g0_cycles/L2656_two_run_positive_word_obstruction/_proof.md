---
name: theory/g0_cycles/L2656_two_run_positive_word_obstruction/_proof
desc: "A two-run transversal has a nonpositive decoded letter in the stated density range."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2656_two_run_positive_word_obstruction/_proof

***

Let t=A-K and normalize the least element of E to zero; translation
preserves both its run count and its decoded exponents. Since gcd(K,A)=1,
E contains one element of every residue modulo K. If it has exactly two
maximal consecutive runs, its first run is [0,p), with 1<=p<K. The
second run must occupy the remaining residues in order, so

    E=[0,p) union [p+cK,K+cK),  c>=1.

Take r=max(p,t). Then p<=r<K and 0<=r-t<p. Temporal succession subtracts
A, hence t, modulo K. The successive representatives r+cK and r-t give

    e=((r-t)-(r+cK)+A)/K=1-c<=0.

This contradicts positivity of every letter. The result is combinatorial
and does not require ordinary integrality or any determinant divisibility.

For K=3,A=5,p=c=1, the formal set {0,4,5} decodes to (3,2,0).
Its carry is 65, divisible by D=5, but its last letter is invalid. A
modular test without positive-word validity would admit this example.

The evidence checks the seam on all 310269 choices with 2<=K<=80,
K<A<2K, coprime counts, every p and c=1,2,3. The proof above, rather
than this finite test, supplies the uniform conclusion. The required
3x-1 and 5x+1 controls are consistent with it: their words in this
range do not have two runs. The 5x+1 cycle (1,3) has K=2,A=5 and is
outside the range K<A<2K.

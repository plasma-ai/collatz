[cut]

statement: |
  The displayed rational four-dimensional tensor tuple has strictly positive F,T of rank two, exact carry equalities, carry ranks (2,4,2), minimum digit row sum 21/8, and B2<=T. Its digit images have zero intersection, so no nonzero common subspace supports invertible restrictions of both digits. Nevertheless no nonzero nonnegative alpha and positive beta makes its canonical scalar value weak for every shortcut step from n>=2; it is not a full certificate.


[cut]

## Exact counterexample and its limits

It is false that every nonnegative tuple with exact carries, irreducible
F+T, and strict row growth has a positive invertible core. 

[cut]

Take u=(3/4,5/4)^T, x=(5/4,3/4)^T, v=(1/2,1/2), and

    Fr=2*u*v, Tr=2*x*v,
    Br0=u*v, Br1=I, Br2=x*v.

As a second factor take

    Fa=[[3/2,1/2],[1/2,3/2]],
    Ta=[[13/8,5/8],[3/8,11/8]],
    Ba0=[[2,1],[1,2]],
    Ba1=[[17/8,9/8],[7/8,15/8]],
    Ba2=[[9/4,5/4],[3/4,7/4]].

Each factor satisfies the six carry equalities. Hence so do
F=Fr tensor Fa, T=Tr tensor Ta, Bc=Brc tensor Bac. F and T are strictly
positive four-by-four matrices of rank two, their minimum row sum is
21/8, and the carry ranks are (2,4,2). The digit images are respectively
span(u) tensor R^2 and span(x) tensor R^2; their intersection is zero.
Any common subspace on which F,T are invertible would lie in this
intersection. Thus there is no nonzero invertible core at all.

This is NOT a full certificate. Its terminal comparison even holds
entrywise, B2<=T, but its initial B1 inequality fails for alpha=e1.
More strongly, no nonnegative nonzero alpha and positive beta can make
its value weak on every positive integer. The row l=(1,1,1,1) satisfies
lF=lT=4l. Since both digit matrices are strictly positive, after the first
digit either of the two possible state rows is bounded above and below
by positive multiples of l. Therefore all canonical values are bounded
above and below by fixed positive multiples of 4^length. The finite odd
prefixes 2^k-1 -> 3^k-1 contradict weakness by comparing the two uniform length bounds.


[cut]

---
name: theory/models_computation/relational_induction/L8269_finite_word_certified_heads/_proof
desc: "Every finite source word can occur beside a positively certified generic head; full top-bit provenance is additional information."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8269_finite_word_certified_heads/_proof

***

For the map with odd multiplier a and carry c, a length-L word F
with d odd letters has affine data (a^d,C,2^L). Its native input
residue is -C*(a^d)^(-1) modulo 2^L. Endpoint integrality implies
all intermediate guards, by induction on the word.

Suppose d>0. The contribution of the last odd letter to C is c times
a power of two. Every earlier odd contribution is divisible by a.
For (a,c)=(3,1),(3,-1),(5,1), C is therefore a unit modulo a^d.
The integer 2 generates the units modulo 3^d and 5^d. To check this
without an external premise, start with orders two and four modulo 3
and 5, then factor successive third or fifth powers: respectively

    v3(2^(2*3^j)-1)=j+1,
    v5(2^(4*5^j)-1)=j+1.

These orders equal the number of units. Choose M>=0 in the exponent
class making 2^(L+M+1)=C modulo a^d, increasing it until the power
of two is larger than C. Then

    y=(2^(L+M+1)-C)/a^d > 0

is an ordinary integer. It follows F natively to 2^(M+1), then
M even steps to 2. If d=0, take a sufficiently large power of two.
All intermediate values are positive for the three stated maps.

Now fix k and a source word W, whose native residue is r modulo 2^L.
Construct a basin lift for the head residue r-a^k. Its sum with a^k
has word W. If the extra condition y<a^k is wanted, first construct
y at k=1, then increase k in an exponent class preserving a^k
modulo 2^L until a^k>y. The same positive certified y works.

## Scope and controls

Each word is realized by its own finite input and certificate. There is
no common ordinary integer for an infinite chosen word. The controls
have disjoint native cycles despite this finite-word density, so it
cannot prove universal convergence.

The hard top-bit domain has extra original restrictions: n=2^b+h,
h>1, no source descent through b, and y=T^b(h) with h<=y<3^k.
For example y=4,k=3 is a certified generic pair, with source 31,
but cannot be a hard top-bit post-prefix state. Its only possible odd
h>1 with h<=y is 3. The allowed b before h's descent are 2 and 3,
which give (y,k)=(8,2) and (4,2), respectively. No theorem here
removes those constraints or disproves original-conditioned transfer.

The evidence exhausts all finite words through lengths 9,8,7 for the
three maps respectively, checks their literal prefixes, and verifies
the explicit power-of-two endpoint. The proof above, not that finite
calibration, supplies the universal quantifier over finite words.

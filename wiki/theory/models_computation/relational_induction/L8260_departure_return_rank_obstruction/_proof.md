---
name: theory/models_computation/relational_induction/L8260_departure_return_rank_obstruction/_proof
desc: "Two exact native expanding returns recharge each other and contradict every fixed rank in the stated family."
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:55:00Z
---

# theory/models_computation/relational_induction/L8260_departure_return_rank_obstruction/_proof

***

Words act from left to right under E(x)=x/2 on even integers and
O(x)=(3x+1)/2 on odd integers. A word with length d, k odd letters,
and carry c has affine map (3^k x+c)/2^d.

Write P(Y) for co-orbiting of 3Y-17 and 4Y-17. Two exact native returns survive upper-descent
pruning:

    Y=204 mod512: (OOEEOOOOE, OOOOOEOEE),
                  f9(Y)=(729Y-748)/512;
    Y=0 mod2048:  (V,V), f0(Y)=2187Y/2048, V=OOOOEOOOEEE.

Both increase Y on their positive domains. Each repeated run alone is
finite: f0 removes eleven units of v2(Y), while f9 removes nine units
of v2(M(Y)), where M(Y)=217Y-748>0, since M(f9(Y))=(729/512)M(Y).

Each run counter is local. Each recharges the other's counter without bound.
For every K>=12, put d=2^(K+1). The following exact congruences supply
positive native examples:

    f0: Y=2048u,
        u=(748+2^K)/(217*2187) mod d;
        v2(M(Y))=2, v2(M(f0(Y)))=K, v2(Y) drops 11.

    f9: Y=512u+204,
        u=(2^K-289)/729 mod d;
        v2(Y)=2, v2(f9(Y))=K, v2(M(Y))=11, then 2.

Every displayed division is inversion of an odd number modulo d. Adding
multiples of d supplies arbitrarily large positive inputs. There is no
identification of different finite inputs with one infinite itinerary.

More precisely, no fixed real a,b makes

    R(Y)=Y*2^(a*v2(Y)+b*v2(M(Y)))

strictly decrease on both complete macro guards. The f0 recharge family
forces b<=0; the f9 family forces a<=0, because their positive size
ratios remain bounded while K is unbounded. But f0 at Y=2048 then has
log2 rank increment log2(2187/2048)-11a-2b>0. This is an exact failure
of this specified rank family. It does not exclude state-dependent ranks,
other original-price heads, or a grammar which avoids these macro calls.

Full affine coefficient, carry, and native-residue identities are recomputed by `util/departures.py` in the linked evidence. Verification is author-recorded.
